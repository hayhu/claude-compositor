"""Esquemas de frase (H9): detector de esquemas galantes y de partimento, y perfil sintáctico.

Busca en una partitura los esquemas del catálogo `references/esquemas-de-frase.md` (§1, §2 y §5.2):
Romanesca (galante, por grados, con saltos), Prinner, Do-Re-Mi, Meyer y sus parientes, Sol-Fa-Mi,
Fenaroli, Fonte, Monte, Ponte, Quiescenza, Indugio, Converging cadence, cadenze semplice / composta /
doppia, Passo indietro, Comma, regla de la octava, bajo de lamento y quintas descendentes.

    python -m herramientas.esquemas detectar <obra.ly | manifiesto.toml> [--notas]
    python -m herramientas.esquemas perfil <obra.ly | manifiesto.toml>
    python -m herramientas.esquemas calibrar [--salida informe.md]

Método (detalle y tolerancias en `docs/investigacion/esquemas-detector.md`):
1. La pieza se reduce a pulsos estructurales en tres niveles: el pulso del compás (negra), el
   pulso estructural (medio compás en 4/4; un compás en 3/4 y 6/8) y el doble de este.
2. En cada pulso: el bajo (la nota que suena, o la más grave si salta abajo en la 1.ª mitad del
   pulso), la voz superior (con la resolución de la apoyatura o el retardo en la 1.ª mitad del
   pulso, como `esqueleto.py fidelidad`), las voces interiores y la sonoridad.
3. Los pulsos seguidos con el mismo bajo forman un evento. Cada esquema es una sucesión de eventos:
   grados del bajo y de la melodía, en el tono local (Krumhansl-Kessler en 3 compases, limitado a
   los tonos vecinos) o en el principal. Fonte, Monte, lamento y quintas se buscan por transporte.
4. Confianza = 0,45 · bajo + 0,35 · melodía + 0,10 · métrica + 0,10 · sonoridad (si el esquema no
   pide alguna, su peso se reparte). Bajo: todos los eventos, o todos menos uno interior si son 4 o
   más. Melodía ≥ 75 % (voz superior 1,0; otra nota del pulso 0,85; voz interior 0,7). Umbral 0,8.
5. Las detecciones solapadas se resuelven de mayor a menor confianza.
"""
from __future__ import annotations

import argparse
import bisect
import math
import random
import statistics
import sys
import tomllib
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas.perfil_estilo import EPS, KK_MAYOR, KK_MENOR, N, _linea  # noqa: E402

UMBRAL = 0.8
DISONANTES = {1, 2, 5, 10, 11}          # intervalos sobre el bajo que se resuelven (el tritono, no)
CONSONANTES = {0, 3, 4, 7, 8, 9}
MAYOR = [0, 2, 4, 5, 7, 9, 11]
MENOR = [0, 2, 3, 5, 7, 8, 10]
NOMBRE_GRADO = {0: "1", 1: "♯1", 2: "2", 3: "♭3", 4: "3", 5: "4", 6: "♯4", 7: "5", 8: "♭6", 9: "6",
                10: "♭7", 11: "7"}
NOTAS = ["do", "do♯", "re", "mi♭", "mi", "fa", "fa♯", "sol", "la♭", "la", "si♭", "si"]
CADENCIAS = {"Cadenza semplice", "Cadenza composta", "Cadenza doppia", "Converging cadence"}


# --------------------------------------------------------------------------- grados

def grado(g: str, mayor: bool) -> set[int]:
    """Semitonos sobre la tónica que admite un grado. Las alteraciones se leen sobre la escala mayor
    (♭7 = 10, ♯4 = 6, ♭6 = 8, ♮7 = 11), como en el catálogo; sin alteración, en menor el 7.º vale
    natural o elevado."""
    if g == "*":
        return set(range(12))
    alt, s = 0, g
    if s[0] in "♯#":
        alt, s = 1, s[1:]
    elif s[0] in "♭b":
        alt, s = -1, s[1:]
    elif s[0] == "♮":
        return {MAYOR[int(s[1:]) - 1]}
    d = int(s) - 1
    if alt:
        return {(MAYOR[d] + alt) % 12}
    if mayor:
        return {MAYOR[d]}
    return {10, 11} if d == 6 else {MENOR[d]}


def grados(texto: str, mayor: bool) -> list[set[int]]:
    """«6 5 4 3» o «1|3 5|2 …» → un conjunto de semitonos por evento."""
    return [set().union(*(grado(x, mayor) for x in ev.split("|"))) for ev in texto.split()]


def nombre_grado(pc: int | None, clave: tuple[int, bool]) -> str:
    return "·" if pc is None else NOMBRE_GRADO[(pc - clave[0]) % 12]


def nombre_clave(clave: tuple[int, bool]) -> str:
    return f"{NOTAS[clave[0]]} {'M' if clave[1] else 'm'}"


# --------------------------------------------------------------------------- datos

@dataclass
class Pieza:
    nombre: str
    mel: list[N]
    bajo: list[N]
    acomp: list[N]                      # todo lo que no es la melodía (incluye el bajo)
    inicio: dict[int, float]
    largo: dict[int, float]
    tonica: int
    mayor: bool
    u: float                            # pulso del compás (redondas)
    t0: float = 0.0
    t1: float = 0.0

    def __post_init__(self):
        if not self.t1:
            self.t1 = max((n.fin for n in self.mel + self.bajo + self.acomp), default=0.0)
        self.compases = [c for c in sorted(self.inicio)
                         if self.t0 - EPS <= self.inicio[c] < self.t1 - EPS and self.largo.get(c, 0) > 0]
        largos = Counter(round(self.largo[c], 5) for c in self.compases)
        self.L = largos.most_common(1)[0][0] if largos else 1.0
        self._ac = sorted(self.acomp, key=lambda n: n.t)
        self._ac_t = [n.t for n in self._ac]
        self._ac_max = max((n.dur for n in self._ac), default=0.0)
        self._b_t = [n.t for n in self.bajo]
        self._m_t = [n.t for n in self.mel]
        self._c_ini = [self.inicio[c] for c in self.compases]
        # si el pentagrama del bajo calla, el bajo es la nota más grave del acompañamiento
        self.grave = _linea([N(n.t, n.dur, n.midi, n.pent) for n in self.acomp], alta=False)
        self._g_t = [n.t for n in self.grave]
        # si la melodía calla (ritornello, introducción), la voz superior es la más aguda del resto
        self.aguda = _linea([N(n.t, n.dur, n.midi, n.pent) for n in self.acomp], alta=True)
        self._a_t = [n.t for n in self.aguda]

    # niveles: (nombre, unidad)
    def niveles(self) -> list[tuple[str, float]]:
        n = round(self.L / self.u)
        s = 2 * self.u if n >= 4 and n % 2 == 0 else self.L
        res = [("estructural", s), ("pulso", self.u if s > self.u + EPS else s / 2), ("lento", 2 * s)]
        return res

    def estructural(self) -> float:
        return self.niveles()[0][1]

    def compas_de(self, t: float) -> int:
        i = bisect.bisect_right(self._c_ini, t + EPS) - 1
        return self.compases[max(0, i)]

    def donde(self, t: float) -> str:
        c = self.compas_de(t)
        pos = (t - self.inicio[c]) / self.u + 1
        return f"{c}" if abs(pos - 1) < 1e-3 else f"{c}.{pos:g}"

    # consultas
    def sonando(self, linea: list[N], tiempos: list[float], t: float) -> N | None:
        i = bisect.bisect_right(tiempos, t + EPS) - 1
        if i >= 0 and linea[i].fin > t + EPS:
            return linea[i]
        return None

    def ataques(self, linea: list[N], tiempos: list[float], a: float, b: float) -> list[N]:
        i = bisect.bisect_left(tiempos, a - EPS)
        j = bisect.bisect_left(tiempos, b - EPS)
        return linea[i:j]

    def acomp_en(self, a: float, b: float) -> list[N]:
        i = bisect.bisect_left(self._ac_t, a - self._ac_max - EPS)
        j = bisect.bisect_left(self._ac_t, b - EPS)
        return [n for n in self._ac[i:j] if n.fin > a + EPS]


