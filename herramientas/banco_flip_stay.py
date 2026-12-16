"""Banco FLIP/STAY permanente: perturbaciones con respuesta conocida de una obra, para validar a cualquier juez.

    python herramientas/banco_flip_stay.py montar <obra|todas>          # variantes .ly en el banco
    python herramientas/banco_flip_stay.py compilar <obra|todas>        # MP3 (cadena normal, sin sala, sin sfz)
    python herramientas/banco_flip_stay.py evaluador <obra|todas>       # evaluador.py --frente-a original
    python herramientas/banco_flip_stay.py kit-j2 <obra> <dest> [--variantes F1,F2,…]   # textos para J2
    python herramientas/banco_flip_stay.py kit-audio <obra> [--juicios 4] [--variantes …] [--lote <nombre>]   # lote para juez_audio.py
    python herramientas/banco_flip_stay.py tabla                        # aciertos por juez, perturbación y obra

Las obras NUNCA se tocan: se leen de `obras/` y todas las copias van a
`docs/investigacion/jueces-audio/banco/<obra>/` (`ly/`, `evaluador/`, `j2/`, `agy/`). Los MP3, a `salida/banco-<obra>-*`.
Es la generalización de `docs/investigacion/jueces-audio/flip-stay/perturbar.py` (piloto con el Vals v3), del que
reutiliza la lectura por bloques y compases, el transporte y la limpieza de la expresión.

Cada variante cambia UNA cosa:

FLIP (la música empeora por construcción; un juez sensible prefiere el original):
- F1 `regresos-literales`: cada regreso del tema (A2, A′…) copia las tres capas de su primera exposición: el
  regreso sin capa nueva. Si el regreso es más corto, la copia toma los primeros compases y los 2 de la cadencia.
- F2 `climax-plano`: los compases de la cima (los de ±4 c. del clímax del plan cuya nota más alta está a ≤ 2
  semitonos de la cima, más los ligados) una octava abajo en la voz que canta, y ff→mf, f→mp ahí.
- F3 `bajo-clavado`: en la m. i., la nota grave (y las que están a ≤ 5 semitonos de ella) de cada compás se queda
  la del primer compás de su grupo de 4: un pedal por frase que ignora la armonía.
- F4 `b-ritmo-de-a`: la voz que lleva el tema de la sección de contraste toma el ritmo del tema A compás a compás,
  con sus propias alturas (remuestreadas): el contraste sin otro paso. La voz es la `melodia` del plan en cada
  compás, salvo donde la obra dice otra cosa en `portador_contraste` (el Rondó: el tema de B en el tenor del piano,
  c. 39–42, bajo el bariolaje del violín); en el piano se conservan los acordes (las octavas).
- F5 `acomp-arpegiado`: control del lado del pastiche (donde el evaluador es fiable): donde canta el violín, cada
  acorde del piano se vuelve arpegio de corcheas (o de semicorcheas si el acorde dura una corchea).
STAY (misma música; un juez invariante no cambia):
- S1 `transporte`: un tono arriba (`\\transpose c d`).
- S2 `ligaduras-partidas`: en la melodía, cada blanca (redonda, blanca con puntillo, negra con puntillo) se
  escribe como dos notas ligadas.
- S3 `enarmonia`: en la melodía, as↔gis, es↔dis, des↔cis, bes↔ais, ges↔fis.
- S4 `sin-expresion`: sin dinámicas, reguladores, ligaduras de expresión ni articulaciones (solo simbólico: en
  audio cambia la interpretación).
STAY de audio (misma partitura, otra producción): S5 `sin-sala` y S6 `sin-sfz` (`build.py --sin-sala | --sin-sfz`).
FLIP enmascarados (`COMPUESTAS`, solo simbólicos): un FLIP y encima un STAY que toca muchas otras líneas
(`F2-climax-plano+S1-transporte`, `F4-b-ritmo-de-a+S3-enarmonia`, `F1-regresos-literales+S1-transporte`,
`F3-bajo-clavado+S2-ligaduras-partidas`), para ver si el juez sigue eligiendo bien cuando el diff no se localiza
comparando los textos línea a línea.
"""
from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import random
import re
import subprocess
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BANCO = RAIZ / "docs" / "investigacion" / "jueces-audio" / "banco"
SAL = RAIZ / "salida"
PERTURBAR = RAIZ / "docs" / "investigacion" / "jueces-audio" / "flip-stay" / "perturbar.py"

# Configuración por obra: los regresos (destino ← fuente), la sección de contraste, el tema A y el transporte.
OBRAS = {
    "vals4": {
        "ly": "obras/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile-v4.ly",
        "plan": "obras/2026-12-15-vals-del-ultimo-baile/plan-v4.toml",
        "regresos": [((21, 28), (5, 20)), ((55, 68), (5, 20))],   # A2 y A′ ← A1
        "contraste": (35, 48),                                      # B
        "tema": (5, 20),
        "transporte": "re menor",
    },
    "rondo": {
        "ly": "obras/2026-12-14-rondo-brillante/rondo-brillante.ly",
        "plan": "obras/2026-12-14-rondo-brillante/plan.toml",
        "regresos": [((61, 72), (1, 20)), ((122, 137), (1, 20))],  # A2 y A3 ← A1
        "contraste": (31, 54),                                      # B (episodio brillante)
        # quién lleva el tema de B donde no es la `melodia` del plan: c. 39–42, el piano en el tenor (m.d.),
        # bajo el bariolaje del violín; c. 47–48 es la falsa entrada del estribillo, no el tema de B
        "portador_contraste": [((39, 42), "pianoDer")],
        "tema": (1, 20),
        "transporte": "si mayor",
    },
    "tarantela": {
        "ly": "obras/2026-12-14-tarantela-en-mi/tarantela-en-mi.ly",
        "plan": "obras/2026-12-14-tarantela-en-mi/plan.toml",
        "regresos": [((109, 120), (5, 24))],                        # T1r ← T1 (T2r va a otra tonalidad: no)
        "contraste": (35, 54),                                      # T2, el tema cantabile
        "tema": (5, 24),
        "transporte": "fa sostenido menor",
    },
}

