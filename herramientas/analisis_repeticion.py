"""Repetición frente a los maestros: medidas **informativas** (sin avisos) de cuánto y dónde repite la obra.

Salen del estudio `docs/investigacion/repeticion-frente-a-maestros.md` (16-12-2026, propuesta 4): en lo lento
repetíamos la melodía de frases enteras más literal que los maestros y, para compensarlo, cambiábamos lo de debajo;
el maestro sostiene el acompañamiento y deja que la melodía cambie de verdad desde el 2.º–4.º compás. Cada medida va
con el **percentil** de la obra entre los maestros de su carácter (lento / rápido; en lo lento, también la mediana
de los líricos), con las distribuciones de `calibrar_repeticion.py` (`repertorio/perfiles/repeticion-maestros.json`;
tablas en `docs/investigacion/calibracion-repeticion.md`). **No hay avisos**: qué regla cambiar se decide tras el
examen fijo (m31).

Las medidas:
1. **La 2.ª frase frente a la 1.ª** (8 + 8 desde el primer compás con melodía): % de compases de melodía literales
   en la 2.ª frase, y por separado en sus c. 1–4 y 5–8; % de patrón de acompañamiento igual.
2. **El regreso del tema medido en 8 compases desde la cabeza** (los dos primeros compases del tema reconocibles,
   a ≥ 12 compases del tema): % literal en los 8, en los c. 1–4 y en los c. 5–8, y la distancia media de los
   compases de melodía que cambian (0, igual; 1, todo distinto). Corrige el sesgo de medir solo el tramo que
   coincide (ver `analisis_economia.Economia.tema`).
3. **Qué capa cambia en cada regreso** (melodía, bajo, armonía, figura del piano, registro: igual o cambia) y la
   configuración: «melodía literal y algo nuevo debajo», «melodía variada sobre lo mismo», etc.
4. **Ecos cortos**: % de compases que repiten o varían el anterior (la idea que se repite o se secuencia).
5. **El patrón del acompañamiento conservado** bajo la 2.ª frase, los regresos y las repeticiones inmediatas.

**Lectura** (la del estudio, que reutilizaba `Pieza` de `docs/investigacion/metodo-2-1/capas_m21.py`; aquí se
lee directamente de los eventos, sin depender de `docs/`):
- la melodía es **siempre el pentagrama del solista** (el primero con notas en el compás; sin solista, la m.d.);
  si el piano canta el tema, ese compás no cuenta como melodía;
- el bajo es el estructural: la nota más grave que suena al empezar cada medio compás (o compás);
- la armonía, las clases de altura de cada medio compás sin la melodía (la misma si Jaccard ≥ 0,6);
- el patrón del acompañamiento, los ataques (posición y número de notas) de lo que no es melodía.

**Clase de un compás de melodía frente a otro** (como `analisis_economia.clasificar`): *literal* (mismas alturas y
ritmo; también a la octava), *transportado* (mismos intervalos y ritmo), *variado* (mismo ritmo y contorno, o
alturas parecidas: SequenceMatcher ≥ 0,75 con ≥ 3 notas), *ritmo* (solo el ritmo) y *nuevo*. Los tres primeros son
«reconocibles». En cada repetición o regreso, una capa **cambia** si conserva menos de la mitad de sus compases; el
registro, si la melodía se mueve ≥ 7 semitonos.
"""
from __future__ import annotations

import json
import math
import statistics
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DISTRIBUCIONES = RAIZ / "repertorio" / "perfiles" / "repeticion-maestros.json"
Q = 48                       # cuantización: 1/48 de redonda (la de capas_m21)
MIN_COMPASES = 16            # por debajo no hay 2.ª frase que medir
LARGO_FRASE = 8              # compases de la frase y de la ventana del regreso del tema
DISTANCIA_REGRESO = 12       # compases mínimos entre un tramo y su original para ser regreso
LITERAL = 0.8                # melodía «literal» en la configuración de un regreso (≥ 80 % de compases literales)
CAMBIA = 0.5                 # una capa cambia si conserva menos de la mitad de sus compases
REGISTRO = 7                 # semitonos de desplazamiento medio de la melodía que cuentan como cambio de registro
RECONOCIBLE = {"lit", "oct", "tra", "var"}

CONFIGURACIONES = {
    "copia": "copia (nada cambia debajo)",
    "literal-nuevo": "melodía literal y algo nuevo debajo",
    "variada-quieta": "melodía variada sobre lo mismo",
    "variada-nuevo": "melodía variada y algo nuevo debajo",
}


