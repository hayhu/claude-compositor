"""Cuaderno de bocetos (palanca 3 de `docs/hoja-de-ruta-maestria.md`): escribir muchas variantes
de un tema, filtrarlas con las herramientas del proyecto y llevar al oyente solo 3, distintas.

    python -m herramientas.cuaderno medir  <bocetos.ly> --plan <plan.toml> [--candidatos candidatos.toml]
    python -m herramientas.cuaderno elegir <bocetos.ly> --plan <plan.toml> [--candidatos ...] [--n 3]
    python -m herramientas.cuaderno kit <nombre> <bocetos.ly> --plan <plan.toml>
    python -m herramientas.cuaderno revelar <nombre>

Los candidatos
--------------
`bocetos.ly` sigue las convenciones del proyecto (plantilla, `\\fixed`, un compás por línea con
`% c. N`, variables `partitura` y `audio`). Cada candidato es un tramo de compases consecutivos:
- **por defecto, uno por marca de ensayo**: cada `\\mark` empieza un candidato en el compás del
  comentario `% c. N` de su misma línea o de la siguiente que lo tenga (como en las plantillas:
  `\\mark \\default` y debajo `s1*8 |  % c. 9   enfoque: …`). El texto que sigue a `% c. N` es el
  nombre del candidato. El candidato acaba donde empieza el siguiente;
- **o los rangos de `--candidatos candidatos.toml`**:

      [comun]                     # opcional: la armonía de todos (ver abajo)
      seccion = "A"
      [[candidato]]
      id = "c01"                  # opcional (por defecto c01, c02…)
      compases = "1-8"            # compases de bocetos.ly
      nombre = "salto de 6.ª"     # opcional
      # seccion / plan_compases / armonia: anulan [comun] para este candidato

La armonía de cada candidato
----------------------------
Cada candidato se mide como una obra de un solo tramo, con un plan propio cuya armonía sale, por
este orden, de: (1) el propio candidato, (2) `[comun]` de candidatos.toml, (3) `--seccion` y, si no
hay nada, (4) **la primera sección del plan con tantos compases como el candidato y la melodía en un
instrumento que no es el piano** (el caso típico de F5: todos los candidatos sobre la armonía del
tema). Las tres formas de darla:
- `seccion = "A"`: la armonía, la tonalidad y la melodía de esa sección del plan;
- `plan_compases = "3-10"`: la de esos compases del plan, aunque crucen secciones;
- `armonia = "I | V6 | …"`: explícita, en la tonalidad de la obra.

Cómo se mide
------------
1. Se compila y analiza `bocetos.ly` entero (`analizar.analizar`): sus errores (compilación,
   comentarios de compás, registros, tocabilidad) se reparten por compases entre los candidatos.
2. Cada candidato se saca a su propio .ly en la carpeta de trabajo (`<carpeta>/cuaderno/`, o
   `salida/<bocetos>/cuaderno/` fuera de `obras/`): es una copia de bocetos.ly que recorta sus
   variables de partitura con `\\recortarCompases` (`herramientas/lib/recortar.ly`), así que
   empieza en el c. 1 con el tempo, la tonalidad y la dinámica que tenía. Ese .ly se analiza con
   su plan (`analizar` con plan: armonía frente al plan, paralelas, avisos de oficio) y sirve para
   el kit de escucha.
3. Por candidato:
   - **filtros duros** (si falla uno, no es finalista):
     - errores del analizador (sin los avisos de LilyPond que causa el recorte, como una ligadura
       cortada por el borde: esos se miran en bocetos.ly entero);
     - oficio de la melodía, **a la escala de un tema**: melodía de arpegio (más 3.as que el 95 % de
       los temas de autor de `repertorio/temas/` con el mismo número de notas), células que no
       vuelven (menos que el 5 % de esos temas; una célula de 4 notas vuelve si se repiten sus
       intervalos o su contorno con su ritmo) y la secuencia mecánica (`[escalera]` del analizador).
       Los avisos `[melodía]` del analizador están calibrados con obras enteras: en los 8 primeros
       compases de los temas de autor, su umbral de 3.as (25 %) rechazaría el 22 %, el de células
       exactas (40 %) más de la mitad y el del culminante único el 21 %. Aquí quedan como
       diagnóstico (`docs/investigacion/cuaderno-bocetos.md`);
     - copia (`no_copia.py`): 2 células de 6 notas o una de 9 (intervalos y ritmo) iguales a las
       de un modelo; por defecto, todas las piezas de `repertorio/corpus.toml`, las de Fauré y los
       46 temas de `repertorio/temas/temas.toml`;
     - el IC a corto plazo (STM) frente al corpus **a igual longitud**: z > +1 DE es una melodía
       que no se reaprovecha a sí misma (`expectativa.py`);
     - la cadencia que no cierra: la nota de llegada de una cadencia del plan (salvo la rota, CR)
       con IC alto (≥ el percentil 90 del corpus);
   - **diagnóstico** (no filtra): IC medio y STM con su z, los picos de IC y dónde caen, el % de
     3.as y de células que vuelven (`analisis_oficio.melodia_huella`), el ámbito, la culminación, la
     distancia al estilo (las medidas de melodía de `perfil_estilo`, frente al grupo del corpus), los
     demás avisos del analizador y las **anomalías** de `memorabilidad.py`: los rasgos fuera del
     percentil 5–95 de los 46 temas de autor (a igual número de notas). Ninguna de estas medidas
     predice el enganche (`docs/investigacion/memorabilidad-temas.md`): sirven para mirar dos veces;
   - **diversidad**, entre cada par de candidatos, de 0 (iguales) a 1:
     - contorno: (1 − r) / 2, con r la correlación de la altura muestreada en 48 puntos;
     - ritmo: media de la distancia de Jaccard entre los ataques (en la rejilla de 1/48 de redonda)
       y la variación total entre los histogramas de duraciones (en pulsos);
     - intervalos: media de la variación total entre los histogramas de intervalos (±12) y la
       distancia de Jaccard entre los tríos de intervalos;
     - total: la media de las tres.
4. `elegir`: de los que pasan los filtros, los 3 con la mayor distancia mínima entre ellos (en
   empate, la mayor suma). **No hay puntuación de enganche**: la da el usuario al oírlos.
5. `kit <nombre>`: monta con `evaluacion_ciegas.montar` un kit a ciegas con los finalistas (un MP3
   por candidato, volumen igualado, letras al azar) y cambia el cuestionario por la pregunta
   «¿se te queda?». `revelar <nombre>` dice qué candidato era cada letra.

Salida: `cuaderno.md` (el informe) y `cuaderno.json` en la carpeta de trabajo.
"""
from __future__ import annotations

import argparse
import base64
import itertools
import json
import math
import re
import statistics
import sys
import tomllib
from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import analisis_oficio as oficio  # noqa: E402
from herramientas import analizar as an  # noqa: E402
from herramientas import expectativa as ex  # noqa: E402
from herramientas import no_copia as nc  # noqa: E402
from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.analisis_musical import Analisis, _reparto  # noqa: E402
from herramientas.compilar import carpeta_salida  # noqa: E402
from herramientas.validar_plan import RE_CADENCIA_TOKEN, segmentos_armonia  # noqa: E402