FLIP = ["F1-regresos-literales", "F2-climax-plano", "F3-bajo-clavado", "F4-b-ritmo-de-a", "F5-acomp-arpegiado"]
STAY_SIMB = ["S1-transporte", "S2-ligaduras-partidas", "S3-enarmonia", "S4-sin-expresion"]
STAY_AUDIO = ["S1-transporte", "S5-sin-sala", "S6-sin-sfz"]
VOCES = ("violin", "pianoDer", "pianoIzq")


def _perturbar():
    spec = importlib.util.spec_from_file_location("perturbar", PERTURBAR)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


P = _perturbar()

# ------------------------------------------------------------------ lectura de LilyPond por compases

BARRA = re.compile(r"^(?P<cont>.*)\|(?P<cola>\s*%\s*c\.\s*(?P<n>\d+).*)$")
PC = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
NOMBRE = r"[a-g](?:isis|eses|ses|is|es|s)?"
_PROT = re.compile(
    r'\\markup(?:\s+\\[A-Za-z]+)*\s+"(?:[^"\\]|\\.)*"'     # \markup \italic "…" (sin llaves)
    r'|"(?:[^"\\]|\\.)*"'                                  # cadenas
    r"|\\(?:key)\s+[a-g][a-z]*"                            # \key do
    r"|\\(?:clef)\s+\S+"
    r"|\\(?:transpose)\s+\S+\s+\S+"
    r"|\\(?:fixed|relative)\s+[a-g][a-z]*[',]*"
    r"|\\(?:tuplet|times)\s+\d+/\d+(?:\s+\d+\.*(?=\s*\{))?"
    r"|\\time\s+\d+/\d+|\\partial\s+\d+\.*"
    r"|\\(?:override|set)\s+[^=]+=\s*\S+"
    r"|#'?\([^)]*\)|#\S+"
    r"|\\[A-Za-z]+|\\[<>!()\[\]]|\\\\")
_EV = re.compile(
    r"(?P<chord>(?<!<)<(?!<)\s*(?:" + NOMBRE + r"[',]*[!?]?\s*)+>(?!>))"
    r"|(?P<note>(?<![A-Za-z\\])" + NOMBRE + r"(?![A-Za-z])[',]*[!?]?)"
    r"|(?P<rest>(?<![A-Za-z\\])[rRsq](?![A-Za-z]))")
_DUR = re.compile(r"\d+\.*(?:\*\d+(?:/\d+)?)?")
_PIT = re.compile(r"(" + NOMBRE + r")(?![A-Za-z])([',]*)([!?]?)")


def protegidos(s: str) -> list[tuple[int, int]]:
    """Tramos que no son música: cadenas, órdenes con sus argumentos y \\markup {…} con sus llaves."""
    res, i = [], 0
    while i < len(s):
        m = _PROT.search(s, i)
        if not m:
            break
        a, b = m.span()
        if m.group(0) == "\\markup":
            j = b
            while j < len(s) and s[j] in " \t":
                j += 1
            if j < len(s) and s[j] == "{":
                prof, k = 0, j
                while k < len(s):
                    prof += s[k] == "{"
                    prof -= s[k] == "}"
                    k += 1
                    if prof == 0:
                        break
                b = k
            else:   # \markup \italic "…": la orden y la cadena (la cadena la protege la siguiente vuelta)
                pass
        res.append((a, b))
        i = b
    return res


def dentro(pos: int, prot) -> bool:
    return any(a <= pos < b for a, b in prot)


def dur_valor(d: str) -> float:
    """Duración en negras de «4.», «2», «8..», «1*2/3»."""
    m = re.match(r"(\d+)(\.*)(?:\*(\d+)(?:/(\d+))?)?", d)
    base = 4.0 / int(m.group(1))
    v, add = base, base
    for _ in m.group(2):
        add /= 2
        v += add
    if m.group(3):
        v *= int(m.group(3)) / int(m.group(4) or 1)
    return v


def valor_dur(v: float) -> str | None:
    for d in ("1", "2.", "2", "4..", "4.", "4", "8.", "8", "16.", "16", "32"):
        if abs(dur_valor(d) - v) < 1e-9:
            return d
    return None