def _eventos(ly: Path, pentagramas: list[str]):
    """Los eventos de LilyPond. salida/<nombre>/ es compartida por los .ly del mismo nombre (p. ej.
    repertorio/corpus/bach-air.ly y repertorio/temas/bach-air.ly): si la copia guardada no tiene los
    pentagramas pedidos, se compila aparte, en salida/esquemas/<carpeta>-<nombre>/."""
    from herramientas.analizar import leer_eventos
    from herramientas.compilar import SALIDA, carpeta_salida, compilar
    ly = ly.resolve()
    for carpeta in (carpeta_salida(ly), SALIDA / "esquemas" / f"{ly.parent.name}-{ly.stem}"):
        tsv = carpeta / f"{ly.stem}.eventos.tsv"
        if tsv.exists() and tsv.stat().st_mtime >= ly.stat().st_mtime:
            ev = leer_eventos(tsv)
            if not pentagramas or {e.pentagrama for e in ev} & set(pentagramas):
                return ev
    res = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
    if not res.ok or res.eventos is None:
        raise SystemExit(f"No compila: {ly}")
    return leer_eventos(res.eventos)


def cargar(ly: Path, ton_txt: str, pulso: str, melodia: list[str], bajo: list[str],
           compases: tuple[int, int] | None = None, nombre: str | None = None) -> Pieza:
    """Como perfil_estilo.Medidor: melodía = la nota más aguda de sus pentagramas; bajo = la más grave."""
    from herramientas.analizar import construir_partes
    from herramientas.cifrados import tonalidad
    from herramientas.perfil_estilo import _linea, _notas_con_ligaduras, unidad_pulso
    eventos = _eventos(ly, list(melodia) + list(bajo))
    notas = _notas_con_ligaduras(eventos, construir_partes(eventos))
    inicio, largo = {}, {}
    for e in eventos:
        inicio.setdefault(e.compas, e.t - e.pos)
        largo.setdefault(e.compas, e.long_compas)
    nombres = list(notas)
    mel_p = [x for x in melodia if x in notas] or nombres[:1]
    baj_p = [x for x in bajo if x in notas] or nombres[-1:]
    t0, t1 = 0.0, max((n.fin for ns in notas.values() for n in ns), default=0.0)
    if compases:
        t0 = inicio.get(compases[0], 0.0)
        t1 = inicio.get(compases[1] + 1, t1)
    notas = {k: [n for n in ns if t0 - EPS <= n.t < t1 - EPS] for k, ns in notas.items()}
    mel = _linea([n for k in mel_p for n in notas[k]], alta=True)
    baj = _linea([n for k in baj_p for n in notas[k]], alta=False)
    acomp = [n for k, ns in notas.items() if k not in mel_p for n in ns]
    ton = tonalidad(ton_txt)
    return Pieza(nombre or ly.stem, mel, baj, acomp, inicio, largo, ton.tonica, ton.mayor,
                 unidad_pulso(pulso), t0, t1)


def sintetica(bajo: list[int | None], mel: list[int | None], acordes: list[list[int]] | None = None, *,
              tonica: int = 0, mayor: bool = True, dur: float = 0.5, compas: float = 1.0,
              pulso: float = 0.25, nombre: str = "sintética") -> Pieza:
    """Una nota de bajo y una de melodía (MIDI) por evento de `dur` redondas; `acordes`, notas
    interiores por evento. Para las pruebas."""
    def linea(alturas, pent):
        return [N(i * dur, dur, x, pent) for i, x in enumerate(alturas) if x is not None]
    acomp = linea(bajo, "bajo")
    for i, ac in enumerate(acordes or []):
        acomp += [N(i * dur, dur, x, "interior") for x in ac]
    total = max(len(bajo), len(mel)) * dur
    n_comp = math.ceil(total / compas - EPS)
    inicio = {c + 1: c * compas for c in range(n_comp)}
    return Pieza(nombre, linea(mel, "mel"), linea(bajo, "bajo"), acomp, inicio,
                 {c: compas for c in inicio}, tonica, mayor, pulso, 0.0, total)


# --------------------------------------------------------------------------- claves locales

def vecinas(tonica: int, mayor: bool) -> list[tuple[int, bool]]:
    t = tonica
    if mayor:
        return [(t, True), ((t + 7) % 12, True), ((t + 5) % 12, True), ((t + 9) % 12, False),
                ((t + 2) % 12, False), ((t + 4) % 12, False), (t, False)]
    return [(t, False), ((t + 3) % 12, True), ((t + 5) % 12, False), ((t + 7) % 12, False),
            ((t + 8) % 12, True), ((t + 10) % 12, True), (t, True)]


def _kk(ps: list[float], clave: tuple[int, bool]) -> float:
    perfil = KK_MAYOR if clave[1] else KK_MENOR
    p = [perfil[(i - clave[0]) % 12] for i in range(12)]
    mv, mp = sum(ps) / 12, sum(p) / 12
    num = sum((a - mv) * (b - mp) for a, b in zip(ps, p))
    den = math.sqrt(sum((a - mv) ** 2 for a in ps) * sum((b - mp) ** 2 for b in p))
    return num / den if den else 0.0


def claves_locales(p: Pieza) -> dict[int, tuple[int, bool]]:
    """Tono de cada compás: Krumhansl-Kessler en el compás y sus vecinos, entre los tonos vecinos."""
    hist: dict[int, list[float]] = {c: [0.0] * 12 for c in p.compases}
    for n in p.mel + p.acomp:
        c = p.compas_de(n.t)
        if c in hist:
            hist[c][n.midi % 12] += n.dur
    cand = vecinas(p.tonica, p.mayor)
    res = {}
    for i, c in enumerate(p.compases):
        ps = [sum(hist[p.compases[j]][k] for j in range(max(0, i - 1), min(len(p.compases), i + 2)))
              for k in range(12)]
        if sum(ps) == 0:
            res[c] = (p.tonica, p.mayor)
            continue
        res[c] = max(cand, key=lambda k: _kk(ps, k) + (0.02 if k == (p.tonica, p.mayor) else 0))
    return res


# --------------------------------------------------------------------------- reducción

@dataclass
class Pulso:
    t: float
    compas: int
    fuerte: bool
    bajo: int | None = None             # MIDI
    mel: int | None = None              # MIDI (resuelta)
    pcs: set[int] = field(default_factory=set)
    interior: set[int] = field(default_factory=set)
    clave: tuple[int, bool] = (0, True)
    hiper: bool = False                 # pulso de un compás o más: el hipermetro no se conoce