EPS = 1e-6
RE_COMP = re.compile(r"%\s*c\.\s*(\d+)\s*(.*)$")
RE_SCORE = re.compile(r"^\s*\\score\b", re.M)
UMBRAL_Z_STM = 1.0                     # IC STM a igual longitud: como mucho +1 DE sobre el corpus
CADENCIAS_QUE_CIERRAN = ("CAP", "CAI", "SC", "PL", "CF")   # la rota (CR) sorprende a propósito
AVISOS_MELODIA = ("escalera",)        # los [melodía] del analizador están calibrados con obras enteras:
                                       # en un tema se miden aparte, frente a los temas de autor
PERCENTIL_TERCERAS = 95                # melodía de arpegio: más 3.as que el 95 % de los temas de autor
PERCENTIL_CELULAS = 5                  # células que no vuelven: menos que el 5 % de los temas de autor
ERRORES_DEL_RECORTE = ("compilación", "comentario de compás")
ESTILO_GRUPO = {"romantico": "dvorak-lirico", "barroco": "barroco-cantabile"}
PERCENTIL_ANOMALIA = 5
# Medidas de perfil_estilo que dependen de la longitud: el perfil es de obras enteras y un tema de
# 8 compases vuelve menos, abarca menos y tiene una sola cima. No entran en la distancia al estilo.
MEDIDAS_DE_OBRA = {"mel_reuso_motivo", "mel_repeticion", "mel_secuencia", "mel_culmen_veces",
                   "mel_culmen_pos", "mel_ambito", "mel_frase"}
REJILLA = 48                           # ataques en 1/48 de redonda (semicorcheas y tresillos)
PUNTOS_CONTORNO = 48
TEMAS = RAIZ / "repertorio" / "temas" / "temas.toml"
CORPUS = RAIZ / "repertorio" / "corpus.toml"


# --------------------------------------------------------------------------- candidatos

@dataclass
class Candidato:
    id: str
    desde: int
    hasta: int
    nombre: str = ""
    seccion: str | None = None
    plan_compases: str | None = None
    armonia: str | None = None

    @property
    def n(self) -> int:
        return self.hasta - self.desde + 1


def _rango(texto: str) -> tuple[int, int]:
    a, b = str(texto).replace("–", "-").split("-")
    return int(a), int(b)


def candidatos_por_marcas(texto: str, ultimo: int) -> list[Candidato]:
    """Un candidato por `\\mark`: empieza en el `% c. N` de su línea o de la siguiente que lo tenga."""
    lineas = texto.splitlines()
    inicios: dict[int, str] = {}
    for i, lin in enumerate(lineas):
        codigo = lin.split("%", 1)[0]
        if "\\mark" not in codigo:
            continue
        for sig in lineas[i:]:
            m = RE_COMP.search(sig)
            if m:
                inicios.setdefault(int(m.group(1)), m.group(2).strip())
                break
    cs = sorted(inicios)
    return [Candidato(f"c{k + 1:02d}", c, (cs[k + 1] - 1 if k + 1 < len(cs) else ultimo), inicios[c])
            for k, c in enumerate(cs)]


def leer_candidatos(ruta: Path) -> tuple[list[Candidato], dict]:
    datos = tomllib.loads(ruta.read_text(encoding="utf-8"))
    res = []
    for k, c in enumerate(datos.get("candidato", [])):
        a, b = _rango(c["compases"])
        res.append(Candidato(str(c.get("id", f"c{k + 1:02d}")), a, b, str(c.get("nombre", "")),
                             c.get("seccion"), c.get("plan_compases"), c.get("armonia")))
    return res, datos.get("comun", {})


def _pentagrama(melodia: str | None, defecto: str) -> str:
    m = (melodia or "").strip().lower()
    if not m:
        return defecto
    return "piano-der" if m.startswith("piano") else m


def plan_del_candidato(cand: Candidato, plan: dict, comun: dict, seccion_cli: str | None,
                       melodia_cli: str | None) -> tuple[dict, str, str]:
    """(plan propio del candidato, pentagrama de la melodía, de dónde sale la armonía)."""
    obra = plan.get("obra", {})
    secs = [s for s in plan.get("secciones", []) if "inicio" in s and "fin" in s]
    defecto_mel = (plan.get("estilo", {}).get("melodia") or ["violin"])[0]
    elegido = None
    for fuente in (cand.__dict__, comun, {"seccion": seccion_cli} if seccion_cli else {}):
        for clave in ("armonia", "plan_compases", "seccion"):
            if fuente.get(clave):
                elegido = (clave, fuente[clave])
                break
        if elegido:
            break
    if elegido is None:
        s = next((s for s in secs if int(s["fin"]) - int(s["inicio"]) + 1 == cand.n
                  and s.get("armonia") and not str(s.get("melodia", "")).lower().startswith("piano")), None)
        if s is None:
            raise SystemExit(f"{cand.id}: no sé sobre qué armonía medirlo (ninguna sección del plan tiene "
                             f"{cand.n} compases): usa --seccion o candidatos.toml.")
        elegido = ("seccion", s["id"])
    clave, valor = elegido
    base = {"id": cand.id, "funcion": f"candidato de tema {cand.id} (cuaderno de bocetos)",
            "cadencia_final": "-", "tension": 3, "textura": "", "dinamica": ""}
    if clave == "armonia":
        compases = segmentos_armonia(valor)
        if len(compases) != cand.n:
            raise SystemExit(f"{cand.id}: la armonía tiene {len(compases)} compases y el candidato {cand.n}.")
        secciones = [{**base, "inicio": 1, "fin": cand.n, "tonalidad": obra.get("tonalidad"),
                      "armonia": valor, "melodia": melodia_cli or defecto_mel}]
        origen = "armonía explícita"
    else:
        if clave == "seccion":
            s = next((s for s in secs if str(s.get("id")) == str(valor)), None)
            if s is None:
                raise SystemExit(f"{cand.id}: el plan no tiene la sección «{valor}».")
            a, b = int(s["inicio"]), int(s["fin"])
            origen = f"sección {valor} del plan (c. {a}–{b})"
        else:
            a, b = _rango(valor)
            origen = f"c. {a}–{b} del plan"
        if b - a + 1 != cand.n:
            raise SystemExit(f"{cand.id}: {origen} tiene {b - a + 1} compases y el candidato {cand.n}.")
        secciones = []
        for s in secs:
            i0, i1 = max(a, int(s["inicio"])), min(b, int(s["fin"]))
            if i0 > i1 or not s.get("armonia"):
                continue
            compases = segmentos_armonia(s["armonia"])[i0 - int(s["inicio"]): i1 - int(s["inicio"]) + 1]
            secciones.append({**base, "id": f"{cand.id}-{s['id']}", "inicio": i0 - a + 1, "fin": i1 - a + 1,
                              "tonalidad": s.get("tonalidad") or obra.get("tonalidad"),
                              "armonia": " | ".join(" ".join(t) for t in compases),
                              "melodia": melodia_cli or s.get("melodia") or defecto_mel})
        if not secciones or sum(s["fin"] - s["inicio"] + 1 for s in secciones) != cand.n:
            raise SystemExit(f"{cand.id}: el plan no da armonía a todos los compases de {origen}.")
    sub = {"obra": {**obra, "compases_totales": cand.n}, "secciones": secciones}
    if plan.get("estilo"):
        sub["estilo"] = plan["estilo"]
    return sub, _pentagrama(secciones[0]["melodia"], defecto_mel), origen


# --------------------------------------------------------------------------- el .ly de cada candidato

