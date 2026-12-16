"""Valida el plan de una obra (plan.toml): compuerta automática de las fases F2–F4 y F6.

Comprueba la coherencia interna del plan antes de escribir una sola nota:
  - campos obligatorios, plantilla existente;
  - compases totales coherentes con la duración y el tempo;
  - secciones contiguas que cubren toda la obra;
  - plan armónico: un segmento por compás y cifrados válidos (ASCII);
  - cadencias con abreviaturas válidas, final conclusivo;
  - curva de tensión con un único máximo y clímax bien situado;
  - variedad: la melodía cambia de instrumento, la textura cambia, hay sorpresas;
  - el bajo de cada sección (`[secciones.bajo]`, método 2: «dúo primero»): salida, meta y punto
    grave como alturas válidas en el registro del instrumento grave, tipo de línea del catálogo,
    `repite_de` hacia una sección anterior, y aviso si todas las secciones tienen el mismo tipo.

Uso:
    python herramientas/validar_plan.py obras/<fecha>-<slug>/plan.toml

Código de salida: 0 sin errores, 1 si hay errores (los avisos no bloquean).
"""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLAS = RAIZ / ".claude" / "skills" / "compositor" / "plantillas"

CADENCIAS = {"CAP", "CAI", "SC", "CR", "PL", "CF", "-"}   # "-" = sin cadencia (sección encadenada)
ROMANO = r"(?:VII|VI|V|IV|III|II|I|vii|vi|v|iv|iii|ii|i)"
RE_ACORDE = re.compile(
    rf"^(?:[#b])?{ROMANO}(?:o|/o|\+)?(?:7|9|6|64|65|43|42)?(?:/(?:[#b])?{ROMANO})?$"
)
ESPECIALES = {"N6", "It6", "Fr6", "Al6", "Cad64", "%"}     # % = se mantiene el acorde anterior
RE_CADENCIA_TOKEN = re.compile(r"^(CAP|CAI|SC|CR|PL|CF):(.+)$")

OBLIGATORIOS_OBRA = ["titulo", "slug", "plantilla", "estilo", "caracter", "tonalidad", "compas",
                     "tempo", "unidad_tempo", "duracion_min", "compases_totales", "recurso_firma",
                     "modo"]
CAMPOS_FASE = {
    "forma": ["id", "funcion", "inicio", "fin", "tonalidad", "cadencia_final", "tension"],
    "armonia": ["armonia"],
    "completo": ["melodia", "textura", "dinamica"],
}
FASES = ["forma", "armonia", "completo"]   # F3, F4, F6 en adelante

# El bajo como línea (método 2, `docs/investigacion/bajo-como-linea.md` §5). Campos de [secciones.bajo]:
#   salida, meta, grave  alturas en español con octava científica (do4 = Do central): "re3", "fa#2", "sib1"
#   tipo                 una de TIPOS_BAJO
#   duo                  texto libre: cómo se relaciona con la melodía
#   repite_de            id de una sección anterior cuyo bloque (melodía y acompañamiento) se repite
METODO_ACTUAL = 2
TIPOS_BAJO = ("grados", "pedal", "arpegio", "cromatico", "saltos", "mixto")
CAMPOS_BAJO = ("salida", "meta", "grave", "tipo", "duo", "repite_de")
NOTAS_ES = {"do": 0, "re": 2, "mi": 4, "fa": 5, "sol": 7, "la": 9, "si": 11}
ALTERACIONES_ES = {"": 0, "#": 1, "♯": 1, "x": 2, "##": 2, "b": -1, "♭": -1, "bb": -2}
RE_ALTURA = re.compile(r"^(do|re|mi|fa|sol|la|si)(##|#|♯|x|bb|b|♭)?(-?\d)$", re.IGNORECASE)
# Instrumento que lleva el bajo según la plantilla, y su registro de bajo cómodo (MIDI): el piano no
# baja de Re1 (`analisis_oficio.SUELO_BAJO`) ni sube de Mi4 como bajo.
BAJO_PLANTILLA = {"cuarteto-cuerda": "cello"}
BAJO_COMODO = {"piano": (26, 64), "cello": (36, 67)}


