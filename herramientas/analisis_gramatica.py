"""Avisos de gramática local: cadencias, apoyaturas, cromatismo, piano y salto de manual.

Salen de la cuarta revisión de `docs/investigacion/vision-de-conjunto.md` (§3): con el método 2.1 la
forma queda en banda, y lo que delata a nuestras obras está en la gramática local. El Vals del último
baile llega a sus seis cadencias por Cad64–V7, su A1 es diatónico, no tiene apoyaturas en el tiempo
fuerte, el piano cambia de figura cada 1,6 compases y el tema es «giro y salto de 6.ª a la blanca».
Cada aviso se dispara solo **fuera de la banda de los maestros del corpus**, con umbrales por estilo
(barroco, clásico y romántico) y, donde hace falta, por carácter. Los umbrales y las tasas de aviso
en cada grupo (maestros, menores, pastiches LLM y nuestras obras) están en
`docs/investigacion/calibracion-gramatica.md`; se rehacen con `python -m herramientas.calibrar_gramatica`.

- `[cadencia de fórmula]`: casi todas las cadencias llegan por la misma fórmula. La fórmula de cada
  cadencia es su tipo (auténtica, semicadencia, rota, plagal o frigia), con o sin 6/4 cadencial, la
  dominante (V, V7 o vii°) y si el bajo llega a la dominante por semitono (♯4 o ♭6).
- `[sin apoyaturas]`: pocas disonancias acentuadas en la melodía (apoyaturas y retardos en el tiempo
  fuerte que resuelven por grado) frente a la banda del estilo.
- `[diatonismo plano]` y `[cromatismo de catálogo]`: el vocabulario cromático por cada 16 compases
  (dominantes secundarias, préstamo modal, napolitana, sextas aumentadas y notas cromáticas de la
  melodía) por debajo o por encima de la banda.
- `[piano cambiante]`: la figura del acompañamiento (los ataques del compás, como
  `analisis_economia.Economia.figura_piano`, que se reutiliza) dura de media demasiado poco.
- `[salto de manual]`: de los saltos de 4.ª a 6.ª de la melodía, demasiados son el salto de manual:
  cae en el tiempo fuerte, sobre una nota más larga que la de partida, y se rellena enseguida por grado
  en sentido contrario (`docs/investigacion/teoria-melodia.md` §3.3). El del maestro llega fuera del
  pulso, sobre una nota breve, y vuelve.

**Cómo se mide.** Todo sale de las notas, sin el plan, para medir igual el corpus y nuestras obras:
- la **melodía** es la línea superior (sin las notas interiores que atacan bajo una nota tenida) del
  instrumento que la lleva: con plan, el de `secciones[].melodia`; sin plan, el de `mel`;
- la **tonalidad local**, por compás: la correlación con los perfiles de Krumhansl y Kessler en una
  ventana de unos 5 compases, suavizada con Viterbi (cambiar de tonalidad cuesta);
- los **acordes**: uno por compás, partido en mitades o pulsos si así se explica claramente mejor,
  con las notas del acompañamiento (la melodía pesa poco) y el bajo, y la escala de la tonalidad local;
- una **cadencia**: un final de frase de la melodía (nota de ≥ 2 pulsos o seguida de un silencio) cuyo
  acorde cambia en tiempo fuerte a la tónica local en estado fundamental desde su dominante (auténtica),
  desde la subdominante (plagal), a la dominante (semicadencia; frigia si viene de iv6), o de la
  dominante al vi (rota). Una por compás.
"""
from __future__ import annotations

import math
import statistics
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass, field

EPS = 1e-6

ESTILOS = ("barroco", "clasico", "romantico")
MIN_CADENCIAS = 5          # cadencias para mirar la variedad de fórmulas
MIN_FUERTES = 24           # notas de la melodía en tiempo fuerte (con acompañamiento) para las apoyaturas
MIN_COMPASES = 24          # compases para el vocabulario cromático y la figura del piano
MIN_SALTOS = 8             # saltos de 4.ª a 6.ª para mirar su clase

# Umbrales por estilo y carácter, de `calibrar_gramatica.py` con los maestros de `repertorio/corpus.toml`
# (corpus corregido, 168 obras); ver docs/investigacion/calibracion-gramatica.md. «Demasiado» es el P90 de los
# maestros del mismo estilo y carácter, y «demasiado poco», el P10 (con menos de 12 maestros, los del estilo
# entero). Las apoyaturas no tienen P10 (un 20 % de los maestros románticos no tiene ninguna en el tiempo fuerte):
# el aviso pide ninguna en obras largas (romántico) o menos del 2 % (clásico), y no se da en el barroco.
UMBRALES: dict[str, dict[str, dict[str, float | None]]] = {
    "barroco": {
        "lento": {"formula_max": 0.78, "apoy_min": None, "apoy_n": 0, "crom_min": 5.09, "crom_max": 21.19,
                  "manual_max": 0.20},
        "rapido": {"formula_max": 0.78, "apoy_min": None, "apoy_n": 0, "crom_min": 5.09, "crom_max": 21.19,
                   "manual_max": 0.18},
    },
    "clasico": {
        "lento": {"formula_max": 0.68, "apoy_min": 0.02, "apoy_n": 48, "crom_min": 6.02, "crom_max": 14.37,
                  "manual_max": 0.12},
        "rapido": {"formula_max": 0.46, "apoy_min": 0.02, "apoy_n": 48, "crom_min": 5.12, "crom_max": 14.58,
                   "manual_max": 0.29},
    },
    "romantico": {
        "lento": {"formula_max": 0.56, "apoy_min": 0.005, "apoy_n": 80, "crom_min": 3.91, "crom_max": 18.81,
                  "manual_max": 0.36},
        "rapido": {"formula_max": 0.60, "apoy_min": 0.005, "apoy_n": 80, "crom_min": 2.91, "crom_max": 16.54,
                   "manual_max": 0.19},
    },
}
# La figura del acompañamiento (medida tolerante) se calibra por textura, no por estilo: P10 de los maestros.
FIGURA_MIN = {"cuerda-piano": 2.37, "piano": 1.45, "conjunto": 1.68}

KK_MAYOR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
KK_MENOR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
MAYOR = (0, 2, 4, 5, 7, 9, 11)
MENOR = (0, 2, 3, 5, 7, 8, 10)
MENOR_TODAS = (0, 2, 3, 5, 7, 8, 9, 10, 11)        # natural, armónica y melódica
CAMBIO_TONALIDAD = 0.30                              # coste de cambiar de tonalidad (en correlación)
BONO_GLOBAL = 0.03                                   # la tonalidad de la obra, a igualdad
NOMBRES = ["Do", "Do♯", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "La♭", "La", "Si♭", "Si"]

COMPOSITOR_ESTILO = {
    "J. S. Bach": "barroco", "G. F. Händel": "barroco", "A. Vivaldi": "barroco", "C. Petzold": "barroco",
    "J. Haydn": "clasico", "W. A. Mozart": "clasico", "L. van Beethoven": "clasico", "M. Clementi": "clasico",
    "J. L. Dussek": "clasico", "J. B. Vanhal": "clasico", "I. Pleyel": "clasico", "A. E. Müller": "clasico",
    "F. Kuhlau": "clasico", "C. Czerny": "clasico",
}


def estilo_de(texto: str | None, compositor: str | None = None) -> str:
    """«barroco», «clasico» o «romantico» (por defecto) del plan (`obra.estilo`) o del compositor."""
    t = (texto or "").lower().replace("á", "a").replace("ó", "o")
    for e in ESTILOS:
        if e in t:
            return e
    if compositor:
        return COMPOSITOR_ESTILO.get(compositor, "romantico")
    return "romantico"