def _momento(t: float) -> str:
    f = Fraction(t).limit_denominator(1536)
    return f"{f.numerator}/{f.denominator}" if f.denominator != 1 else str(f.numerator)


def variables_de_score(texto: str) -> list[str]:
    """Variables de música que usan los bloques \\score (en la plantilla, `partitura` y `audio`)."""
    nombres = []
    for m in RE_SCORE.finditer(texto):
        bloque = texto[m.start(): m.start() + 2000]
        fin = bloque.find("\n\\score", 1)
        bloque = bloque if fin < 0 else bloque[:fin]
        for n in re.findall(r"\\([A-Za-z]+)", bloque):
            d = re.search(rf"^{n}\s*=\s*(\S+)", texto, re.M)
            if d and n not in nombres and (d.group(1).startswith(("<<", "{", "\\fixed", "\\new", "\\relative",
                                                                   "\\transpose"))):
                nombres.append(n)
    return nombres


def generar_ly(bocetos: Path, cand: Candidato, t0: float, t1: float, destino: Path) -> Path:
    texto = bocetos.read_text(encoding="utf-8")
    m = RE_SCORE.search(texto)
    if m is None:
        raise SystemExit(f"{bocetos}: no tiene bloque \\score.")
    nombres = variables_de_score(texto)
    if not nombres:
        raise SystemExit(f"{bocetos}: sus \\score no usan variables de música (partitura, audio) que recortar.")
    rec = [f"% --- recorte del cuaderno: {cand.id} = c. {cand.desde}–{cand.hasta} de {bocetos.name}",
           '\\include "recortar.ly"',
           f'\\header {{ piece = "Candidato {cand.id} (c. {cand.desde}–{cand.hasta} de {bocetos.name})" }}']
    rec += [f"{n} = \\recortarCompases #(ly:make-moment {_momento(t0)}) #(ly:make-moment {_momento(t1)}) \\{n}"
            for n in nombres]
    cab = (f"% Generado por herramientas/cuaderno.py: el candidato {cand.id} ({cand.nombre or 'sin nombre'}),\n"
           f"% c. {cand.desde}–{cand.hasta} de {bocetos.name}. No lo edites: edita {bocetos.name} y vuelve a medir.\n"
           f"% Los comentarios «% c. N» son los de {bocetos.name}; el candidato empieza en el c. 1.\n")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(cab + texto[:m.start()] + "\n".join(rec) + "\n\n" + texto[m.start():], encoding="utf-8")
    return destino


# --------------------------------------------------------------------------- modelos (copia)

def modelos_copia(contra: list[str] | None) -> list[dict]:
    """Piezas contra las que se busca copia: ids del corpus o de los temas, o rutas .ly."""
    piezas = []
    if CORPUS.exists():
        piezas += tomllib.loads(CORPUS.read_text(encoding="utf-8")).get("pieza", [])
    piezas += ex.EXTRA
    if TEMAS.exists():
        piezas += tomllib.loads(TEMAS.read_text(encoding="utf-8")).get("pieza", [])
    if not contra:
        return piezas
    por_id = {p["id"]: p for p in piezas}
    res = []
    for c in contra:
        if c in por_id:
            res.append(por_id[c])
        else:
            res.append({"id": Path(c).stem, "ly": str(Path(c).resolve()), "melodia": ["violin"], "bajo": []})
    return res


_LINEAS: dict[str, list] = {}


def linea_modelo(p: dict) -> list:
    if p["id"] not in _LINEAS:
        ly = Path(p["ly"]) if Path(p["ly"]).is_absolute() else RAIZ / p["ly"]
        mel = list(p.get("melodia", []))
        if not mel and p.get("tramos"):
            mel = sorted({x for t in p["tramos"] for x in t["melodia"]})
        mel = mel or [x for t in ex.TRAMOS.get(p["id"], []) for x in t["melodia"]]
        _LINEAS[p["id"]] = nc.lineas(ly, mel, [])[0]
    return _LINEAS[p["id"]]


def buscar_copia(linea: list, modelos: list[dict], avisar=print) -> dict:
    """Células de 6 notas (en sitios distintos) y de 9 con los mismos intervalos y ritmo que un modelo."""
    peores = []
    for p in modelos:
        try:
            mm = linea_modelo(p)
        except SystemExit as e:              # un modelo que no compila no detiene el cuaderno
            avisar(f"  (copia: salto {p['id']}: {e})")
            continue
        seis = nc.coincidencias(linea, mm, 6)
        nueve = nc.coincidencias(linea, mm, 9)
        if seis or nueve:
            # dos células solapadas (una coincidencia de 7 notas) son un solo sitio: se cuentan los
            # sitios distintos del candidato, no las células
            pos = sorted({i for _k, io, _im in seis for i in io})
            sitios = sum(1 for j, i in enumerate(pos) if j == 0 or i - pos[j - 1] >= 6)
            peores.append({"modelo": p["id"], "celulas6": sitios, "celulas9": len(nueve),
                           "intervalos": [list(k[0]) for k, _, _ in seis[:3]]})
    copia = [x for x in peores if x["celulas6"] >= 2 or x["celulas9"] >= 1]
    return {"copia": bool(copia), "aviso": bool(peores) and not copia, "coincidencias": peores}


# --------------------------------------------------------------------------- medición

class Contexto:
    """Lo que se carga una sola vez: modelo de expectativa, perfil de estilo, modelos de copia y
    (si se piden) los rasgos de memorabilidad de los 46 temas."""

    def __init__(self, plan: dict, estilo: str | None, contra: list[str] | None, anomalias: bool, avisar=print):
        self.avisar = avisar
        self.ltm, self.datos = ex.cargar_modelo()
        par = self.datos["parametros"]
        self.orden, self.ventana = par["orden"], par["ventana"]
        self.sesgos = (par["sesgo_puntos"], par["sesgo_ltm_stm"])
        self.ref = self.datos["referencia"]
        self.umbral = self.ref["umbral_ic_alto"]
        est = str(plan.get("obra", {}).get("estilo", "romantico")).lower()
        self.grupo = estilo or ESTILO_GRUPO.get(est, "dvorak-lirico")
        ruta = pe.PERFILES / f"{self.grupo}.json"
        self.perfil = json.loads(ruta.read_text(encoding="utf-8"))["perfil"] if ruta.exists() else None
        self.modelos = modelos_copia(contra)
        self.temas_mel = cargar_temas_mel(avisar)
        self._umbrales: dict[int, dict] = {}
        self.mem = None
        self.temas: list = []
        self._ref_temas: dict[int, list[dict]] = {}
        if anomalias:
            from herramientas import memorabilidad as mb
            self.mb = mb
            self.mem = mb.Medidor(lambda *x: avisar(*x))
            self.temas = mb.cargar_temas()

    def umbrales(self, n: int) -> dict:
        """Umbrales de 3.as y de células a igual número de notas (n), con los temas de autor."""
        if n not in self._umbrales:
            hs = [huella_tema(m.notas[:n], m.u) for m in self.temas_mel]
            ter = [h["terceras"] for h in hs if "terceras" in h]
            cel = [h["celulas"] for h in hs if "celulas" in h]
            self._umbrales[n] = {"terceras": ex.percentil(ter, PERCENTIL_TERCERAS),
                                 "celulas": ex.percentil(cel, PERCENTIL_CELULAS), "temas": len(hs)}
        return self._umbrales[n]

    def rasgos_temas(self, n: int) -> list[dict]:
        if n not in self._ref_temas:
            self._ref_temas[n] = [self.mem.medir(m, n) for _, m in self.temas]
        return self._ref_temas[n]