def reducir(p: Pieza, unidad: float, claves: dict[int, tuple[int, bool]]) -> list[Pulso]:
    tiempos: list[tuple[float, int, bool]] = []
    if unidad <= p.L + EPS:
        for c in p.compases:
            ini, fin = p.inicio[c], p.inicio[c] + p.largo[c]
            n = max(1, round(p.largo[c] / unidad))
            k, t = 0, ini
            while t < fin - EPS:
                if t >= p.t0 - EPS:
                    fuerte = (k % 2 == 0) if (n % 2 == 0) else (k == 0)
                    if abs(unidad - p.L) < EPS:
                        fuerte = None           # se fija abajo, por compases alternos
                    tiempos.append((t, c, fuerte))
                k += 1
                t += unidad
        if abs(unidad - p.L) < EPS:
            tiempos = [(t, c, i % 2 == 0) for i, (t, c, _) in enumerate(tiempos)]
    else:
        paso = max(1, round(unidad / p.L))
        enteros = [c for c in p.compases if abs(p.largo[c] - p.L) < EPS]
        tiempos = [(p.inicio[c], c, i % 2 == 0) for i, c in enumerate(enteros[::paso])]
    res = []
    for t, c, fuerte in tiempos:
        q = Pulso(t, c, fuerte, clave=claves.get(c, (p.tonica, p.mayor)), hiper=unidad >= p.L - EPS)
        linea, tiempos_l = p.bajo, p._b_t
        if p.sonando(linea, tiempos_l, t) is None and not p.ataques(linea, tiempos_l, t, t + unidad / 2):
            linea, tiempos_l = p.grave, p._g_t
        b = p.sonando(linea, tiempos_l, t)
        ventana = p.ataques(linea, tiempos_l, t, t + unidad / 2)
        if b is None and ventana:
            b = ventana[0]
        if b is not None and ventana:
            bajo_min = min(ventana, key=lambda n: n.midi)
            if bajo_min.midi < b.midi - 2:          # salto abajo (arpegio, octava): la nota grave
                b = bajo_min
        lm, tm = p.mel, p._m_t
        if p.sonando(lm, tm, t) is None and not p.ataques(lm, tm, t, t + unidad / 2):
            lm, tm = p.aguda, p._a_t
        m = p.sonando(lm, tm, t)
        if m is None:
            sig = p.ataques(lm, tm, t, t + unidad / 2)
            m = sig[0] if sig else None
        if m is not None and b is not None and m.midi <= b.midi:
            m = None                                # la «melodía» es el bajo: no hay voz superior
        if m is not None and b is not None and (m.midi - b.midi) % 12 in DISONANTES:
            i = bisect.bisect_right(tm, m.t + EPS)
            if i < len(lm):
                x = lm[i]
                if x.t < t + unidad / 2 - EPS and 1 <= abs(x.midi - m.midi) <= 2 and \
                        (x.midi - b.midi) % 12 in CONSONANTES:
                    m = x
        q.bajo = b.midi if b else None
        q.mel = m.midi if m else None
        ac = p.acomp_en(t, t + unidad / 2)
        q.interior = {n.midi % 12 for n in ac if b is None or n.midi != b.midi}
        q.pcs = set(q.interior)
        if b:
            q.pcs.add(b.midi % 12)
        if m:
            q.pcs.add(m.midi % 12)
        res.append(q)
    return res


@dataclass
class Ev:
    pulsos: list[Pulso]
    unidad: float

    @property
    def b(self) -> int:
        return self.pulsos[0].bajo % 12

    @property
    def t(self) -> float:
        return self.pulsos[0].t

    @property
    def fin(self) -> float:
        return self.pulsos[-1].t + self.unidad

    @property
    def dur(self) -> int:
        return len(self.pulsos)

    @property
    def fuerte(self) -> bool:
        return self.pulsos[0].fuerte

    @property
    def mel(self) -> int | None:
        return None if self.pulsos[0].mel is None else self.pulsos[0].mel % 12

    @property
    def mels(self) -> list[int]:
        return [q.mel % 12 for q in self.pulsos if q.mel is not None]

    @property
    def pcs(self) -> set[int]:
        return self.pulsos[0].pcs

    @property
    def pcs_todas(self) -> set[int]:
        return set().union(*(q.pcs for q in self.pulsos))


def eventos(pulsos: list[Pulso], unidad: float) -> list[Ev]:
    res: list[Ev] = []
    for q in pulsos:
        if q.bajo is None:
            continue
        if res and res[-1].b == q.bajo % 12 and abs(res[-1].fin - q.t) < EPS:
            res[-1].pulsos.append(q)
        else:
            res.append(Ev([q], unidad))
    return res


# --------------------------------------------------------------------------- plantillas

@dataclass
class Plantilla:
    nombre: str
    bajos: list[str]
    melodias: list[str] | None          # None: esquema de bajo (sin melodía que comprobar)
    metrica: str | None = None          # «FdFd»…
    sonoridad: str | None = None        # «53 63 53 63», «-» = sin exigencia
    breve: bool = False
    dur_dominante: tuple[int, int] | None = None   # cadencias: duración (en pulsos) del 2.º evento
    final_fuerte: bool = False


PLANTILLAS = [
    Plantilla("Romanesca", ["1 7 6 3"], ["1 5 1 1", "3 2 1 5", "1|3 2|5 1 1|5"], "FdFd", "53 63 53 63"),
    Plantilla("Romanesca (grados)", ["1 7 6 5"], ["3 2 1 7", "5 5 3 2"], "FdFd", "53 63 53 63"),
    Plantilla("Romanesca (saltos)", ["1 5 6 3"], ["3 2 1 7", "1 7 6 5", "5 5 3 3"], "FdFd", "53 53 53 53"),
    Plantilla("Prinner", ["4 3 2 1"], ["6 5 4 3"], "FdFd", "53 63 63 53"),
    Plantilla("Prinner", ["4 3 2 5 1"], ["6 5 4 2 3", "6 5 4 7 1"], "FdFdF", "53 63 63 53 53"),
    Plantilla("Do-Re-Mi", ["1 7 1", "1 5 1"], ["1 2 3"], "FdF", "53 - 53"),
    Plantilla("Meyer", ["1 2 7 1", "1 2 5 1"], ["1 7 4 3"], None),
    Plantilla("Jupiter", ["1 2 7 1", "1 2 5 1"], ["1 2 4 3"], None),
    Plantilla("Pastorella", ["1 2 7 1", "1 2 5 1"], ["3 2 4 3"], None),
    Plantilla("Aprile", ["1 2 7 1", "1 2 5 1"], ["1 7 2 1"], None),
    Plantilla("Sol-Fa-Mi", ["1 2 7 1", "1 2 5 1"], ["5 4 4 3"], None),
    Plantilla("Fenaroli", ["7 1 2 3"], ["4 3 7 1", "2 3 7 1"], None, "- 53 63 63"),
    Plantilla("Converging cadence", ["3 4 ♯4 5"], ["3 2 1 7"], "dFdF"),
    Plantilla("Converging cadence", ["4 ♯4 5"], ["2 1 7", "4 3 2"], None),
    Plantilla("Cadenza semplice", ["4 5 1", "2 5 1", "6 5 1", "3 5 1"], ["* 2|7|4 1|3"], None, dur_dominante=(1, 1),
              final_fuerte=True),
    Plantilla("Cadenza composta", ["4 5 1", "2 5 1", "6 5 1", "3 5 1"], ["* 2|7|4 1|3"], None, dur_dominante=(2, 3),
              final_fuerte=True),
    Plantilla("Cadenza doppia", ["4 5 1", "2 5 1", "6 5 1", "3 5 1"], ["* 2|7|4 1|3"], None, dur_dominante=(4, 99),
              final_fuerte=True),
    Plantilla("Passo indietro", ["4 3"], ["7 1"], "Fd", breve=True),
    Plantilla("Comma", ["7 1"], ["4 3"], "dF", breve=True),
]


@dataclass
class Det:
    nombre: str
    nivel: str
    t0: float
    t1: float
    conf: float
    clave: tuple[int, bool]
    bajo: list[int | None]
    mel: list[int | None]
    breve: bool = False
    nota: str = ""
    llegada: float | None = None       # cadencias: tiempo de llegada

    @property
    def n(self) -> int:
        return len(self.bajo)


def _mel_punt(ev: Ev, admite: set[int], clave: int) -> float:
    rel = lambda x: (x - clave) % 12  # noqa: E731
    if len(admite) == 12:
        return 1.0 if ev.mels or ev.pulsos[0].interior else 0.0
    if ev.mel is not None and rel(ev.mel) in admite:
        return 1.0
    if any(rel(x) in admite for x in ev.mels):
        return 0.85
    if any(rel(x) in admite for x in ev.pulsos[0].interior):
        return 0.7
    return 0.0