# --------------------------------------------------------------------------- lectura

class _Nota:
    __slots__ = ("p", "c", "pos", "t", "midi", "dur")

    def __init__(self, p, c, pos, t, midi, dur):
        self.p, self.c, self.pos, self.t, self.midi, self.dur = p, c, pos, t, midi, dur

    @property
    def fin(self) -> float:
        return self.t + self.dur


def _q(x: float) -> int:
    return int(round(x * Q))


class Lectura:
    """Notas por compás y pentagrama, leídas de los eventos del extractor como `capas_m21.Pieza`: la anacrusa
    (posición negativa) va a un compás propio (el anterior), sin notas de adorno y sin notas repetidas en el mismo
    pentagrama, instante y altura."""

    def __init__(self, eventos, mel: list[str], bajo: list[str], pulso: float):
        self.mel_p, self.bajo_p, self.pulso = list(mel), list(bajo), pulso
        self.inicio: dict[int, float] = {}
        self.largo: dict[int, float] = {}
        anac: dict[int, list[float]] = {}
        pend, vistos, notas = [], set(), []
        for e in eventos:
            comp, pos, lc, t = int(e.compas), float(e.pos), float(e.long_compas), float(e.t)
            if pos < -1e-9:
                anac.setdefault(comp - 1, []).append(t)
                comp -= 1
                pos = None
            if e.tipo in ("nota", "silencio", "multi") and pos is not None:
                self.inicio.setdefault(comp, round(t - pos, 6))
                self.largo.setdefault(comp, lc)
            if e.gracia or e.tipo != "nota":
                continue
            midi, dur = int(e.valores[0]), float(e.valores[4])
            clave = (e.pentagrama, round(t, 6), midi)
            if clave in vistos:
                continue
            vistos.add(clave)
            n = _Nota(e.pentagrama, comp, pos, t, midi, dur)
            notas.append(n)
            if pos is None:
                pend.append(n)
        for k, ts in anac.items():
            if k not in self.inicio and k + 1 in self.inicio:
                self.inicio[k] = round(min(ts), 6)
                self.largo[k] = round(self.inicio[k + 1] - self.inicio[k], 6)
        for n in pend:
            n.pos = n.t - self.inicio.get(n.c, n.t)
        self.compases = sorted(self.inicio)
        por_c: dict[int, dict[str, list]] = defaultdict(lambda: defaultdict(list))
        for n in notas:
            por_c[n.c][n.p].append(n)
        self.por_c = por_c
        # la melodía: el solista, siempre (el primero de sus pentagramas con notas en el compás)
        self.portador = {c: next((m for m in self.mel_p if por_c[c].get(m)), None) for c in self.compases}

    def tope(self, c: int, p: str, alta: bool = True) -> list[tuple[int, int, int]]:
        """Línea monofónica de un pentagrama en un compás: [(posición, duración, midi)] en 1/48 de redonda."""
        por_t = defaultdict(list)
        for n in self.por_c[c].get(p, []):
            por_t[_q(n.pos)].append(n)
        out, fin_c = [], _q(self.largo[c])
        for k in sorted(por_t):
            n = (max if alta else min)(por_t[k], key=lambda x: x.midi)
            out.append([k, min(_q(n.dur), fin_c - k), n.midi])
        for x, y in zip(out, out[1:]):
            x[1] = min(x[1], y[0] - x[0])
        return [tuple(x) for x in out]

    def mel(self, c: int):
        p = self.portador.get(c)
        return self.tope(c, p) if p else []

    def textura(self, c: int):
        """Patrón del acompañamiento: por pentagrama que no lleva la melodía, los ataques (posición, n.º de notas)."""
        port = self.portador.get(c)
        return tuple((p, tuple(sorted(Counter(_q(n.pos) for n in self.por_c[c][p]).items())))
                     for p in sorted(self.por_c[c]) if p != port)

    def unidades(self, c: int) -> list[tuple[float, float]]:
        """Dos mitades si el compás tiene un número par de pulsos ≥ 4; si no, el compás entero
        (como `analisis_oficio.unidades`)."""
        t0, lc = self.inicio[c], self.largo[c]
        k = max(1, int(round(lc / self.pulso)))
        if k >= 4 and k % 2 == 0:
            return [(t0, t0 + lc / 2), (t0 + lc / 2, t0 + lc)]
        return [(t0, t0 + lc)]

    def _notas_unidad(self, c: int, pents: set[str]):
        i = self.compases.index(c)
        ns = [n for k, ps in self.por_c[c].items() if k in pents for n in ps]
        if i:
            cp = self.compases[i - 1]
            ns += [n for k, ps in self.por_c[cp].items() if k in pents for n in ps if n.fin > self.inicio[c] + 1e-6]
        return ns

    def bajo_pulso(self, c: int, tr: int = 0):
        """El bajo estructural: la nota más grave que suena al empezar cada unidad, sin mirar la figuración."""
        ns = (self._notas_unidad(c, set(self.bajo_p))
              or self._notas_unidad(c, {k for k in self.por_c[c] if k not in self.mel_p}))
        out = []
        for u0, u1 in self.unidades(c):
            son = [n.midi for n in ns if n.t < u1 - 1e-6 and n.fin > u0 + 1e-6]
            out.append(min(son) + tr if son else None)
        return tuple(out)

    def armonia(self, c: int, tr: int = 0):
        """Clases de altura de cada unidad, sin la melodía."""
        ns = self._notas_unidad(c, {k for k in self.por_c[c] if k not in self.mel_p})
        return tuple(frozenset((n.midi + tr) % 12 for n in ns if n.t < u1 - 1e-6 and n.fin > u0 + 1e-6)
                     for u0, u1 in self.unidades(c))

    def acomp_exacto(self, c: int):
        return tuple(sorted((k, _q(n.pos), _q(n.dur), n.midi) for k, ps in self.por_c[c].items()
                            if k not in self.mel_p for n in ps))