def cargar_temas_mel(avisar=print) -> list[ex.Melodia]:
    """Las melodías de los temas de autor de repertorio/temas/temas.toml (los 48, también los que
    están en el corpus): la referencia de lo que es normal en un tema."""
    if not TEMAS.exists():
        return []
    res = []
    for p in tomllib.loads(TEMAS.read_text(encoding="utf-8")).get("pieza", []):
        try:
            res.append(ex.melodia_de_pieza(p))
        except SystemExit as e:
            avisar(f"  (temas: salto {p['id']}: {e})")
    return res


BEMOLES = ("Do", "Re♭", "Re", "Mi♭", "Mi", "Fa", "Sol♭", "Sol", "La♭", "La", "Si♭", "Si")
_TON_BEMOLES = {(True, t) for t in (5, 10, 3, 8, 1, 6)} | {(False, t) for t in (2, 7, 0, 5, 10, 3)}
_bemoles = False


def _nombre(midi: int) -> str:
    """Nombre de la nota, con bemoles en las tonalidades con bemoles (Re♭, no Do♯, en mi bemol)."""
    return f"{BEMOLES[midi % 12]}{midi // 12 - 1}" if _bemoles else ex.nombre_nota(midi)


def _cadencias(sub: dict, mel: ex.Melodia, largo: dict[int, float], preds: dict[int, ex.Prediccion],
               umbral: float) -> list[dict]:
    """Nota de llegada de cada cadencia del plan propio y su IC."""
    res = []
    notas = mel.notas
    for s in sub["secciones"]:
        for k, tokens in enumerate(segmentos_armonia(s["armonia"])):
            c = int(s["inicio"]) + k
            tokens = [t for t in tokens if t != "-"]
            if c not in mel.inicio or not tokens:
                continue
            pulsos = max(1, round(largo.get(c, mel.u) / mel.u))
            t = mel.inicio[c]
            for tok, nb in zip(tokens, _reparto(pulsos, len(tokens))):
                m = RE_CADENCIA_TOKEN.match(tok)
                if m and m.group(1) in CADENCIAS_QUE_CIERRAN:
                    # la nota en la que se posa la melodía: la última que se ataca mientras suena el
                    # acorde de llegada (o, si no se ataca ninguna, la que suena al llegar)
                    fin_c = t + nb * mel.u
                    dentro = [j for j, n in enumerate(notas) if t - EPS <= n.t < fin_c - EPS]
                    i = dentro[-1] if dentro else next((j for j, n in enumerate(notas) if n.t <= t + EPS < n.fin), None)
                    if i is not None:
                        p = preds.get(i)
                        ic = p.ic if p and not p.fuera else None
                        res.append({"compas": c, "cadencia": tok, "nota": _nombre(notas[i].midi),
                                    "ic": ic, "abierta": ic is not None and ic >= umbral})
                t += nb * mel.u
    return res


def _culminacion(mel: ex.Melodia) -> dict:
    alt = [n.midi for n in mel.notas]
    mx = max(alt)
    grupos = [k for k in range(len(alt)) if alt[k] == mx and (k == 0 or alt[k - 1] != mx)]
    t0 = mel.notas[0].t
    t1 = mel.notas[-1].fin
    n = mel.notas[grupos[0]]
    c, pos = mel.compas_y_pos(n.t)
    return {"nota": _nombre(mx), "compas": c, "pulso": round(pos + 1, 2), "veces": len(grupos),
            "posicion": round((n.t - t0) / max(t1 - t0, EPS), 2)}


