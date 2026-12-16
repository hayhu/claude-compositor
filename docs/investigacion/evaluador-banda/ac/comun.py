"""Carga, fragmentos, acordes y nombres de notas para el discriminador de superficie.

Se ejecuta con `python -I` (lee fuentes descargadas): la raíz del repositorio se añade a mano.
Tiempos en redondas, como en el resto de herramientas.
"""
from __future__ import annotations

import bisect
import math
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]          # copia en evaluador-banda/ac/: un nivel más hondo que el original
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))
sys.stdout.reconfigure(encoding="utf-8")

from herramientas.perfil_estilo import EPS, N, _linea, unidad_pulso  # noqa: E402

# --------------------------------------------------------------------------- nombres

LETRAS = ["C", "D", "E", "F", "G", "A", "B"]
PC_LETRA = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
MAYOR = [0, 2, 4, 5, 7, 9, 11]
MENOR = [0, 2, 3, 5, 7, 8, 10]
TONICA_LETRA = {0: ("C", 0), 1: ("D", -1), 2: ("D", 0), 3: ("E", -1), 4: ("E", 0), 5: ("F", 0),
                6: ("F", 1), 7: ("G", 0), 8: ("A", -1), 9: ("A", 0), 10: ("B", -1), 11: ("B", 0)}
TONICA_LETRA_MENOR = {0: ("C", 0), 1: ("C", 1), 2: ("D", 0), 3: ("E", -1), 4: ("E", 0), 5: ("F", 0),
                      6: ("F", 1), 7: ("G", 0), 8: ("G", 1), 9: ("A", 0), 10: ("B", -1), 11: ("B", 0)}


def ortografia(tonica: int, mayor: bool) -> dict[int, str]:
    """Nombre de cada clase de altura en la tonalidad: diatónicas por la escala; cromáticas como
    alteración ascendente del grado inferior (♯1, ♯2, ♯4, ♯5 en mayor; ♯3 = no, ♯4, ♯6, ♯7 en menor)
    o descendente del superior (♭3, ♭6, ♭7 en mayor; ♭2, ♭5 en menor)."""
    letra0, alt0 = (TONICA_LETRA if mayor else TONICA_LETRA_MENOR)[tonica]
    i0 = LETRAS.index(letra0)
    escala = MAYOR if mayor else MENOR
    nombres: dict[int, str] = {}
    diat = []
    for g, iv in enumerate(escala):
        letra = LETRAS[(i0 + g) % 7]
        pc = (tonica + iv) % 12
        alt = (pc - PC_LETRA[letra] + 6) % 12 - 6
        nombres[pc] = letra + ("#" * alt if alt > 0 else "b" * -alt)
        diat.append((g, letra, alt, pc))
    subir = {0, 1, 3, 4} if mayor else {0, 2, 3, 5, 6}
    for pc in range(12):
        if pc in nombres:
            continue
        # grado inferior y superior
        inf = next((d for d in diat if (pc - d[3]) % 12 == 1), None)
        sup = next((d for d in diat if (d[3] - pc) % 12 == 1), None)
        if inf is not None and (inf[0] in subir or sup is None):
            letra, alt = inf[1], inf[2] + 1
        else:
            letra, alt = sup[1], sup[2] - 1
        nombres[pc] = letra + ("#" * alt if alt > 0 else "b" * -alt)
    return nombres


def nombre_nota(midi: int, orto: dict[int, str]) -> str:
    nombre = orto[midi % 12]
    # la octava sigue a la letra (B#3 = C4; Cb4 = B3)
    letra_pc = PC_LETRA[nombre[0]]
    alt = nombre.count("#") - nombre.count("b")
    octava = (midi - letra_pc - alt) // 12 - 1
    return f"{nombre}{octava}"


# --------------------------------------------------------------------------- acordes

CALIDADES = {           # intervalos sobre la fundamental, sufijo, penalización (preferir tríadas)
    "": ((0, 4, 7), 0.0),
    "m": ((0, 3, 7), 0.0),
    "dim": ((0, 3, 6), 0.08),
    "7": ((0, 4, 7, 10), 0.06),
    "m7": ((0, 3, 7, 10), 0.16),
    "m7b5": ((0, 3, 6, 10), 0.12),
    "dim7": ((0, 3, 6, 9), 0.06),
    "maj7": ((0, 4, 7, 11), 0.22),
    "aug": ((0, 4, 8), 0.20),
}