def _mel_ventana(evs: list[Ev], gs: list[set[int]], clave: int) -> float:
    """Media de la melodía evento a evento; una voz interior solo puede suplir a un evento."""
    punt = [_mel_punt(e, g, clave) for e, g in zip(evs, gs)]
    if sum(x == 1.0 for x in punt) < len(punt) / 2:
        return 0.0                              # la mitad de los eventos, en la voz superior y a tiempo
    interiores = sorted(x for x in punt if x == 0.7)
    if len(interiores) > 1:
        punt = [0.0 if x == 0.7 else x for x in punt]
        punt[punt.index(0.0)] = 0.7
    return statistics.mean(punt)


def _metrica(evs: list[Ev], patron: str | None) -> float | None:
    if not patron:
        return None
    x = sum((c == "F") == bool(e.fuerte) for e, c in zip(evs, patron)) / len(evs)
    if evs[0].pulsos[0].hiper:
        return max(x, 1 - x)                    # se toma la paridad de compases que mejor encaje
    return x


def _sonoridad(evs: list[Ev], patron: str | None) -> float | None:
    if not patron:
        return None
    ok, tot = 0, 0
    for e, s in zip(evs, patron.split()):
        if s == "-":
            continue
        tot += 1
        quinta = (e.b + 7) % 12 in e.pcs
        sexta = (e.b + 8) % 12 in e.pcs or (e.b + 9) % 12 in e.pcs
        ok += (quinta and not sexta) if s == "53" else (sexta and not quinta)
    return ok / tot if tot else None


def _confianza(bajo: float, mel: float | None, met: float | None, son: float | None) -> float:
    partes = [(0.45, bajo), (0.35, mel), (0.10, met), (0.10, son)]
    w = sum(a for a, v in partes if v is not None)
    return sum(a * v for a, v in partes if v is not None) / w


def _claves(evs: list[Ev], p: Pieza) -> set[tuple[int, bool]]:
    return {q.clave for e in evs for q in e.pulsos[:1]} | {(p.tonica, p.mayor)}


def buscar_plantillas(evs: list[Ev], p: Pieza, nivel: str) -> list[Det]:
    res = []
    unidad = evs[0].unidad if evs else 0.0
    for i in range(len(evs)):
        for pl in PLANTILLAS:
            if pl.nombre in CADENCIAS and unidad > p.L + EPS:
                continue                        # una cadencia no tiene acordes de más de un compás
            for bajo_txt in pl.bajos:
                k = len(bajo_txt.split())
                ventana = evs[i:i + k]
                if len(ventana) < k:
                    continue
                if any(abs(a.fin - b.t) > EPS for a, b in zip(ventana, ventana[1:])):
                    continue                    # un silencio del bajo corta el esquema
                durs = [e.dur for e in ventana]
                if pl.dur_dominante:
                    lo, hi = pl.dur_dominante
                    if not lo <= durs[1] <= hi:
                        continue
                elif k >= 3 and max(durs) > 3 * min(durs):
                    continue
                if _unisono(ventana):
                    continue
                if pl.final_fuerte and not (ventana[-1].fuerte or ventana[-1].pulsos[0].hiper):
                    continue                    # la llegada, en parte fuerte (en el nivel de compás, cualquiera)
                mejor = None
                for clave in _claves(ventana, p):
                    gb = grados(bajo_txt, clave[1])
                    ok = [(e.b - clave[0]) % 12 in g for e, g in zip(ventana, gb)]
                    fallos = k - sum(ok)
                    if not (ok[0] and ok[-1]) or fallos > (1 if k >= 4 else 0):
                        continue
                    if fallos and len({e.b for e in ventana}) < k:
                        continue
                    if pl.final_fuerte:
                        llegada = ventana[-1]
                        if (llegada.b + 8) % 12 in llegada.pcs or (llegada.b + 9) % 12 in llegada.pcs:
                            continue                # llegada en 6/3: no es una cadencia
                        if _mel_punt(llegada, grados(pl.melodias[0], clave[1])[-1], clave[0]) < 1.0:
                            continue                # la voz superior llega a 1̂ o 3̂, a tiempo
                    m = None
                    if pl.melodias:
                        m = max(_mel_ventana(ventana, grados(mt, clave[1]), clave[0]) for mt in pl.melodias)
                        if m < 0.75:
                            continue
                    c = _confianza(sum(ok) / k, m, _metrica(ventana, pl.metrica),
                                   _sonoridad(ventana, pl.sonoridad))
                    if c >= UMBRAL and (mejor is None or c > mejor.conf):
                        mejor = Det(pl.nombre, nivel, ventana[0].t, _fin(ventana), round(c, 3), clave,
                                    [e.b for e in ventana], [e.mel for e in ventana], pl.breve,
                                    llegada=ventana[-1].t if pl.nombre in CADENCIAS else None)
                if mejor:
                    res.append(mejor)
    return res


def _unisono(evs: list[Ev]) -> bool:
    """Pasaje al unísono o en octavas (sin sonoridad): más de la mitad de los eventos con una sola
    clase de altura."""
    return sum(len(e.pcs) < 2 for e in evs) > len(evs) / 2


def _fin(evs: list[Ev]) -> float:
    u = evs[-1].unidad
    return evs[-1].t + min(evs[-1].dur, 2) * u


def _dominante(e: Ev) -> bool:
    """Sonoridad de dominante sobre la sensible local: el tritono sobre el bajo (4̂ sobre 7̂, V6/5 o
    vii°) o el V6 (2̂ y 5̂ sobre 7̂: 3.ª menor y 6.ª menor)."""
    pcs = e.pcs_todas
    return (e.b + 6) % 12 in pcs or ((e.b + 3) % 12 in pcs and (e.b + 8) % 12 in pcs)


def _par_mel(a: Ev, b: Ev) -> float:
    x = 1.0 if a.mel is not None and (a.mel - a.b) % 12 == 6 else \
        0.7 if a.mel is not None and (a.mel - a.b) % 12 in (3, 8) else 0.0
    y = 1.0 if b.mel is not None and (b.mel - b.b) % 12 in (3, 4) else \
        0.7 if b.mel is not None and (b.mel - b.b) % 12 in (0, 7) else 0.0
    return (x + y) / 2


def buscar_secuencias(evs: list[Ev], p: Pieza, nivel: str) -> list[Det]:
    res = []
    n = len(evs)
    for i in range(n - 3):
        a, b = evs[i], evs[i + 1]
        if (b.b - a.b) % 12 != 1 or not _dominante(a):
            continue
        # Fonte: (7–1 en ii) … (7–1 en I), un tono más abajo; se tolera una nota intercalada (5–7–1)
        for hueco in (0, 1):
            j = i + 2 + hueco
            if j + 1 >= n:
                break
            c, d = evs[j], evs[j + 1]
            if (c.b - a.b) % 12 == 10 and (d.b - c.b) % 12 == 1 and _dominante(c):
                mel = (_par_mel(a, b) + _par_mel(c, d)) / 2
                if mel < 0.75:
                    continue
                calidad = (((b.b + 3) % 12 in b.pcs) + ((d.b + 4) % 12 in d.pcs)) / 2
                conf = _confianza(1.0, mel, _metrica([a, b, c, d], "dFdF"), calidad)
                if conf >= UMBRAL:
                    clave = (d.b, True)
                    res.append(Det("Fonte", nivel, a.t, _fin([d]), round(conf, 3), clave,
                                   [e.b for e in evs[i:j + 2]], [e.mel for e in evs[i:j + 2]]))
                break
        # Monte: (7–1) … (7–1) un tono más arriba, dos o más peldaños
        pares = [(a, b)]
        j = i + 2
        while j + 1 < n and (evs[j].b - pares[-1][0].b) % 12 == 2 and (evs[j + 1].b - evs[j].b) % 12 == 1 \
                and _dominante(evs[j]) and abs(evs[j - 1].fin - evs[j].t) < EPS:
            pares.append((evs[j], evs[j + 1]))
            j += 2
        if len(pares) >= 2:
            mel = statistics.mean(_par_mel(x, y) for x, y in pares)
            if mel >= 0.75:
                todos = [e for par in pares for e in par]
                conf = _confianza(1.0, mel, _metrica(todos, "dF" * len(pares)), None)
                if conf >= UMBRAL:
                    clave = ((pares[0][1].b - 5) % 12, True)        # la 1.ª llegada es IV
                    res.append(Det("Monte", nivel, a.t, _fin([pares[-1][1]]), round(conf, 3), clave,
                                   [e.b for e in todos], [e.mel for e in todos],
                                   nota=f"{len(pares)} peldaños"))
    return res