def medir_candidato(ctx: Contexto, cand: Candidato, ly: Path, sub: dict, pent: str,
                    errores_bocetos: list[str]) -> dict:
    obra = sub["obra"]
    ton = sub["secciones"][0]["tonalidad"] or obra["tonalidad"]
    pulso = str(obra.get("unidad_tempo", "4"))
    informe, _ = an.analizar(ly, cand.n, plan=sub)
    if not informe.compila:
        return {"id": cand.id, "nombre": cand.nombre, "desde": cand.desde, "hasta": cand.hasta,
                "compila": False, "errores": [h.mensaje for h in informe.errores], "pasa": False,
                "motivos": ["no compila"]}
    errores = errores_bocetos + [f"[{h.comprobacion}] {h.mensaje}" for h in informe.errores
                                 if h.comprobacion not in ERRORES_DEL_RECORTE]
    av_mel = [f"[{h.comprobacion}] {h.mensaje}" for h in informe.avisos if h.comprobacion in AVISOS_MELODIA]
    otros = Counter(h.comprobacion for h in informe.avisos if h.comprobacion not in AVISOS_MELODIA)
    otros_txt = [f"[{h.comprobacion}] {h.mensaje}" for h in informe.avisos if h.comprobacion not in AVISOS_MELODIA]

    # melodía (perfil_estilo.Medidor: la nota más aguda del pentagrama, con las ligaduras unidas)
    global _bemoles
    bajo = ["piano-izq"]
    med = pe.Medidor(ly, ton, pulso, [pent], bajo)
    _bemoles = (med.ton.mayor, med.ton.tonica) in _TON_BEMOLES
    mel = ex.Melodia(cand.id, [ex.Nota(n.t, n.dur, n.midi) for n in med.mel], med.ton.tonica, med.ton.mayor,
                     med.u, dict(med.inicio))
    if len(mel.notas) < 4:
        return {"id": cand.id, "nombre": cand.nombre, "desde": cand.desde, "hasta": cand.hasta, "compila": True,
                "errores": errores + ["la melodía tiene menos de 4 notas"], "pasa": False,
                "motivos": ["melodía vacía"]}

    # expectativa
    preds = ex.predecir(mel, ctx.ltm, ctx.orden, ctx.ventana, sesgos=ctx.sesgos)
    perf = ex.perfil(mel, preds, ctx.umbral)
    n_notas = perf["notas"]
    mi, di, k = ex.referencia_misma_longitud(ctx.ref, n_notas, "ic")
    ms, ds, _ = ex.referencia_misma_longitud(ctx.ref, n_notas, "ic_stm")
    z_ic = (perf["ic_medio"] - mi) / di if di and not math.isnan(di) else float("nan")
    z_stm = (perf["ic_stm"] - ms) / ds if ds and not math.isnan(ds) else float("nan")
    por_i = {p.i: p for p in preds}
    picos = []
    for p in ex.validas(preds):
        if p.ic >= ctx.umbral:
            c, pos = mel.compas_y_pos(mel.notas[p.i].t)
            picos.append({"compas": c, "pulso": round(pos + 1, 2), "nota": _nombre(mel.notas[p.i].midi),
                          "ic": round(p.ic, 2), "metrica": mel.metrica(mel.notas[p.i].t)})
    cads = _cadencias(sub, mel, dict(med.largo), por_i, ctx.umbral)

    # huella de oficio: la del analizador (calibrada con obras enteras, diagnóstico) y la del tema
    # (3.as y células frente a los temas de autor a igual número de notas: filtro)
    eventos = an.leer_eventos(carpeta_salida(ly) / f"{ly.stem}.eventos.tsv")
    a = Analisis(an.construir_partes(eventos), eventos, sub, an.Hallazgo)
    huella_obra = oficio.melodia_huella(a, [pent])
    huella = huella_tema(mel.notas, mel.u)
    umb = ctx.umbrales(len(mel.notas))
    oficio_tema = []
    if huella.get("terceras", 0) > umb["terceras"]:
        oficio_tema.append(f"[arpegio] el {huella['terceras']:.0f} % de los intervalos son 3.as: más que el "
                           f"{PERCENTIL_TERCERAS} % de los temas de autor a igual longitud (umbral {umb['terceras']:.0f} %)")
    if "celulas" in huella and huella["celulas"] < umb["celulas"]:
        oficio_tema.append(f"[células] solo vuelve el {huella['celulas']:.0f} % de las células de 4 notas (por "
                           f"intervalos o por contorno y ritmo): menos que el {100 - PERCENTIL_CELULAS} % de los "
                           f"temas de autor a igual longitud (umbral {umb['celulas']:.0f} %)")
    av_mel = oficio_tema + av_mel

    # estilo (solo las medidas de melodía: el piano de los bocetos es provisional)
    medidas = {k: v for k, v in med.melodia().items() if k not in MEDIDAS_DE_OBRA}
    dist_estilo, fuera = None, []
    if ctx.perfil:
        filas, dist_estilo = pe.comparar(medidas, ctx.perfil)
        fuera = [f"{pe.DESCRIPCION[f[0]]} {_f(float(f[1]), 1)}" for f in sorted(filas, key=lambda f: -f[5]) if f[5] > 0][:3]

    copia = buscar_copia(nc.lineas(ly, [pent], [])[0], ctx.modelos, ctx.avisar)

    anom = []
    if ctx.mem is not None:
        r = ctx.mem.medir(mel)
        ref = ctx.rasgos_temas(len(mel.notas))
        for clave, nombre, _ in ctx.mb.TODOS:
            if clave == "ic_medio" or clave not in r or math.isnan(r[clave]):
                continue
            pc = ctx.mb._percentil_en(r[clave], [x[clave] for x in ref])
            if not math.isnan(pc) and (pc < PERCENTIL_ANOMALIA or pc > 100 - PERCENTIL_ANOMALIA):
                anom.append(f"{nombre.split(' ', 1)[1]} {_f(r[clave])} (p{pc:.0f})")

    alt = [n.midi for n in mel.notas]
    motivos = []
    if errores:
        motivos.append(f"{len(errores)} error(es)")
    if av_mel:
        motivos.append("oficio de melodía: " + ", ".join(sorted({m.split(']')[0][1:] for m in av_mel})))
    if copia["copia"]:
        motivos.append("copia de " + ", ".join(x["modelo"] for x in copia["coincidencias"]
                                                if x["celulas6"] >= 2 or x["celulas9"] >= 1))
    if not math.isnan(z_stm) and z_stm > UMBRAL_Z_STM:
        motivos.append(f"IC STM z {z_stm:+.2f}")
    abiertas = [c for c in cads if c["abierta"]]
    if abiertas:
        motivos.append("cadencia que no cierra (c. " + ", ".join(str(c["compas"]) for c in abiertas) + ")")
    return {
        "id": cand.id, "nombre": cand.nombre, "desde": cand.desde, "hasta": cand.hasta, "compila": True,
        "ly": ly.resolve().relative_to(RAIZ).as_posix() if ly.resolve().is_relative_to(RAIZ) else str(ly),
        "errores": errores, "avisos_melodia": av_mel, "otros_avisos": dict(otros), "otros_avisos_txt": otros_txt,
        "copia": copia, "notas": n_notas, "ic_medio": perf["ic_medio"], "z_ic": z_ic, "ic_stm": perf["ic_stm"],
        "z_stm": z_stm, "ref_k": k, "picos": picos, "cadencias": cads,
        "terceras": huella.get("terceras"), "celulas": huella.get("celulas"),
        "celulas_exactas": huella.get("celulas_exactas"), "umbrales_tema": umb,
        "huella_obra": huella_obra,
        "ambito": max(alt) - min(alt), "ambito_txt": f"{_nombre(min(alt))}–{_nombre(max(alt))}",
        "culminacion": _culminacion(mel), "dist_estilo": dist_estilo, "estilo_fuera": fuera,
        "anomalias": anom, "pasa": not motivos, "motivos": motivos,
        "melodia": [[round(n.t, 6), round(n.dur, 6), n.midi] for n in mel.notas],
        "u": mel.u,
    }


# --------------------------------------------------------------------------- diversidad

def _contorno(notas: list, puntos: int = PUNTOS_CONTORNO) -> list[float]:
    t0, t1 = notas[0][0], notas[-1][0] + notas[-1][1]
    res = []
    for j in range(puntos):
        t = t0 + (t1 - t0) * (j + 0.5) / puntos
        k = max(i for i, n in enumerate(notas) if n[0] <= t + EPS)
        res.append(notas[k][2])
    return res


def _correlacion(x: list[float], y: list[float]) -> float:
    mx, my = statistics.mean(x), statistics.mean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    return sxy / (sx * sy) if sx and sy else 0.0


def _jaccard(a: set, b: set) -> float:
    return 1 - len(a & b) / len(a | b) if a | b else 0.0


def _vt(a: Counter, b: Counter) -> float:
    """Variación total entre dos histogramas (0–1)."""
    na, nb = sum(a.values()) or 1, sum(b.values()) or 1
    return 0.5 * sum(abs(a[k] / na - b[k] / nb) for k in set(a) | set(b))


def distancias(x: dict, y: dict) -> dict[str, float]:
    nx, ny = x["melodia"], y["melodia"]
    u = x.get("u", 0.25)
    d_cont = (1 - _correlacion(_contorno(nx), _contorno(ny))) / 2
    ataques = lambda ns: {round(n[0] * REJILLA) for n in ns}  # noqa: E731
    dur = lambda ns: Counter(round(n[1] / u, 2) for n in ns)  # noqa: E731
    d_ritmo = (_jaccard(ataques(nx), ataques(ny)) + _vt(dur(nx), dur(ny))) / 2
    ivs = lambda ns: [max(-12, min(12, b[2] - a[2])) for a, b in zip(ns, ns[1:])]  # noqa: E731
    trios = lambda iv: {tuple(iv[i:i + 3]) for i in range(len(iv) - 2)}  # noqa: E731
    ix, iy = ivs(nx), ivs(ny)
    d_int = (_vt(Counter(ix), Counter(iy)) + _jaccard(trios(ix), trios(iy))) / 2
    return {"contorno": round(d_cont, 3), "ritmo": round(d_ritmo, 3), "intervalos": round(d_int, 3),
            "total": round((d_cont + d_ritmo + d_int) / 3, 3)}


