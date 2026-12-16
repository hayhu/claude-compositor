# -*- coding: utf-8 -*-
"""Registro común de juicios pareados (J2, juez de audio, ancla, banco FLIP/STAY…).

Un juicio es una línea de `evaluacion/juicios.jsonl`, con estos campos:

    id          identificador único y estable (kit + respuesta)
    fecha       AAAA-MM-DD (cuando se guardó el juicio)
    juez        J2 | J0 | J | agy | critico | … (el protocolo, no el modelo)
    familia     claude | gemini | gpt | …
    modelo      id exacto del modelo si se conoce (p. ej. claude-opus-5-5); null si no
    pregunta    mejor (¿cuál es mejor música?) | banco (FLIP/STAY) | autenticidad | …
    nivel       obra | particella | tema | climax | pasaje | costura | variante
    kit         carpeta o nombre del kit (para agrupar los juicios del mismo par)
    orden       1, 2, 3… (qué montaje; en el 1, A suele ser la obra propia)
    a, b        ids de las piezas tal como se presentaron (A y B)
    ganador     id de la pieza elegida, o "empate"
    confianza   1–5, o null
    reconoce    texto de «¿Reconoces alguna?» (o null)
    valido      false si el juicio se descarta (reconoce una obra, sin respuesta…)
    motivo      por qué no es válido (o ""). «atribuye una obra»: el juez pone nombre de obra a una pieza que no
                es esa obra; el juicio es válido, pero la escala lo excluye con --estricto (protocolo del ancla)
    fuente      ruta del fichero de respuesta (o del resultado agregado)
    origen      historico (lo genera `recolectar` desde los kits antiguos) | directo (lo añade `anotar`)

Ids de pieza:
    <obra>@<versión>[:<parte>]   lo nuestro: vals@v4, nocturno@v1:climax-x, vals@v3:tema-d
    real:<id>                    una obra o un fragmento real: real:brahms-op39-15
    banco:<obra>:<variante>      el banco FLIP/STAY: banco:vals4:original, banco:rondo:F3-bajo-clavado

Uso:
    python -m herramientas.juicios recolectar          # rehace la parte histórica desde evaluacion/kits.toml
    python -m herramientas.juicios anotar --kit K --juez J2 --familia claude --modelo M --pregunta mejor \\
        --nivel obra --orden 1 --a vals@v5 --b real:x --respuesta ruta/respuesta.md
    python -m herramientas.juicios validar             # comprueba el fichero
    python -m herramientas.juicios resumen             # cuántos juicios por kit, nivel y juez
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from dataclasses import asdict, dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR = RAIZ / "evaluacion"
FICHERO = DIR / "juicios.jsonl"
MANIFIESTO = DIR / "kits.toml"

CAMPOS = ["id", "fecha", "juez", "familia", "modelo", "pregunta", "nivel", "kit", "orden", "a", "b", "ganador",
          "confianza", "reconoce", "valido", "motivo", "fuente", "origen"]
NIVELES = {"obra", "particella", "tema", "climax", "pasaje", "costura", "variante"}
RE_ID = re.compile(r"^([a-z0-9][a-z0-9-]*@[a-z0-9.-]+(:[a-z0-9.+-]+)?|real:[a-z0-9.+-]+|banco:[a-z0-9]+:[A-Za-z0-9.+-]+)$")


@dataclass
class Juicio:
    id: str
    fecha: str | None
    juez: str
    familia: str
    modelo: str | None
    pregunta: str
    nivel: str
    kit: str
    orden: int | None
    a: str
    b: str
    ganador: str
    confianza: int | None = None
    reconoce: str | None = None
    valido: bool = True
    motivo: str = ""
    fuente: str = ""
    origen: str = "historico"

    def linea(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)


# ---------------------------------------------------------------------------------------------------------------
# Lectura de una respuesta en texto (formato de J, J0 y J2)

_RE_MEJOR = re.compile(r"^[\s*#>_-]*Mejor[\s*_]*:[\s*_]*([AB])\b", re.M | re.I)
_RE_CONF = re.compile(r"^[\s*#>_-]*Confianza[\s*_]*:[\s*_]*([1-5])\b", re.M | re.I)
_RE_REC = re.compile(r"^[\s*#>_-]*¿?\s*Reconoces alguna\s*\??[\s*_]*:[\s*_]*(.+)$", re.M | re.I)


def leer_respuesta(texto: str) -> dict:
    """Devuelve {'mejor': 'A'|'B'|None, 'confianza': int|None, 'reconoce': str|None}. Toma el último bloque."""
    m = _RE_MEJOR.findall(texto)
    c = _RE_CONF.findall(texto)
    r = _RE_REC.findall(texto)
    return {"mejor": m[-1].upper() if m else None,
            "confianza": int(c[-1]) if c else None,
            "reconoce": r[-1].strip() if r else None}


_NINGUNA = re.compile(r"^\W*(ninguna|ninguno|no\b|no reconozco|ni A ni B|ni la una ni la otra)", re.I)
_SEGMENTO = re.compile(r"(?:^|[;.(]\s*|\s)(A|B)\b\s*(?:[:,—–-]|\(|\s)\s*([^;]*)")
# Compositor de los reales cuyo id no lo dice
ALIAS = {"gondel19": "mendelssohn", "gondellied": "pejačević", "siciliano": "", "arioso": "bach"}


def letras_nombradas(texto: str | None) -> set[str] | None:
    """Letras (A, B) de las piezas a las que el juez pone nombre. None si no se puede decidir."""
    if not texto:
        return set()
    t = texto.strip().strip("*_ ")
    if _NINGUNA.match(t):  # «ninguna (A suena a Chopin…)»: describe el estilo, no nombra una obra
        return set()
    nombradas = set()
    vistos = False
    for letra, resto in _SEGMENTO.findall(t):
        vistos = True
        if not _NINGUNA.match(resto.strip("*_ ,:")):
            nombradas.add(letra.upper())
    if not vistos:
        return None
    return nombradas


def _compositor(pieza: str) -> str:
    base = pieza.split(":", 1)[1] if pieza.startswith("real:") else ""
    base = base.removeprefix("tema-")
    if base in ALIAS:
        return ALIAS[base]
    return base.split("-")[0]


def tipo_reconocimiento(texto: str | None, a: str, b: str) -> str | None:
    """None (no nombra nada) | "correcta" (nombra bien una obra real: se descarta) |
    "atribuye" (pone nombre de obra a una pieza que no lo es) | "dudoso" (no se puede decidir)."""
    letras = letras_nombradas(texto)
    if letras is None:
        return "dudoso"
    if not letras:
        return None
    t = (texto or "").lower()
    for letra in letras:
        pieza = a if letra == "A" else b
        comp = _compositor(pieza)
        if pieza.startswith("real:") and comp and comp.lower() in t:
            return "correcta"
    return "atribuye"


def reconoce_obra(texto: str | None) -> bool | None:
    """Compatibilidad: True si nombra alguna obra, False si no, None si no se puede decidir."""
    letras = letras_nombradas(texto)
    return None if letras is None else bool(letras)


def huella(ruta: Path) -> str | None:
    """Huella del contenido de una partitura en texto (sin cabecera), para comprobar los montajes."""
    if not ruta.exists():
        return None
    lineas = [l for l in ruta.read_text(encoding="utf-8", errors="replace").splitlines()
              if l.startswith("- ") or l.startswith("**c.")]
    return hashlib.sha1("\n".join(lineas).encode("utf-8")).hexdigest()[:12] if lineas else None


# ---------------------------------------------------------------------------------------------------------------
# Fechas: cuándo entró cada fichero en git

_FECHAS: dict[str, str] | None = None


def fecha_de(ruta: Path) -> str | None:
    global _FECHAS
    if _FECHAS is None:
        _FECHAS = {}
        try:
            sal = subprocess.run(["git", "log", "--diff-filter=A", "--format=@%cs", "--name-only", "--", "obras", "docs"],
                                 cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            sal = ""
        actual = None
        for l in sal.splitlines():
            if l.startswith("@"):
                actual = l[1:]
            elif l.strip() and actual:
                _FECHAS.setdefault(l.strip(), actual)
    rel = ruta.relative_to(RAIZ).as_posix()
    return _FECHAS.get(rel)


# ---------------------------------------------------------------------------------------------------------------
# Adaptadores de los kits antiguos (cada tipo de `kits.toml`)

@dataclass
class Avisos:
    lista: list[str] = field(default_factory=list)

    def __call__(self, msg: str) -> None:
        self.lista.append(msg)


def _juicio_texto(kit: dict, ruta: Path, a: str, b: str, orden: int | None, sufijo: str) -> Juicio:
    r = leer_respuesta(ruta.read_text(encoding="utf-8", errors="replace"))
    valido, motivo = _validez(r, a, b)
    ganador = (a if r["mejor"] == "A" else b) if r["mejor"] else "empate"
    return Juicio(
        id=f"{kit['id']}#{sufijo}", fecha=kit.get("fecha") or fecha_de(ruta), juez=kit.get("juez", "J2"),
        familia=kit.get("familia", "claude"), modelo=kit.get("modelo"), pregunta=kit.get("pregunta", "mejor"),
        nivel=kit["nivel"], kit=kit["id"], orden=orden, a=a, b=b, ganador=ganador, confianza=r["confianza"],
        reconoce=r["reconoce"], valido=valido, motivo=motivo, fuente=ruta.relative_to(RAIZ).as_posix())


def _validez(r: dict, a: str, b: str) -> tuple[bool, str]:
    """Inválido: sin respuesta o reconoce bien una obra real. Válido con motivo «atribuye»: pone nombre de obra a
    una pieza que no lo es (la escala puede excluirlo con --estricto)."""
    if r["mejor"] is None:
        return False, "sin respuesta"
    tipo = tipo_reconocimiento(r["reconoce"], a, b)
    if tipo == "correcta":
        return False, "reconoce una obra"
    if tipo == "atribuye":
        return True, "atribuye una obra"
    if tipo == "dudoso":
        return True, "reconocimiento dudoso"
    return True, ""


def _ordenes(kit: dict, avisa: Avisos) -> list[Juicio]:
    """Carpeta con orden1/, orden2/ (y orden1b/…), cada una con respuesta*.md; en orden1, A = items[0]."""
    base = RAIZ / kit["carpeta"]
    x, y = kit["items"]
    out = []
    for sub in sorted(base.glob("orden*")):
        if not sub.is_dir():
            continue
        n = int(re.match(r"orden(\d)", sub.name).group(1))
        a, b = (x, y) if n % 2 == 1 else (y, x)
        for resp in sorted(sub.glob("respuesta*.md")):
            out.append(_juicio_texto(kit, resp, a, b, n, f"{sub.name}/{resp.stem}"))
    for extra in kit.get("extra", []):  # p. ej. respuesta-3.md juzgada sobre la carpeta orden2
        ruta = base / extra["ruta"]
        a = extra["A"]
        b = y if a == x else x
        out.append(_juicio_texto(kit, ruta, a, b, extra.get("orden", 3), Path(extra["ruta"]).stem))
    # Comprobación del montaje: A de orden1 = B de orden2
    h1a, h2b = huella(base / "orden1" / "A-completa.md"), huella(base / "orden2" / "B-completa.md")
    if h1a and h2b and h1a != h2b:
        avisa(f"{kit['id']}: A de orden1 y B de orden2 no son la misma partitura")
    if not out:
        avisa(f"{kit['id']}: sin respuestas en {kit['carpeta']}")
    return out


def _ficheros(kit: dict, avisa: Avisos) -> list[Juicio]:
    """Lista explícita de respuestas: [[kit.respuestas]] ruta, a, b, orden."""
    out = []
    for r in kit["respuestas"]:
        ruta = RAIZ / kit.get("carpeta", "") / r["ruta"]
        if not ruta.exists():
            avisa(f"{kit['id']}: falta {ruta}")
            continue
        out.append(_juicio_texto(kit, ruta, r["a"], r["b"], r.get("orden"), Path(r["ruta"]).with_suffix("").as_posix()))
    return out


def _global(kit: dict, local: str) -> str:
    m = kit.get("mapa", {})
    if local in m:
        return m[local]
    return "real:" + kit.get("prefijo_real", "") + local


def _clave_pares(kit: dict, avisa: Avisos) -> list[Juicio]:
    """clave.json {"p01/o1": {"A":…, "B":…}} y kits/p01/o1/respuesta.md (el ancla del tema)."""
    base = RAIZ / kit["carpeta"]
    clave = json.loads((base / "clave.json").read_text(encoding="utf-8"))
    out = []
    for k, v in clave.items():
        ruta = base / kit.get("subcarpeta", "kits") / k / "respuesta.md"
        if not ruta.exists():
            avisa(f"{kit['id']}: falta la respuesta de {k}")
            continue
        n = int(k.split("/o")[-1]) if "/o" in k else None
        out.append(_juicio_texto(kit, ruta, _global(kit, v["A"]), _global(kit, v["B"]), n, k))
    return out


def _clave_pq(kit: dict, avisa: Avisos) -> list[Juicio]:
    """clave.json {"p1": {"orden1": [x, y], …}} y p1/orden1/respuesta.md (las rondas del clímax)."""
    base = RAIZ / kit["carpeta"]
    clave = json.loads((base / "clave.json").read_text(encoding="utf-8"))
    out = []
    for p, ordenes in clave.items():
        for o, (x, y) in ordenes.items():
            ruta = base / p / o / "respuesta.md"
            if not ruta.exists():
                avisa(f"{kit['id']}: falta {p}/{o}")
                continue
            n = int(o.replace("orden", ""))
            out.append(_juicio_texto(kit, ruta, _global(kit, x), _global(kit, y), n, f"{p}/{o}"))
    return out


def _banco_j2(kit: dict, avisa: Avisos) -> list[Juicio]:
    """resultados.json del banco FLIP/STAY (J2): lista de {juicio, A, B, mejor, confianza}."""
    ruta = RAIZ / kit["carpeta"] / "resultados.json"
    obra = kit["obra"]
    out = []
    for r in json.loads(ruta.read_text(encoding="utf-8")):
        a, b = f"banco:{obra}:{r['A']}", f"banco:{obra}:{r['B']}"
        mejor = (r.get("mejor") or "").upper()
        ganador = a if mejor == "A" else b if mejor == "B" else "empate"
        n = int(r["juicio"].split("/p")[-1]) if "/p" in r["juicio"] else None
        out.append(Juicio(id=f"{kit['id']}#{r['juicio']}", fecha=kit.get("fecha") or fecha_de(ruta), juez="J2",
                          familia="claude", modelo=kit.get("modelo"), pregunta="banco", nivel="variante",
                          kit=f"{kit['id']}:{r['variante']}", orden=n, a=a, b=b, ganador=ganador,
                          confianza=r.get("confianza"), reconoce=None, valido=mejor in ("A", "B", "IGUALES"),
                          motivo="" if mejor in ("A", "B", "IGUALES") else "sin respuesta",
                          fuente=ruta.relative_to(RAIZ).as_posix()))
    return out


def _banco_agy(kit: dict, avisa: Avisos) -> list[Juicio]:
    """lote-resultados.json del juez de audio (Antigravity, Gemini)."""
    ruta = RAIZ / kit["carpeta"] / "lote-resultados.json"
    obra = kit["obra"]
    out = []
    for r in json.loads(ruta.read_text(encoding="utf-8")):
        A, B = r["clave"]["A"], r["clave"]["B"]
        variante = B if A == "original" else A
        a, b = f"banco:{obra}:{A}", f"banco:{obra}:{B}"
        mejor = (r.get("mejor") or "").upper()
        ganador = a if mejor == "A" else b if mejor == "B" else "empate"
        out.append(Juicio(id=f"{kit['id']}#{r['id']}", fecha=kit.get("fecha") or fecha_de(ruta), juez="agy",
                          familia="gemini", modelo=kit.get("modelo"), pregunta="banco", nivel="variante",
                          kit=f"{kit['id']}:{variante}", orden=r.get("repeticion"), a=a, b=b, ganador=ganador,
                          confianza=r.get("confianza"), reconoce=r.get("reconoce"),
                          valido=bool(r.get("valido")), motivo="" if r.get("valido") else "no válido (lote)",
                          fuente=ruta.relative_to(RAIZ).as_posix()))
    return out


ADAPTADORES = {"ordenes": _ordenes, "ficheros": _ficheros, "clave-pares": _clave_pares, "clave-pq": _clave_pq,
               "banco-j2": _banco_j2, "banco-agy": _banco_agy}


def recolectar_historicos(manifiesto: Path = MANIFIESTO) -> tuple[list[Juicio], list[str]]:
    datos = tomllib.loads(manifiesto.read_text(encoding="utf-8"))
    avisa = Avisos()
    out: list[Juicio] = []
    for kit in datos["kit"]:
        try:
            out.extend(ADAPTADORES[kit["tipo"]](kit, avisa))
        except FileNotFoundError as e:
            avisa(f"{kit['id']}: {e}")
    return out, avisa.lista


# ---------------------------------------------------------------------------------------------------------------
# Fichero común

def leer(ruta: Path = FICHERO) -> list[dict]:
    if not ruta.exists():
        return []
    return [json.loads(l) for l in ruta.read_text(encoding="utf-8").splitlines() if l.strip()]


def escribir(juicios: list[dict], ruta: Path = FICHERO) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in juicios), encoding="utf-8")


def validar(juicios: list[dict]) -> list[str]:
    errores = []
    vistos = set()
    for j in juicios:
        falta = [c for c in CAMPOS if c not in j]
        if falta:
            errores.append(f"{j.get('id')}: faltan {falta}")
            continue
        if j["id"] in vistos:
            errores.append(f"{j['id']}: id repetido")
        vistos.add(j["id"])
        if j["nivel"] not in NIVELES:
            errores.append(f"{j['id']}: nivel desconocido {j['nivel']!r}")
        for campo in ("a", "b"):
            if not RE_ID.match(j[campo]):
                errores.append(f"{j['id']}: id de pieza mal formado {j[campo]!r}")
        if j["a"] == j["b"]:
            errores.append(f"{j['id']}: A y B son la misma pieza")
        if j["ganador"] not in (j["a"], j["b"], "empate"):
            errores.append(f"{j['id']}: el ganador no es A ni B")
        if j["confianza"] is not None and not (1 <= j["confianza"] <= 5):
            errores.append(f"{j['id']}: confianza fuera de 1–5")
    return errores


def anotar(args) -> Juicio:
    ruta = Path(args.respuesta)
    r = leer_respuesta(ruta.read_text(encoding="utf-8", errors="replace"))
    ganador = args.a if r["mejor"] == "A" else args.b if r["mejor"] == "B" else "empate"
    valido, motivo = _validez(r, args.a, args.b)
    try:
        fuente = ruta.resolve().relative_to(RAIZ).as_posix()
    except ValueError:
        fuente = str(ruta)
    return Juicio(id=f"{args.kit}#orden{args.orden}" + (f"/{args.sufijo}" if args.sufijo else ""),
                  fecha=args.fecha, juez=args.juez, familia=args.familia, modelo=args.modelo,
                  pregunta=args.pregunta, nivel=args.nivel, kit=args.kit, orden=args.orden, a=args.a, b=args.b,
                  ganador=ganador, confianza=r["confianza"], reconoce=r["reconoce"], valido=valido, motivo=motivo,
                  fuente=fuente, origen="directo")


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden_cli", required=True)
    sub.add_parser("recolectar", help="rehace la parte histórica desde evaluacion/kits.toml")
    sub.add_parser("validar")
    sub.add_parser("resumen")
    an = sub.add_parser("anotar", help="añade un juicio nuevo desde su respuesta")
    for c in ("kit", "juez", "familia", "pregunta", "nivel", "a", "b", "respuesta"):
        an.add_argument(f"--{c}", required=True)
    an.add_argument("--orden", type=int, required=True)
    an.add_argument("--modelo", default=None)
    an.add_argument("--fecha", default=None)
    an.add_argument("--sufijo", default="")
    args = ap.parse_args(argv)

    if args.orden_cli == "recolectar":
        nuevos, avisos = recolectar_historicos()
        directos = [j for j in leer() if j.get("origen") == "directo"]
        todos = [asdict(j) for j in nuevos] + directos
        errores = validar(todos)
        for a in avisos:
            print("aviso:", a)
        for e in errores:
            print("error:", e)
        if errores:
            return 1
        escribir(todos)
        print(f"{len(nuevos)} juicios históricos y {len(directos)} directos → {FICHERO.relative_to(RAIZ)}")
        return 0
    if args.orden_cli == "validar":
        errores = validar(leer())
        for e in errores:
            print("error:", e)
        print(f"{len(leer())} juicios; {len(errores)} errores")
        return 1 if errores else 0
    if args.orden_cli == "resumen":
        from collections import Counter
        js = leer()
        print(f"{len(js)} juicios ({sum(j['valido'] for j in js)} válidos)")
        for campo in ("juez", "pregunta", "nivel"):
            print(campo, dict(Counter(j[campo] for j in js)))
        print("descartes", dict(Counter(j["motivo"] for j in js if not j["valido"])))
        return 0
    if args.orden_cli == "anotar":
        j = anotar(args)
        todos = leer() + [asdict(j)]
        errores = validar(todos)
        if errores:
            for e in errores:
                print("error:", e)
            return 1
        escribir(todos)
        print(j.linea())
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