RDO_SUBE = {1: {1, 3, 5}, 2: {2, 4, 5, 7}, 3: {3, 5, 1}, 4: {4, 6, 1, 2}, 5: {5, 7, 2}, 6: {6, 1, 3},
            7: {7, 2, 4, 5}}
RDO_BAJA = {1: {1, 3, 5}, 7: {7, 2, 5}, 6: {6, 1, 2, 4}, 5: {5, 7, 2}, 4: {4, 5, 7, 2}, 3: {3, 5, 1},
            2: {2, 4, 5, 7}}


def _indice(pc: int, clave: tuple[int, bool]) -> int | None:
    """Grado (1–7) de una clase de altura en la clave, con las alteraciones del menor."""
    r = (pc - clave[0]) % 12
    if clave[1]:
        return MAYOR.index(r) + 1 if r in MAYOR else None
    return {0: 1, 2: 2, 3: 3, 5: 4, 7: 5, 8: 6, 9: 6, 10: 7, 11: 7}.get(r)


def _indice_cualquiera(pc: int, clave: tuple[int, bool]) -> int:
    r = (pc - clave[0]) % 12
    return {0: 1, 1: 1, 2: 2, 3: 3, 4: 3, 5: 4, 6: 4, 7: 5, 8: 6, 9: 6, 10: 7, 11: 7}[r]


def buscar_bajos(evs: list[Ev], p: Pieza, nivel: str) -> list[Det]:
    """Movimientos del bajo de partimento: regla de la octava, lamento y quintas descendentes."""
    res = []
    n = len(evs)
    seguidos = [abs(evs[k].fin - evs[k + 1].t) < EPS for k in range(n - 1)]
    for i in range(n):
        claves = _claves(evs[i:i + 6], p)
        # regla de la octava: 5 o más grados seguidos en una dirección, con sus sonoridades
        for clave in claves:
            g0 = _indice(evs[i].b, clave)
            if g0 is None:
                continue
            for d in (1, -1):
                if i > 0 and seguidos[i - 1] and _indice(evs[i - 1].b, clave) == (g0 - d - 1) % 7 + 1:
                    continue                    # solo la racha máxima
                j, gs = i, [g0]
                while j + 1 < n and seguidos[j]:
                    g = _indice(evs[j + 1].b, clave)
                    if g is None or g != (gs[-1] + d - 1) % 7 + 1:
                        break
                    paso = (evs[j + 1].b - evs[j].b) % 12
                    if paso not in ((1, 2) if d == 1 else (10, 11)):
                        break
                    gs.append(g)
                    j += 1
                if len(gs) < 5:
                    continue
                tabla = RDO_SUBE if d == 1 else RDO_BAJA
                aciertos = 0
                for e, g in zip(evs[i:j + 1], gs):
                    son = [_indice_cualquiera(x, clave) for x in e.pcs]
                    if len(e.pcs) >= 2:                 # un unísono no es una sonoridad
                        aciertos += sum(x in tabla[g] for x in son) >= 0.75 * len(son)
                son = aciertos / len(gs)
                conf = 0.45 + 0.55 * son
                if conf >= UMBRAL:
                    tramo = evs[i:j + 1]
                    res.append(Det(f"Regla de la octava ({'sube' if d == 1 else 'baja'})", nivel, tramo[0].t,
                                   _fin(tramo), round(conf, 3), clave, [e.b for e in tramo],
                                   [e.mel for e in tramo]))
        # lamento: de 1̂ a 5̂ en menor, bajando por grados (cromático si hay 5 o 6 notas)
        for clave in claves:
            if clave[1] or (evs[i].b - clave[0]) % 12 != 0:
                continue
            j = i
            while j + 1 < n and seguidos[j] and (evs[j + 1].b - evs[j].b) % 12 in (10, 11) and j - i < 5:
                j += 1
                if (evs[j].b - clave[0]) % 12 == 7:
                    break
            tramo = evs[i:j + 1]
            if (tramo[-1].b - clave[0]) % 12 == 7 and len(tramo) >= 4 and not _unisono(tramo):
                cromatico = len(tramo) >= 5
                durs = [e.dur for e in tramo]
                conf = 0.8 + 0.1 * cromatico + 0.1 * (max(durs) <= 2 * min(durs))
                res.append(Det("Lamento cromático" if cromatico else "Lamento", nivel, tramo[0].t, _fin(tramo),
                               round(conf, 3), clave, [e.b for e in tramo], [e.mel for e in tramo]))
        # quintas descendentes: 3 o más movimientos seguidos de 5.ª abajo (4.ª arriba)
        if i == 0 or not (seguidos[i - 1] and (evs[i].b - evs[i - 1].b) % 12 == 5):
            j = i
            while j + 1 < n and seguidos[j] and (evs[j + 1].b - evs[j].b) % 12 == 5:
                j += 1
            if j - i >= 3:
                tramo = evs[i:j + 1]
                raiz = sum(((e.b + 3) % 12 in e.pcs or (e.b + 4) % 12 in e.pcs) and
                           ((e.b + 7) % 12 in e.pcs or (e.b + 10) % 12 in e.pcs) for e in tramo) / len(tramo)
                conf = 0.45 + 0.55 * raiz
                if conf >= UMBRAL:
                    res.append(Det("Quintas descendentes", nivel, tramo[0].t, _fin(tramo), round(conf, 3),
                                   evs[i].pulsos[0].clave, [e.b for e in tramo], [e.mel for e in tramo],
                                   nota=f"{j - i} quintas"))
    return res


def _secuencia_en(alturas: list[int], patron: list[set[int]], clave: int) -> bool:
    rel = []
    for x in alturas:
        r = (x - clave) % 12
        if not rel or rel[-1] != r:
            rel.append(r)
    k = len(patron)
    return any(all(rel[i + j] in patron[j] for j in range(k)) for i in range(len(rel) - k + 1))