def elegir(medidas: list[dict], dist: dict[str, dict], n: int = 3) -> tuple[list[str], str]:
    """Los n candidatos que pasan los filtros, preseleccionados por la célula que vuelve y, entre
    ellos, con la mayor distancia mínima.

    Escucha del piloto (14-12-2026, `docs/investigacion/cuaderno-bocetos.md`): la diversidad sola
    no acertó, y el tema que más se quedó era el de IC STM más bajo. Hipótesis por confirmar: se
    queda la mitad de los válidos (como mínimo, 2n) con la z STM más baja; el más bajo entra
    siempre, y el resto se elige por diversidad."""
    validos = [m["id"] for m in medidas if m.get("pasa")]
    zs = {m["id"]: _nan(m.get("z_stm", float("nan"))) for m in medidas}
    orden = sorted(validos, key=lambda x: (math.isnan(zs[x]), zs[x]))
    validos = orden[:max(2 * n, (len(orden) + 1) // 2)]
    if len(validos) <= n:
        return validos, (f"solo {len(validos)} candidato(s) pasan los filtros duros" if len(validos) < n
                         else "pasan justo los necesarios")
    mejor, clave = None, None
    for combo in itertools.combinations(validos, n):
        if orden[0] not in combo:
            continue
        ds = [dist[_par(a, b)]["total"] for a, b in itertools.combinations(combo, 2)]
        k = (min(ds), sum(ds))
        if clave is None or k > clave:
            mejor, clave = combo, k
    return list(mejor), (f"distancia mínima entre ellos {_f(clave[0])}, suma {_f(clave[1])} "
                         f"(de {math.comb(len(validos), n)} combinaciones de {len(validos)} candidatos válidos)")


def _par(a: str, b: str) -> str:
    return "|".join(sorted((a, b)))


def huella_tema(notas: list, u: float) -> dict[str, float]:
    """% de 3.as y % de células de 4 notas que vuelven, en un tema. Mismo corte que
    `analisis_oficio.melodia_huella` (sin los intervalos que cruzan un silencio de un pulso o más),
    pero una célula «vuelve» si se repiten sus intervalos **o** su contorno con su ritmo (la
    variación motívica): con solo los intervalos exactos, el 10 % de los temas de autor da 0 % en
    sus 8 primeros compases (la Canción de cuna de Brahms, la Marcha militar de Schubert…).
    `notas`: objetos con t, dur y midi."""
    pares = [(a, b) for a, b in zip(notas, notas[1:]) if b.t - (a.t + a.dur) < u - EPS]
    iv = [b.midi - a.midi for a, b in pares]
    r: dict[str, float] = {"intervalos": len(iv)}
    if len(iv) < 3:
        return r
    r["terceras"] = 100 * sum(3 <= abs(x) <= 4 for x in iv) / len(iv)
    exactas, formas = [], []
    for i in range(len(notas) - 3):
        w = notas[i:i + 4]
        if any(b.t - (a.t + a.dur) >= u - EPS for a, b in zip(w, w[1:])):
            continue
        ivs = tuple(b.midi - a.midi for a, b in zip(w, w[1:]))
        exactas.append(ivs)
        formas.append((tuple((x > 0) - (x < 0) for x in ivs), tuple(round((b.t - a.t) / u, 3) for a, b in zip(w, w[1:]))))
    if exactas:
        ce, cf = Counter(exactas), Counter(formas)
        r["celulas_exactas"] = 100 * sum(ce[x] > 1 for x in exactas) / len(exactas)
        r["celulas"] = 100 * sum(ce[x] > 1 or cf[f] > 1 for x, f in zip(exactas, formas)) / len(exactas)
    return r


# --------------------------------------------------------------------------- el cuaderno

def carpeta_trabajo(bocetos: Path, dir_: Path | None) -> Path:
    if dir_:
        return dir_
    b = bocetos.resolve()
    if b.parent.parent == RAIZ / "obras":
        return b.parent / "cuaderno"
    return carpeta_salida(b) / "cuaderno"


def _bar_de_linea(texto: str) -> dict[int, int]:
    res = {}
    for i, lin in enumerate(texto.splitlines(), start=1):
        m = RE_COMP.search(lin)
        if m:
            res[i] = int(m.group(1))
    return res


def medir(bocetos: Path, plan_ruta: Path, candidatos_ruta: Path | None = None, seccion: str | None = None,
          melodia: str | None = None, estilo: str | None = None, contra: list[str] | None = None,
          anomalias: bool = True, dir_: Path | None = None, avisar=print) -> dict:
    bocetos = bocetos.resolve()
    plan = tomllib.loads(plan_ruta.read_text(encoding="utf-8"))
    texto = bocetos.read_text(encoding="utf-8")
    avisar(f"analizando {bocetos.name} entero…")
    informe, carpeta = an.analizar(bocetos, None, plan=None)
    if not informe.compila:
        raise SystemExit(f"{bocetos} no compila:\n" + "\n".join(h.mensaje for h in informe.errores))
    eventos = an.leer_eventos(carpeta / f"{bocetos.stem}.eventos.tsv")
    inicio: dict[int, float] = {}
    for e in eventos:
        inicio.setdefault(e.compas, e.t - e.pos)
    fin_total = max(p.fin for p in an.construir_partes(eventos))
    ultimo = informe.compases or max(inicio)
    if candidatos_ruta:
        cands, comun = leer_candidatos(candidatos_ruta)
    else:
        cands, comun = candidatos_por_marcas(texto, ultimo), {}
    if not cands:
        raise SystemExit(f"{bocetos}: no hay candidatos (ni marcas de ensayo con «% c. N» ni --candidatos).")

    # errores de bocetos.ly entero, por compases
    linea_bar = _bar_de_linea(texto)
    por_compas: dict[int, list[str]] = {}
    globales = []
    for h in informe.errores:
        cs = list(h.compases) or [linea_bar[x] for x in h.lineas if x in linea_bar]
        if cs:
            for c in cs:
                por_compas.setdefault(c, []).append(f"[{h.comprobacion}] {h.mensaje}")
        else:
            globales.append(f"[{h.comprobacion}] {h.mensaje}")

    ctx = Contexto(plan, estilo, contra, anomalias, avisar)
    trabajo = carpeta_trabajo(bocetos, dir_)
    prefijo = str(plan.get("obra", {}).get("slug") or bocetos.stem)
    res, origenes = [], {}
    for cand in cands:
        if cand.desde not in inicio:
            raise SystemExit(f"{cand.id}: el c. {cand.desde} no existe en {bocetos.name}.")
        sub, pent, origen = plan_del_candidato(cand, plan, comun, seccion, melodia)
        origenes[cand.id] = origen
        t0 = inicio[cand.desde]
        t1 = inicio.get(cand.hasta + 1, fin_total)
        ly = generar_ly(bocetos, cand, t0, t1, trabajo / f"{prefijo}-{cand.id}.ly")
        avisar(f"midiendo {cand.id} (c. {cand.desde}–{cand.hasta}) {cand.nombre}…")
        errs = globales + [e for c in range(cand.desde, cand.hasta + 1) for e in por_compas.get(c, [])]
        res.append(medir_candidato(ctx, cand, ly, sub, pent, errs))
    validas = [m for m in res if m.get("compila") and m.get("melodia")]
    dist = {_par(a["id"], b["id"]): distancias(a, b) for a, b in itertools.combinations(validas, 2)}
    datos = {"bocetos": bocetos.relative_to(RAIZ).as_posix() if bocetos.is_relative_to(RAIZ) else str(bocetos),
             "plan": plan_ruta.resolve().relative_to(RAIZ).as_posix() if plan_ruta.resolve().is_relative_to(RAIZ)
             else str(plan_ruta),
             "armonia": origenes, "grupo_estilo": ctx.grupo, "modelos_copia": len(ctx.modelos),
             "umbral_ic_alto": ctx.umbral, "anomalias": anomalias, "candidatos": res, "distancias": dist,
             "finalistas": None, "eleccion": None}
    guardar(datos, trabajo)
    return datos


def guardar(datos: dict, trabajo: Path) -> None:
    trabajo.mkdir(parents=True, exist_ok=True)
    (trabajo / "cuaderno.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1, default=_json),
                                           encoding="utf-8")
    (trabajo / "cuaderno.md").write_text(informe_md(datos), encoding="utf-8")


def _json(x):
    if isinstance(x, float) and math.isnan(x):
        return None
    raise TypeError(type(x))


# --------------------------------------------------------------------------- informe

def _f(x, d: int = 2, signo: bool = False) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "—"
    s = f"{x:+.{d}f}" if signo else f"{x:.{d}f}"
    return s.replace(".", ",")


def _nan(x):
    return float("nan") if x is None else x


def informe_md(d: dict) -> str:
    cs = d["candidatos"]
    origen = sorted(set(d["armonia"].values()))
    lin = [f"# Cuaderno de bocetos: `{d['bocetos']}`", "",
           "Generado por `python -m herramientas.cuaderno` (ver su docstring). Ninguna medida de esta página "
           "predice el enganche: los filtros quitan lo que está mal hecho y la diversidad elige 3 candidatos "
           "distintos; **el enganche lo decide el oyente**.", "",
           f"- Plan: `{d['plan']}`; armonía: {'; '.join(origen)}.",
           f"- Copia: frente a {d['modelos_copia']} modelos. Estilo: medidas de melodía frente a `{d['grupo_estilo']}`.",
           f"- IC alto (pico): ≥ {_f(d['umbral_ic_alto'])} bits (percentil 90 del corpus). z: frente al corpus a "
           f"igual número de notas.",
           f"- Oficio de melodía (filtro): 3.as por encima del percentil {PERCENTIL_TERCERAS} y células que vuelven por "
           f"debajo del percentil {PERCENTIL_CELULAS} de los temas de autor (`repertorio/temas/`) con el mismo número de "
           f"notas, y la escalera del analizador. Los avisos [melodía] del analizador, calibrados con obras enteras "
           f"(≤ 25 % de 3.as, ≥ 40 % de células, culminante único), quedan como diagnóstico.", "",
           "## Filtros duros", "",
           "| Candidato | Compases | Errores | Avisos de melodía | Copia | IC STM z (≤ +1) | Cadencias (nota, IC) | Pasa |",
           "|---|---|---:|---|---|---:|---|:-:|"]
    for m in cs:
        if not m.get("compila", True) or "z_stm" not in m:
            lin.append(f"| {m['id']} {m.get('nombre', '')} | {m['desde']}–{m['hasta']} | {len(m['errores'])} | — | — | — | — | **no** |")
            continue
        avm = ", ".join(sorted({x.split("]")[0][1:] for x in m["avisos_melodia"]})) or "—"
        if m["avisos_melodia"]:
            avm = f"{len(m['avisos_melodia'])}: {avm}"
        cp = m["copia"]
        cop = ("**sí**: " if cp["copia"] else "aviso: " if cp["aviso"] else "no") + \
            ", ".join(f"{x['modelo']} ({x['celulas6']}×6{', ' + str(x['celulas9']) + '×9' if x['celulas9'] else ''})"
                      for x in cp["coincidencias"][:2])
        cad = "; ".join(f"c. {c['compas']} {c['cadencia']}: {c['nota']} {_f(c['ic'], 1)}" + (" **abierta**" if c["abierta"] else "")
                        for c in m["cadencias"]) or "—"
        z = _nan(m["z_stm"])
        zt = f"**{_f(z, 2, True)}**" if not math.isnan(z) and z > UMBRAL_Z_STM else _f(z, 2, True)
        lin.append(f"| {m['id']} {m['nombre']} | {m['desde']}–{m['hasta']} | {len(m['errores'])} | {avm} | {cop} | "
                   f"{zt} | {cad} | {'sí' if m['pasa'] else '**no**'} |")
    lin += ["", "## Diagnóstico (no filtra)", "",
            "| Candidato | Notas | IC medio (z) | IC STM (z) | Picos de IC (compás, pulso, nota) | % 3.as (umbral) | "
            "% células: vuelven (umbral) / exactas | Ámbito | Culminación | Dist. estilo | Otros avisos | "
            "Anomalías (memorabilidad) |",
            "|---|---:|---|---|---|---:|---:|---|---|---:|---|---|"]
    for m in cs:
        if "z_stm" not in m:
            continue
        picos = ", ".join(f"c{p['compas']} p{_f(p['pulso'], 0) if p['pulso'] == int(p['pulso']) else _f(p['pulso'], 1)} {p['nota']}"
                          for p in m["picos"]) or "—"
        cu = m["culminacion"]
        cul = f"{cu['nota']} c. {cu['compas']} ({_f(100 * cu['posicion'], 0)} %)" + ("" if cu["veces"] == 1 else f" ×{cu['veces']}")
        otros = ", ".join(f"{k} {v}" for k, v in sorted(m["otros_avisos"].items())) or "—"
        lin.append(f"| {m['id']} | {m['notas']} | {_f(m['ic_medio'])} ({_f(_nan(m['z_ic']), 1, True)}) | "
                   f"{_f(m['ic_stm'])} ({_f(_nan(m['z_stm']), 1, True)}) | {picos} | {_f(m['terceras'], 0)} "
                   f"({_f(m['umbrales_tema']['terceras'], 0)}) | {_f(m['celulas'], 0)} ({_f(m['umbrales_tema']['celulas'], 0)}) "
                   f"/ {_f(m['celulas_exactas'], 0)} | {m['ambito']} ({m['ambito_txt']}) | {cul} | {_f(m['dist_estilo'])} | "
                   f"{otros} | {'; '.join(m['anomalias']) or '—'} |")
    ids = [m["id"] for m in cs if m.get("melodia")]
    if len(ids) > 1:
        lin += ["", "## Diversidad", "",
                "Distancia total entre candidatos (0 = iguales, 1 = nada en común): media de contorno, ritmo e "
                "intervalos. En negrita, los que pasan los filtros.", "",
                "| | " + " | ".join(ids) + " |", "|---|" + "---:|" * len(ids)]
        pasa = {m["id"] for m in cs if m.get("pasa")}
        for a in ids:
            fila = [("·" if a == b else _f(d["distancias"][_par(a, b)]["total"])) for b in ids]
            lin.append(f"| {'**' + a + '**' if a in pasa else a} | " + " | ".join(fila) + " |")
    if d.get("finalistas") is not None:
        fin = d["finalistas"]
        lin += ["", "## Finalistas", "", f"**{', '.join(fin) or 'ninguno'}**: {d['eleccion']}.", ""]
        if len(fin) > 1:
            lin += ["| Par | Contorno | Ritmo | Intervalos | Total |", "|---|---:|---:|---:|---:|"]
            for a, b in itertools.combinations(fin, 2):
                x = d["distancias"][_par(a, b)]
                lin.append(f"| {a}–{b} | {_f(x['contorno'])} | {_f(x['ritmo'])} | {_f(x['intervalos'])} | {_f(x['total'])} |")
    lin += ["", "## Detalle por candidato", ""]
    for m in cs:
        lin.append(f"### {m['id']} {m.get('nombre', '')} (c. {m['desde']}–{m['hasta']})")
        lin.append("")
        lin.append(f"- **{'Pasa' if m['pasa'] else 'No pasa'}**" + (f": {'; '.join(m['motivos'])}." if m["motivos"] else "."))
        for e in m.get("errores", []):
            lin.append(f"- error {e}")
        for e in m.get("avisos_melodia", []):
            lin.append(f"- aviso {e}")
        for x in m.get("copia", {}).get("coincidencias", []):
            lin.append(f"- copia: {x['modelo']}: {x['celulas6']} célula(s) de 6 notas y {x['celulas9']} de 9; "
                       f"intervalos {x['intervalos']}")
        if m.get("estilo_fuera"):
            lin.append(f"- estilo, lo más alejado: {'; '.join(m['estilo_fuera'])}")
        for e in m.get("otros_avisos_txt", []):
            lin.append(f"- (diagnóstico) aviso {e}")
        lin.append("")
    return "\n".join(lin)


# --------------------------------------------------------------------------- kit de escucha

CUESTIONARIO = """# Escucha a ciegas: ¿se te queda?

Son {n} candidatos de tema de la misma obra, sobre la misma armonía y con el mismo acompañamiento;
cada uno dura unos {seg} segundos. Están en `salida/{carpeta}/` (pieza-A.mp3, pieza-B.mp3…), con el
volumen igualado y las letras al azar. No abras `clave.b64`.

1. Escucha cada uno **una sola vez**, en el orden que quieras.
2. Deja pasar unos minutos (haz otra cosa).
3. Intenta tararear cada uno de memoria y puntúa: **¿se te queda?** del 1 (no recuerdo nada) al 5
   (me lo sé y me lo llevo puesto). Después puedes volver a oírlos para el comentario.

| Pieza | Duración | ¿Se te queda? (1–5) | ¿Lo tarareas de memoria? (sí / a medias / no) | Comentario |
|---|---|---:|---|---|
{filas}

¿Cuál elegirías como tema de la obra? …
"""


def kit(nombre: str, datos: dict) -> None:
    from herramientas import evaluacion_ciegas as ec
    fin = datos.get("finalistas")
    if not fin:
        raise SystemExit("No hay finalistas: ejecuta antes `elegir`.")
    por_id = {m["id"]: m for m in datos["candidatos"]}
    partituras = [RAIZ / por_id[x]["ly"] for x in fin]
    ec.montar(nombre, partituras)
    kit_dir, docs = ec.carpetas(nombre)
    import subprocess
    filas, dur = [], []
    for mp3 in sorted(kit_dir.glob("pieza-*.mp3")):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)],
                           capture_output=True, text=True, check=True)
        s = float(r.stdout)
        dur.append(s)
        letra = mp3.stem.split("-")[1]
        filas.append(f"| {letra} | {int(s // 60)}:{int(s % 60):02d} |  |  |  |")
    (docs / "cuestionario.md").write_text(CUESTIONARIO.format(n=len(filas), seg=round(statistics.mean(dur)),
                                                               carpeta=kit_dir.name, filas="\n".join(filas)),
                                          encoding="utf-8")
    print(f"Kit «¿se te queda?» con {len(filas)} candidatos: {kit_dir}\nCuestionario: {docs / 'cuestionario.md'}")