def altura(texto) -> int | None:
    """«re3» → 50, «fa#2» → 42, «sib1» → 34 (do4 = 60). None si no es una altura."""
    m = RE_ALTURA.match(str(texto).strip())
    if not m:
        return None
    nota, alt, octava = m.group(1).lower(), m.group(2) or "", int(m.group(3))
    return 12 * (octava + 1) + NOTAS_ES[nota] + ALTERACIONES_ES[alt]


LENTO_NEGRAS = 100.0      # como `analisis_global.RAPIDO`: por debajo de 100 negras por minuto, la obra es lenta
CARACTERES_LENTOS = ("nocturno", "barcarola", "romanza", "lamento", "elegia", "elegía", "arioso", "largo", "adagio",
                     "lento", "andante", "berceuse", "cancion", "canción", "siciliana", "coral", "intermezzo")


def plan_lento(obra: dict) -> bool:
    """La obra es lenta: por el tempo del plan (`tempo` en `unidad_tempo`, pasado a negras) o, sin tempo, por el
    carácter."""
    try:
        tempo = float(obra.get("tempo", 0) or 0)
    except (TypeError, ValueError):
        tempo = 0.0
    if tempo > 0:
        u = str(obra.get("unidad_tempo", "4")).strip()
        m = re.match(r"(\d+)(\.*)$", u)
        negras = 4 / int(m[1]) * (1.5 if m[2] else 1.0) if m and int(m[1]) > 0 else 1.0
        return tempo * negras < LENTO_NEGRAS
    texto = str(obra.get("caracter", "")).lower()
    return any(k in texto for k in CARACTERES_LENTOS)


def instrumento_grave(plantilla: str) -> str:
    return BAJO_PLANTILLA.get(plantilla, "piano")


def obligatorios_seccion(fase: str) -> list[str]:
    campos: list[str] = []
    for f in FASES[: FASES.index(fase) + 1]:
        campos += CAMPOS_FASE[f]
    return campos


@dataclass
class Resultado:
    errores: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)

    def error(self, msg: str) -> None:
        self.errores.append(msg)

    def aviso(self, msg: str) -> None:
        self.avisos.append(msg)


def pulsos_por_compas(compas: str, unidad: str) -> Fraction:
    """«6/8» con unidad «4.» → 2; «4/4» con «4» → 4; «3/4» con «2.» → 1."""
    num, den = (int(x) for x in compas.split("/"))
    base = int(unidad.rstrip("."))
    largo_unidad = Fraction(1, base) * (Fraction(3, 2) if unidad.endswith(".") else 1)
    return Fraction(num, den) / largo_unidad


def acorde_valido(token: str) -> bool:
    m = RE_CADENCIA_TOKEN.match(token)
    if m:
        token = m.group(2)
    return token in ESPECIALES or bool(RE_ACORDE.match(token))


def segmentos_armonia(texto: str) -> list[list[str]]:
    """Divide el plan armónico en compases (por «|») y cada compás en acordes.

    Se ignoran las anotaciones entre paréntesis: «N6 (clímax)».
    """
    sin_notas = re.sub(r"\([^)]*\)", " ", texto)
    return [seg.split() for seg in sin_notas.split("|")]