def buscar_pedales(evs: list[Ev], p: Pieza, nivel: str) -> list[Det]:
    """Ponte (pedal de V), Quiescenza (pedal de I con ♭7–6–♮7–1) e Indugio (4̂ prolongado → 5̂)."""
    res = []
    for i, e in enumerate(evs):
        if e.fin - e.t < p.L - EPS:
            continue
        for clave in _claves([e], p):
            r = (e.b - clave[0]) % 12
            if r == 7 and e.dur >= 4 and e.fin - e.t >= 2 * p.L - EPS:
                v7 = {(clave[0] + x) % 12 for x in (7, 11, 2, 5)}
                mel = [x for x in e.mels]
                fm = sum(x in v7 for x in mel) / len(mel) if mel else 0.0
                fs = statistics.mean(sum(x in v7 for x in q.pcs) >= 0.75 * len(q.pcs) for q in e.pulsos)
                conf = 0.45 + 0.35 * fm + 0.2 * fs
                if conf >= UMBRAL and len(set(mel)) >= 2:
                    res.append(Det("Ponte", nivel, e.t, e.fin, round(conf, 3), clave, [e.b], [e.mel],
                                   nota=f"pedal de {e.dur} pulsos"))
            if r == 0 and e.dur >= 2 and nivel != "lento":
                # ♭7–6–♮7–1 (o 5–6–7–1) en notas de corchea o más largas (en 4/4), dentro de 2 compases
                minimo = p.u / 2 - EPS
                pats = [grados("♭7 6 7 1", clave[1]), grados("5 6 7 1", clave[1])]
                conf = 0.0
                a0 = e.t
                while a0 < e.fin - EPS and not conf:
                    a1 = min(e.fin, a0 + 2 * p.L)
                    notas = [n.midi for n in p.ataques(p.mel, p._m_t, a0, a1) if n.dur >= minimo]
                    arriba = sorted((n for n in p.acomp_en(a0, a1) if n.dur >= minimo and n.t >= a0 - EPS),
                                    key=lambda n: (n.t, -n.midi))
                    interior, ult = [], None
                    for n in arriba:
                        if ult is None or abs(n.t - ult) > EPS:
                            interior.append(n.midi)
                            ult = n.t
                    if any(_secuencia_en(notas, pt, clave[0]) for pt in pats):
                        conf = 0.9
                    elif any(_secuencia_en(interior, pt, clave[0]) for pt in pats):
                        conf = 0.85
                    a0 += p.L
                if not conf:
                    continue
                res.append(Det("Quiescenza", nivel, e.t, e.fin, conf, clave, [e.b], [e.mel],
                               nota=f"pedal de {e.dur} pulsos"))
            if r == 5 and e.dur >= 3 and i + 1 < len(evs):
                sig = evs[i + 1]
                cromatico = (sig.b - clave[0]) % 12 == 6
                if cromatico and i + 2 < len(evs):
                    sig = evs[i + 2]
                if (sig.b - clave[0]) % 12 != 7:
                    continue
                if not cromatico and e.fin - e.t < 2 * p.L - EPS:
                    continue                    # sin ♯4̂, solo una demora larga (2 compases) es Indugio
                adm = {(clave[0] + x) % 12 for x in (2, 5, 9, 0)}
                fm = sum(x in adm for x in e.mels) / max(1, len(e.mels))
                fin = 1.0 if sig.mel is not None and (sig.mel - clave[0]) % 12 in (11, 2, 7, 5) else 0.0
                conf = 0.45 + 0.35 * fm + 0.2 * fin
                if conf >= UMBRAL:
                    res.append(Det("Indugio", nivel, e.t, _fin([sig]), round(conf, 3), clave, [e.b, sig.b],
                                   [e.mel, sig.mel], nota=f"4̂ durante {e.dur} pulsos"))
    return res


# --------------------------------------------------------------------------- detección

def _barajar(pulsos: list[Pulso], rng: random.Random) -> list[Pulso]:
    contenido = [(q.bajo, q.mel, q.pcs, q.interior) for q in pulsos]
    rng.shuffle(contenido)
    return [Pulso(q.t, q.compas, q.fuerte, b, m, pcs, inn, q.clave)
            for q, (b, m, pcs, inn) in zip(pulsos, contenido)]


def _estable(p: Pieza, pul: list[Pulso], unidad: float, claves) -> list[Pulso]:
    """Nivel lento: el bajo de cada pulso tiene que durar el pulso entero. Se mira en el nivel
    estructural: en su 2.ª mitad, el bajo es el mismo (o su 5.ª, como en un bajo de vals). Sin esto,
    tomar una nota de cada dos convierte cualquier bajo por saltos en uno por grados."""
    medio = {round(q.t, 5): q.bajo for q in reducir(p, unidad / 2, claves)}
    for q in pul:
        b2 = medio.get(round(q.t + unidad / 2, 5))
        if q.bajo is not None and (b2 is None or (b2 - q.bajo) % 12 not in (0, 7)):
            q.bajo = None
    return pul


def candidatos(p: Pieza, semilla: int | None = None) -> list[Det]:
    claves = claves_locales(p)
    rng = random.Random(semilla) if semilla is not None else None
    res = []
    for nivel, unidad in p.niveles():
        pul = reducir(p, unidad, claves)
        if nivel == "lento":
            pul = _estable(p, pul, unidad, claves)
        if rng:
            pul = _barajar(pul, rng)
        evs = eventos(pul, unidad)
        for f in (buscar_plantillas, buscar_secuencias, buscar_bajos, buscar_pedales):
            res += f(evs, p, nivel)
    return res


ORDEN_NIVEL = {"estructural": 0, "pulso": 1, "lento": 2}


def es_clausula(d: Det) -> bool:
    return d.nombre in CADENCIAS or d.breve


def seleccionar(cands: list[Det]) -> list[Det]:
    """Dos capas: las cláusulas (cadencias, Comma, Passo indietro), que pueden solapar el final de un
    esquema, y los demás esquemas. En cada capa, de mayor a menor confianza (y más eventos); se
    descarta lo que solapa más de la mitad del más corto."""
    return sorted(_capa([d for d in cands if es_clausula(d)]) + _capa([d for d in cands if not es_clausula(d)]),
                  key=lambda d: d.t0)


def _capa(cands: list[Det]) -> list[Det]:
    elegidos: list[Det] = []
    for d in sorted(cands, key=lambda d: (-d.conf, -d.n, ORDEN_NIVEL[d.nivel], d.t0)):
        ok = True
        for e in elegidos:
            sol = min(d.t1, e.t1) - max(d.t0, e.t0)
            if sol > 0.5 * min(d.t1 - d.t0, e.t1 - e.t0) + EPS:
                ok = False
                break
        if ok:
            elegidos.append(d)
    return elegidos


def detectar(p: Pieza, semilla: int | None = None) -> list[Det]:
    return seleccionar(candidatos(p, semilla))


# --------------------------------------------------------------------------- perfil

def bajo_conduce(p: Pieza) -> tuple[float, float, int]:
    """% de movimientos del bajo por grado conjunto (y por 4.ª/5.ª) entre pulsos estructurales.
    Se cuenta la clase de altura: el salto de octava es una repetición."""
    pul = reducir(p, p.estructural(), {})
    pcs = [q.bajo % 12 for q in pul if q.bajo is not None]
    movs = [min((b - a) % 12, (a - b) % 12) for a, b in zip(pcs, pcs[1:]) if a != b]
    if not movs:
        return 0.0, 0.0, 0
    return (round(100 * sum(m in (1, 2) for m in movs) / len(movs), 1),
            round(100 * sum(m == 5 for m in movs) / len(movs), 1), len(movs))


def cobertura(p: Pieza, dets: list[Det]) -> float:
    spans = [(d.t0, d.t1) for d in dets if not d.breve]
    cub = 0
    for c in p.compases:
        a, b = p.inicio[c], p.inicio[c] + p.largo[c]
        dentro = 0.0
        for x, y in _unir(spans):
            dentro += max(0.0, min(b, y) - max(a, x))
        cub += dentro >= 0.5 * (b - a) - EPS
    return round(100 * cub / max(1, len(p.compases)), 1)


def _unir(spans):
    res = []
    for a, b in sorted(spans):
        if res and a <= res[-1][1] + EPS:
            res[-1] = (res[-1][0], max(res[-1][1], b))
        else:
            res.append((a, b))
    return res


def cuadratura(p: Pieza, dets: list[Det]) -> tuple[float | None, int]:
    """% de distancias entre cadencias seguidas que miden exactamente 4 u 8 compases."""
    llegadas = []
    for d in dets:
        if d.llegada is None:
            continue
        c = p.compas_de(d.llegada)
        x = c + (d.llegada - p.inicio[c]) / p.largo[c]
        if not llegadas or x - llegadas[-1] >= 2 - EPS:
            llegadas.append(x)
    dist = [b - a for a, b in zip(llegadas, llegadas[1:])]
    if len(dist) < 2:
        return None, len(dist)
    return round(100 * sum(abs(x - 4) < 0.01 or abs(x - 8) < 0.01 for x in dist) / len(dist), 1), len(dist)