def _frac(a: float, b: float) -> float:
    return a / b if b else float("nan")


def _ok(x) -> bool:
    return isinstance(x, (int, float)) and x == x


def _rango(cs) -> str:
    cs = sorted(set(cs))
    if not cs:
        return "—"
    grupos, ini, prev = [], cs[0], cs[0]
    for c in cs[1:]:
        if c != prev + 1:
            grupos.append((ini, prev))
            ini = c
        prev = c
    grupos.append((ini, prev))
    return ", ".join(f"{x}" if x == y else f"{x}–{y}" for x, y in grupos)


# --------------------------------------------------------------------------- notas

@dataclass
class Nt:
    t: float
    dur: float
    midi: int
    pent: str = ""

    @property
    def fin(self) -> float:
        return self.t + self.dur


def _ligadas(a) -> dict[str, list[Nt]]:
    from herramientas.analisis_economia import notas_ligadas
    return {p: [Nt(n.t, n.dur, n.midi, p) for n in ns] for p, ns in notas_ligadas(a).items()}


def _linea(notas: list[Nt], alta: bool = True) -> list[Nt]:
    """Línea superior (o inferior) de un conjunto de notas: en cada ataque, la más aguda; un ataque más
    grave mientras la nota anterior aún suena por encima no cuenta (es una voz interior)."""
    por_t: dict[float, list[Nt]] = defaultdict(list)
    for n in notas:
        por_t[round(n.t, 5)].append(n)
    res: list[Nt] = []
    for t in sorted(por_t):
        n = (max if alta else min)(por_t[t], key=lambda x: x.midi)
        if res and res[-1].fin > n.t + EPS and ((res[-1].midi > n.midi) if alta else (res[-1].midi < n.midi)):
            continue
        res.append(Nt(n.t, n.dur, n.midi, n.pent))
    for x, y in zip(res, res[1:]):
        if x.fin > y.t + EPS:
            x.dur = y.t - x.t
    return res


def _quien_lleva(a, mel: list[str]) -> dict[int, tuple[str, ...]]:
    """Compás → pentagramas de la melodía (con plan, `secciones[].melodia`, como `analisis_economia`)."""
    res = {c: tuple(mel) for c in a.compases}
    if not a.secciones:
        return res
    pianos = [p.pentagrama for p in a.partes if p.instrumento == "piano" and p.notas]
    der = [p.pentagrama for p in a.partes if p.instrumento == "piano" and "m.d." in p.etiqueta and p.notas] or pianos[:1]
    for s in a.secciones:
        m = str(s.get("melodia", "")).lower()
        if not m:
            continue
        if m.startswith("piano"):
            ps = der
        else:
            ps = [p.pentagrama for p in a.partes if p.notas and p.instrumento != "piano"
                  and ((p.instrumento and p.instrumento in m) or p.pentagrama in m)]
        for c in range(int(s["inicio"]), int(s["fin"]) + 1):
            if c in res and ps:
                res[c] = tuple(ps)
    return res


class _Ventanas:
    def __init__(self, notas):
        self.notas = sorted(notas, key=lambda n: n.t)
        self.ts = [n.t for n in self.notas]
        self.maxdur = max((n.dur for n in self.notas), default=0.0)

    def en(self, t0: float, t1: float):
        i = bisect_left(self.ts, t0 - self.maxdur - EPS)
        res = []
        for n in self.notas[i:]:
            if n.t >= t1 - EPS:
                break
            if n.fin > t0 + EPS:
                res.append(n)
        return res


# --------------------------------------------------------------------------- tonalidad local

def _correlacion(xs: list[float], ys: list[float]) -> float:
    mx, my = sum(xs) / 12, sum(ys) / 12
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy) if dx > EPS and dy > EPS else 0.0


def tonalidades(a, todas: list[Nt], global_: tuple[int, bool] | None) -> dict[int, tuple[int, bool]]:
    """Compás → (tónica, mayor): Krumhansl–Kessler en una ventana de compases, con Viterbi."""
    cs = a.compases
    hist = {c: [0.0] * 12 for c in cs}
    ini = [a.inicio[c] for c in cs]
    for n in todas:
        i = max(0, bisect_right(ini, n.t + EPS) - 1)
        while i < len(cs) and ini[i] < n.fin - EPS:
            c = cs[i]
            sol = min(n.fin, a.inicio[c] + a.largo[c]) - max(n.t, a.inicio[c])
            if sol > EPS:
                hist[c][n.midi % 12] += sol
            i += 1
    largos = Counter(round(a.largo[c], 4) for c in cs)
    L = largos.most_common(1)[0][0] if largos else 1.0
    hw = max(2, round(1.5 / max(L, 0.25)))
    claves = [(k, m) for m in (True, False) for k in range(12)]
    perfiles = {(k, m): [(KK_MAYOR if m else KK_MENOR)[(p - k) % 12] for p in range(12)] for k, m in claves}
    if global_ is None:
        tot = [sum(hist[c][p] for c in cs) for p in range(12)]
        global_ = max(claves, key=lambda km: _correlacion(tot, perfiles[km]))
    puntos = []
    for i, c in enumerate(cs):
        v = [0.0] * 12
        for j in range(max(0, i - hw), min(len(cs), i + hw + 1)):
            peso = 1.0 if j == i else 0.7
            for p in range(12):
                v[p] += peso * hist[cs[j]][p]
        puntos.append({km: _correlacion(v, perfiles[km]) + (BONO_GLOBAL if km == global_ else 0.0) for km in claves})
    if not puntos:
        return {}
    # Viterbi
    previo = {km: puntos[0][km] for km in claves}
    atras: list[dict] = []
    for pt in puntos[1:]:
        mejor_prev = max(previo, key=previo.get)
        nuevo, vuelta = {}, {}
        for km in claves:
            quedar = previo[km]
            cambiar = previo[mejor_prev] - CAMBIO_TONALIDAD
            if quedar >= cambiar:
                nuevo[km], vuelta[km] = quedar + pt[km], km
            else:
                nuevo[km], vuelta[km] = cambiar + pt[km], mejor_prev
        atras.append(vuelta)
        previo = nuevo
    km = max(previo, key=previo.get)
    camino = [km]
    for vuelta in reversed(atras):
        km = vuelta[km]
        camino.append(km)
    camino.reverse()
    return dict(zip(cs, camino))


def escala(ton: tuple[int, bool], todas_menor: bool = True) -> set[int]:
    k, m = ton
    return {(k + i) % 12 for i in (MAYOR if m else (MENOR_TODAS if todas_menor else MENOR))}


# --------------------------------------------------------------------------- acordes