def revelar(nombre: str) -> None:
    from herramientas import evaluacion_ciegas as ec
    _, docs = ec.carpetas(nombre)
    clave = json.loads(base64.b64decode((docs / "clave.b64").read_text(encoding="utf-8")))
    texto = (docs / "cuestionario.md").read_text(encoding="utf-8")
    filas = []
    for lin in texto.splitlines():
        c = [x.strip() for x in lin.strip().strip("|").split("|")]
        if len(c) >= 3 and c[0] in clave:
            m = re.fullmatch(r"([1-5](?:[.,]5)?)", c[2])
            filas.append((c[0], clave[c[0]]["partitura"], float(m.group(1).replace(",", ".")) if m else None,
                          c[3] if len(c) > 3 else "", c[4] if len(c) > 4 else ""))
    sin = [x for x, _, n, _, _ in filas if n is None]
    if sin or len(filas) < len(clave):
        raise SystemExit(f"Faltan respuestas: {', '.join(sin) or 'filas'}")
    lin = [f"# Resultados «{nombre}» (¿se te queda?)", "", "| Pieza | Candidato | ¿Se te queda? | ¿Lo tarareas? | Comentario |",
           "|---|---|---:|---|---|"]
    for x, p, n, tar, com in sorted(filas, key=lambda f: -f[2]):
        nota = f'{n:g}'.replace('.', ',')
        lin.append(f"| {x} | `{p}` | {nota} | {tar} | {com} |")
    salida = "\n".join(lin) + "\n"
    (docs / "resultados.md").write_text(salida, encoding="utf-8")
    print(salida)