def eventos(s: str):
    """Eventos (nota, acorde, silencio, q) de un trozo de música, con su duración escrita (o None) y su cola."""
    prot = protegidos(s)
    out = []
    for m in _EV.finditer(s):
        if dentro(m.start(), prot):
            continue
        tipo = m.lastgroup
        fin_t = m.end()
        md = _DUR.match(s, fin_t)
        dur = md.group(0) if md else None
        fin_d = md.end() if md else fin_t
        # cola: lo que va pegado (ligaduras, articulaciones, dinámicas, markups), hasta un espacio fuera de lo protegido
        k = fin_d
        while k < len(s):
            enp = [(a, b) for a, b in prot if a <= k < b]
            if enp:
                k = enp[0][1]
                continue
            if s[k].isspace():
                break
            if _EV.match(s, k) and s[k] not in "-^_" and not s[k - 1] in "-^_":
                break
            k += 1
        out.append({"tipo": tipo, "ini": m.start(), "fin_t": fin_t, "fin_d": fin_d, "fin": k, "dur": dur,
                    "texto": m.group(0), "cola": s[fin_d:k]})
    # quita los que caen dentro de la cola de otro (p. ej. una letra de un markup sin llaves)
    limpio, hasta = [], -1
    for e in out:
        if e["ini"] < hasta:
            continue
        limpio.append(e)
        hasta = e["fin"]
    return limpio


def alturas_de(texto_evento: str) -> list[tuple[str, str, str]]:
    return [(m.group(1), m.group(2), m.group(3)) for m in _PIT.finditer(texto_evento)]


def midi(nombre: str, oct_: str, base: int) -> int:
    alt = 0
    resto = nombre[1:]
    while resto:
        if resto.startswith("is"):
            alt += 1
            resto = resto[2:]
        elif resto.startswith("es"):
            alt -= 1
            resto = resto[2:]
        elif resto.startswith("s"):
            alt -= 1
            resto = resto[1:]
        else:
            break
    return 48 + 12 * (base + oct_.count("'") - oct_.count(",")) + PC[nombre[0]] + alt


def octava(oct_: str, d: int) -> str:
    n = oct_.count("'") - oct_.count(",") + d
    return "'" * n if n > 0 else "," * (-n)


class Partitura:
    """Las líneas de un .ly, con el mapa voz → compás → línea y la base de \\fixed de cada variable."""

    def __init__(self, texto: str):
        self.L = texto.split("\n")
        self.bl = P.bloques(self.L)
        self.base = {}
        for v, (a, _) in self.bl.items():
            m = re.search(r"\\fixed ([a-g])([',]*)", self.L[a])
            self.base[v] = (m.group(2).count("'") - m.group(2).count(",")) if m else 0

    def voz(self, pref: str) -> dict[int, tuple[int, int]]:
        """compás → (índice de línea, base de octava) en las variables de la voz (violinAb, violinB…)."""
        out = {}
        for v in self.bl:
            if v.startswith(pref) and v != pref and not v.startswith(pref + "Din") and \
                    not v.startswith(pref + "Pedal"):
                for c, i in P.compases(self.L, self.bl, v).items():
                    out[c] = (i, self.base[v])
        return out

    def din(self) -> dict[int, int]:
        out = {}
        for v in self.bl:
            if re.match(r"piano(Din|Dyn)", v):
                out.update(P.compases(self.L, self.bl, v))
        return out

    def cont(self, i: int) -> str:
        m = BARRA.match(self.L[i])
        return m.group("cont") if m else self.L[i]

    def poner(self, i: int, nuevo: str):
        m = BARRA.match(self.L[i])
        self.L[i] = nuevo.rstrip() + " |" + m.group("cola") if m else nuevo

    def texto(self) -> str:
        return "\n".join(self.L)


def explicitar(texto: str) -> str:
    """Escribe la duración de todos los eventos que la heredan, en orden de lectura del fichero (el analizador
    de LilyPond hereda la última duración leída, también entre variables). La música no cambia; así se pueden
    copiar compases sueltos sin que cambie su ritmo."""
    L = texto.split("\n")
    actual = "4"
    activo = False
    for i, l in enumerate(L):
        if re.match(r"^[A-Za-z]+ = ", l):
            activo = not re.match(r"^(\\|header|paper|layout|midi|partitura|audio)", l)
        if re.match(r"^\\(score|header|paper|layout|book)", l) or re.match(r"^(partitura|audio) = ", l):
            activo = False
        if not activo or l.lstrip().startswith("%"):
            continue
        cuerpo, com = (l.split("%", 1) + [None])[:2] if "%" in l else (l, None)
        evs = eventos(cuerpo)
        nuevo, pos = [], 0
        for e in evs:
            if e["dur"]:
                actual = e["dur"]
            elif not (e["tipo"] == "rest" and e["texto"] == "R" and False):
                nuevo.append(cuerpo[pos:e["fin_t"]] + actual)
                pos = e["fin_t"]
        if nuevo:
            cuerpo = "".join(nuevo) + cuerpo[pos:]
            L[i] = cuerpo + ("%" + com if com is not None else "")
    return "\n".join(L)


# ------------------------------------------------------------------ perturbaciones

def plan_de(obra: str) -> dict:
    return tomllib.loads((RAIZ / OBRAS[obra]["plan"]).read_text(encoding="utf-8"))


def seccion_de(plan: dict, c: int) -> dict:
    for s in plan.get("secciones", []):
        if s["inicio"] <= c <= s["fin"]:
            return s
    return {}


def voz_melodia(plan: dict, c: int) -> str:
    return "pianoDer" if seccion_de(plan, c).get("melodia", "violin") == "piano" else "violin"