@dataclass
class Acorde:
    t: float
    fin: float
    raiz: int
    calidad: str
    bajo: int | None        # clase de altura del bajo

    @property
    def pcs(self) -> set[int]:
        return {(self.raiz + i) % 12 for i in CALIDADES[self.calidad][0]}


def _puntua(pesos: list[float], bajo: int | None, raiz: int, calidad: str) -> float:
    ivs, pen = CALIDADES[calidad]
    pcs = {(raiz + i) % 12 for i in ivs}
    tot = sum(pesos) or 1.0
    dentro = sum(pesos[p] for p in pcs)
    fuera = tot - dentro
    # cuántas notas del acorde suenan de verdad (una tríada sin 3.ª no es una tríada)
    presentes = sum(1 for p in pcs if pesos[p] > 0.05 * tot)
    s = (dentro - 0.8 * fuera) / tot - pen + 0.04 * presentes
    if bajo is not None:
        if bajo == raiz:
            s += 0.12
        elif bajo in pcs:
            s += 0.03
        else:
            s -= 0.10
    if pesos[(raiz + ivs[1]) % 12] < 0.03 * tot:     # sin la 3.ª: dudoso
        s -= 0.08 if len(ivs) == 3 else 0.18
    return s


def mejor_acorde(pesos: list[float], bajo: int | None, previo: tuple[int, str] | None = None,
                 escala: set[int] | None = None) -> tuple[int, str, float]:
    mejor = (0, "", -9.0)
    for r in range(12):
        for q in CALIDADES:
            s = _puntua(pesos, bajo, r, q)
            if escala and all((r + i) % 12 in escala for i in CALIDADES[q][0]):
                s += 0.06          # diatónico en el tono principal (en menor, la natural y la armónica)
            if previo and (r, q) == previo:
                s += 0.08          # inercia: el acorde anterior sigue si casi explica igual
            if s > mejor[2]:
                mejor = (r, q, s)
    return mejor


# --------------------------------------------------------------------------- pieza

@dataclass
class Pieza:
    id: str
    mel: list[N]
    bajo: list[N]
    armonia: list[N]            # todas las notas salvo las de la línea melódica
    inicio: dict[int, float]
    largo: dict[int, float]
    tonica: int
    mayor: bool
    u: float
    meta: dict = field(default_factory=dict)

    def __post_init__(self):
        self.compases = sorted(c for c in self.inicio if self.largo.get(c, 0) > 0)
        largos = Counter(round(self.largo[c], 5) for c in self.compases)
        self.L = largos.most_common(1)[0][0] if largos else 1.0
        self._ini = [self.inicio[c] for c in self.compases]

    def compas_de(self, t: float) -> int:
        i = bisect.bisect_right(self._ini, t + EPS) - 1
        return self.compases[max(0, i)]

    def pos(self, t: float) -> float:
        """Posición en el compás, en pulsos desde 0."""
        c = self.compas_de(t)
        return (t - self.inicio[c]) / self.u

    def fragmento(self, a: int, b: int, nuevo_id: str | None = None, con_anacrusa: bool = True) -> "Pieza":
        """Compases a..b (incluidos). Si `a` es el primero y hay anacrusa, la incluye."""
        t0 = self.inicio[a]
        if con_anacrusa and a == self.compases[0]:
            t0 = min([t0] + [n.t for n in self.mel + self.armonia if n.t < t0 - EPS])
        sig = [c for c in self.compases if c > b]
        t1 = self.inicio[sig[0]] if sig else max(n.fin for n in self.mel + self.armonia)

        def corta(ns):
            return [N(n.t, min(n.dur, t1 - n.t), n.midi, n.pent) for n in ns if t0 - EPS <= n.t < t1 - EPS]
        cs = [c for c in self.compases if a <= c <= b]
        return Pieza(nuevo_id or f"{self.id}@{a}-{b}", corta(self.mel), corta(self.bajo), corta(self.armonia),
                     {c: self.inicio[c] for c in cs}, {c: self.largo[c] for c in cs}, self.tonica, self.mayor,
                     self.u, dict(self.meta, compases=(a, b), t0=t0, t1=t1))

    @property
    def t0(self) -> float:
        return self.meta.get("t0", min((n.t for n in self.mel + self.armonia), default=0.0))

    @property
    def t1(self) -> float:
        return self.meta.get("t1", max((n.fin for n in self.mel + self.armonia), default=0.0))


