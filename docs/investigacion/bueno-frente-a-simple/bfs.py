"""Común al estudio «lo bueno frente a lo simple»: piezas, fragmentos plegados, pares y textos a ciegas.

- Las piezas salen de `repertorio/corpus.toml` y de `repertorio/corpus-pedagogico.toml` (mismo esquema).
- Se cargan con el núcleo congelado del modelo de superficie (`herramientas/superficie_nucleo.py`), así
  que el evaluador A las mide exactamente como `herramientas/superficie.py`.
- **Plegado de las repeticiones inmediatas.** Los envoltorios despliegan las repeticiones; un periodo de
  8 compases con barra de repetición sale dos veces seguidas, y eso infla la repetición literal (justo lo
  que más pesa en A). Antes de cortar el fragmento se quita la segunda vuelta de todo bloque de ≥ 4
  compases que se repite *inmediatamente* e idéntico en todos los pentagramas (con primera y segunda
  casilla: se queda la primera parte y la segunda casilla). Los regresos no inmediatos se conservan.
  Se aplica igual a los dos grupos; A y B se miden también sin plegar, como control.
- **Fragmento**: desde el primer compás, la longitud de los fragmentos del modelo de superficie
  (`compases_fragmento`: 16 compases de 4/4, 3/4 o 6/8; 24 de 2/4; 32 de 3/8), alargada hasta el cierre
  de frase (`fin_de_frase`, hasta 4 compases más). Se puede fijar a mano en `pares.toml`.
- **Textos a ciegas**: la reducción a dos voces del juez D+E (`discriminador-superficie/juez.py`) y la
  partitura completa por pentagramas (para el juez ingenuo), las dos transportadas a la tonalidad común
  del par, sin título, tempo ni dinámicas.
"""
from __future__ import annotations

import json
import random
import sys
import tomllib
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import superficie_nucleo as S  # noqa: E402

EPS = S.EPS
MANIFIESTOS = [RAIZ / "repertorio" / "corpus.toml", RAIZ / "repertorio" / "corpus-pedagogico.toml"]
SALIDA = RAIZ / "salida"
DATOS = AQUI / "datos"
NOMBRES = ["do", "do sostenido", "re", "mi bemol", "mi", "fa", "fa sostenido", "sol", "la bemol", "la",
           "si bemol", "si"]


def cfgs() -> dict[str, dict]:
    res = {}
    for m in MANIFIESTOS:
        for p in tomllib.loads(m.read_text(encoding="utf-8"))["pieza"]:
            p.setdefault("nivel", "maestro")
            p["_manifiesto"] = m.name
            res[p["id"]] = p
    return res


def pares() -> list[dict]:
    return tomllib.loads((AQUI / "pares.toml").read_text(encoding="utf-8"))["par"]


def cargar(pid: str, c: dict | None = None) -> S.Pieza:
    c = c or cfgs()[pid]
    ly = RAIZ / c["ly"]
    return S.cargar(ly, c["tonalidad"], str(c.get("pulso", "4")), c["melodia"], c["bajo"], pid,
                    carpeta=SALIDA / ly.stem)


# --------------------------------------------------------------------------- plegado y empalme

def _firma(p: S.Pieza, c: int) -> tuple:
    t0, t1 = p.inicio[c], p.inicio[c] + p.largo[c]
    ns = [n for n in p.mel + p.armonia if t0 - EPS <= n.t < t1 - EPS]
    return (round(p.largo[c], 4),) + tuple(sorted((round(n.t - t0, 4), round(min(n.dur, t1 - n.t), 4), n.midi)
                                                   for n in ns))


def plegar(p: S.Pieza, minimo: int = 4) -> list[int]:
    """Compases que quedan al quitar las segundas vueltas inmediatas (ver el docstring del módulo)."""
    cs = list(p.compases)
    f = [_firma(p, c) for c in cs]
    quitar: set[int] = set()
    i = 0
    while i < len(cs):
        hecho = False
        # bloque [s, i) seguido de su copia desde i (la copia puede acabar en otra casilla)
        for k in range(min(i, 64), minimo - 1, -1):
            s = i - k
            if any(cs[j] in quitar for j in range(s, i)):
                continue
            m = 0
            while m < k and i + m < len(cs) and f[s + m] == f[i + m]:
                m += 1
            if m >= minimo and m >= min(k, len(cs) - i) - 2 and f[s] != ():
                # primera casilla (s+m .. i-1) fuera; la copia idéntica (i .. i+m-1) fuera
                quitar.update(cs[j] for j in range(s + m, i))
                quitar.update(cs[j] for j in range(i, i + m))
                i += m
                hecho = True
                break
        if not hecho:
            i += 1
    return [c for c in cs if c not in quitar]