# --------------------------------------------------------------------------- CLI

def _cargar_o_medir(a, avisar) -> tuple[dict, Path]:
    trabajo = carpeta_trabajo(a.bocetos.resolve(), a.dir)
    ruta = trabajo / "cuaderno.json"
    fuentes = [a.bocetos, a.plan] + ([a.candidatos] if a.candidatos else [])
    if ruta.exists() and not a.rehacer and all(ruta.stat().st_mtime >= f.stat().st_mtime for f in fuentes):
        return json.loads(ruta.read_text(encoding="utf-8")), trabajo
    return medir(a.bocetos, a.plan, a.candidatos, a.seccion, a.melodia, a.estilo, a.contra,
                 not a.sin_anomalias, a.dir, avisar), trabajo


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="orden", required=True)

    def opciones(p):
        p.add_argument("bocetos", type=Path)
        p.add_argument("--plan", type=Path, required=True)
        p.add_argument("--candidatos", type=Path, help="candidatos.toml (por defecto, uno por marca de ensayo)")
        p.add_argument("--seccion", help="sección del plan cuya armonía comparten todos los candidatos")
        p.add_argument("--melodia", help="pentagrama de la melodía (anula el de la sección)")
        p.add_argument("--estilo", help="grupo de perfil_estilo (por defecto, según [obra] estilo)")
        p.add_argument("--contra", action="append", help="modelo para la copia (id o .ly); se puede repetir. "
                                                         "Por defecto: corpus, Fauré y temas")
        p.add_argument("--sin-anomalias", action="store_true", help="no medir los rasgos de memorabilidad")
        p.add_argument("--dir", type=Path, help="carpeta de trabajo (por defecto <obra>/cuaderno/)")
        p.add_argument("--rehacer", action="store_true", help="medir aunque haya un cuaderno.json reciente")

    opciones(sub.add_parser("medir", help="mide cada candidato"))
    e = sub.add_parser("elegir", help="propone los finalistas")
    opciones(e)
    e.add_argument("--n", type=int, default=3)
    k = sub.add_parser("kit", help="kit de escucha a ciegas con los finalistas")
    k.add_argument("nombre")
    opciones(k)
    r = sub.add_parser("revelar", help="qué candidato era cada letra del kit")
    r.add_argument("nombre")
    a = ap.parse_args(argv)
    avisar = lambda *x: print(*x, file=sys.stderr, flush=True)  # noqa: E731

    if a.orden == "revelar":
        revelar(a.nombre)
        return 0
    if a.orden == "medir":
        a.rehacer = True
    datos, trabajo = _cargar_o_medir(a, avisar)
    if a.orden in ("elegir", "kit") and (a.orden == "elegir" or datos.get("finalistas") is None):
        datos["finalistas"], datos["eleccion"] = elegir(datos["candidatos"], datos["distancias"], getattr(a, "n", 3))
        guardar(datos, trabajo)
    if a.orden == "kit":
        kit(a.nombre, datos)
        return 0
    print(informe_md(datos))
    print(f"\n→ {trabajo / 'cuaderno.md'}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