def perfil(p: Pieza, dets: list[Det], azar: int = 0) -> dict:
    largos = [d for d in dets if not d.breve]
    n_comp = max(1, len(p.compases))
    paso, salto, nmov = bajo_conduce(p)
    cad = Counter(f"{a.nombre} → {b.nombre}" for a, b in zip(largos, largos[1:]) if b.t0 - a.t1 < p.L + EPS)
    cuad, ndist = cuadratura(p, dets)
    r = {
        "compases": n_comp,
        "cobertura": cobertura(p, dets),
        "esquemas_8": round(8 * len(largos) / n_comp, 2),
        "bajo_paso": paso,
        "bajo_4_5": salto,
        "cuadratura": cuad,
        "cadencias_8": round(8 * sum(d.nombre in CADENCIAS for d in dets) / n_comp, 2),
        "cadencias_dist": ndist,
        "cadena": cad.most_common(1)[0] if cad else None,
        "inventario": Counter(d.nombre.split(" (")[0] for d in largos),
        "breves": sum(d.breve for d in dets),
    }
    if azar:
        cobs, n8 = [], []
        for s in range(azar):
            dd = detectar(p, semilla=s)
            cobs.append(cobertura(p, dd))
            n8.append(8 * sum(not d.breve for d in dd) / n_comp)
        r["cobertura_azar"] = round(statistics.mean(cobs), 1)
        r["esquemas_8_azar"] = round(statistics.mean(n8), 2)
    return r


# --------------------------------------------------------------------------- piezas

def _version_plan(ly: Path) -> Path:
    v = ly.stem.rsplit("-v", 1)
    if len(v) == 2 and (ly.parent / f"plan-v{v[1]}.toml").exists():
        return ly.parent / f"plan-v{v[1]}.toml"
    return ly.parent / "plan.toml"


def config_obra(ly: Path) -> dict | None:
    plan_p = _version_plan(ly)
    if not plan_p.exists():
        return None
    plan = tomllib.loads(plan_p.read_text(encoding="utf-8"))
    est = plan.get("estilo", {})
    grupo = plan.get("modelo", {}).get("perfil") or         ("barroco-cantabile" if plan["obra"].get("estilo") == "barroco" else "romantico")
    return {"id": ly.stem, "ly": str(ly), "tonalidad": plan["obra"]["tonalidad"], "grupo": grupo,
            "pulso": str(plan["obra"].get("unidad_tempo", "4")),
            "melodia": est.get("melodia") or ["violin", "cello", "viola"],
            "bajo": est.get("bajo") or ["piano-izq"]}


EXTRA = [
    {"id": "berceuse-faure", "titulo": "Berceuse op. 16", "compositor": "G. Fauré",
     "ly": "repertorio/berceuse-faure.ly", "tonalidad": "re mayor", "pulso": "4.",
     "melodia": ["violin"], "bajo": ["piano-izq"], "grupos": ["faure"]},
    {"id": "sicilienne-faure", "titulo": "Sicilienne op. 78", "compositor": "G. Fauré",
     "ly": "repertorio/sicilienne-faure.ly", "tonalidad": "sol menor", "pulso": "4.",
     "melodia": ["cello"], "bajo": ["piano-izq"], "grupos": ["faure"]},
]


def corpus() -> list[dict]:
    datos = tomllib.loads((RAIZ / "repertorio" / "corpus.toml").read_text(encoding="utf-8"))
    return datos["pieza"] + EXTRA


def nuestras() -> list[dict]:
    res = []
    for carpeta in sorted(RAIZ.glob("obras/2026-12-13-*")):
        slug = carpeta.name[len("2026-12-13-"):]
        principal = carpeta / f"{slug}.ly"
        rutas = [principal] if principal.exists() else []
        for ly in sorted(carpeta.glob(f"{slug}-v*.ly")):
            v = ly.stem.rsplit("-v", 1)[1]
            if (carpeta / f"plan-v{v}.toml").exists():
                rutas.append(ly)
        for ly in rutas:
            cfg = config_obra(ly)
            if cfg:
                cfg["version"] = ly != principal
                res.append(cfg)
    return res


def pieza_de(cfg: dict) -> Pieza:
    ruta = Path(cfg["ly"])
    if not ruta.is_absolute():
        ruta = RAIZ / ruta
    compases = None
    if cfg.get("compases"):
        a, b = str(cfg["compases"]).split("-")
        compases = (int(a), int(b))
    return cargar(ruta, cfg["tonalidad"], str(cfg.get("pulso", "4")), list(cfg.get("melodia", [])),
                  list(cfg.get("bajo", [])), compases, cfg.get("id"))


def configs(arg: Path, a) -> list[dict]:
    if arg.suffix == ".toml":
        return tomllib.loads(arg.read_text(encoding="utf-8")).get("pieza", [])
    if a.tonalidad:
        return [{"id": arg.stem, "ly": str(arg.resolve()), "tonalidad": a.tonalidad, "pulso": a.pulso or "4",
                 "melodia": (a.melodia or "violin,cello").split(","), "bajo": (a.bajo or "piano-izq").split(",")}]
    cfg = config_obra(arg.resolve())
    if cfg:
        return [cfg]
    rel = arg.resolve().relative_to(RAIZ).as_posix() if arg.resolve().is_relative_to(RAIZ) else None
    for c in corpus():
        if c["ly"] == rel:
            return [c]
    sys.exit(f"No sé la tonalidad de {arg}: falta su plan.toml, no está en el corpus y no se dio --tonalidad.")


# --------------------------------------------------------------------------- salida

def linea_det(p: Pieza, d: Det) -> str:
    bajo = "–".join(nombre_grado(x, d.clave) for x in d.bajo)
    mel = "–".join(nombre_grado(x, d.clave) for x in d.mel)
    notas = " ".join(NOTAS[x] for x in d.bajo)
    extra = f"; {d.nota}" if d.nota else ""
    return (f"c. {p.donde(d.t0)}–{p.donde(max(d.t0, d.t1 - EPS))}  {d.nombre:<34} {d.conf:.2f}  "
            f"{nombre_clave(d.clave)}: bajo {bajo} ({notas}), melodía {mel}  [{d.nivel}{extra}]")


def reduccion(p: Pieza, d: Det) -> str:
    unidad = dict(p.niveles())[d.nivel]
    lin = []
    for q in reducir(p, unidad, {}):
        if d.t0 - EPS <= q.t < d.t1 - EPS:
            b = f"{NOTAS[q.bajo % 12]}{q.bajo // 12 - 1}" if q.bajo else "—"
            m = f"{NOTAS[q.mel % 12]}{q.mel // 12 - 1}" if q.mel else "—"
            lin.append(f"      {p.donde(q.t):>7}  bajo {b:<6} mel {m:<6} sonoridad "
                       + " ".join(nombre_grado(x, d.clave) for x in sorted(q.pcs, key=lambda x: (x - d.clave[0]) % 12)))
    return "\n".join(lin)


def fmt(v) -> str:
    if v is None:
        return "—"
    if isinstance(v, float):
        return f"{v:.2f}".rstrip("0").rstrip(".") if abs(v) < 10 else f"{v:.0f}"
    return str(v)


def fila_perfil(nombre: str, r: dict) -> str:
    cad = f"{r['cadena'][0]} ({r['cadena'][1]})" if r["cadena"] else "—"
    inv = ", ".join(f"{k} {v}" for k, v in r["inventario"].most_common())
    azar = f" | {fmt(r['cobertura_azar'])}" if "cobertura_azar" in r else ""
    return (f"| {nombre} | {r['compases']} | {fmt(r['cobertura'])}{azar} | {fmt(r['esquemas_8'])} | "
            f"{fmt(r['bajo_paso'])} | {fmt(r['bajo_4_5'])} | {fmt(r['cadencias_8'])} | "
            f"{fmt(r['cuadratura'])} ({r['cadencias_dist']}) | "
            f"{cad} | {inv or '—'} |")