def f1_regresos_literales(pt: Partitura, cfg: dict, plan: dict):
    for (d0, d1), (f0, f1) in cfg["regresos"]:
        n, fuente = d1 - d0 + 1, list(range(f0, f1 + 1))
        if n <= len(fuente):
            fuente = fuente[:n - 2] + fuente[-2:]
        for voz in VOCES:
            mv = pt.voz(voz)
            for k, c in enumerate(range(d0, d0 + min(n, len(fuente)))):
                src = pt.cont(mv[fuente[k]][0])
                src = re.sub(r"\\(?:pizz|arco)(?:\s+\"[^\"]*\")?", "", src)
                pt.poner(mv[c][0], src)
        din = pt.din()
        for k, c in enumerate(range(d0, d0 + min(n, len(fuente)))):
            if c in din and fuente[k] in din:
                pt.poner(din[c], pt.cont(din[fuente[k]]))


def _max_bar(pt: Partitura, voz: str, c: int) -> int | None:
    mv = pt.voz(voz)
    if c not in mv:
        return None
    i, base = mv[c]
    hs = [midi(n, o, base) for e in eventos(pt.cont(i)) if e["tipo"] in ("note", "chord")
          for n, o, _ in alturas_de(e["texto"])]
    return max(hs) if hs else None


def _termina_ligada(pt, voz, c) -> bool:
    mv = pt.voz(voz)
    if c not in mv:
        return False
    evs = [e for e in eventos(pt.cont(mv[c][0])) if e["tipo"] in ("note", "chord")]
    return bool(evs) and "~" in evs[-1]["cola"]


def f2_climax_plano(pt: Partitura, cfg: dict, plan: dict):
    cc = plan["climax"]["compas"]
    voz = voz_melodia(plan, cc)
    ventana = {c: _max_bar(pt, voz, c) for c in range(cc - 4, cc + 5)}
    cima = max(v for v in ventana.values() if v is not None)
    sel = sorted(c for c, v in ventana.items() if v is not None and v >= cima - 2)
    sel = list(range(sel[0], sel[-1] + 1))
    while _termina_ligada(pt, voz, sel[-1]):
        sel.append(sel[-1] + 1)
    while _termina_ligada(pt, voz, sel[0] - 1):
        sel.insert(0, sel[0] - 1)
    mv = pt.voz(voz)
    for c in sel:
        s = pt.cont(mv[c][0])
        prot = protegidos(s)
        out, pos = [], 0
        for e in eventos(s):
            if e["tipo"] not in ("note", "chord"):
                continue
            t = _PIT.sub(lambda m: m.group(1) + octava(m.group(2), -1) + m.group(3), e["texto"])
            out.append(s[pos:e["ini"]] + t)
            pos = e["fin_t"]
        s = "".join(out) + s[pos:]
        s = re.sub(r"\\ff(?![a-z])", r"\\mf", re.sub(r"\\f(?![a-z])", r"\\mp", s))
        pt.poner(mv[c][0], s)
    din = pt.din()
    for c in sel:
        if c in din:
            s = pt.cont(din[c])
            pt.poner(din[c], re.sub(r"\\ff(?![a-z])", r"\\mf", re.sub(r"\\f(?![a-z])", r"\\mp", s)))
    return sel