def empalmar(p: S.Pieza, compases: list[int], nuevo_id: str) -> S.Pieza:
    """Una pieza nueva con esos compases seguidos, renumerados desde 1 (las notas que cruzan un empalme
    se cortan en la barra)."""
    mel, baj, arm = [], [], []
    inicio, largo = {}, {}
    t = 0.0
    for i, c in enumerate(compases, 1):
        t0, L = p.inicio[c], p.largo[c]
        cont = i < len(compases) and compases[i] == c + 1
        for fuente, dest in ((p.mel, mel), (p.bajo, baj), (p.armonia, arm)):
            for n in fuente:
                if t0 - EPS <= n.t < t0 + L - EPS:
                    d = n.dur if cont else min(n.dur, t0 + L - n.t)
                    dest.append(S.N(t + n.t - t0, d, n.midi, n.pent))
        inicio[i], largo[i] = t, L
        t += L
    return S.Pieza(nuevo_id, mel, baj, arm, inicio, largo, p.tonica, p.mayor, p.u,
                   dict(p.meta, compases_origen=compases))


def fragmento(pid: str, par: dict | None = None, plegado: bool = True) -> tuple[S.Pieza, list[int]]:
    """El fragmento de la pieza: plegado (o no), desde el primer compás con melodía."""
    p = cargar(pid)
    cs = plegar(p) if plegado else list(p.compases)
    q = empalmar(p, cs, pid)
    clave = "compases_" + ("a" if par and par.get("maestro") == pid else "b")
    fijo = (par or {}).get(f"{clave}{'' if plegado else '_desplegado'}")
    if fijo:
        a, b = fijo
    else:
        a = S.primer_compas_con_melodia(q)
        n = S.compases_fragmento(q.L)
        b = S.fin_de_frase(q, min(a + n - 1, q.compases[-1]))
    f = q.fragmento(a, b, pid, con_anacrusa=(a == q.compases[0]))
    return f, [cs[i - 1] for i in range(a, b + 1)]


# --------------------------------------------------------------------------- texto a ciegas

def frac(x: float) -> str:
    f = Fraction(x * 4).limit_denominator(48)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def compas_txt(L: float, u: float) -> str:
    if abs(u - 0.375) < EPS or abs(u - 0.1875) < EPS:          # pulso con puntillo: 6/8, 9/8, 12/8, 6/4
        den = 8 if u < 0.3 or abs(u - 0.375) < EPS else 4
        return f"{round(L * den)}/{den}"
    for den in (4, 2, 8, 16):
        n = L * den
        if abs(n - round(n)) < EPS and (den != 2 or round(n) <= 3):
            return f"{round(n)}/{den}"
    return f"{L} redondas"


def _notas_en(ns, t0, t1):
    return [n for n in ns if t0 - EPS <= n.t < t1 - EPS]


def linea_txt(notas, t0: float, t1: float, orto, desplaz: int, ultimo: bool) -> str:
    ns = _notas_en(notas, t0, t1)
    out, t = [], t0
    for n in ns:
        if n.t - t > 1 / 64:
            out.append(f"— {frac(n.t - t)}")
        out.append(f"{S.nombre_nota(n.midi + desplaz, orto)} {frac(min(n.dur, t1 - n.t))}" + (" ~" if n.fin > t1 + EPS else ""))
        t = n.t + n.dur
    if t1 - t > 1 / 64 and ultimo:
        out.append(f"— {frac(t1 - t)}")
    return " · ".join(out) if out else "—"


def pentagrama_txt(notas, t0: float, t1: float, orto, desplaz: int) -> str:
    """Todas las notas de un pentagrama: acordes entre corchetes; si las notas de un ataque duran
    distinto, cada una con su duración."""
    por_t = defaultdict(list)
    for n in _notas_en(notas, t0, t1):
        por_t[round(n.t, 5)].append(n)
    out, fin = [], t0
    for tt in sorted(por_t):
        g = sorted(por_t[tt], key=lambda n: n.midi)
        if tt - fin > 1 / 64:
            out.append(f"— {frac(tt - fin)}")
        durs = {round(min(n.dur, t1 - n.t), 5) for n in g}
        liga = " ~" if any(n.fin > t1 + EPS for n in g) else ""
        nombres = [S.nombre_nota(n.midi + desplaz, orto) for n in g]
        if len(durs) == 1:
            d = frac(min(g[0].dur, t1 - g[0].t))
            out.append((f"[{' '.join(nombres)}]" if len(g) > 1 else nombres[0]) + f" {d}" + liga)
        else:
            out.append("[" + ", ".join(f"{nm} {frac(min(n.dur, t1 - n.t))}" for nm, n in zip(nombres, g)) + "]" + liga)
        fin = max(fin, max(n.fin for n in g))
    return " · ".join(out) if out else "—"