def validar(plan: dict, fase: str = "completo") -> Resultado:
    """fase: «forma» (F3), «armonia» (F4) o «completo» (F6 en adelante)."""
    r = Resultado()
    con_armonia = FASES.index(fase) >= FASES.index("armonia")
    completo = fase == "completo"
    obra = plan.get("obra", {})
    for campo in OBLIGATORIOS_OBRA:
        valor = obra.get(campo)
        if valor in (None, "") or (campo in ("tempo", "duracion_min", "compases_totales") and not valor):
            r.error(f"[obra] falta «{campo}».")
    if r.errores:
        return r

    if not (PLANTILLAS / f"{obra['plantilla']}.ly").exists():
        disponibles = ", ".join(sorted(p.stem for p in PLANTILLAS.glob("*.ly")))
        r.error(f"[obra] plantilla «{obra['plantilla']}» no existe (hay: {disponibles}).")
    if obra["modo"] not in ("colaborativo", "autonomo"):
        r.error("[obra] modo debe ser «colaborativo» o «autonomo».")

    # Compases frente a duración y tempo (forma.md §4).
    try:
        pulsos = pulsos_por_compas(obra["compas"], str(obra["unidad_tempo"]))
        esperados = float(obra["duracion_min"]) * float(obra["tempo"]) / float(pulsos)
        total = int(obra["compases_totales"])
        if abs(total - esperados) / esperados > 0.25:
            r.error(f"[obra] {total} compases no cuadran con {obra['duracion_min']} min a "
                    f"{obra['tempo']} pulsos/min en {obra['compas']} (≈ {esperados:.0f} compases).")
        elif abs(total - esperados) / esperados > 0.10:
            r.aviso(f"[obra] {total} compases frente a ≈ {esperados:.0f} esperados: revisa la duración.")
    except (ValueError, ZeroDivisionError) as exc:
        r.error(f"[obra] compás o unidad de tempo no válidos: {exc}")
        return r

    secciones = plan.get("secciones", [])
    if len(secciones) < 2:
        r.error("Hacen falta al menos 2 secciones.")
        return r

    # Campos y contigüidad.
    anacrusa = bool(obra.get("anacrusa", False))
    esperado_inicio = 0 if anacrusa else 1
    for s in secciones:
        nombre = s.get("id", "?")
        faltan = [c for c in obligatorios_seccion(fase) if s.get(c) in (None, "")]
        if faltan:
            r.error(f"[sección {nombre}] faltan: {', '.join(faltan)}.")
            continue
        if s["inicio"] != esperado_inicio:
            r.error(f"[sección {nombre}] empieza en el c. {s['inicio']} y debería empezar en el "
                    f"{esperado_inicio} (huecos o solapes entre secciones).")
        if s["fin"] < s["inicio"]:
            r.error(f"[sección {nombre}] termina antes de empezar.")
        esperado_inicio = s["fin"] + 1
        if s["cadencia_final"] not in CADENCIAS:
            r.error(f"[sección {nombre}] cadencia «{s['cadencia_final']}» no válida "
                    f"(usa {', '.join(sorted(CADENCIAS))}).")
        if not (isinstance(s["tension"], int) and 0 <= s["tension"] <= 10):
            r.error(f"[sección {nombre}] tensión debe ser un entero de 0 a 10.")

        if not con_armonia:
            continue
        # Plan armónico: un segmento por compás, cifrados válidos.
        compases = s["fin"] - s["inicio"] + 1
        segs = segmentos_armonia(s["armonia"])
        if len(segs) != compases:
            r.error(f"[sección {nombre}] el plan armónico tiene {len(segs)} compases y la sección "
                    f"{compases} (separa los compases con «|»).")
        vacios = [i for i, seg in enumerate(segs) if not seg]
        if vacios:
            r.error(f"[sección {nombre}] compases sin acorde en el plan armónico "
                    f"(posiciones {', '.join(str(i + 1) for i in vacios)}).")
        malos = sorted({t for seg in segs for t in seg if not acorde_valido(t)})
        if malos:
            r.aviso(f"[sección {nombre}] cifrados no reconocidos: {' '.join(malos)} "
                    f"(notación ASCII de armonia.md: viio7, ii/o65, bVI, V7/V, N6, CAP:I…).")
    if r.errores:
        return r

    total = int(obra["compases_totales"])
    if secciones[-1]["fin"] != total:
        r.error(f"Las secciones terminan en el c. {secciones[-1]['fin']} y la obra tiene {total}.")

    # Cadencias.
    if secciones[-1]["cadencia_final"] not in ("CAP", "PL"):
        r.aviso("La última sección no termina en CAP ni PL: ¿final abierto a propósito?")
    caps_seguidas = [f"{a['id']}→{b['id']}" for a, b in zip(secciones, secciones[1:])
                     if a["cadencia_final"] == b["cadencia_final"] == "CAP"
                     and a["tonalidad"] == b["tonalidad"] == obra["tonalidad"]
                     and b is not secciones[-1]]
    if caps_seguidas:
        r.aviso(f"CAP en la tónica en secciones seguidas ({', '.join(caps_seguidas)}): varía las "
                f"cadencias (forma.md §8).")

    # Curva de tensión y clímax (enganche.md §4).
    tensiones = [s["tension"] for s in secciones]
    maximo = max(tensiones)
    if tensiones.count(maximo) > 1:
        r.aviso(f"La tensión máxima ({maximo}) se repite en varias secciones: el clímax debe ser único.")
    climax = plan.get("climax", {})
    if not climax.get("compas"):
        r.error("[climax] falta «compas».")
    else:
        c = int(climax["compas"])
        posicion = c / total
        seccion_c = next((s for s in secciones if s["inicio"] <= c <= s["fin"]), None)
        if seccion_c is None:
            r.error(f"[climax] el c. {c} está fuera de la obra.")
        else:
            if seccion_c["tension"] != maximo:
                r.error(f"[climax] el c. {c} cae en la sección {seccion_c['id']} (tensión "
                        f"{seccion_c['tension']}), no en la de tensión máxima ({maximo}).")
            lento = plan_lento(obra)
            coda = next((s for s in secciones[::-1] if "coda" in f"{s.get('id', '')} {s.get('funcion', '')}".lower()
                         and s is secciones[-1]), None)
            pct_coda = (coda["fin"] - coda["inicio"] + 1) / total if coda else 0.0
            if lento:
                # Método 2.3: en lo lento, el clímax en B (40–60 %) o en el regreso del tema, hasta el 85 %, si
                # la coda dura al menos el 10 % (corpus lento: mediana 52 %; 8 de 53 pasan del 80 %).
                if not (0.40 <= posicion <= 0.60 or (0.60 < posicion <= 0.85 and pct_coda >= 0.10)):
                    r.aviso(f"[climax] está al {posicion:.0%} de la obra lenta (orientativo: en B, 40–60 %; en el "
                            f"regreso del tema, hasta el 85 %, con una coda de ≥ 10 %; la coda dura el "
                            f"{pct_coda:.0%}).")
            elif not 0.55 <= posicion <= 0.80:
                r.aviso(f"[climax] está al {posicion:.0%} de la obra (orientativo en lo rápido: hacia el 60–75 %, se tolera 55–80 %).")

    validar_bajo(plan, r)

    if not completo:
        return r
    # Variedad (anticliches.md).
    melodias = {s["melodia"] for s in secciones}
    if len(melodias) < 2 and not obra["plantilla"].startswith("piano"):
        r.aviso("La melodía la lleva siempre el mismo instrumento: intercambia papeles en alguna sección.")
    # Una sección que repite el bloque de otra (`bajo.repite_de`) puede, y suele, repetir su textura:
    # cuando la melodía repite, el maestro repite el acompañamiento (discriminador-armonia-capas.md).
    repite = {s.get("id"): (s.get("bajo") or {}).get("repite_de") for s in secciones if isinstance(s.get("bajo"), dict)}
    vistas: dict[str, str] = {}
    iguales = []
    for s in secciones:
        t = s["textura"].strip().lower()
        if t in vistas and repite.get(s.get("id")) is None:
            iguales.append(f"{vistas[t]} y {s.get('id')}")
        vistas.setdefault(t, s.get("id"))
    if iguales:
        r.aviso(f"Hay secciones con la misma textura literal ({'; '.join(iguales)}): varía el acompañamiento "
                f"entre secciones distintas, o marca con `bajo.repite_de` la que repite el bloque de otra.")
    sorpresas = [s["id"] for s in secciones if s.get("sorpresa")]
    if not sorpresas:
        r.aviso("No hay ninguna sorpresa planificada (enganche.md §2).")
    if not obra.get("recurso_firma"):
        r.aviso("Falta el recurso firma (semillas.md §6).")
    if not plan.get("motivo", {}).get("descripcion"):
        r.aviso("[motivo] sin descripción todavía (se completa en F5).")
    return r