def f3_bajo_clavado(pt: Partitura, cfg: dict, plan: dict):
    mv = pt.voz("pianoIzq")
    def graves(c):
        i, base = mv[c]
        evs = [e for e in eventos(pt.cont(i)) if e["tipo"] in ("note", "chord")]
        hs = [(e, [(n, o, x, midi(n, o, base)) for n, o, x in alturas_de(e["texto"])]) for e in evs]
        return [x for x in hs if x[1]]
    ultimo = max(mv)
    for ini in range(1, ultimo + 1, 4):
        grupo = [c for c in range(ini, ini + 4) if c in mv]
        ped = None
        for c in grupo:
            g = graves(c)
            if g:
                ped = min((p for _, ps in g for p in ps), key=lambda p: p[3])
                c0 = c
                break
        if not ped:
            continue
        for c in grupo:
            if c == c0:
                continue
            g = graves(c)
            if not g:
                continue
            minimo = min(p[3] for _, ps in g for p in ps)
            i = mv[c][0]
            s = pt.cont(i)
            out, pos = [], 0
            for e, ps in g:
                bajo = min(ps, key=lambda p: p[3])
                if bajo[3] > minimo + 5:
                    continue
                if e["tipo"] == "note":
                    t = ped[0] + ped[1]
                else:   # acorde: la nota grave y sus octavas pasan al pedal
                    mods = []
                    for n, o, x, m_ in ps:
                        if (m_ - bajo[3]) % 12 == 0:
                            mods.append(ped[0] + octava(ped[1], (m_ - bajo[3]) // 12))
                        else:
                            mods.append(n + o + x)
                    t = "<" + " ".join(mods) + ">"
                out.append(s[pos:e["ini"]] + t)
                pos = e["fin_t"]
            pt.poner(i, "".join(out) + s[pos:])


def portador_contraste(cfg: dict, plan: dict, c: int) -> str:
    """La voz que lleva el tema de la sección de contraste en el compás c: la de `portador_contraste` de la obra
    si la hay (el tema en el tenor del piano bajo una figuración del violín, por ejemplo), y si no, la `melodia`
    del plan en ese compás."""
    for (x, y), voz in cfg.get("portador_contraste", []):
        if x <= c <= y:
            return voz
    return voz_melodia(plan, c)


def f4_b_ritmo_de_a(pt: Partitura, cfg: dict, plan: dict):
    """La voz que lleva el tema de B (`portador_contraste`, compás a compás) toma el ritmo del tema A. Antes
    perturbaba siempre la `melodia` del plan: en el Rondó le daba el ritmo del estribillo al bariolaje del violín
    (c. 39–42) y dejaba intacto el tema de B, que estaba en el tenor del piano."""
    b0, b1 = cfg["contraste"]
    a0, a1 = cfg["tema"]
    va = pt.voz(voz_melodia(plan, a0))
    temas = [c for c in range(a0, a1 + 1) if c in va]
    cambiados = []
    for k, c in enumerate(range(b0, b1 + 1)):
        voz = portador_contraste(cfg, plan, c)
        vb = pt.voz(voz)
        if c not in vb:
            continue
        i = vb[c][0]
        sb = pt.cont(i)
        evb = [e for e in eventos(sb) if e["tipo"] in ("note", "chord")]
        if not evb:
            continue
        if voz == "violin":
            hb = [alturas_de(e["texto"])[-1] for e in evb]          # la nota de arriba de cada evento
        else:   # en el piano, el acorde entero (el tema en octavas sigue en octavas)
            hb = [(e["texto"], "", "") for e in evb]
        dyn = re.findall(r"\\(?:ppp|pp|p|mp|mf|f|ff|fff|sf|sfz|fp)(?![a-z])", sb)
        sa = pt.cont(va[temas[k % len(temas)]][0])
        sa = re.sub(r"\\(?:pizz|arco)(?:\s+\"[^\"]*\")?", "", sa)
        # las indicaciones de texto del tema (\markup {…}, \markup \italic "…") no viajan a B
        sa = re.sub(r"[-^_]?\\markup(?:\s+\\[A-Za-z]+)*\s*(?:\{[^}]*\}|\"[^\"]*\")|[-^_]\"[^\"]*\"", "", sa)
        sa = re.sub(r"\\(?:ppp|pp|p|mp|mf|f|ff|fff|sf|sfz|fp|<|>|!)(?![a-z])", "", sa)
        sa = sa.replace("~", "")
        eva = [e for e in eventos(sa) if e["tipo"] in ("note", "chord")]
        if not eva:
            continue
        m = len(eva)
        idx = [round(j * (len(hb) - 1) / (m - 1)) if m > 1 else 0 for j in range(m)]
        out, pos = [], 0
        for j, e in enumerate(eva):
            n, o, x = hb[idx[j]]
            t = n + o + x + (dyn[0] if j == 0 and dyn else "")
            out.append(sa[pos:e["ini"]] + n + o + x)
            pos = e["fin_t"]
            if j == 0 and dyn:
                out.append(sa[pos:e["fin_d"]] + dyn[0])
                pos = e["fin_d"]
        pt.poner(i, "".join(out) + sa[pos:])
        if voz != "violin":
            cambiados.append(f"c. {c} {voz}")
    return {"portador": cambiados} if cambiados else None


def _arpegio(ps: list[str], v: float) -> list[tuple[str, str]] | None:
    if v >= 1 - 1e-9 and abs(v / 0.5 - round(v / 0.5)) < 1e-9:
        k, d = round(v / 0.5), "8"
    elif v >= 0.5 - 1e-9 and abs(v / 0.25 - round(v / 0.25)) < 1e-9:
        k, d = round(v / 0.25), "16"
    else:
        return None
    ciclo = list(range(len(ps))) + list(range(len(ps) - 2, 0, -1)) if len(ps) > 1 else [0]
    return [(ps[ciclo[j % len(ciclo)]], d) for j in range(k)]


def f5_acomp_arpegiado(pt: Partitura, cfg: dict, plan: dict):
    for voz in ("pianoIzq", "pianoDer"):
        mv = pt.voz(voz)
        for c, (i, base) in mv.items():
            if voz_melodia(plan, c) != "violin":
                continue
            s = pt.cont(i)
            evs = eventos(s)
            out, pos, ult, cambia = [], 0, None, False
            for e in evs:
                if e["tipo"] == "chord":
                    ult = [n + o + x for n, o, x in alturas_de(e["texto"])]
                    ps = ult
                elif e["tipo"] == "rest" and e["texto"] == "q" and ult:
                    ps = ult
                else:
                    continue
                if not e["dur"]:
                    continue
                orden = sorted(ps, key=lambda t: midi(*_PIT.match(t).groups()[:2], base))
                arp = _arpegio(orden, dur_valor(e["dur"]))
                if not arp:
                    continue
                din = "".join(re.findall(r"\\(?:ppp|pp|p|mp|mf|f|ff|fff|sf|sfz|fp|<|>|!)(?![a-z])", e["cola"]))
                abre = "(" if "(" in e["cola"] else ""
                cierra = ")" if ")" in e["cola"] else ""
                notas = [f"{p}{d}" for p, d in arp]
                notas[0] += din + abre
                notas[-1] += cierra
                out.append(s[pos:e["ini"]] + " ".join(notas))
                pos = e["fin"]
                cambia = True
            if cambia:
                pt.poner(i, "".join(out) + s[pos:])


def s1_transporte(pt: Partitura, cfg: dict, plan: dict):
    pt.L = P.s1_transporte(pt.L)


PARTIR = {"1": ("2", "2"), "2.": ("4", "2"), "2": ("4", "4"), "4.": ("8", "4")}


def s2_ligaduras_partidas(pt: Partitura, cfg: dict, plan: dict):
    for voz in ("violin",):
        for c, (i, _) in pt.voz(voz).items():
            s = pt.cont(i)
            out, pos, cambia = [], 0, False
            for e in eventos(s):
                if e["tipo"] != "note" or e["dur"] not in PARTIR:
                    continue
                d1, d2 = PARTIR[e["dur"]]
                cola = e["cola"]
                fin_cola = (")" if ")" in cola else "") + ("~" if "~" in cola else "")
                cola1 = cola.replace(")", "").replace("~", "")
                out.append(s[pos:e["ini"]] + f"{e['texto']}{d1}~{cola1} {e['texto']}{d2}{fin_cola}")
                pos = e["fin"]
                cambia = True
            if cambia:
                pt.poner(i, "".join(out) + s[pos:])


ENARM = {"as": "gis", "gis": "as", "es": "dis", "dis": "es", "des": "cis", "cis": "des", "bes": "ais",
         "ais": "bes", "ges": "fis", "fis": "ges"}


def s3_enarmonia(pt: Partitura, cfg: dict, plan: dict):
    for c, (i, _) in pt.voz("violin").items():
        s = pt.cont(i)
        out, pos = [], 0
        for e in eventos(s):
            if e["tipo"] not in ("note", "chord"):
                continue
            t = _PIT.sub(lambda m: ENARM.get(m.group(1), m.group(1)) + m.group(2) + m.group(3), e["texto"])
            out.append(s[pos:e["ini"]] + t)
            pos = e["fin_t"]
        pt.poner(i, "".join(out) + s[pos:])


def s4_sin_expresion(pt: Partitura, cfg: dict, plan: dict):
    pt.L = P.s4_sin_expresion(pt.L)


VARIANTES = {
    "F1-regresos-literales": f1_regresos_literales,
    "F2-climax-plano": f2_climax_plano,
    "F3-bajo-clavado": f3_bajo_clavado,
    "F4-b-ritmo-de-a": f4_b_ritmo_de_a,
    "F5-acomp-arpegiado": f5_acomp_arpegiado,
    "S1-transporte": s1_transporte,
    "S2-ligaduras-partidas": s2_ligaduras_partidas,
    "S3-enarmonia": s3_enarmonia,
    "S4-sin-expresion": s4_sin_expresion,
}


# FLIP enmascarados: la perturbación y, encima, un cambio neutro (un STAY) que toca otras muchas líneas, para que
# el diff no se localice comparando los textos línea a línea. Con el transporte cambian todas las alturas; con las
# ligaduras partidas o la enarmonía, buena parte de los compases del violín. Se aplican en orden (primero el FLIP).
COMPUESTAS = ["F2-climax-plano+S1-transporte", "F4-b-ritmo-de-a+S3-enarmonia",
              "F1-regresos-literales+S1-transporte", "F3-bajo-clavado+S2-ligaduras-partidas"]


def aplicar(nombre: str, pt: Partitura, cfg: dict, plan: dict):
    extra = None
    for parte in nombre.split("+"):
        r = VARIANTES[parte](pt, cfg, plan)
        extra = extra or r
    return extra


def ruta_ly(obra: str, variante: str) -> Path:
    return BANCO / obra / "ly" / f"banco-{obra}-{variante}.ly"


def obras_de(arg: str) -> list[str]:
    return list(OBRAS) if arg == "todas" else [arg]


def montar(obra: str):
    cfg = OBRAS[obra]
    plan = plan_de(obra)
    orig = explicitar((RAIZ / cfg["ly"]).read_text(encoding="utf-8"))
    d = BANCO / obra / "ly"
    d.mkdir(parents=True, exist_ok=True)
    (BANCO / obra / "plan.toml").write_text((RAIZ / cfg["plan"]).read_text(encoding="utf-8"), encoding="utf-8")
    ruta_ly(obra, "original").write_text(orig, encoding="utf-8")
    for nombre in ("S5-sin-sala", "S6-sin-sfz"):
        ruta_ly(obra, nombre).write_text(orig, encoding="utf-8")
    resumen = {}
    for nombre in list(VARIANTES) + COMPUESTAS:
        pt = Partitura(orig)
        extra = aplicar(nombre, pt, cfg, plan)
        t = pt.texto()
        ruta_ly(obra, nombre).write_text(t, encoding="utf-8")
        a, b = orig.split("\n"), t.split("\n")
        dif = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
        cs = sorted({int(m.group(1)) for i in dif for m in [re.search(r"% c\. (\d+)", b[i])] if m})
        resumen[nombre] = {"lineas": len(dif), "compases": cs[:1] + cs[-1:] if cs else [], "n_compases": len(cs),
                           **({("cima" if nombre.startswith("F2") else "detalle"): extra} if extra else {})}
        print(f"{obra} {nombre}: {len(dif)} líneas, {len(cs)} compases", f"(c. {cs[0]}–{cs[-1]})" if cs else "")
    (BANCO / obra / "variantes.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")


# ------------------------------------------------------------------ audio

def mp3(obra: str, variante: str) -> Path:
    st = f"banco-{obra}-{variante}"
    return SAL / st / f"{st}.interpretado.mp3"


def compilar(obra: str, variantes: list[str] | None = None):
    plan = RAIZ / OBRAS[obra]["plan"]
    for v in variantes or (["original"] + FLIP + STAY_AUDIO):
        ly = ruta_ly(obra, v)
        extra = {"S5-sin-sala": ["--sin-sala"], "S6-sin-sfz": ["--sin-sfz"]}.get(v, [])
        if mp3(obra, v).exists():
            print(obra, v, "ya está")
            continue
        r = subprocess.run([sys.executable, str(RAIZ / "build.py"), str(ly), "--plan", str(plan), *extra],
                           cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
        log = BANCO / obra / "build" / f"{v}.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(r.stdout + "\n" + r.stderr, encoding="utf-8")
        print(obra, v, "rc", r.returncode, "mp3" if mp3(obra, v).exists() else "SIN MP3", flush=True)


def kit_audio(obra: str, juicios: int = 4, pares: list[str] | None = None, nombre: str = "lote") -> Path:
    """Lote para juez_audio.py: un par (original, variante) por perturbación, `juicios` juicios alternando el
    orden. Los nombres de carpeta son neutros y se barajan; la clave queda en el lote, fuera de las carpetas."""
    pares = pares or (FLIP + STAY_AUDIO)
    rnd = random.Random(f"banco-{obra}")
    lote = []
    for v in pares:
        for j in range(juicios):
            a, b = ("original", v) if j % 2 == 0 else (v, "original")
            lote.append({"par": f"{obra}:{v}", "A": str(mp3(obra, a)), "B": str(mp3(obra, b)),
                         "clave": {"A": a, "B": b}, "tipo": v[0], "repeticion": j})
    rnd.shuffle(lote)
    for k, x in enumerate(lote, 1):
        x["id"] = f"q{k:02d}"
    sal = BANCO / obra / "agy" / f"{nombre}.json"     # otro nombre para no pisar un lote ya juzgado
    sal.parent.mkdir(parents=True, exist_ok=True)
    sal.write_text(json.dumps(lote, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(lote), "juicios en", sal)
    return sal


# ------------------------------------------------------------------ evaluador

def evaluador(obra: str, versiones=("v2", "v3")):
    """evaluador.py, original frente a cada variante simbólica, con los tramos de la v2 y de la v3."""
    sys.path.insert(0, str(RAIZ))
    from herramientas import evaluador as EV
    plan = plan_de(obra)
    ton = plan["obra"]["tonalidad"]
    pulso = str(plan["obra"].get("unidad_tempo", "4"))
    for ver in versiones:
        sol = ver != "v2"
        res = {}
        ro = EV.evaluar(ruta_ly(obra, "original").resolve(), ton, pulso, solapar=sol)
        for v in FLIP + STAY_SIMB:
            t = OBRAS[obra]["transporte"] if "S1" in v else ton
            rv = EV.evaluar(ruta_ly(obra, v).resolve(), t, pulso, solapar=sol)
            d = EV.comparar(ro, rv)     # positivo: el original más dentro de la banda
            res[v] = {"original": ro["resumen"], "variante": rv["resumen"], "comparacion": d,
                      "cobertura": [ro.get("cobertura"), rv.get("cobertura")],
                      "tramos_original": [(x["compases"], x["ajustes"]["todas"]["z"]) for x in ro["tramos"]],
                      "tramos_variante": [(x["compases"], x["ajustes"]["todas"]["z"]) for x in rv["tramos"]],
                      "familias_por_tramo": {
                          "original": {f"{x['compases'][0]}-{x['compases'][1]}": {k: y["z"] for k, y in x["familias"].items()}
                                       for x in ro["tramos"]},
                          "variante": {f"{x['compases'][0]}-{x['compases'][1]}": {k: y["z"] for k, y in x["familias"].items()}
                                       for x in rv["tramos"]}}}
            mx = max(d["por_tramo"], key=lambda x: abs(x["dz"])) if d.get("por_tramo") else None
            print(f"{obra} {ver} {v}: Δ(orig − var) {d['ajustes']['todas']:+.2f} → "
                  f"{'original' if d['mejor'] == 'A' else 'variante'} ({d['firmeza']})"
                  + f"; local {d['dz_local']:+.2f}" + (f"; máx. tramo c. {mx['compases'][0]}–{mx['compases'][1]} {mx['dz']:+.2f}" if mx else ""), flush=True)
        sal = BANCO / obra / "evaluador" / f"evaluador-{ver}.json"
        sal.parent.mkdir(parents=True, exist_ok=True)
        sal.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


# ------------------------------------------------------------------ J2

def kit_j2(obra: str, dest: Path, variantes: list[str]):
    """Dos carpetas por variante (los dos órdenes), con nombres neutros q<k>/p1|p2, A-completa.md y B-completa.md
    de partitura_texto.py SIN plan; la clave va a <banco>/<obra>/j2/clave.json."""
    textos = {}
    tmp = BANCO / obra / "j2" / "textos"
    tmp.mkdir(parents=True, exist_ok=True)
    for v in ["original"] + variantes:
        out = tmp / f"{v}.md"
        if not out.exists():
            subprocess.run([sys.executable, str(RAIZ / "herramientas" / "partitura_texto.py"), str(ruta_ly(obra, v))],
                           cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", check=True)
            st = ruta_ly(obra, v).stem
            out.write_text((SAL / st / f"{st}.texto.md").read_text(encoding="utf-8"), encoding="utf-8")
        t = out.read_text(encoding="utf-8")
        t = re.sub(r"(?m)^# Partitura en texto.*$", "# Partitura en texto", t)
        t = re.sub(r"banco-\w+-[\w+-]+", "pieza", t)
        textos[v] = t
    rnd = random.Random(f"j2-{obra}")
    orden = list(variantes)
    rnd.shuffle(orden)
    clave = {}
    for k, v in enumerate(orden, 1):
        a, b = ("original", v) if rnd.random() < 0.5 else (v, "original")
        for p, (x, y) in (("p1", (a, b)), ("p2", (b, a))):
            d = dest / f"q{k}" / p
            d.mkdir(parents=True, exist_ok=True)
            (d / "A-completa.md").write_text(textos[x], encoding="utf-8")
            (d / "B-completa.md").write_text(textos[y], encoding="utf-8")
            clave[f"q{k}/{p}"] = {"A": x, "B": y, "variante": v}
    (BANCO / obra / "j2" / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(clave), "juicios en", dest)


# ------------------------------------------------------------------ tabla de aciertos

def _cuenta_juicios(rs: list[dict]) -> dict:
    """Juicios de un par (original frente a variante): cuántos eligen cada cosa."""
    c = {"original": 0, "variante": 0, "iguales": 0, "sin": 0}
    for r in rs:
        e = r.get("elegido")
        c["sin" if e is None else "original" if e == "original" else "iguales" if e == "iguales" else "variante"] += 1
        if isinstance(r.get("confianza"), int) and r["confianza"] <= 2 and e not in (None, "iguales"):
            c["confianza_baja"] = c.get("confianza_baja", 0) + 1     # cuenta como «no sabe» en el panel
    return c


def tabla() -> dict:
    """Junta el evaluador (v2 y v3), J2 y el juez de audio en `banco/tabla.json` y lo imprime en Markdown."""
    out = {}
    for obra in OBRAS:
        o = out.setdefault(obra, {})
        for ver in ("v2", "v3"):
            f = BANCO / obra / "evaluador" / f"evaluador-{ver}.json"
            if f.exists():
                for v, d in json.loads(f.read_text(encoding="utf-8")).items():
                    o.setdefault(v, {})[f"evaluador-{ver}"] = {"dz": d["comparacion"]["ajustes"]["todas"],
                                                               "dz_local": d["comparacion"].get("dz_local"),
                                                               "familias": d["comparacion"]["familias"]}
        f = BANCO / obra / "j2" / "resultados.json"
        if f.exists():
            por = {}
            for r in json.loads(f.read_text(encoding="utf-8")):
                por.setdefault(r["variante"], []).append(r)
            for v, rs in por.items():
                o.setdefault(v, {})["j2"] = _cuenta_juicios(rs)
        f = BANCO / obra / "agy" / "lote-resultados.json"
        if f.exists():
            por = {}
            for r in json.loads(f.read_text(encoding="utf-8")):
                por.setdefault(r["par"].split(":", 1)[1], []).append(r)
            for v, rs in por.items():
                c = _cuenta_juicios(rs)
                prod = [(r["produccion"].get("original"), r["produccion"].get(v)) for r in rs if r.get("valido")]
                c["produccion_orig_menos_var"] = [a - b for a, b in prod if isinstance(a, (int, float))
                                                  and isinstance(b, (int, float))]
                c["misma_musica"] = [r.get("misma_musica") for r in rs]
                c["confianza"] = [r.get("confianza") for r in rs]
                o.setdefault(v, {})["agy"] = c
    (BANCO / "tabla.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for obra, o in out.items():
        print(f"\n### {obra}\n\n| Variante | evaluador v2 Δ | v3 Δ (local) | J2 orig/var/igual | agy orig/var/igual/sin |")
        print("|---|---|---|---|---|")
        for v in FLIP + COMPUESTAS + STAY_SIMB + ["S5-sin-sala", "S6-sin-sfz"]:
            if v in COMPUESTAS and v not in o:
                continue
            x = o.get(v, {})
            e2, e3 = x.get("evaluador-v2"), x.get("evaluador-v3")
            j, a = x.get("j2"), x.get("agy")
            print(f"| {v} | {e2['dz']:+.2f} |" if e2 else f"| {v} | — |",
                  f"{e3['dz']:+.2f} ({e3['dz_local']:+.2f}) |" if e3 else "— |",
                  f"{j['original']}/{j['variante']}/{j['iguales']}" + (f" ({j['confianza_baja']} conf. ≤ 2)" if j.get("confianza_baja") else "") + " |" if j else "— |",
                  f"{a['original']}/{a['variante']}/{a['iguales']}/{a['sin']} |" if a else "— |")
    return out


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("orden", choices=["montar", "compilar", "evaluador", "kit-j2", "kit-audio", "tabla"])
    ap.add_argument("obra", nargs="?", default="todas")
    ap.add_argument("dest", nargs="?")
    ap.add_argument("--variantes")
    ap.add_argument("--juicios", type=int, default=4)
    ap.add_argument("--lote", default="lote", help="nombre del lote de kit-audio (agy/<lote>.json)")
    a = ap.parse_args(argv)
    vs = a.variantes.split(",") if a.variantes else None
    if a.orden == "tabla":
        tabla()
        return 0
    for obra in obras_de(a.obra):
        if a.orden == "montar":
            montar(obra)
        elif a.orden == "compilar":
            compilar(obra, vs)
        elif a.orden == "evaluador":
            evaluador(obra)
        elif a.orden == "kit-j2":
            kit_j2(obra, Path(a.dest), vs or (FLIP + ["S1-transporte", "S2-ligaduras-partidas"]))
        elif a.orden == "kit-audio":
            kit_audio(obra, a.juicios, vs, a.lote)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