def _eventos(ly: Path, pentagramas: list[str], carpeta: Path | None = None):
    from herramientas.esquemas import _eventos as ev_esquemas
    if carpeta is None:
        return ev_esquemas(ly, pentagramas)
    from herramientas.analizar import leer_eventos
    from herramientas.compilar import compilar
    tsv = carpeta / f"{ly.stem}.eventos.tsv"
    if tsv.exists() and tsv.stat().st_mtime >= ly.stat().st_mtime:
        return leer_eventos(tsv)
    res = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
    if not res.ok or res.eventos is None:
        raise SystemExit(f"No compila: {ly}\n" + "\n".join(str(m) for m in getattr(res, "mensajes", [])[:10]))
    return leer_eventos(res.eventos)


def cargar(ly: Path, ton_txt: str, pulso: str, melodia: list[str], bajo: list[str], id_: str | None = None,
           carpeta: Path | None = None, meta: dict | None = None) -> Pieza:
    from herramientas.analizar import construir_partes
    from herramientas.cifrados import tonalidad
    from herramientas.perfil_estilo import _notas_con_ligaduras
    eventos = _eventos(ly, list(melodia) + list(bajo), carpeta)
    notas = _notas_con_ligaduras(eventos, construir_partes(eventos))
    inicio, largo = {}, {}
    for e in eventos:
        inicio.setdefault(e.compas, e.t - e.pos)
        largo.setdefault(e.compas, e.long_compas)
    nombres = list(notas)
    mel_p = [x for x in melodia if x in notas] or nombres[:1]
    baj_p = [x for x in bajo if x in notas] or nombres[-1:]
    mel = _linea([n for k in mel_p for n in notas[k]], alta=True)
    baj = _linea([n for k in baj_p for n in notas[k]], alta=False)
    claves_mel = {(round(n.t, 5), n.midi, n.pent) for n in mel}
    armonia = [n for ns in notas.values() for n in ns if (round(n.t, 5), n.midi, n.pent) not in claves_mel]
    ton = tonalidad(ton_txt)
    return Pieza(id_ or ly.stem, mel, baj, armonia, inicio, largo, ton.tonica, ton.mayor, unidad_pulso(pulso),
                 dict(meta or {}, ly=str(ly), tonalidad=ton_txt, melodia=mel_p, bajo_p=baj_p))


# --------------------------------------------------------------------------- análisis armónico

def ventanas(p: Pieza) -> list[tuple[float, float]]:
    """Una ventana por pulso (en compases de un solo pulso, por compás)."""
    res = []
    for c in p.compases:
        ini, lar = p.inicio[c], p.largo[c]
        w = p.u if lar > p.u + EPS else lar
        n = max(1, round(lar / w))
        for k in range(n):
            res.append((ini + k * w, ini + (k + 1) * w))
    # anacrusa
    t0 = p.t0
    if res and t0 < res[0][0] - EPS:
        res.insert(0, (t0, res[0][0]))
    return res


def _pesos(ns, ts, dmax, bajo, bt, a, b):
    pesos = [0.0] * 12
    i = bisect.bisect_left(ts, a - dmax - EPS)
    j = bisect.bisect_left(ts, b - EPS)
    for n in ns[i:j]:
        sol = min(n.fin, b) - max(n.t, a)
        if sol > EPS:
            # lo que se ataca en la ventana pesa más que lo que viene sonando
            pesos[n.midi % 12] += sol * (1.0 if n.t >= a - EPS else 0.6)
    # bajo: el que suena al principio de la ventana o el más grave atacado en su 1.ª mitad
    k = bisect.bisect_right(bt, a + EPS) - 1
    bj = None
    if k >= 0 and bajo[k].fin > a + EPS:
        bj = bajo[k].midi
    cand = [n.midi for n in bajo[bisect.bisect_left(bt, a - EPS):bisect.bisect_left(bt, a + (b - a) / 2 - EPS)]]
    if cand and (bj is None or min(cand) < bj):
        bj = min(cand)
    if bj is not None:
        pesos[bj % 12] += 0.5 * (b - a)
    return pesos, (None if bj is None else bj % 12)


def _divisiones(p: Pieza, a: float, b: float) -> list[tuple[float, float]]:
    """Cómo se parte una ventana: el compás en mitades (si tiene 4 pulsos o más, pares) o en pulsos;
    la mitad, en pulsos."""
    n = round((b - a) / p.u)
    if n <= 1:
        return []
    if n >= 4 and n % 2 == 0:
        m = a + (b - a) / 2
        return [(a, m), (m, b)]
    return [(a + k * p.u, a + (k + 1) * p.u) for k in range(n)]