def validar_bajo(plan: dict, r: Resultado) -> None:
    """`[secciones.bajo]` (opcional; con `[obra] version_metodo = 2`, aviso si falta en una sección)."""
    obra = plan.get("obra", {})
    secciones = plan.get("secciones", [])
    version = obra.get("version_metodo", 1)
    if not isinstance(version, int) or isinstance(version, bool) or version not in range(1, METODO_ACTUAL + 1):
        r.error(f"[obra] version_metodo debe ser un entero de 1 a {METODO_ACTUAL} (ahora «{version}»).")
        version = 1
    inst = instrumento_grave(str(obra.get("plantilla", "")))
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from herramientas.instrumentos import INSTRUMENTOS
    absoluto = INSTRUMENTOS[inst].absoluto
    comodo = BAJO_COMODO[inst]
    ids_previos: list[str] = []
    tipos: dict[str, str] = {}
    sin_bajo = []
    for s in secciones:
        nombre = s.get("id", "?")
        bajo = s.get("bajo")
        if bajo is None:
            sin_bajo.append(nombre)
            ids_previos.append(nombre)
            continue
        if not isinstance(bajo, dict):
            r.error(f"[sección {nombre}] «bajo» debe ser una tabla [secciones.bajo] (salida, meta, grave, tipo…).")
            ids_previos.append(nombre)
            continue
        raros = sorted(set(bajo) - set(CAMPOS_BAJO))
        if raros:
            r.aviso(f"[sección {nombre}] bajo: campos desconocidos {', '.join(raros)} (usa {', '.join(CAMPOS_BAJO)}).")
        alturas = {}
        for campo in ("salida", "meta", "grave"):
            if campo not in bajo:
                continue
            m = altura(bajo[campo])
            if m is None:
                r.error(f"[sección {nombre}] bajo.{campo} = «{bajo[campo]}» no es una altura (en español con "
                        f"octava: «re3», «fa#2», «sib1»; do4 = Do central).")
                continue
            alturas[campo] = m
            if not absoluto[0] <= m <= absoluto[1]:
                r.error(f"[sección {nombre}] bajo.{campo} = «{bajo[campo]}» está fuera del registro de "
                        f"{INSTRUMENTOS[inst].nombre.lower()}.")
            elif not comodo[0] <= m <= comodo[1]:
                r.aviso(f"[sección {nombre}] bajo.{campo} = «{bajo[campo]}» está fuera del registro cómodo de un "
                        f"bajo de {INSTRUMENTOS[inst].nombre.lower()}.")
        g = alturas.get("grave")
        if g is not None and any(alturas.get(c, g) < g for c in ("salida", "meta")):
            r.error(f"[sección {nombre}] bajo.grave («{bajo['grave']}») no puede quedar por encima de la salida "
                    f"ni de la meta: es el punto más grave de la sección.")
        if "tipo" in bajo:
            t = str(bajo["tipo"]).strip().lower()
            if t not in TIPOS_BAJO:
                r.error(f"[sección {nombre}] bajo.tipo «{bajo['tipo']}» no válido (usa {' | '.join(TIPOS_BAJO)}).")
            else:
                tipos[nombre] = t
        if "repite_de" in bajo:
            ref = bajo["repite_de"]
            if ref not in ids_previos:
                ids = {x.get("id") for x in secciones}
                r.error(f"[sección {nombre}] bajo.repite_de = «{ref}»: "
                        + ("esa sección va después; solo se repite una anterior." if ref in ids
                           else "no hay ninguna sección con ese id."))
        ids_previos.append(nombre)
    propios = {n: t for n, t in tipos.items()
               if not (isinstance(next((s for s in secciones if s.get("id") == n), {}).get("bajo"), dict)
                       and "repite_de" in next(s for s in secciones if s.get("id") == n)["bajo"])}
    if len(propios) >= 2 and len(set(propios.values())) == 1:
        r.aviso(f"Todas las secciones tienen el mismo tipo de bajo («{next(iter(propios.values()))}»): es una "
                f"plantilla de bajo. El maestro usa un tipo de línea por frase y lo cambia en la siguiente.")
    if version >= 2 and sin_bajo:
        r.aviso(f"Método {version} («dúo primero»): faltan [secciones.bajo] en {', '.join(sin_bajo)} (salida, meta, "
                f"grave, tipo y duo de cada sección).")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--fase", choices=FASES, default="completo",
                        help="forma (F3) · armonia (F4) · completo (F6 en adelante, por defecto)")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        plan = tomllib.loads(args.plan.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        print(f"ERROR: plan.toml mal formado: {exc}")
        return 1
    r = validar(plan, args.fase)
    ne, na = len(r.errores), len(r.avisos)
    print(f"# Validación ({args.fase}) de {args.plan.as_posix()}: "
          f"{ne} {'error' if ne == 1 else 'errores'}, {na} {'aviso' if na == 1 else 'avisos'}")
    for e in r.errores:
        print(f"- ERROR {e}")
    for a in r.avisos:
        print(f"- aviso {a}")
    return 1 if r.errores else 0


if __name__ == "__main__":
    sys.exit(main())