# --------------------------------------------------------------------------- clases

def _rit(m):
    return tuple((a, b) for a, b, _ in m)


def _alt(m):
    return tuple(x for _, _, x in m)


def _cont(m):
    a = _alt(m)
    return tuple((y > x) - (y < x) for x, y in zip(a, a[1:]))


def ratio(a, b) -> float:
    if not a and not b:
        return 1.0
    return SequenceMatcher(None, a, b, autojunk=False).ratio()


def clase(m1, m2) -> str | None:
    """Clase del compás de melodía m1 frente a m2 ([(pos, dur, midi)]): lit, oct, tra, var, rit, nue (None si
    alguno calla)."""
    if not m1 or not m2:
        return None
    r1, r2 = _rit(m1), _rit(m2)
    a1, a2 = _alt(m1), _alt(m2)
    if r1 == r2:
        if a1 == a2:
            return "lit"
        d = a1[0] - a2[0]
        if all(x - y == d for x, y in zip(a1, a2)):
            return "oct" if d % 12 == 0 else "tra"
        if _cont(m1) == _cont(m2):
            return "var"
    if len(a1) >= 3 and abs(len(a1) - len(a2)) <= max(len(a1), len(a2)) * 0.6 and ratio(a1, a2) >= 0.75:
        return "var"
    if r1 == r2:
        return "rit"
    return "nue"


def misma_armonia(a, b) -> bool:
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if not x and not y:
            continue
        if not x or not y or len(x & y) / len(x | y) < 0.6:
            return False
    return True


def _media(xs):
    xs = [x for x in xs if x is not None and not (isinstance(x, float) and math.isnan(x))]
    return statistics.mean(xs) if xs else None


def configuracion(r: dict) -> str:
    """La configuración de un regreso o repetición: qué cambia (`CONFIGURACIONES`)."""
    debajo = (r["bajo_pulso"] < CAMBIA or r["armonia"] < CAMBIA or r["textura"] < CAMBIA
              or r["registro"] >= REGISTRO)
    if r["mel_lit"] >= LITERAL:
        return "literal-nuevo" if debajo else "copia"
    return "variada-quieta" if r["bajo_pulso"] >= CAMBIA and r["textura"] >= CAMBIA else "variada-nuevo"


# --------------------------------------------------------------------------- medida