CALIDADES = {           # intervalos sobre la fundamental, penalización (preferir tríadas)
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
UMBRAL_PARTIR = 0.10


@dataclass
class Acorde:
    t: float
    fin: float
    raiz: int
    calidad: str
    bajo: int | None
    pesos: list[float] = field(default_factory=list)

    @property
    def pcs(self) -> set[int]:
        return {(self.raiz + i) % 12 for i in CALIDADES[self.calidad][0]}

    @property
    def mayor(self) -> bool:
        return self.calidad in ("", "7", "maj7")

    @property
    def menor(self) -> bool:
        return self.calidad in ("m", "m7")

    @property
    def disminuido(self) -> bool:
        return self.calidad in ("dim", "dim7", "m7b5")

    def tiene(self, pc: int, fraccion: float = 0.06) -> bool:
        tot = sum(self.pesos) or 1.0
        return self.pesos[pc % 12] > fraccion * tot


def _puntua(pesos: list[float], bajo: int | None, raiz: int, calidad: str) -> float:
    ivs, pen = CALIDADES[calidad]
    pcs = {(raiz + i) % 12 for i in ivs}
    tot = sum(pesos) or 1.0
    dentro = sum(pesos[p] for p in pcs)
    fuera = tot - dentro
    presentes = sum(1 for p in pcs if pesos[p] > 0.05 * tot)
    s = (dentro - 0.8 * fuera) / tot - pen + 0.04 * presentes
    if bajo is not None:
        if bajo == raiz:
            s += 0.12
        elif bajo in pcs:
            s += 0.03
        else:
            s -= 0.10
    if pesos[(raiz + ivs[1]) % 12] < 0.03 * tot:
        s -= 0.08 if len(ivs) == 3 else 0.18
    return s


def _mejor(pesos, bajo, previo, esc) -> tuple[int, str, float]:
    mejor = (0, "", -9.0)
    for r in range(12):
        for q, (ivs, _) in CALIDADES.items():
            s = _puntua(pesos, bajo, r, q)
            if esc and all((r + i) % 12 in esc for i in ivs):
                s += 0.06
            if previo and (r, q) == previo:
                s += 0.08
            if s > mejor[2]:
                mejor = (r, q, s)
    return mejor


class Armonia:
    """Reconocedor de acordes: pesos de las clases de altura en una ventana (el acompañamiento pesa 1,
    la melodía `peso_mel`, lo que viene sonando 0,6) y el bajo de la ventana, que suma medio pulso a su
    clase. El bajo es el más grave que suena al empezar o se ataca en la primera mitad; si es una nota
    de un acorde de la m.i. («pa-pa» del vals) y el compás empezó con una nota sola más grave, el bajo
    sigue siendo esa («oom»)."""

    def __init__(self, a, armonia: list[Nt], melodia: list[Nt], bajo: list[Nt], pent_bajo: list[Nt],
                 tons: dict[int, tuple[int, bool]], peso_mel: float = 0.3):
        self.a = a
        self.ns = sorted([(n, 1.0) for n in armonia] + [(n, peso_mel) for n in melodia], key=lambda x: x[0].t)
        self.ts = [n.t for n, _ in self.ns]
        self.dmax = max((n.dur for n, _ in self.ns), default=0.0)
        self.bajo = bajo
        self.bt = [n.t for n in bajo]
        self.tons = tons
        self.ataques_bajo = Counter(round(n.t, 5) for n in pent_bajo)

    def bajo_en(self, x: float, y: float) -> int | None:
        bajo, bt = self.bajo, self.bt
        k = bisect_right(bt, x + EPS) - 1
        bj = bajo[k] if k >= 0 and bajo[k].fin > x + EPS else None
        cand = bajo[bisect_left(bt, x - EPS):bisect_left(bt, x + (y - x) / 2 - EPS)]
        if cand:
            m = min(cand, key=lambda n: n.midi)
            if bj is None or m.midi < bj.midi:
                bj = m
        if bj is None:
            return None
        if self.ataques_bajo[round(bj.t, 5)] >= 2:                         # «pa-pa»: busca el «oom»
            c = self.a.compas_de(x)
            ini = self.a.inicio[c]
            previas = [n for n in bajo[bisect_left(bt, ini - EPS):bisect_left(bt, min(x, bj.t) - EPS)]
                       if n.midi < bj.midi - 2 and self.ataques_bajo[round(n.t, 5)] <= 2]
            if previas:
                bj = min(previas, key=lambda n: n.midi)
        return bj.midi

    def pesos(self, x: float, y: float) -> tuple[list[float], int | None]:
        pesos = [0.0] * 12
        i = bisect_left(self.ts, x - self.dmax - EPS)
        j = bisect_left(self.ts, y - EPS)
        for n, w in self.ns[i:j]:
            sol = min(n.fin, y) - max(n.t, x)
            if sol > EPS:
                pesos[n.midi % 12] += w * sol * (1.0 if n.t >= x - EPS else 0.6)
        b = self.bajo_en(x, y)
        if b is not None:
            pesos[b % 12] += 0.5 * (y - x)
        return pesos, (None if b is None else b % 12)

    def acorde(self, x: float, y: float, previo: tuple[int, str] | None = None) -> Acorde | None:
        pesos, bpc = self.pesos(x, y)
        if sum(pesos) < EPS:
            return None
        esc = escala(self.tons.get(self.a.compas_de(x), (0, True)))
        r, q, _ = _mejor(pesos, bpc, previo, esc)
        return Acorde(x, y, r, q, bpc, pesos)

    def acordes(self) -> list[Acorde]:
        """Acorde por compás, partido en mitades o pulsos si así se explica claramente mejor, con inercia;
        se unen los acordes seguidos iguales."""
        a, u = self.a, self.a.unidad
        estado = {"previo": None}
        res: list[Acorde] = []

        def divisiones(x: float, y: float):
            n = round((y - x) / u)
            if n <= 1:
                return []
            if n >= 4 and n % 2 == 0:
                m = x + (y - x) / 2
                return [(x, m), (m, y)]
            return [(x + k * u, x + (k + 1) * u) for k in range(n)]

        def resolver(x, y, esc):
            pesos, bpc = self.pesos(x, y)
            if sum(pesos) < EPS:
                return [(x, y, -1, "", None, 0.0, pesos)]
            r, q, s = _mejor(pesos, bpc, estado["previo"], esc)
            subs = divisiones(x, y)
            if subs:
                guardado = estado["previo"]
                partes = []
                for x2, y2 in subs:
                    partes += resolver(x2, y2, esc)
                validas = [z for z in partes if z[2] >= 0]
                if validas:
                    media = sum(z[5] * (z[1] - z[0]) for z in validas) / sum(z[1] - z[0] for z in validas)
                    if len({(z[2], z[3]) for z in validas}) > 1 and media - s > UMBRAL_PARTIR:
                        return partes
                estado["previo"] = guardado
            estado["previo"] = (r, q)
            return [(x, y, r, q, bpc, s, pesos)]

        for c in a.compases:
            x, y = a.inicio[c], a.inicio[c] + a.largo[c]
            esc = escala(self.tons.get(c, (0, True)))
            for x2, y2, r, q, bpc, _, pesos in resolver(x, y, esc):
                if r < 0:
                    if res:
                        res[-1].fin = y2
                    continue
                if res and (res[-1].raiz, res[-1].calidad) == (r, q) and abs(res[-1].fin - x2) < EPS:
                    res[-1].fin = y2
                    res[-1].pesos = [p + q2 for p, q2 in zip(res[-1].pesos, pesos)]
                else:
                    res.append(Acorde(x2, y2, r, q, bpc, list(pesos)))
        return res


def _acorde_en(acs: list[Acorde], ts: list[float], t: float) -> int:
    return bisect_right(ts, t + EPS) - 1


# --------------------------------------------------------------------------- datos

def datos(a, mel=None, bajo=None, tonalidad: str | None = None) -> dict:
    """Melodía (línea superior, ligaduras unidas), acompañamiento, bajo, tonalidad por compás y acordes."""
    from herramientas import analisis_oficio as of
    mel_p, _, bajo_p = of.pentagramas(a, mel, bajo)
    notas = _ligadas(a)
    quien = _quien_lleva(a, mel_p)
    # un compás sin notas en el pentagrama que la lleva según el plan: la melodía es la del solista
    con_notas = {(p, a.compas_de(n.t)) for p, ns in notas.items() for n in ns}
    for c, ps in list(quien.items()):
        if not any((p, c) in con_notas for p in ps):
            quien[c] = tuple(mel_p)
    melodia: list[Nt] = []
    for pents in sorted(set(quien.values())):
        cs = {c for c, v in quien.items() if v == pents}
        lin = _linea([n for p in pents for n in notas.get(p, [])])
        melodia += [n for n in lin if a.compas_de(n.t) in cs]
    melodia.sort(key=lambda n: n.t)
    for x, y in zip(melodia, melodia[1:]):
        if x.fin > y.t + EPS:
            x.dur = y.t - x.t
    clave_mel = {(n.pent, round(n.t, 5), n.midi) for n in melodia}
    todas = [n for ns in notas.values() for n in ns]
    armonia = [n for n in todas if (n.pent, round(n.t, 5), n.midi) not in clave_mel]
    linea_bajo = _linea([n for p in bajo_p for n in notas.get(p, [])], alta=False)
    glob = None
    if tonalidad:
        try:
            from herramientas.cifrados import tonalidad as leer_ton
            t = leer_ton(tonalidad)
            glob = (t.tonica, t.mayor)
        except ValueError:
            glob = None
    tons = tonalidades(a, todas, glob)
    arm = Armonia(a, armonia, melodia, linea_bajo, [n for p in bajo_p for n in notas.get(p, [])], tons)
    return {"mel": melodia, "armonia": armonia, "bajo": linea_bajo, "tons": tons, "acordes": arm.acordes(),
            "arm": arm, "acomp": _Ventanas(armonia), "global": glob, "mel_p": mel_p, "bajo_p": bajo_p}


def _fuerte(a, t: float) -> bool:
    c = a.compas_de(t)
    pos = t - a.inicio[c]
    nb = round(a.largo[c] / a.unidad)
    return abs(pos) < EPS or (nb >= 4 and nb % 2 == 0 and abs(pos - a.largo[c] / 2) < EPS)


def _en_pulso(a, t: float) -> bool:
    c = a.compas_de(t)
    x = (t - a.inicio[c]) / a.unidad
    return abs(x - round(x)) < 1e-4


# --------------------------------------------------------------------------- 1. cadencias

def _es_dominante(ac: Acorde, tonica: int) -> bool:
    d = (ac.raiz - tonica) % 12
    return (d == 7 and ac.calidad in ("", "7")) or (d == 11 and ac.disminuido)


def finales_de_frase(a, mel: list[Nt]) -> list[Nt]:
    """Notas que cierran frase: seguidas de un silencio ≥ ½ pulso, la última, o largas: ≥ 2 pulsos y ≥ ¾ del
    compás (la blanca de un vals a medio tema no cierra; la blanca con puntillo, sí)."""
    u = a.unidad
    res = []
    for i, n in enumerate(mel):
        sig = mel[i + 1] if i + 1 < len(mel) else None
        larga = max(2 * u, 0.75 * a.largo[a.compas_de(n.t)])
        if sig is None or n.dur >= larga - EPS or sig.t - n.fin >= u / 2 - EPS:
            res.append(n)
    return res


def _fuertes_del_compas(a, c: int) -> list[float]:
    ini, lar = a.inicio[c], a.largo[c]
    nb = round(lar / a.unidad)
    return [ini] + ([ini + lar / 2] if nb >= 4 and nb % 2 == 0 else [])


def cadencias(a, d: dict) -> list[dict]:
    """Cada cadencia con su compás, su tipo y su fórmula. Candidatas: los tiempos fuertes en que el acorde
    llega a la tónica o a la dominante local en estado fundamental. Los acordes de la llegada y de los
    pulsos que la preceden (hasta dos compases) se reconocen pulso a pulso, para ver el 6/4 y la 7.ª aunque
    el compás entero se lea como un solo acorde. Es cadencia si la melodía cierra frase ahí (nota larga o
    silencio después) o, en la auténtica y la rota, si la melodía llega a una nota del acorde y la
    progresión es cadencial (6/4 o predominante antes de la dominante: Caplin)."""
    arm: Armonia = d["arm"]
    tons = d["tons"]
    u = a.unidad
    if not a.compases:
        return []
    mel = d["mel"]
    mts = [n.t for n in mel]
    finales = {round(n.t, 5) for n in finales_de_frase(a, mel)}
    pulsos_t: list[float] = []
    for c in a.compases:
        nb = max(1, round(a.largo[c] / u))
        pulsos_t += [a.inicio[c] + k * u for k in range(nb)]
    cache: dict[float, Acorde | None] = {}

    def pulso(t: float) -> Acorde | None:
        k = round(t, 5)
        if k not in cache:
            cache[k] = arm.acorde(t, t + u)
        return cache[k]

    res: list[dict] = []
    for c in a.compases:
        for T in _fuertes_del_compas(a, c):
            sig = [x for x in _fuertes_del_compas(a, c) if x > T + EPS]
            fin = sig[0] if sig else a.inicio[c] + a.largo[c]
            lleg = arm.acorde(T, max(fin, T + u))
            if lleg is None or lleg.bajo != lleg.raiz or not (lleg.mayor or lleg.menor):
                continue
            i0 = bisect_left(pulsos_t, T - EPS)
            atras = [pulso(t) for t in reversed(pulsos_t[max(0, i0 - max(2, round(2 * a.largo[c] / u))):i0])]
            atras = [x for x in atras if x is not None]
            if not atras:
                continue
            # la melodía: ¿cierra frase en la llegada (hasta 2 pulsos después) o llega a una nota del acorde?
            j = bisect_left(mts, T - EPS)
            en_llegada = [n for n in mel[j:j + 6] if n.t < min(fin, T + 2 * u + EPS) - EPS]
            cierra = any(round(n.t, 5) in finales for n in en_llegada)
            llega = any(n.t < T + u - EPS and n.midi % 12 in lleg.pcs for n in en_llegada)
            if not (cierra or llega):
                continue
            if (atras[0].raiz, atras[0].calidad) == (lleg.raiz, lleg.calidad) and not cierra:
                continue                      # sin cambio de acorde en la llegada: solo si la melodía cierra
            cad = None
            for ton in [x for x in (tons.get(c), tons.get(c + 1), tons.get(c - 1)) if x]:
                cad = _clasificar(lleg, atras, ton)
                if cad:
                    break
            if not cad or not (cierra or (cad["tipo"] in ("auténtica", "rota") and cad["cadencial"])):
                continue
            if res and res[-1]["compas"] == c:
                continue
            res.append({"compas": c, **cad, "repite": _firma_cadencia(a, mel, mts, T)})
    vistas: set = set()
    for x in res:                             # la cadencia de un pasaje que repite otro (la melodía de los
        f = x["repite"]                       # dos compases anteriores y la llegada) no cuenta otra vez
        x["repite"] = f is not None and f in vistas
        if f is not None:
            vistas.add(f)
    return res


def _firma_cadencia(a, mel: list[Nt], mts: list[float], T: float):
    """La melodía (intervalos y ritmo) de los dos compases anteriores a la llegada y el pulso de la llegada."""
    c = a.compas_de(T)
    i = a.compases.index(c)
    t0 = a.inicio[a.compases[max(0, i - 2)]]
    ns = mel[bisect_left(mts, t0 - EPS):bisect_left(mts, T + a.unidad - EPS)]
    if len(ns) < 3:
        return None
    return tuple((round((n.t - T) * 64), n.midi - ns[-1].midi, round(n.dur * 64)) for n in ns)


def _es_64(x: Acorde, k: int) -> bool:
    return x.raiz == k and x.bajo == (k + 7) % 12 and (x.mayor or x.menor)


def _es_v(x: Acorde, k: int, fundamental: bool = False) -> bool:
    """V o V7 de `k` (en estado fundamental si se pide), o vii° (con cualquier bajo)."""
    g = (x.raiz - k) % 12
    if g == 11 and x.disminuido:
        return True
    return g == 7 and x.calidad in ("", "7") and (not fundamental or x.bajo == x.raiz)


def _tramo(pulsos: list[Acorde], k: int, v_de: int | None = None) -> tuple[list[Acorde], int]:
    """El tramo de dominante hacia atrás desde la llegada: vii° (solo junto a la llegada), V o V7 y, antes,
    el 6/4 cadencial. `v_de`: la raíz de la dominante (por defecto, la de `k`)."""
    dom = (k + 7) % 12 if v_de is None else v_de
    tramo, fase, i = [], "vii", 0
    while i < len(pulsos):
        x = pulsos[i]
        if fase == "vii" and (x.raiz - k) % 12 == 11 and x.disminuido and v_de is None:
            pass
        elif fase in ("vii", "v") and x.raiz == dom and x.calidad in ("", "7"):
            fase = "v"
        elif fase in ("v", "64") and _es_64(x, k):
            fase = "64"
        else:
            break
        tramo.append(x)
        i += 1
    return tramo, i


def _clasificar(lleg: Acorde, pulsos: list[Acorde], ton: tuple[int, bool]) -> dict | None:
    k, mayor = ton
    dom = (k + 7) % 12
    g = (lleg.raiz - k) % 12
    tipo, tramo, antes = None, [], None
    if g == 0 and (lleg.mayor or lleg.menor) and lleg.calidad != "7":
        tramo, i = _tramo(pulsos, k)
        antes = pulsos[i] if i < len(pulsos) else None
        doms = [x for x in tramo if not _es_64(x, k)]
        if doms and (doms[-1].disminuido or any(x.bajo == x.raiz for x in doms if x.raiz == dom)):
            tipo = "auténtica"
        elif not tramo and (pulsos[0].raiz - k) % 12 == 5 and (pulsos[0].mayor or pulsos[0].menor):
            tipo = "plagal"
    elif g == 7 and lleg.calidad in ("", "7"):
        tramo, i = _tramo(pulsos, k, v_de=dom)
        antes = pulsos[i] if i < len(pulsos) else None
        if antes is not None:
            if not mayor and (antes.raiz - k) % 12 == 5 and antes.menor and antes.bajo == (k + 8) % 12                     and not any(_es_64(x, k) for x in tramo):
                tipo = "frigia"
            else:
                tipo = "semicadencia"
            tramo = tramo + [lleg]
    elif g in (8, 9) and _es_v(pulsos[0], k) and (lleg.mayor or lleg.menor) and lleg.bajo == lleg.raiz:
        tipo = "rota"
        tramo, i = _tramo(pulsos, k)
        antes = pulsos[i] if i < len(pulsos) else None
    if tipo is None:
        return None
    seis_cuatro = any(_es_64(x, k) for x in tramo)
    doms = [x for x in tramo if not _es_64(x, k)]
    if tipo in ("frigia", "plagal"):
        dominante = "—"
    elif any((x.raiz - k) % 12 == 11 and x.disminuido for x in doms):
        dominante = "vii°"
    elif any(x.calidad == "7" or x.tiene(k + 5, 0.06) for x in doms):
        dominante = "V7"
    else:
        dominante = "V"
    semitono = bool(tipo not in ("frigia", "plagal") and antes is not None and antes.bajo is not None
                    and antes.bajo in ((dom + 1) % 12, (dom - 1) % 12))
    cadencial = seis_cuatro or semitono or (antes is not None and _predominante(antes, k))
    return {"tipo": tipo, "tonica": k, "mayor": mayor, "seis_cuatro": seis_cuatro, "dominante": dominante,
            "semitono": semitono, "cadencial": cadencial, "formula": formula_txt(tipo, seis_cuatro, dominante, semitono),
            "llegada": llegada_txt(tipo, seis_cuatro, dominante, semitono)}


def _predominante(x: Acorde, k: int) -> bool:
    """ii, IV, iv, ♭VI, napolitana, V/V o vii°/V, o una sexta aumentada (bajo ♭6 con ♯4)."""
    g = (x.raiz - k) % 12
    if g in (2, 5) and not x.calidad == "7":
        return True
    if g == 2 and x.calidad == "7" or g == 6 and x.disminuido or g == 1 and x.calidad == "":
        return True
    if g == 8 and (x.mayor or x.tiene(k + 6)):
        return True
    return x.bajo is not None and (x.bajo - k) % 12 == 8 and x.tiene(k + 6)


def llegada_txt(tipo: str, seis_cuatro: bool, dominante: str, semitono: bool) -> str:
    """La fórmula de llegada sin el destino: cómo se llega a la dominante (6/4, V o V7, bajo por semitono)."""
    if tipo in ("plagal", "frigia"):
        return tipo
    return "–".join((["bajo ♯4/♭6"] if semitono else []) + (["Cad64"] if seis_cuatro else []) + [dominante])


def formula_txt(tipo: str, seis_cuatro: bool, dominante: str, semitono: bool) -> str:
    if tipo in ("plagal", "frigia"):
        return tipo
    partes = []
    if semitono:
        partes.append("bajo ♯4/♭6")
    if seis_cuatro:
        partes.append("Cad64")
    if tipo != "semicadencia":
        partes.append(dominante)
        partes.append("vi" if tipo == "rota" else "I")
    else:
        partes.append(f"{dominante} (SC)")
    return "–".join(partes)


def medir_cadencias(a, d: dict) -> dict:
    todas = cadencias(a, d)
    cads = [x for x in todas if not x["repite"]]
    cuenta = Counter(x["formula"] for x in cads)
    n = len(cads)
    top, ntop = cuenta.most_common(1)[0] if cuenta else ("—", 0)
    probs = [v / n for v in cuenta.values()] if n else []
    lleg = Counter(x["llegada"] for x in cads)
    ltop, nltop = lleg.most_common(1)[0] if lleg else ("—", 0)
    return {"cadencias": todas, "n_cad": n, "n_cad_todas": len(todas), "formula_top": top, "formula_top_pct": _frac(ntop, n),
            "llegada_top": ltop, "llegada_top_pct": _frac(nltop, n), "llegadas_distintas": len(lleg),
            "formulas_distintas": len(cuenta),
            "formula_entropia": -sum(p * math.log2(p) for p in probs) if probs else float("nan"),
            "cad64_pct": _frac(sum(x["seis_cuatro"] for x in cads), n),
            "autentica_pct": _frac(sum(x["tipo"] == "auténtica" for x in cads), n)}


# --------------------------------------------------------------------------- 2. apoyaturas

def apoyaturas(a, d: dict) -> dict:
    """Disonancias acentuadas de la melodía: nota atacada en tiempo fuerte, ajena al acorde y a lo que
    suena en el acompañamiento, que resuelve por grado (1–2 semitonos) en la nota siguiente, consonante.
    Retardo si la nota se prepara (la misma altura justo antes); nota de paso acentuada si se llega por
    grado en el mismo sentido en que resuelve; apoyatura si no."""
    mel, acs = d["mel"], d["acordes"]
    ts = [x.t for x in acs]
    va = d["acomp"]
    u = a.unidad
    cuenta = Counter()
    donde: dict[str, list[int]] = defaultdict(list)
    n_fuertes = 0

    def suena(t: float) -> set[int]:
        return {n.midi % 12 for n in va.en(t, t + EPS * 10)}

    n_largas = 0
    for i, n in enumerate(mel):
        if not _fuerte(a, n.t):
            continue
        acomp = suena(n.t)
        if not acomp:
            continue
        n_fuertes += 1
        n_largas += n.dur >= u - EPS
        j = _acorde_en(acs, ts, n.t)
        if j < 0:
            continue
        ac = acs[j]
        pc = n.midi % 12
        if pc in acomp or pc in ac.pcs:
            continue
        sig = mel[i + 1] if i + 1 < len(mel) else None
        if sig is None or sig.t - n.fin > u / 2 + EPS or not 1 <= abs(sig.midi - n.midi) <= 2:
            continue
        k = _acorde_en(acs, ts, sig.t)
        destino = (acs[k].pcs if k >= 0 else set()) | suena(sig.t)
        if sig.midi % 12 not in destino:
            continue
        ant = mel[i - 1] if i > 0 and n.t - mel[i - 1].fin < u / 2 + EPS else None
        res_dir = sig.midi - n.midi
        if ant is not None and ant.midi == n.midi:
            clase = "retardo"
        elif ant is not None and 1 <= abs(n.midi - ant.midi) <= 2 and (n.midi - ant.midi) * res_dir > 0:
            clase = "paso"
        else:
            clase = "apoyatura"
        cuenta[clase] += 1
        if n.dur >= u - EPS and clase != "paso":
            cuenta["larga"] += 1
        donde[clase].append(a.compas_de(n.t))
    return {"n_fuertes": n_fuertes, "apoyaturas": cuenta["apoyatura"], "retardos": cuenta["retardo"],
            "pasos_acentuados": cuenta["paso"],
            "apoy": _frac(cuenta["apoyatura"] + cuenta["retardo"], n_fuertes),
            "disonancias": _frac(cuenta["apoyatura"] + cuenta["retardo"] + cuenta["paso"], n_fuertes),
            "n_fuertes_largas": n_largas, "apoy_largas": _frac(cuenta["larga"], n_largas),
            "apoy_compases": sorted(set(donde["apoyatura"] + donde["retardo"]))}


# --------------------------------------------------------------------------- 3. cromatismo

DIAT_MAYOR = {0: {"", "maj7"}, 2: {"m", "m7"}, 4: {"m", "m7"}, 5: {"", "maj7"}, 7: {"", "7"},
              9: {"m", "m7"}, 11: {"dim", "m7b5"}}
DIAT_MENOR = {0: {"m", "m7"}, 2: {"dim", "m7b5"}, 3: {"", "maj7", "aug"}, 5: {"m", "m7"}, 7: {"", "7", "m"},
              8: {"", "maj7"}, 10: {""}, 11: {"dim", "dim7"}}


def clase_cromatica(ac: Acorde, ton: tuple[int, bool]) -> str | None:
    """None si el acorde es diatónico en la tonalidad local; si no: «sexta aumentada», «napolitana»,
    «secundaria» (dominante o sensible de un grado diatónico), «préstamo» u «otro»."""
    k, mayor = ton
    g = (ac.raiz - k) % 12
    diat = DIAT_MAYOR if mayor else DIAT_MENOR
    if ac.bajo is not None and (ac.bajo - k) % 12 == 8 and ac.tiene(k + 6, 0.06) and ac.tiene(k, 0.04):
        return "sexta aumentada"
    if ac.calidad in diat.get(g, set()):
        return None
    if ac.raiz == k and ac.bajo == (k + 7) % 12:
        return None                                          # 6/4 cadencial
    if g == 1 and ac.calidad == "":
        return "napolitana"
    raices = {r for r, qs in diat.items() if qs & {"", "m", "maj7", "m7"}} - {0}
    if ac.calidad in ("", "7") and (g + 5) % 12 in raices:
        return "secundaria"
    if ac.disminuido and (g + 1) % 12 in raices:
        return "secundaria"
    if mayor:
        if (g, ac.calidad) in {(5, "m"), (5, "m7"), (8, ""), (8, "maj7"), (3, ""), (10, ""), (2, "dim"),
                               (2, "m7b5"), (11, "dim7"), (0, "m"), (7, "m")}:
            return "préstamo"
    else:
        if (g, ac.calidad) in {(0, ""), (5, ""), (5, "7"), (2, "m"), (9, "dim"), (9, "m7b5")}:
            return "préstamo"
    return "otro"


def cromatismo(a, d: dict) -> dict:
    """Acordes cromáticos (cambios de acorde de ≥ 1 pulso fuera de la tonalidad local) y notas cromáticas
    de la melodía (ajenas a la escala local —en menor, natural, armónica y melódica— que llegan o salen
    por semitono), por cada 16 compases."""
    tons = d["tons"]
    u = a.unidad
    clases = Counter()
    compases_crom: set[int] = set()
    t_total = t_prim = 0.0
    for ac in d["acordes"]:
        if ac.fin - ac.t < u - EPS:
            continue
        c = a.compas_de(ac.t)
        ton = tons.get(c)
        if not ton:
            continue
        k = clase_cromatica(ac, ton)
        if k:
            clases[k] += 1
            compases_crom.add(c)
        g = (ac.raiz - ton[0]) % 12
        t_total += ac.fin - ac.t
        if (g in (0, 5) and (ac.mayor or ac.menor) and ac.calidad != "7") or (g == 7 and ac.calidad in ("", "7")):
            t_prim += ac.fin - ac.t
    mel = d["mel"]
    notas_crom = 0
    for i, n in enumerate(mel):
        ton = tons.get(a.compas_de(n.t))
        if not ton or n.midi % 12 in escala(ton):
            continue
        ant = mel[i - 1] if i > 0 else None
        sig = mel[i + 1] if i + 1 < len(mel) else None
        if (ant and abs(n.midi - ant.midi) == 1) or (sig and abs(sig.midi - n.midi) == 1):
            notas_crom += 1
            compases_crom.add(a.compas_de(n.t))
    ncomp = len(a.compases)
    f = 16 / ncomp if ncomp else float("nan")
    acordes_crom = sum(clases.values())
    # el tramo diatónico más largo (compases seguidos sin acorde ni nota cromática)
    largo, run, ini, mejor_ini = 0, 0, None, None
    for c in a.compases:
        if c in compases_crom:
            run, ini = 0, None
        else:
            run += 1
            ini = c if ini is None else ini
            if run > largo:
                largo, mejor_ini = run, ini
    return {"primarios": _frac(t_prim, t_total), "crom_acordes_16": acordes_crom * f, "crom_notas_16": notas_crom * f,
            "crom_16": (acordes_crom + notas_crom) * f, "crom_clases": dict(clases),
            "crom_tipos": len(clases), "diatonico_max": largo,
            "diatonico_tramo": (mejor_ini, mejor_ini + largo - 1) if mejor_ini is not None else None}


# --------------------------------------------------------------------------- 4. piano cambiante

def figura_piano(a, mel=None, compases: tuple[int, int] | None = None) -> tuple[float | None, float | None]:
    """Compases que dura de media la figura del acompañamiento antes de cambiar: la de
    `analisis_economia.Economia.figura_piano` (los ataques del compás, idénticos) y una tolerante (la figura
    sigue si los ataques de dos compases seguidos comparten ≥ ⅔ de su unión: una nota de paso no la cambia)."""
    from herramientas.analisis_economia import Economia
    try:
        e = Economia(a, mel=mel, minutos=1.0)
    except Exception:
        return None, None
    if compases:
        e.cs = [c for c in e.cs if compases[0] <= c <= compases[1]]
    if not e.acomp or not e.cs:
        return None, None
    estricta = e.figura_piano()
    pat: dict[int, set] = defaultdict(set)
    for p in e.acomp:
        for x in e.notas.get(p, []):
            c = a.compas_de(x.t)
            pat[c].add(round((x.t - a.inicio[c]) * 96))
    tir, run = [], 1
    for x, y in zip(e.cs, e.cs[1:]):
        px, py = pat[x], pat[y]
        if px and py and len(px & py) >= 2 / 3 * len(px | py):
            run += 1
        else:
            tir.append(run)
            run = 1
    tir.append(run)
    return estricta, statistics.mean(tir)


# --------------------------------------------------------------------------- 5. salto de manual

def saltos(a, d: dict) -> dict:
    """Saltos de 4.ª a 6.ª (5–9 semitonos) de la melodía dentro de la frase, por clase:
    - **de manual** (el del pastiche, `teoria-melodia.md` §3.3): llega a una nota más larga que la de
      partida, de ≥ 1 pulso y acentuada, por el metro (tiempo fuerte) o por su duración (≥ 2 pulsos: la
      blanca del vals en el 2.º tiempo); `manual_relleno`, los que además vuelven enseguida por grado en
      sentido contrario; `manual_estricto`, los de tiempo fuerte con relleno;
    - **ligero** (el del maestro): llega fuera del pulso o a una nota no más larga que la de partida."""
    mel = d["mel"]
    u = a.unidad
    n_saltos = manual = relleno = estricto = ligero = 0
    compases: list[int] = []
    for i in range(1, len(mel)):
        x, y = mel[i - 1], mel[i]
        if y.t - x.fin > u / 2 + EPS:
            continue
        iv = y.midi - x.midi
        if not 5 <= abs(iv) <= 9:
            continue
        n_saltos += 1
        fuerte = _fuerte(a, y.t)
        larga = y.dur > x.dur + EPS and y.dur >= u - EPS
        if larga and (fuerte or y.dur >= 2 * u - EPS):
            manual += 1
            compases.append(a.compas_de(y.t))
            z = mel[i + 1] if i + 1 < len(mel) else None
            if z is not None and z.t - y.fin <= u / 2 + EPS and 1 <= abs(z.midi - y.midi) <= 2                     and (z.midi - y.midi) * iv < 0:
                relleno += 1
                estricto += fuerte
        if not _en_pulso(a, y.t) or y.dur <= x.dur + EPS:
            ligero += 1
    ncomp = len(a.compases)
    return {"n_saltos": n_saltos, "saltos_manual": manual, "manual": _frac(manual, n_saltos),
            "manual_relleno": _frac(relleno, n_saltos), "manual_estricto": _frac(estricto, n_saltos),
            "ligero": _frac(ligero, n_saltos),
            "manual_16": manual * 16 / ncomp if ncomp else float("nan"), "manual_compases": compases}


# --------------------------------------------------------------------------- todo

def medir(a, mel=None, bajo=None, tonalidad: str | None = None, compases: tuple[int, int] | None = None) -> dict:
    """Todas las medidas (para el aviso y para la calibración). `compases`, un tramo (a, b) para medir
    solo un fragmento (los pares con el pastiche); la tonalidad y los acordes se calculan en la obra
    entera."""
    if tonalidad is None:
        tonalidad = a.plan.get("obra", {}).get("tonalidad")
    d = datos(a, mel, bajo, tonalidad)
    if compases:
        c0, c1 = compases
        dentro = lambda t: c0 <= a.compas_de(t) <= c1  # noqa: E731
        d = dict(d, mel=[n for n in d["mel"] if dentro(n.t)], acordes=[x for x in d["acordes"] if dentro(x.t)])
        sub = _Sub(a, c0, c1)
    else:
        sub = a
    r: dict = {}
    r.update(medir_cadencias(sub, d))
    r.update(apoyaturas(sub, d))
    r.update(cromatismo(sub, d))
    r.update(saltos(sub, d))
    r["figura_piano"], r["figura_tolerante"] = figura_piano(a, d["mel_p"], compases)
    r["n_compases"] = len(sub.compases)
    r["textura"] = textura(a)
    r["tonalidades"] = _resumen_tonalidades(d["tons"])
    return r


def textura(a) -> str:
    """«cuerda-piano» (un solista con piano), «piano» (piano solo) o «conjunto» (sin piano: cuarteto,
    orquesta). La figura del acompañamiento se calibra por textura: en piano solo es la m.i."""
    con_notas = [p for p in a.partes if p.notas]
    piano = any(p.instrumento == "piano" for p in con_notas)
    otros = any(p.instrumento != "piano" for p in con_notas)
    return "cuerda-piano" if piano and otros else ("piano" if piano else "conjunto")


class _Sub:
    """Vista de un tramo de compases de `a` (para medir los fragmentos de los pastiches)."""

    def __init__(self, a, c0: int, c1: int):
        self._a = a
        self.compases = [c for c in a.compases if c0 <= c <= c1]

    def __getattr__(self, k):
        return getattr(self._a, k)


def _resumen_tonalidades(tons: dict[int, tuple[int, bool]]) -> str:
    res, prev, ini = [], None, None
    for c in sorted(tons):
        if tons[c] != prev:
            if prev is not None:
                res.append((ini, c - 1, prev))
            prev, ini = tons[c], c
    if prev is not None:
        res.append((ini, max(tons), prev))
    return "; ".join(f"{NOMBRES[k]}{'' if m else 'm'} {x}–{y}" for x, y, (k, m) in res)


# --------------------------------------------------------------------------- avisos

def umbrales(estilo: str, caracter: str, textura_: str | None = None) -> dict:
    u = dict(UMBRALES.get(estilo, UMBRALES["romantico"]).get(caracter, UMBRALES["romantico"]["lento"]))
    u["figura_min"] = FIGURA_MIN.get(textura_ or "cuerda-piano", FIGURA_MIN["cuerda-piano"])
    return u


def evaluar(r: dict, estilo: str, caracter: str, u: dict | None = None) -> dict[str, list[str]]:
    """{aviso: [razones]} con los avisos que dispara `r` (las medidas de `medir`). Lo usan el
    analizador y la calibración, para que las tasas de aviso sean las del analizador."""
    u = u or umbrales(estilo, caracter, r.get("textura"))
    res: dict[str, list[str]] = {}
    if r.get("n_cad", 0) >= MIN_CADENCIAS and _ok(r.get("formula_top_pct")) and r["formula_top_pct"] > u["formula_max"]:
        res["cadencia de fórmula"] = [
            f"{round(r['formula_top_pct'] * r['n_cad'])} de {r['n_cad']} cadencias llegan por {r['formula_top']} "
            f"({100 * r['formula_top_pct']:.0f} %; banda del maestro ≤ {100 * u['formula_max']:.0f} %)"]
    if (u["apoy_min"] is not None and r.get("n_fuertes", 0) >= max(MIN_FUERTES, u["apoy_n"]) and _ok(r.get("apoy"))
            and r["apoy"] < u["apoy_min"]):
        res["sin apoyaturas"] = [
            f"apoyaturas y retardos en el {100 * r['apoy']:.1f} % de las notas de la melodía en tiempo fuerte "
            f"({r['apoyaturas'] + r['retardos']} de {r['n_fuertes']}; banda del maestro ≥ {100 * u['apoy_min']:.1f} %)"]
    if r.get("n_compases", 0) >= MIN_COMPASES and _ok(r.get("crom_16")):
        if r["crom_16"] < u["crom_min"]:
            res["diatonismo plano"] = [
                f"{r['crom_16']:.1f} sucesos cromáticos por cada 16 compases ({r['crom_acordes_16']:.1f} acordes y "
                f"{r['crom_notas_16']:.1f} notas de la melodía; banda del maestro ≥ {u['crom_min']:.1f})"]
        elif r["crom_16"] > u["crom_max"]:
            res["cromatismo de catálogo"] = [
                f"{r['crom_16']:.1f} sucesos cromáticos por cada 16 compases ({r['crom_acordes_16']:.1f} acordes y "
                f"{r['crom_notas_16']:.1f} notas de la melodía; banda del maestro ≤ {u['crom_max']:.1f})"]
    if r.get("n_compases", 0) >= MIN_COMPASES and _ok(r.get("figura_tolerante")) and r["figura_tolerante"] < u["figura_min"]:
        res["piano cambiante"] = [
            f"la figura del acompañamiento dura de media {r['figura_tolerante']:.1f} compases antes de cambiar "
            f"(banda del maestro, {r.get('textura') or 'cuerda-piano'}: ≥ {u['figura_min']:.1f})"]
    if r.get("n_saltos", 0) >= MIN_SALTOS and _ok(r.get("manual")) and r["manual"] > u["manual_max"]:
        res["salto de manual"] = [
            f"{r['saltos_manual']} de {r['n_saltos']} saltos de 4.ª a 6.ª de la melodía ({100 * r['manual']:.0f} %) "
            f"caen sobre una nota larga y acentuada (en tiempo fuerte o de dos pulsos o más), más larga que la de "
            f"partida (banda del maestro ≤ {100 * u['manual_max']:.0f} %)"]
    return res


def _caracter(a) -> str:
    from herramientas import analisis_global as gl
    _, negras = gl.negras_por_minuto(a, None)
    return gl.caracter(negras)


def _pct(x, dec: int = 0) -> str:
    return f"{100 * x:.{dec}f} %" if _ok(x) else "—"


def _num(x, dec: int = 1) -> str:
    return f"{x:.{dec}f}" if _ok(x) else "—"


def comprobar(a, caracter: str | None = None, estilo: str | None = None) -> None:
    """Añade los avisos de gramática local y su tabla a `a` (analisis_musical.Analisis)."""
    if len(a.compases) < 16:
        return
    r = medir(a)
    caracter = caracter or _caracter(a)
    estilo = estilo or estilo_de(a.plan.get("obra", {}).get("estilo"))
    u = umbrales(estilo, caracter, r["textura"])
    cads = r["cadencias"]
    cuenta = Counter(x["formula"] for x in cads)
    tabla = ["## Gramática local", "",
             f"Estilo **{estilo}**, carácter **{'rápido' if caracter == 'rapido' else 'lento'}**. Bandas del maestro: "
             f"`docs/investigacion/calibracion-gramatica.md`. Tonalidad estimada por compás: {r['tonalidades']}.", "",
             "| Medida | Obra | Banda del maestro |", "|---|---:|---|",
             f"| Cadencias: la fórmula más frecuente | {_pct(r['formula_top_pct'])} de {r['n_cad']} "
             f"({r['formula_top']}) | ≤ {_pct(u['formula_max'])} |",
             f"| Fórmulas distintas · con 6/4 cadencial | {r['formulas_distintas']} · {_pct(r['cad64_pct'])} | — |",
             f"| Apoyaturas y retardos (de las notas de la melodía en tiempo fuerte) | {_pct(r['apoy'], 1)} de "
             f"{r['n_fuertes']} | " + (f"≥ {_pct(u['apoy_min'], 1)} (con ≥ {u['apoy_n']} notas)" if u['apoy_min'] is not None
                                   else "— (el barroco no se mide)") + " |",
             f"| Disonancias acentuadas con la nota de paso acentuada | {_pct(r['disonancias'], 1)} | — |",
             f"| Sucesos cromáticos por cada 16 c. (acordes + notas de la melodía) | {_num(r['crom_16'])} "
             f"({_num(r['crom_acordes_16'])} + {_num(r['crom_notas_16'])}) | {_num(u['crom_min'])}–{_num(u['crom_max'])} |",
             f"| Acordes cromáticos por clase | "
             f"{', '.join(f'{k} {v}' for k, v in sorted(r['crom_clases'].items(), key=lambda kv: -kv[1])) or '—'} | — |",
             f"| Tramo diatónico más largo | {r['diatonico_max']} c."
             + (f" (c. {r['diatonico_tramo'][0]}–{r['diatonico_tramo'][1]})" if r["diatonico_tramo"] else "") + " | — |",
             f"| Figura del acompañamiento ({r['textura']}): compases que dura, tolerante · idéntica | "
             f"{_num(r['figura_tolerante'])} · {_num(r['figura_piano'])} | ≥ {_num(u['figura_min'])} · — |",
             f"| Saltos de 4.ª a 6.ª de manual (a nota larga y acentuada) · ligeros | "
             f"{_pct(r['manual'])} · {_pct(r['ligero'])} de {r['n_saltos']} | ≤ {_pct(u['manual_max'])} · — |"]
    if cads:
        tabla += ["", "Cadencias: " + "; ".join(f"c. {x['compas']} {x['formula']} ({NOMBRES[x['tonica']]}"
                                                f"{'' if x['mayor'] else 'm'})" for x in cads) + "."]
    a.tablas.append("\n".join(tabla) + "\n")

    av = evaluar(r, estilo, caracter, u)
    if "cadencia de fórmula" in av:
        cs = [x["compas"] for x in cads if x["formula"] == r["formula_top"]]
        a.aviso("cadencia de fórmula", "Las cadencias llegan casi todas por la misma fórmula: "
                + "; ".join(av["cadencia de fórmula"]) + ". Gradúa las llegadas: guarda el 6/4 "
                "cadencial para la cadencia importante y llega a las otras por V o V7 directo, por un vii°7, con el "
                "bajo por semitono (♯4–5 o ♭6–5), con una rota que se rehace o con una semicadencia.", cs)
    if "sin apoyaturas" in av:
        a.aviso("sin apoyaturas", "La melodía casi nunca se apoya en una disonancia: "
                + "; ".join(av["sin apoyaturas"]) + ". El tiempo 1 cae casi siempre en nota del acorde. Una apoyatura "
                "o un retardo en la nota larga de la frase (4–3, 9–8, ♭6–5) es la firma del canto romántico.", [])
    if "diatonismo plano" in av:
        tr = r["diatonico_tramo"]
        a.aviso("diatonismo plano", "La armonía casi no sale de la escala: " + "; ".join(av["diatonismo plano"])
                + (f"; el tramo más largo sin nada cromático, c. {tr[0]}–{tr[1]}" if tr else "")
                + ". Una dominante secundaria hacia la cadencia, un préstamo del modo menor o una nota cromática de "
                  "paso en el tema dan color sin cambiar la forma.", list(range(tr[0], tr[1] + 1)) if tr else [])
    if "cromatismo de catálogo" in av:
        a.aviso("cromatismo de catálogo", "Demasiado vocabulario cromático: " + "; ".join(av["cromatismo de catálogo"])
                + ". El maestro coloca el acorde especial en un sitio (la cadencia, el clímax); repartido por todas "
                  "partes deja de oírse.", [])
    if "piano cambiante" in av:
        a.aviso("piano cambiante", "El piano cambia de figura con demasiada frecuencia: " + "; ".join(av["piano cambiante"])
                + ". Fija una figura de acompañamiento por sección y cambia el bajo o la armonía, no la textura; el "
                  "cambio de figura se coloca en las costuras.", [])
    if "salto de manual" in av:
        a.aviso("salto de manual", "La melodía salta como en los manuales: " + "; ".join(av["salto de manual"])
                + ". El salto del maestro es más amplio (5.ª, 6.ª u 8.ª), llega "
                  "fuera del pulso sobre una nota breve y vuelve al centro; guarda el salto expresivo a la nota larga "
                  "para un solo sitio.", r["manual_compases"])