UMBRAL_PARTIR = 0.10


def acordes(p: Pieza, notas: list[N] | None = None, bajo: list[N] | None = None) -> list[Acorde]:
    """Acorde por compás, partido en mitades o pulsos solo si así se explica claramente mejor
    (UMBRAL_PARTIR), con inercia; se unen los acordes seguidos iguales."""
    notas = p.armonia if notas is None else notas
    bajo = p.bajo if bajo is None else bajo
    ns = sorted(notas, key=lambda n: n.t)
    ts = [n.t for n in ns]
    dmax = max((n.dur for n in ns), default=0.0)
    bt = [n.t for n in bajo]
    res: list[Acorde] = []
    estado = {"previo": None}
    escala = {(p.tonica + i) % 12 for i in (MAYOR if p.mayor else MENOR)}
    if not p.mayor:
        escala |= {(p.tonica + 11) % 12, (p.tonica + 9) % 12}

    def resolver(a, b) -> list[tuple[float, float, int, str, int | None, float]]:
        pesos, bpc = _pesos(ns, ts, dmax, bajo, bt, a, b)
        if sum(pesos) < EPS:
            return [(a, b, -1, "", None, 0.0)]
        r, q, s = mejor_acorde(pesos, bpc, estado["previo"], escala)
        subs = _divisiones(p, a, b)
        if subs:
            guardado = estado["previo"]
            partes = []
            for x, y in subs:
                partes += resolver(x, y)
            validas = [z for z in partes if z[2] >= 0]
            if validas:
                media = sum(z[5] * (z[1] - z[0]) for z in validas) / sum(z[1] - z[0] for z in validas)
                distintas = len({(z[2], z[3]) for z in validas}) > 1
                if distintas and media - s > UMBRAL_PARTIR:
                    return partes
            estado["previo"] = guardado
        estado["previo"] = (r, q)
        return [(a, b, r, q, bpc, s)]

    vs = []
    for c in p.compases:
        vs.append((p.inicio[c], p.inicio[c] + p.largo[c]))
    t0 = p.t0
    if vs and t0 < vs[0][0] - EPS:
        vs.insert(0, (t0, vs[0][0]))
    for a, b in vs:
        for x, y, r, q, bpc, _ in resolver(a, b):
            if r < 0:
                if res:
                    res[-1].fin = y
                continue
            if res and (res[-1].raiz, res[-1].calidad) == (r, q) and abs(res[-1].fin - x) < EPS:
                res[-1].fin = y
            else:
                res.append(Acorde(x, y, r, q, bpc))
    return res


def acorde_en(acs: list[Acorde], t: float) -> Acorde | None:
    ts = [a.t for a in acs]
    i = bisect.bisect_right(ts, t + EPS) - 1
    return acs[i] if i >= 0 else None


def nombre_acorde(a: Acorde, orto: dict[int, str]) -> str:
    s = orto[a.raiz] + a.calidad
    if a.bajo is not None and a.bajo != a.raiz and a.bajo in a.pcs:
        s += "/" + orto[a.bajo]
    return s


# --------------------------------------------------------------------------- utilidades

def primer_compas_con_melodia(p: Pieza) -> int:
    if not p.mel:
        return p.compases[0]
    return p.compas_de(p.mel[0].t)


def compases_fragmento(L: float) -> int:
    """Longitud del fragmento según el compás: unos 14–16 compases de 4/4."""
    if L >= 1.5 - EPS:
        return 12
    if L >= 0.75 - EPS:
        return 16
    if L >= 0.5 - EPS:
        return 24
    return 32


def fin_de_frase(p: Pieza, c_fin: int, holgura: int = 4) -> int:
    """El primer compás desde c_fin (hasta c_fin + holgura) en que la melodía cierra: silencio ≥ ½ pulso
    o nota ≥ 2 pulsos que acaba el compás (o pasa al siguiente)."""
    for c in range(c_fin, c_fin + holgura + 1):
        if c not in p.inicio:
            break
        fin = p.inicio[c] + p.largo[c]
        en = [n for n in p.mel if p.inicio[c] - EPS <= n.t < fin - EPS]
        if not en:
            return c
        ult = en[-1]
        sig = next((n for n in p.mel if n.t > ult.t + EPS), None)
        if ult.dur >= 2 * p.u - EPS or sig is None or sig.t - ult.fin >= p.u / 2 - EPS:
            return c
    return c_fin