class _Medida:
    def __init__(self, lec: Lectura):
        self.p = lec
        self.cs = lec.compases
        cs = self.cs
        self.M = {c: lec.mel(c) for c in cs}
        self.BP = {c: lec.bajo_pulso(c) for c in cs}
        self.H = {c: lec.armonia(c) for c in cs}
        self.T = {c: lec.textura(c) for c in cs}
        self.X = {c: lec.acomp_exacto(c) for c in cs}

    def comparar(self, xs, ys, cl) -> dict:
        """El tramo xs frente a su original ys (clases de melodía cl): qué parte conserva cada capa."""
        M, p = self.M, self.p
        L = len(xs)
        llenos = [k for k in cl if k is not None]
        tr = 0
        for x, y, k in zip(xs, ys, cl):
            if k in ("tra", "oct"):
                tr = M[x][0][2] - M[y][0][2]
                break
        bp = sum(self.BP[x] == tuple(None if m is None else m + tr for m in self.BP[y]) for x, y in zip(xs, ys)) / L
        arm = sum(misma_armonia(self.H[x], p.armonia(y, tr % 12)) for x, y in zip(xs, ys)) / L
        tex = sum(self.T[x] == self.T[y] for x, y in zip(xs, ys)) / L
        exacto = sum(self.X[x] == self.X[y] for x, y in zip(xs, ys)) / L
        mel_lit = sum(k in ("lit", "oct") for k in llenos) / max(1, len(llenos))
        mel_rec = sum(k in RECONOCIBLE for k in llenos) / max(1, len(llenos))
        mx = [statistics.mean(_alt(M[x])) for x in xs if M[x]]
        my = [statistics.mean(_alt(M[y])) for y in ys if M[y]]
        registro = abs(statistics.mean(mx) - statistics.mean(my)) if mx and my else 0.0
        dif = [1 - ratio(_alt(M[x]), _alt(M[y])) for x, y, k in zip(xs, ys, cl)
               if k not in (None, "lit", "oct") and M[x] and M[y]]
        capas = {"melodia": mel_lit < CAMBIA, "bajo": bp < CAMBIA, "armonia": arm < CAMBIA, "textura": tex < CAMBIA,
                 "registro": registro >= REGISTRO}
        r = {"c": xs[0], "fin": xs[-1], "de": ys[0], "L": L, "mel_lit": mel_lit, "mel_rec": mel_rec,
             "bajo_pulso": bp, "armonia": arm, "textura": tex, "acomp": exacto, "registro": registro,
             "dif_mel": _media(dif), "capas": sum(capas.values()), "capas_d": capas,
             "copia_total": mel_lit == 1 and exacto == 1}
        r["config"] = configuracion(r)
        return r

    def capa_compases(self, xs, ys) -> dict:
        """Como `comparar`, y además la melodía nueva y lo literal en cada mitad (c. 1–4 y c. 5–8)."""
        cl = [clase(self.M[x], self.M[y]) for x, y in zip(xs, ys)]
        r = self.comparar(xs, ys, cl)
        ll = [k for k in cl if k is not None]
        r["mel_nueva"] = sum(k in ("rit", "nue") for k in ll) / max(1, len(ll))
        mitad = len(xs) // 2
        a1 = [k for k in cl[:mitad] if k is not None]
        a2 = [k for k in cl[mitad:] if k is not None]
        r["lit_1a_mitad"] = sum(k in ("lit", "oct") for k in a1) / len(a1) if a1 else None
        r["lit_2a_mitad"] = sum(k in ("lit", "oct") for k in a2) / len(a2) if a2 else None
        return r