CABECERA = ("| Pieza | comp. | cobertura % | esquemas / 8 c. | bajo por grado % | bajo 4.ª/5.ª % | "
            "cadencias / 8 c. | cuadratura % (n) | cadena típica | inventario |")


def _auc(nos: list[float], ref: list[float]) -> float:
    """P(una obra nuestra > una real); 0,5 = no separa."""
    tot = sum((x > y) + 0.5 * (x == y) for x in nos for y in ref)
    return tot / (len(nos) * len(ref))


MEDIDAS = [("cobertura", "cobertura %"), ("exceso", "cobertura − azar (p. p.)"),
           ("esquemas_8", "esquemas / 8 c."), ("bajo_paso", "bajo por grado %"),
           ("bajo_4_5", "bajo 4.ª/5.ª %"), ("cadencias_8", "cadencias / 8 c."), ("cuadratura", "cuadratura %")]


def discriminacion(reales: dict[str, dict], nos: dict[str, dict]) -> list[str]:
    """Todas las obras reales frente a todas las nuestras (AUC), sin mirar el estilo."""
    lin = ["| Medida | corpus (mín–máx; mediana) | nuestras actuales (mín–máx) | AUC | "
           "¿discrimina? |", "|---|---|---|---:|---|"]
    for k, nombre in MEDIDAS:
        ref = [r[k] for r in reales.values() if r.get(k) is not None]
        ns = [r[k] for r in nos.values() if r.get(k) is not None]
        if len(ref) < 3 or len(ns) < 2:
            continue
        auc = _auc(ns, ref)
        lo, hi = min(ref), max(ref)
        fuera = max(sum(x > hi for x in ns), sum(x < lo for x in ns))
        if auc >= 0.85 or auc <= 0.15:
            veredicto = "sí" if fuera >= len(ns) / 2 else "tendencia (dentro del rango)"
        elif auc >= 0.75 or auc <= 0.25:
            veredicto = "débil"
        else:
            veredicto = "no"
        lin.append(f"| {nombre} | {fmt(lo)}–{fmt(hi)}; {fmt(statistics.median(ref))} | "
                   f"{fmt(min(ns))}–{fmt(max(ns))} | {auc:.2f} | {veredicto} |")
    return lin


GRUPOS_ROMANTICO = {"dvorak-lirico", "faure"}


def por_estilo(reales: dict[str, dict], grupos: dict[str, list[str]], nos: dict[str, dict],
               grupo_de: dict[str, str]) -> list[str]:
    """Cada obra nuestra frente al estilo que imita (z con la media y la desviación del grupo).
    Una medida discrimina si las 6 obras se desvían hacia el mismo lado y al menos 4 caen fuera del
    rango (mín–máx) de su grupo: el criterio de huella.py y de calibracion-h9."""
    def miembros(g):
        if g == "romantico":
            return sorted({i for gg in GRUPOS_ROMANTICO for i in grupos.get(gg, [])})
        return grupos.get(g, [])
    lin = ["| Medida | " + " | ".join(f"{n} (frente a {grupo_de[n]})" for n in nos) + " | ¿discrimina? |",
           "|---|" + "---|" * (len(nos) + 1)]
    for k, nombre in MEDIDAS:
        celdas, signos, fuera = [], [], 0
        for n, r in nos.items():
            ref = [reales[i][k] for i in miembros(grupo_de[n]) if reales[i].get(k) is not None]
            if r.get(k) is None or len(ref) < 3:
                celdas.append("—")
                continue
            m, de = statistics.mean(ref), statistics.pstdev(ref) or 1.0
            z = (r[k] - m) / de
            afuera = r[k] > max(ref) or r[k] < min(ref)
            fuera += afuera
            signos.append(1 if z > 0 else -1 if z < 0 else 0)
            celdas.append(f"{fmt(r[k])} ({fmt(min(ref))}–{fmt(max(ref))}; z {z:+.1f}){' ✗' if afuera else ''}")
        mismo = len(signos) == len(nos) and abs(sum(signos)) == len(signos)
        veredicto = "sí" if mismo and fuera >= 4 else ("tendencia" if mismo else "no")
        lin.append(f"| {nombre} | " + " | ".join(celdas) + f" | {veredicto} ({fuera} fuera) |")
    return lin


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="orden", required=True)
    for nombre in ("detectar", "perfil"):
        s = sub.add_parser(nombre)
        s.add_argument("entrada", type=Path, help="obra.ly (con su plan.toml o del corpus) o manifiesto.toml")
        s.add_argument("--tonalidad")
        s.add_argument("--pulso")
        s.add_argument("--melodia")
        s.add_argument("--bajo")
        s.add_argument("--azar", type=int, default=0, help="barajados para la cobertura al azar")
        if nombre == "detectar":
            s.add_argument("--notas", action="store_true", help="muestra la reducción de cada esquema")
            s.add_argument("--breves", action="store_true", help="incluye Comma y Passo indietro")
    c = sub.add_parser("calibrar")
    c.add_argument("--azar", type=int, default=5)
    c.add_argument("--salida", type=Path)
    a = ap.parse_args(argv)

    if a.orden in ("detectar", "perfil"):
        for cfg in configs(a.entrada, a):
            p = pieza_de(cfg)
            dets = detectar(p)
            if a.orden == "detectar":
                print(f"\n## {p.nombre} ({nombre_clave((p.tonica, p.mayor))}, {len(p.compases)} compases)")
                for d in dets:
                    if d.breve and not a.breves:
                        continue
                    print(linea_det(p, d))
                    if a.notas:
                        print(reduccion(p, d))
            else:
                r = perfil(p, dets, a.azar)
                print(CABECERA.replace("cobertura % |", "cobertura % | azar % |") if a.azar else CABECERA)
                print("|---|" + "---:|" * (9 if a.azar else 8) + "---|")
                print(fila_perfil(p.nombre, r))
        return 0

    filas, reales, nos, grupos, grupo_de = [], {}, {}, defaultdict(list), {}
    cab = CABECERA.replace("cobertura % |", "cobertura % | azar % |")
    filas += [cab, "|---|" + "---:|" * 9 + "---|"]
    for clase, lista in (("corpus", corpus()), ("nuestras", nuestras())):
        for cfg in lista:
            try:
                p = pieza_de(cfg)
            except SystemExit as e:
                filas.append(f"| {cfg['id']} | no compila: {e} |")
                continue
            r = perfil(p, detectar(p), a.azar)
            r["exceso"] = round(r["cobertura"] - r.get("cobertura_azar", 0), 1)
            nombre = cfg["id"] if clase == "corpus" else f"**{cfg['id']}**"
            filas.append(fila_perfil(nombre, r))
            print(filas[-1], flush=True)
            if clase == "corpus":
                reales[cfg["id"]] = r
                for g in cfg.get("grupos", []):
                    grupos[g].append(cfg["id"])
            elif not cfg.get("version"):
                nos[cfg["id"]] = r
                grupo_de[cfg["id"]] = cfg["grupo"]
    filas += ["", f"Todas las obras reales ({len(reales)}) frente a las nuestras actuales ({len(nos)}, sin versiones):", ""]
    filas += discriminacion(reales, nos)
    filas += ["", "Cada obra nuestra frente al estilo que imita (valor, rango del grupo, z; ✗ = fuera del rango):", ""]
    filas += por_estilo(reales, grupos, nos, grupo_de)
    texto = "\n".join(filas) + "\n"
    print("\n".join(filas[-(2 * len(MEDIDAS) + 8):]))
    if a.salida:
        a.salida.write_text(texto, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