ESP = {"C": "do", "D": "re", "E": "mi", "F": "fa", "G": "sol", "A": "la", "B": "si"}
TONICAS_KIT = [0, 2, 5, 7, 9]          # do, re, fa, sol, la: las dos modalidades con ≤ 4 alteraciones


def tonalidad_txt(tonica: int, mayor: bool) -> str:
    letra, alt = (S.TONICA_LETRA if mayor else S.TONICA_LETRA_MENOR)[tonica % 12]
    return f"{ESP[letra]}{ {-1: ' bemol', 1: ' sostenido', 0: ''}[alt] } {'mayor' if mayor else 'menor'}"


def desplazamiento(p: S.Pieza, tonica_destino: int) -> int:
    d = (tonica_destino - p.tonica) % 12
    return d - 12 if d > 6 else d


def cabecera(letra: str, p: S.Pieza, desplaz: int, tipo: str) -> list[str]:
    ton = tonalidad_txt(p.tonica + desplaz, p.mayor)
    compas = compas_txt(p.L, p.u)
    if tipo == "reducida":
        return [f"# Partitura en texto: {letra}", "",
                f"> Tonalidad: {ton}. Compás: {compas}. Reducción a dos voces: la melodía (la línea más aguda) y el bajo.",
                "> Alturas absolutas (C4 = do central). Tras cada nota, su duración en negras; `—` es un silencio;",
                "> `~` una nota que sigue sonando en el compás siguiente.", ""]
    return [f"# Partitura en texto: {letra}", "",
            f"> Tonalidad: {ton}. Compás: {compas}. Todas las notas de cada pentagrama.",
            "> Alturas absolutas (C4 = do central). Tras cada nota, su duración en negras; `[...]` es un acorde",
            "> (si sus notas duran distinto, cada una lleva la suya); `—` es un silencio; `~` una nota que sigue",
            "> sonando en el compás siguiente.", ""]


ETIQUETA = {"violin": "Violín", "cello": "Violonchelo", "viola": "Viola", "piano-der": "Piano (m.d.)",
            "piano-izq": "Piano (m.i.)"}


def texto(p: S.Pieza, letra: str, desplaz: int, tipo: str) -> str:
    orto = S.ortografia((p.tonica + desplaz) % 12, p.mayor)
    s = cabecera(letra, p, desplaz, tipo)
    cs = list(p.compases)
    t_ini = p.t0
    bloques = []
    if t_ini < p.inicio[cs[0]] - EPS:
        bloques.append(("c. 0 (anacrusa)", t_ini, p.inicio[cs[0]], False))
    for i, c in enumerate(cs, 1):
        bloques.append((f"c. {i}", p.inicio[c], p.inicio[c] + p.largo[c], c == cs[-1]))
    if tipo == "completa":
        todas = p.mel + p.armonia
        pents = sorted({n.pent for n in todas}, key=lambda x: (x.startswith("piano"), x != "piano-der", x))
    for nombre, t0, t1, ultimo in bloques:
        s.append(f"**{nombre}**")
        if tipo == "reducida":
            s += ["- Melodía: " + linea_txt(p.mel, t0, t1, orto, desplaz, ultimo),
                  "- Bajo: " + linea_txt(p.bajo, t0, t1, orto, desplaz, ultimo)]
        else:
            for pe in pents:
                s.append(f"- {ETIQUETA.get(pe, pe)}: " + pentagrama_txt([n for n in todas if n.pent == pe], t0, t1, orto, desplaz))
        s.append("")
    return "\n".join(s)


def guardar_json(nombre: str, datos) -> None:
    DATOS.mkdir(exist_ok=True)
    (DATOS / nombre).write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")


def leer_json(nombre: str):
    return json.loads((DATOS / nombre).read_text(encoding="utf-8"))


def semilla(texto_: str) -> random.Random:
    return random.Random(sum(ord(ch) * (i + 1) for i, ch in enumerate(texto_)))