def medir(eventos, mel: list[str], bajo: list[str], pulso: float) -> dict:
    """Todas las medidas de repetición de una obra (para la tabla y para la calibración).

    `eventos`: los del extractor (`analizar.leer_eventos`); `mel`, `bajo`: pentagramas del solista y del bajo;
    `pulso`: el pulso en redondas (0,25 = negra; 0,375 = negra con puntillo)."""
    lec = Lectura(eventos, mel, bajo, pulso)
    md = _Medida(lec)
    cs, M = md.cs, md.M
    n = len(cs)
    idx = {c: i for i, c in enumerate(cs)}

    # ---------------------------------------------------------------- 1. compás a compás: el eco corto
    pares = [(cs[i - 1], cs[i]) for i in range(1, n) if M[cs[i]] and M[cs[i - 1]]]
    cl1 = [clase(M[b], M[a]) for a, b in pares]
    compas = {"eco": None, "mismo_ritmo": None, "ritmos_por_8": None}
    if pares:
        compas["eco"] = sum(k in RECONOCIBLE for k in cl1) / len(pares)
        compas["mismo_ritmo"] = sum(_rit(M[a]) == _rit(M[b]) for a, b in pares) / len(pares)
    vent = []
    for i in range(0, max(1, n - LARGO_FRASE + 1), 2):
        w = [c for c in cs[i:i + LARGO_FRASE] if M[c]]
        if len(w) >= 6:
            vent.append(len({_rit(M[c]) for c in w}) * LARGO_FRASE / len(w))
    compas["ritmos_por_8"] = _media(vent)
    compas["ecos"] = [b for (a, b), k in zip(pares, cl1) if k in RECONOCIBLE]

    # ---------------------------------------------------------------- 2. repetición inmediata (bloques de 8 o 4)
    def bloque(s, L):
        if s - L < 0 or s + L > n:
            return None
        xs, ys = cs[s:s + L], cs[s - L:s]
        if xs[-1] - xs[0] != L - 1 or ys[-1] - ys[0] != L - 1 or ys[-1] != xs[0] - 1:
            return None
        cl = [clase(M[x], M[y]) for x, y in zip(xs, ys)]
        llenos = [k for k in cl if k is not None]
        if len(llenos) < max(2, L // 2):
            return None
        cabeza = next(k for k in cl if k is not None)
        if cabeza not in RECONOCIBLE or sum(k in RECONOCIBLE for k in llenos) / len(llenos) < 0.5:
            return None
        return xs, ys, cl

    cubiertos, repeticiones = set(), []
    for L in (8, 4):
        s = L
        while s + L <= n:
            if any(c in cubiertos for c in cs[s:s + L]):
                s += 1
                continue
            r = bloque(s, L)
            if r:
                xs, ys, cl = r
                cubiertos |= set(xs)
                repeticiones.append(md.comparar(xs, ys, cl))
                s += L
            else:
                s += 1
    repeticiones.sort(key=lambda r: r["c"])

    # ---------------------------------------------------------------- 3a. tramos que vuelven (≥ 4 c. a ≥ 12 c.)
    cand = []
    for d in range(DISTANCIA_REGRESO, n):
        ok = [None] * n
        for i in range(d, n):
            ok[i] = clase(M[cs[i]], M[cs[i - d]])
        i = d
        while i < n:
            if ok[i] not in RECONOCIBLE:
                i += 1
                continue
            j, fallos, ult = i, 0, i
            while j < n:
                if ok[j] in RECONOCIBLE:
                    ult, fallos = j, 0
                elif ok[j] is None and M[cs[j]] == [] and M[cs[j - d]] == []:
                    pass
                else:
                    fallos += 1
                    if fallos > 1:
                        break
                j += 1
            L = ult - i + 1
            if L >= 4 and d >= L and cs[ult] - cs[i] == L - 1:
                cand.append((L, -d, i))
            i = ult + 1
    cand.sort(reverse=True)
    usados, regresos = set(), []
    for L, md_, i in cand:
        rng = set(range(i, i + L))
        if rng & usados:
            continue
        usados |= rng
        xs, ys = cs[i:i + L], cs[i + md_:i + md_ + L]
        r = md.comparar(xs, ys, [clase(M[x], M[y]) for x, y in zip(xs, ys)])
        r["distancia"] = -md_
        r["adyacente"] = (-md_) == L
        regresos.append(r)
    regresos.sort(key=lambda r: r["c"])

    # ---------------------------------------------------------------- 2a. la 2.ª frase frente a la 1.ª
    t0 = next((i for i, c in enumerate(cs) if M[c]), None)
    frase2 = {}
    for L in (4, LARGO_FRASE):
        if t0 is not None and t0 + 2 * L <= n and cs[t0 + 2 * L - 1] - cs[t0] == 2 * L - 1:
            frase2[L] = md.capa_compases(cs[t0 + L:t0 + 2 * L], cs[t0:t0 + L])

    # ---------------------------------------------------------------- 3b. el regreso del tema, 8 c. desde la cabeza
    tema = []
    F = LARGO_FRASE
    if t0 is not None and t0 + F <= n and cs[t0 + F - 1] - cs[t0] == F - 1:
        i = t0 + DISTANCIA_REGRESO
        while i + F <= n:
            if (cs[i + F - 1] - cs[i] == F - 1 and clase(M[cs[i]], M[cs[t0]]) in RECONOCIBLE
                    and clase(M[cs[i + 1]], M[cs[t0 + 1]]) in RECONOCIBLE):
                r = md.capa_compases(cs[i:i + F], cs[t0:t0 + F])
                r["distancia"] = i - t0
                tema.append(r)
                i += F
            else:
                i += 1

    return {"compases": n, "con_melodia": sum(1 for c in cs if M[c]),
            "tema_inicio": cs[t0] if t0 is not None else None,
            "compas": compas, "frase2": frase2, "repeticiones": repeticiones, "regresos": regresos, "tema": tema,
            "repeticion": _resumen(repeticiones, n), "regreso": _resumen(regresos, n)}


def _resumen(rs: list[dict], n: int) -> dict:
    """Medias de un grupo de tramos, ponderadas por su largo."""
    if not rs:
        return {"cubierto": 0.0, "n": 0}
    w = sum(r["L"] for r in rs)

    def pm(k):
        return sum(r[k] * r["L"] for r in rs) / w
    return {"cubierto": w / max(1, n), "n": len(rs), "mel_lit": pm("mel_lit"), "bajo_pulso": pm("bajo_pulso"),
            "armonia": pm("armonia"), "textura": pm("textura"), "capas": statistics.mean(r["capas"] for r in rs),
            "dif_mel": _media([r["dif_mel"] for r in rs])}


# --------------------------------------------------------------------------- medidas planas (percentiles)

# (clave, texto de la fila, escala: 100 = porcentaje, 1 = número con dos decimales, 0 = recuento)
MEDIDAS = [
    ("eco", "**Eco corto:** compases que repiten o varían el anterior", 100),
    ("ritmos_8", "Ritmos distintos de la melodía por cada 8 c.", 1),
    ("frase2_lit", "**2.ª frase** ({f2}): melodía literal", 100),
    ("frase2_lit_1_4", "… literal en sus c. 1–4", 100),
    ("frase2_lit_5_8", "… literal en sus c. 5–8", 100),
    ("frase2_patron", "… patrón del acompañamiento igual", 100),
    ("tema_n", "**Regreso del tema, 8 c. desde la cabeza:** cuántos", 0),
    ("tema_lit", "… melodía literal en los 8 c.", 100),
    ("tema_lit_1_4", "… literal en los c. 1–4", 100),
    ("tema_lit_5_8", "… literal en los c. 5–8", 100),
    ("tema_dif", "… distancia del compás de melodía que cambia (0–1)", 1),
    ("tema_patron", "… patrón del acompañamiento igual", 100),
    ("reg_cubierto", "**Tramos que vuelven** (≥ 4 c., a ≥ 12 c.): % de la obra", 100),
    ("reg_lit", "… melodía literal", 100),
    ("reg_dif", "… distancia del compás de melodía que cambia (0–1)", 1),
    ("reg_bajo", "… bajo igual", 100),
    ("reg_patron", "… patrón del acompañamiento igual", 100),
    ("reg_capas", "… capas que cambian (de 5)", 1),
    ("rep_cubierto", "**Repetición inmediata** (bloques de 8 o 4 c.): % de la obra", 100),
    ("rep_lit", "… melodía literal", 100),
    ("rep_patron", "… patrón del acompañamiento igual", 100),
]


def planas(m: dict) -> dict:
    """Las medidas de `medir` en una fila plana (las de `MEDIDAS`); None donde no hay qué medir."""
    f2 = m["frase2"].get(LARGO_FRASE)
    t = m["tema"]

    def mt(k):
        return _media([x[k] for x in t])
    rg, rp = m["regreso"], m["repeticion"]
    return {
        "eco": m["compas"]["eco"], "ritmos_8": m["compas"]["ritmos_por_8"],
        "frase2_lit": f2["mel_lit"] if f2 else None, "frase2_lit_1_4": f2["lit_1a_mitad"] if f2 else None,
        "frase2_lit_5_8": f2["lit_2a_mitad"] if f2 else None, "frase2_patron": f2["textura"] if f2 else None,
        "frase2_bajo": f2["bajo_pulso"] if f2 else None, "frase2_nueva": f2["mel_nueva"] if f2 else None,
        "tema_n": len(t), "tema_lit": mt("mel_lit"), "tema_lit_1_4": mt("lit_1a_mitad"),
        "tema_lit_5_8": mt("lit_2a_mitad"), "tema_dif": mt("dif_mel"), "tema_patron": mt("textura"),
        "tema_bajo": mt("bajo_pulso"),
        "reg_cubierto": rg["cubierto"], "reg_lit": rg.get("mel_lit"), "reg_dif": rg.get("dif_mel"),
        "reg_bajo": rg.get("bajo_pulso"), "reg_patron": rg.get("textura"), "reg_capas": rg.get("capas"),
        "rep_cubierto": rp["cubierto"], "rep_lit": rp.get("mel_lit"), "rep_patron": rp.get("textura"),
    }


def configuraciones(m: dict) -> dict[str, list[str]]:
    """Las configuraciones de los regresos del tema, de los tramos que vuelven y de las repeticiones inmediatas,
    sin las copias totales (la repetición con signo, que el corpus tiene desplegada)."""
    return {"tema": [r["config"] for r in m["tema"] if not r["copia_total"]],
            "regresos": [r["config"] for r in m["regresos"] if not r["copia_total"]],
            "repeticiones": [r["config"] for r in m["repeticiones"] if not r["copia_total"]]}


# --------------------------------------------------------------------------- percentiles

def percentil_de(xs: list[float], v: float | None) -> float | None:
    """% de los valores menores que v (los iguales cuentan la mitad): «P84»."""
    xs = [x for x in xs if x is not None]
    if v is None or not xs:
        return None
    return 100 * (sum(x < v for x in xs) + sum(x == v for x in xs) / 2) / len(xs)


def cuantil(xs: list[float], p: float) -> float | None:
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    k = (len(xs) - 1) * p
    f = int(k)
    return xs[f] + (xs[min(f + 1, len(xs) - 1)] - xs[f]) * (k - f)


_CACHE: dict = {}


def distribuciones(ruta: Path = DISTRIBUCIONES) -> dict | None:
    if ruta not in _CACHE:
        try:
            _CACHE[ruta] = json.loads(ruta.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _CACHE[ruta] = None
    return _CACHE[ruta]


# --------------------------------------------------------------------------- tabla del informe

def _fmt(x, esc: int) -> str:
    if x is None:
        return "—"
    if esc == 0:
        return f"{x:.1f}".rstrip("0").rstrip(".").replace(".", ",")
    return f"{x * esc:.0f} %" if esc == 100 else f"{x:.2f}".replace(".", ",")


def _fmt_ref(x, esc: int) -> str:
    if x is None:
        return "—"
    if esc == 0:
        return _fmt(x, 0)
    return f"{x * esc:.0f}" if esc == 100 else f"{x:.2f}".replace(".", ",")


def _rango(c0: int, c1: int) -> str:
    return f"{c0}–{c1}" if c1 != c0 else str(c0)


def _capa(v: float) -> str:
    return f"{'igual' if v >= CAMBIA else 'cambia'} ({100 * v:.0f} %)"


def _pulso(a) -> float:
    u = str(a.plan.get("obra", {}).get("unidad_tempo", "") or "")
    if not u:
        largos = Counter(round(a.largo[c], 5) for c in a.compases)
        largo = largos.most_common(1)[0][0] if largos else 1.0
        u = "4." if any(abs(largo - k * 0.375) < 1e-4 for k in (1, 2, 3, 4)) else "4"
    base = 1 / int(u.rstrip("."))
    return base * (1.5 if u.endswith(".") else 1)


def tabla(m: dict, car: str, dist: dict | None, solista: str = "") -> str:
    """La sección «Repetición frente a los maestros» del informe."""
    pl = planas(m)
    g = (dist or {}).get("grupos", {}).get(car)
    lir = (dist or {}).get("grupos", {}).get("lirico") if car == "lento" else None
    nombre = {"lento": "maestros lentos", "rapido": "maestros rápidos"}[car]
    f2 = m["frase2"].get(LARGO_FRASE)
    out = ["## Repetición frente a los maestros", "",
           "Información, **no avisos**: dónde cae la obra entre los maestros de su carácter (P = el % de ellos con un "
           "valor menor; P10 y P90 son extremos). Estudio: `docs/investigacion/repeticion-frente-a-maestros.md`; "
           "distribuciones: `docs/investigacion/calibracion-repeticion.md`."
           + (f" Carácter **{'lento' if car == 'lento' else 'rápido'}** ({g['n']} {nombre})." if g else
              " Sin distribuciones de los maestros (`python -I herramientas/calibrar_repeticion.py`): solo los valores.")
           + (f" Melodía: {solista}." if solista else "")
           + (f" El tema empieza en el c. {m['tema_inicio']}." if m.get("tema_inicio") is not None else ""), ""]
    cab = "| Medida | Obra | P | " + (f"{nombre.capitalize()} P10 · P50 · P90 |" if g else "") \
        + (" Líricos P50 |" if lir else "")
    out += [cab, "|---|---:|---:|" + ("---|" if g else "") + ("---:|" if lir else "")]
    for k, texto, esc in MEDIDAS:
        v = pl.get(k)
        if k.startswith("frase2") and f2 is None:
            continue
        if k.startswith("tema_") and k != "tema_n" and not m["tema"]:
            continue
        if k.startswith("reg_") and k != "reg_cubierto" and not m["regresos"]:
            continue
        if k.startswith("rep_") and k != "rep_cubierto" and not m["repeticiones"]:
            continue
        texto = texto.format(f2=(f"c. {_rango(f2['c'], f2['fin'])} frente a c. "
                                 f"{_rango(f2['de'], f2['de'] + f2['L'] - 1)}") if f2 else "")
        celdas = [texto, _fmt(v, esc)]
        if g:
            xs = g["medidas"].get(k, [])
            p = percentil_de(xs, v)
            celdas.append(f"P{p:.0f}" if p is not None else "—")
            celdas.append(" · ".join(_fmt_ref(cuantil(xs, q), esc) for q in (.1, .5, .9)))
        else:
            celdas.append("—")
        if lir:
            celdas.append(_fmt_ref(cuantil(lir["medidas"].get(k, []), .5), esc))
        out.append("| " + " | ".join(celdas) + " |")

    # ---- qué capa cambia en cada regreso
    filas = []
    for r in m["tema"]:
        filas.append(("regreso del tema (8 c.)", r))
    for r in m["regresos"]:
        filas.append(("tramo que vuelve", r))
    for r in m["repeticiones"]:
        filas.append(("repetición inmediata", r))
    if f2:
        filas.insert(0, ("2.ª frase", f2))
    out += ["", "### Qué capa cambia en cada regreso", ""]
    if not filas:
        out.append("Ningún regreso ni repetición que medir.")
    else:
        out += ["| Tramo | Melodía | Bajo | Armonía | Figura del piano | Registro | Configuración |",
                "|---|---|---|---|---|---|---|"]
        for tipo, r in filas[:16]:
            tipo_mel = "literal" if r["mel_lit"] >= LITERAL else ("variada" if r["mel_rec"] >= CAMBIA else "nueva")
            mel = (f"{tipo_mel} ({100 * r['mel_lit']:.0f} % literal"
                   + (f"; c. 1–4 {100 * r['lit_1a_mitad']:.0f} %, c. 5–8 {100 * r['lit_2a_mitad']:.0f} %"
                      if r.get("lit_1a_mitad") is not None and r.get("lit_2a_mitad") is not None else "")
                   + (f"; distancia {r['dif_mel']:.2f}".replace(".", ",") if r.get("dif_mel") is not None else "")
                   + ")")
            reg = "cambia" if r["registro"] >= REGISTRO else "igual"
            conf = "copia en todas las capas" if r["copia_total"] else CONFIGURACIONES[r["config"]]
            out.append(f"| {tipo}: c. {_rango(r['c'], r['fin'])} (de c. {_rango(r['de'], r['de'] + r['L'] - 1)}) | "
                       f"{mel} | {_capa(r['bajo_pulso'])} | {_capa(r['armonia'])} | {_capa(r['textura'])} | "
                       f"{reg} ({r['registro']:.0f} st) | {conf} |")
        if len(filas) > 16:
            out.append(f"| … y {len(filas) - 16} más | | | | | | |")
    if g and g.get("config"):
        out.append("")
        for clave, texto in (("tema", "regresos del tema"), ("regresos", "tramos que vuelven"),
                             ("repeticiones", "repeticiones inmediatas")):
            cf = g["config"].get(clave)
            if not cf or not cf.get("n"):
                continue
            out.append(f"- En los {nombre}, {texto} ({cf['n']}, sin las copias con signo): "
                       + "; ".join(f"{CONFIGURACIONES[k]} {100 * cf[k]:.0f} %" for k in CONFIGURACIONES if k in cf)
                       + ".")
    ecos = m["compas"].get("ecos") or []
    out += ["", f"Ecos cortos (compases que repiten o varían el anterior): "
            + (", ".join(f"c. {c}" for c in ecos[:24]) + (" …" if len(ecos) > 24 else "") if ecos else "ninguno") + "."]
    return "\n".join(out) + "\n"


def caracter_de(a) -> str:
    from herramientas import analisis_global as gl
    return gl.caracter(gl.negras_por_minuto(a, None)[1])


def comprobar(a) -> None:
    """Añade la tabla «Repetición frente a los maestros» a `a` (analisis_musical.Analisis). Sin avisos."""
    if len(a.compases) < MIN_COMPASES:
        return
    from herramientas import analisis_oficio as of
    mel, _, bajo = of.pentagramas(a, getattr(a, "_mel", None), getattr(a, "_bajo", None))
    if not mel:
        return
    m = medir(a.eventos, mel, bajo, _pulso(a))
    etiquetas = {p.pentagrama: p.etiqueta for p in a.partes}
    a.tablas.append(tabla(m, caracter_de(a), distribuciones(), ", ".join(etiquetas.get(x, x) for x in mel)))
