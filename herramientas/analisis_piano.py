"""Aviso global `[piano socio]`: el papel del piano frente a la cuerda, en la obra entera.

Sale del defecto que los críticos a ciegas encontraron en nuestras tres obras rápidas
(`docs/calibracion-obras-reales/resultados.md`): el piano hace «oom-pah», dobla la melodía a la
octava o tapa a la cuerda en su registro. Es un **aviso**, como los de H5 y H9, y sus umbrales salen
de las 10 obras reales de cuerda y piano del corpus (`docs/investigacion/calibracion-h9.md`, «Piano
socio»; se recalibra con `python -m herramientas.calibrar_global`). Las de piano solo no cuentan.

Mide, en las obras con un instrumento de cuerda y piano:

1. **Doblaje.** % de pulsos (con la cuerda sonando) dentro de tramos de 2 compases o más en que la
   m.d. ataca, en el mismo instante, cada nota de la cuerda al unísono, a la 8.ª o a la 15.ª.
2. **Enmascaramiento.** % de pulsos en que el acompañamiento ataca en el registro de la melodía:
   - mientras canta la cuerda, el piano (las dos manos) a ≤ 3 semitonos de ella o, con el violín,
     por encima;
   - mientras canta el piano y la cuerda acompaña, la cuerda a ≤ 3 semitonos de la voz superior del
     piano o por encima.
   Cada pulso pesa según la dinámica del que acompaña frente a la del que canta: 2^(diferencia / 2),
   entre 0,5 y 2 (pp = 2 … ff = 7). Amplía el `[registro relativo]` de `analisis_oficio`, que sigue
   como está: unísono o m.d. encima del violín, en las notas que suenan, sin la m.i. ni la dinámica.
3. **Socio frente a fórmula**, compás a compás (con la cuerda y el piano sonando):
   - *socio*: la voz superior del piano lleva una línea propia (≥ 4 alturas en 3 compases, ≥ 40 %
     de grados conjuntos, ≤ la mitad de acordes, sin el ritmo de la cuerda y sin doblarla), imita
     una célula de la cuerda (3 intervalos con su ritmo) o la cuerda la imita a él, o lleva el tema
     mientras la cuerda acompaña;
   - *fórmula* (en la m.d.): **acordes a contratiempo** con el bajo en el pulso («oom-pah»), el
     mismo acorde repetido, trémolo, arpegio o Alberti (≥ 4 notas sueltas de ≤ 4 clases, casi sin
     grados conjuntos), o la misma figura (ritmo, notas por ataque y contorno, en el 75 % de los
     ataques) que un compás vecino, sin línea.

Quién lleva la melodía: la cuerda, salvo cuando acompaña: todo a contratiempo y corto, dobles
cuerdas repetidas, como mucho 2 alturas en 3 compases mientras el piano canta con 4 o más, o una
figuración en notas iguales frente a una línea del piano con ritmo propio y menos ataques. No se
usa el plan, para medir igual el corpus (sin plan) y nuestras obras.

**Lo que separa** (calibración): el «oom-pah» y, en lo rápido, la falta de socio. El doblaje y el
enmascaramiento no: Beethoven dobla más (6–8 % de los pulsos) y escribe el piano en el registro de
la cuerda más que nosotros (25–45 %). Sus umbrales están por encima del máximo del corpus, y sus
tramos se nombran en la tabla y en el aviso de fórmula, como sitios donde mirar.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass

EPS = 1e-6
CUERDAS = ("violin", "viola", "cello", "contrabajo")
FRANJA = 3                  # semitonos alrededor de la nota de la cuerda que la tapan
TRAMO_DOBLAJE = 2           # compases mínimos de un tramo de doblaje
DINAMICAS = {"pppp": 0, "ppp": 1, "pp": 2, "p": 3, "mp": 4, "mf": 5, "f": 6, "ff": 7, "fff": 8,
             "ffff": 9, "fp": 5, "sf": 6, "sfz": 6, "sfp": 5, "rfz": 6}

# Umbrales por carácter (calibración: docs/investigacion/calibracion-h9.md, «Piano socio»).
UMBRALES = {
    "lento": {                   # Arioso (Franko), Largo (Nachez), Dvořák op. 75 n.º 1–4
        "oompah": 22.0,          # % de compases con acordes a contratiempo (máx. 20, Arioso; Dvořák ≤ 2,5)
        "socio_min": 0.0,        # sin mínimo: las lentas del corpus son cantos acompañados (socio 0–8 %)
        "doblaje": 6.0,          # máx. 3,9 % (Dvořák op. 75 n.º 2)
        "enmascaramiento": 90.0, # máx. 82 % (op. 75 n.º 4): no separa
    },
    "rapido": {                  # Kreutzer, op. 30 n.º 2, op. 69 (Beethoven), Rieding op. 35
        "oompah": 15.0,          # Beethoven 0–9,2 %; Rieding 23 % (el crítico a ciegas también se lo señaló)
        "socio_min": 15.0,       # Beethoven 25–41 %; Rieding 7 %
        "doblaje": 10.0,         # máx. 8,3 % (op. 30 n.º 2)
        "enmascaramiento": 55.0, # máx. 45 % (Rieding, Kreutzer): no separa
    },
}
TRAMO_FORMULA = 4           # compases seguidos de fórmula que se nombran (el «oom-pah», desde 2)


@dataclass
class N:
    t: float
    dur: float
    midi: int

    @property
    def fin(self) -> float:
        return self.t + self.dur


# --------------------------------------------------------------------------- datos

def _ligadas(a, parte) -> list[N]:
    """Las notas de la parte con las ligaduras unidas (el extractor emite cada nota ligada aparte)."""
    ligas = {round(e.t, 5) for e in a.eventos if e.tipo == "liga" and e.pentagrama == parte.pentagrama}
    notas = sorted((N(n.t, n.dur, n.midi) for n in parte.notas), key=lambda n: (n.t, n.midi))
    por_inicio: dict[float, list[N]] = defaultdict(list)
    for n in notas:
        por_inicio[round(n.t, 5)].append(n)
    quitar: set[int] = set()
    for n in notas:
        if id(n) in quitar:
            continue
        actual = n
        while round(actual.t, 5) in ligas:
            sig = [m for m in por_inicio.get(round(actual.fin, 5), []) if m.midi == n.midi and id(m) not in quitar]
            if not sig:
                break
            quitar.add(id(sig[0]))
            n.dur = sig[0].fin - n.t
            actual = sig[0]
    return [n for n in notas if id(n) not in quitar]


def roles(a, cuerda: list[str] | None = None, der: list[str] | None = None,
          izq: list[str] | None = None):
    """(parte de cuerda, partes de la m.d., partes de la m.i.) o None si no es una obra de cuerda y piano.
    Sin nombres, la cuerda es la primera parte de violín, viola o violonchelo, y las manos, las partes
    de piano (o, si no hay instrumento, los pentagramas «up»/«down», como en el Dvořák de Mutopia)."""
    partes = [p for p in a.partes if p.notas]
    if cuerda:
        cs = [p for p in partes if p.pentagrama in cuerda]
    else:
        cs = [p for p in partes if p.instrumento in CUERDAS]
    if der:
        ds = [p for p in partes if p.pentagrama in der]
    else:
        ds = [p for p in partes if p.instrumento == "piano" and "m.d." in p.etiqueta] or \
             [p for p in partes if p.instrumento is None and p.pentagrama.lower() in ("up", "right", "rh", "der")]
    if izq:
        iz = [p for p in partes if p.pentagrama in izq]
    else:
        iz = [p for p in partes if p.instrumento == "piano" and "m.i." in p.etiqueta] or \
             [p for p in partes if p.instrumento is None and p.pentagrama.lower() in ("down", "left", "lh", "izq")]
    if not cs or not ds:
        return None
    return cs[0], ds, iz


def _por_ataque(notas: list[N]) -> dict[float, list[N]]:
    g: dict[float, list[N]] = defaultdict(list)
    for n in notas:
        g[round(n.t, 6)].append(n)
    return g


def _superior(notas: list[N]) -> list[N]:
    """La voz superior: la nota más aguda de cada ataque."""
    return [max(g, key=lambda n: n.midi) for _, g in sorted(_por_ataque(notas).items())]


def _sonando(notas: list[N], t: float) -> list[N]:
    return [n for n in notas if n.t <= t + EPS and n.fin > t + EPS]


def _rejilla(a) -> list[tuple[int, float, float, bool]]:
    """Pulsos de la obra: (compás, t0, t1, es pulso del plan). Un pulso de blanca o de compás entero
    se parte en negras, para no medir un compás de 3/4 a ♩. = 100 con un solo punto."""
    u = a.unidad
    k = max(1, round(u / 0.25)) if u >= 0.5 - EPS else 1
    res = []
    for c in a.compases:
        n = max(1, round(a.largo[c] / u))
        paso = a.largo[c] / n
        for i in range(n):
            for j in range(k):
                t0 = a.inicio[c] + i * paso + j * paso / k
                res.append((c, t0, t0 + paso / k, j == 0))
    return res


def _dinamicas(a, pent_cuerda: str, pents_piano: set[str]):
    """Funciones t → nivel de la cuerda y del piano (mf si no hay ninguna indicación)."""
    otras = {p.pentagrama for p in a.partes if p.notas} - pents_piano
    cu, pi = [], []
    for e in a.eventos:
        if e.tipo != "dinamica" or not e.valores or e.valores[0] not in DINAMICAS:
            continue
        v = DINAMICAS[e.valores[0]]
        if e.pentagrama == pent_cuerda:
            cu.append((e.t, v))
        elif e.pentagrama in pents_piano or e.pentagrama not in otras:
            pi.append((e.t, v))           # una mano o un contexto Dynamics («piano», «pianoDin»)
    cu.sort()
    pi.sort()

    def vigente(lista, t, defecto):
        v = defecto
        for tt, x in lista:
            if tt > t + EPS:
                break
            v = x
        return v
    return (lambda t: vigente(cu, t, vigente(pi, t, 5))), (lambda t: vigente(pi, t, vigente(cu, t, 5)))


def _figuracion(a, linea: list[N], c: int) -> bool:
    """Figuración: al menos dos notas por pulso, casi todas del mismo valor (≤ ½ pulso)."""
    pulsos = max(1, round(a.largo[c] / a.unidad))
    if len(linea) < 2 * pulsos:
        return False
    cuenta = Counter(round(n.dur, 4) for n in linea)
    valor, k = cuenta.most_common(1)[0]
    return k >= 0.8 * len(linea) and valor <= a.unidad / 2 + EPS


def _pasos(alturas: list[int]) -> float:
    iv = [b - x for x, b in zip(alturas, alturas[1:])]
    return sum(1 <= abs(x) <= 2 for x in iv) / len(iv) if iv else 0.0


def _celulas(linea: list[N], minimo: int = 3) -> dict[tuple, list[float]]:
    """Células de 3 intervalos (con su ritmo: las distancias entre ataques, relativas a la primera)
    de una línea → instantes en que empiezan. Sin las triviales: notas repetidas, una escala por
    grados en una sola dirección o un arpegio de notas iguales (están en todas partes)."""
    res: dict[tuple, list[float]] = defaultdict(list)
    for i in range(len(linea) - minimo):
        ns = linea[i:i + minimo + 1]
        iv = tuple(ns[k + 1].midi - ns[k].midi for k in range(minimo))
        if all(x == 0 for x in iv) or all(1 <= x <= 2 for x in iv) or all(-2 <= x <= -1 for x in iv):
            continue
        if any(ns[k + 1].t - ns[k].fin > 0.25 + EPS for k in range(minimo)):
            continue                      # con un silencio largo en medio no es una célula
        ioi = [ns[k + 1].t - ns[k].t for k in range(minimo)]
        if ioi[0] <= EPS:
            continue
        ritmo = tuple(round(x / ioi[0], 2) for x in ioi)
        if all(abs(x) >= 3 for x in iv) and all(r == 1 for r in ritmo):
            continue                      # un arpegio en notas iguales: figura, no tema
        res[iv + ritmo].append(ns[0].t)
    return dict(res)


# --------------------------------------------------------------------------- medida

def medir(a, cuerda: list[str] | None = None, der: list[str] | None = None,
          izq: list[str] | None = None) -> dict | None:
    """Las tres medidas. None si la obra no es de cuerda y piano."""
    r = roles(a, cuerda, der, izq)
    if r is None:
        return None
    p_cuerda, p_der, p_izq = r
    instrumento = p_cuerda.instrumento or "violin"
    s_notas = _ligadas(a, p_cuerda)
    d_notas = sorted((n for p in p_der for n in _ligadas(a, p)), key=lambda n: (n.t, n.midi))
    i_notas = sorted((n for p in p_izq for n in _ligadas(a, p)), key=lambda n: (n.t, n.midi))
    piano = sorted(d_notas + i_notas, key=lambda n: (n.t, n.midi))
    s_sup = _superior(s_notas)
    d_sup = _superior(d_notas)
    d_ataques = _por_ataque(d_notas)
    i_ataques = _por_ataque(i_notas)
    s_ataques = _por_ataque(s_notas)
    dyn_c, dyn_p = _dinamicas(a, p_cuerda.pentagrama, {p.pentagrama for p in p_der + p_izq})

    def en(notas, c):
        t0, t1 = a.inicio[c], a.inicio[c] + a.largo[c]
        return [n for n in notas if t0 - EPS <= n.t < t1 - EPS]
    s_c = {c: en(s_sup, c) for c in a.compases}
    sn_c = {c: en(s_notas, c) for c in a.compases}
    d_c = {c: en(d_notas, c) for c in a.compases}
    dsup_c = {c: en(d_sup, c) for c in a.compases}
    p_sup = _superior(piano)
    psup_c = {c: en(p_sup, c) for c in a.compases}
    suena_c = {c: any(n.t < a.inicio[c] + a.largo[c] - EPS and n.fin > a.inicio[c] + EPS for n in s_notas)
               for c in a.compases}

    # ---- quién lleva la melodía: la cuerda, salvo cuando acompaña
    def en_pulso(t):
        return a.en_pulso(t)

    def acompana(c) -> bool:
        ns = sn_c[c]
        if not ns:
            return False
        grupos = _por_ataque(ns)
        fuera = [t for t in grupos if not en_pulso(t)]
        acordes = [t for t, g in grupos.items() if len({x.midi % 12 for x in g}) >= 2]
        cortos = all(max(x.dur for x in g) <= a.unidad / 2 + EPS for g in grupos.values())
        if len(grupos) >= 2 and len(fuera) == len(grupos) and cortos:
            return True                      # todo a contratiempo y corto: el «pah»
        if len(acordes) >= max(2, 0.75 * len(grupos)) and len({max(x.midi for x in g) for g in grupos.values()}) <= 2:
            return True                      # acordes repetidos en dobles cuerdas
        vecinos = [x for x in (c - 1, c, c + 1) if x in s_c]
        alt_s = {n.midi for x in vecinos for n in s_c[x]}
        linea_p = [n for x in vecinos for n in psup_c.get(x, [])]
        alt_p = [n.midi for n in linea_p]
        if len(alt_s) <= 2 and len(set(alt_p)) >= 4 and _pasos(alt_p) >= 0.4:
            return True                      # notas tenidas o repetidas mientras el piano canta
        # figuración en la cuerda (notas iguales y breves) frente a una línea del piano con ritmo
        # propio y menos ataques: el piano lleva el tema (Kreutzer, c. 7–12 y 80–83)
        if _figuracion(a, s_c[c], c) and not _figuracion(a, psup_c[c], c):
            sp = psup_c[c]
            en_el_pulso = sum(1 for n in sp if en_pulso(n.t))
            if (2 <= len(sp) <= 0.7 * len(s_c[c]) and len(set(alt_p)) >= 3 and en_el_pulso >= 0.5 * len(sp)
                    and len({round(n.dur, 4) for n in sp}) >= 2):
                return True
        return False
    acomp = {c: acompana(c) for c in a.compases}
    lleva = {c: suena_c[c] and not acomp[c] for c in a.compases}

    # ---- 1. doblaje, por pulso
    rejilla = _rejilla(a)
    estado = []                              # (compás, t0, t1, doblado | None si la cuerda calla)
    for c, t0, t1, _ in rejilla:
        sonando = _sonando(s_notas, t0) or [n for n in s_notas if t0 - EPS <= n.t < t1 - EPS]
        if not sonando:
            estado.append((c, t0, t1, None))
            continue
        ataques = [n for n in s_sup if t0 - EPS <= n.t < t1 - EPS]
        if ataques:
            ok = all(any(abs(m.t - n.t) < EPS and (m.midi - n.midi) % 12 == 0 and abs(m.midi - n.midi) <= 24
                         for m in d_ataques.get(round(n.t, 6), []))
                     for n in ataques)
        else:
            d_at = [m for m in d_notas if t0 - EPS <= m.t < t1 - EPS]
            s_pc = {n.midi % 12 for n in sonando}
            ok = (not d_at) and any(m.midi % 12 in s_pc and min(abs(m.midi - x.midi) for x in sonando) <= 24
                                    for m in _sonando(d_notas, t0))
            ok = ok and bool(estado) and bool(estado[-1][3])      # una nota tenida solo continúa un tramo
        estado.append((c, t0, t1, ok))
    largo_tipico = Counter(round(a.largo[c], 6) for c in a.compases).most_common(1)[0][0]
    tramos, actual = [], []
    for x in estado + [(None, 0, 0, None)]:
        if x[3]:
            actual.append(x)
            continue
        if actual and actual[-1][2] - actual[0][1] >= TRAMO_DOBLAJE * largo_tipico - EPS:
            tramos.append(actual)
        actual = []
    con_cuerda = [x for x in estado if x[3] is not None]
    doblados = sum(len(t) for t in tramos)
    doblaje = {"pct": 100 * doblados / len(con_cuerda) if con_cuerda else 0.0,
               "tramos": [(t[0][0], t[-1][0]) for t in tramos],
               "pulsos_doblados": {round(x[1], 6) for t in tramos for x in t}}

    # ---- 2. enmascaramiento, por pulso: el acompañamiento en el registro de la melodía
    # Mientras la cuerda canta, el piano (las dos manos) que ataca a ≤ FRANJA semitonos de ella (o
    # por encima del violín); mientras canta el piano y la cuerda acompaña, la cuerda que ataca a
    # ≤ FRANJA semitonos de la voz superior del piano o por encima de ella.
    total, pesado, crudo, encima, cs_masc, invertido, detalle = 0, 0.0, 0, 0, [], [], []
    for c, t0, t1, _ in rejilla:
        if not (_sonando(s_notas, t0) or any(t0 - EPS <= n.t < t1 - EPS for n in s_notas)):
            continue
        tapa, arriba = False, False
        if lleva[c]:
            total += 1
            for m in piano:
                if m.t < t0 - EPS:
                    continue
                if m.t >= t1 - EPS:
                    break
                s = _sonando(s_notas, m.t)
                if not s:
                    continue
                sm = max(x.midi for x in s)
                if abs(m.midi - sm) <= FRANJA:
                    tapa = True
                elif instrumento == "violin" and m.midi > sm:
                    tapa = arriba = True
                if tapa:
                    break
            w = min(2.0, max(0.5, 2 ** ((dyn_p(t0) - dyn_c(t0)) / 2)))
        elif acomp[c] and psup_c[c]:
            total += 1
            for n in s_notas:
                if n.t < t0 - EPS:
                    continue
                if n.t >= t1 - EPS:
                    break
                p = _sonando(p_sup, n.t)
                if p and (abs(n.midi - p[0].midi) <= FRANJA or n.midi > p[0].midi):
                    tapa = True
                    invertido.append(c)
                    break
            w = min(2.0, max(0.5, 2 ** ((dyn_c(t0) - dyn_p(t0)) / 2)))
        else:
            continue
        if tapa:
            crudo += 1
            encima += arriba
            pesado += w
            cs_masc.append(c)
            n_banda = sum(1 for m in piano if t0 - EPS <= m.t < t1 - EPS and _sonando(s_notas, m.t)
                          and abs(m.midi - max(x.midi for x in _sonando(s_notas, m.t))) <= FRANJA)
            detalle.append((c, n_banda, dyn_p(t0), dyn_c(t0), bool(lleva[c])))
    enmasc = {"pct": min(100.0, 100 * pesado / total) if total else 0.0,
              "crudo": 100 * crudo / total if total else 0.0,
              "encima": 100 * encima / total if total else 0.0,
              "compases": cs_masc, "invertido": sorted(set(invertido)), "pulsos": total, "detalle": detalle}

    # ---- 3. socio frente a fórmula, por compás
    i_sup = _superior(i_notas)
    s_cel = _celulas(s_sup)
    p_cel = _celulas(d_sup)
    for cel, ts in _celulas(i_sup).items():
        p_cel.setdefault(cel, []).extend(ts)
    clase: dict[int, str] = {}
    motivo: dict[int, str] = {}
    pulso_t = {round(t0, 6) for c, t0, t1, es in rejilla if es}
    p_c = {c: en(piano, c) for c in a.compases}

    def firma(c):
        ns = d_c.get(c)
        if not ns:
            return None
        sig, previo = [], None
        for t, g in sorted(_por_ataque(ns).items()):
            lo, hi = min(x.midi for x in g), max(x.midi for x in g)
            item = (round((t - a.inicio[c]) * 64), round(max(x.dur for x in g) * 64), len({x.midi % 12 for x in g}))
            item += ((0, 0) if previo is None else ((lo > previo[0]) - (lo < previo[0]), (hi > previo[1]) - (hi < previo[1])),)
            previo = (lo, hi)
            sig.append(item)
        return tuple(sig)

    def parecida(f, g) -> bool:
        """La misma figura: el mismo número de ataques y ≥ 75 % de ellos iguales (ritmo, notas, contorno)."""
        return bool(f) and bool(g) and len(f) == len(g) and sum(x == y for x, y in zip(f, g)) >= 0.75 * len(f)
    firmas = {c: firma(c) for c in a.compases}
    plan_piano = set()
    for s in getattr(a, "secciones", []):
        if str(s.get("melodia", "")).lower().startswith("piano"):
            plan_piano |= set(range(int(s["inicio"]), int(s["fin"]) + 1))
    for c in a.compases:
        if not suena_c[c] or not p_c[c]:
            continue
        t0c, t1c = a.inicio[c], a.inicio[c] + a.largo[c]
        grupos = sorted(_por_ataque(d_c[c]).items())
        n_at = len(grupos)
        acordes = [g for _, g in grupos if len({x.midi % 12 for x in g}) >= 2]
        sueltas = [g for _, g in grupos if len({x.midi % 12 for x in g}) == 1]
        tops = [max(x.midi for x in g) for _, g in grupos]
        pcs = {x.midi % 12 for _, g in grupos for x in g}
        # fórmula (en la m.d.)
        f = None
        bajo_en_pulso = any(round(t, 6) in pulso_t for t in i_ataques if t0c - EPS <= t < t1c - EPS)
        fuera = [g for t, g in grupos if round(t, 6) not in pulso_t]
        if n_at >= 2 and len(fuera) >= 0.6 * n_at and bajo_en_pulso \
                and len([g for g in fuera if len({x.midi % 12 for x in g}) >= 2]) >= 0.6 * len(fuera):
            f = "acordes a contratiempo"
        elif n_at >= 3 and len(acordes) >= 0.75 * n_at and len(set(tops)) <= 2:
            f = "acorde repetido"
        elif n_at >= 4 and len(set(tops)) <= 2:
            f = "trémolo"
        elif len(sueltas) >= 4 and len(pcs) <= 4 and _pasos(tops) <= 0.25:
            f = "arpegio"
        # línea propia: la voz superior del piano (3 compases alrededor)
        vecinos = [x for x in (c - 1, c, c + 1) if x in psup_c]
        linea = sorted((n for x in vecinos for n in psup_c[x]), key=lambda n: n.t)
        alts = [n.midi for n in linea]
        gr_v = [g for x in vecinos for _, g in _por_ataque(d_c[x]).items()]
        acordes_v = sum(len({y.midi % 12 for y in g}) >= 2 for g in gr_v)
        s_t = {round(n.t, 6) for n in s_sup if t0c - EPS <= n.t < t1c - EPS}
        d_t = {round(n.t, 6) for n in psup_c[c]}
        homorritmo = bool(d_t) and len(d_t & s_t) >= 0.75 * len(d_t) and len(d_t & s_t) >= 0.75 * max(1, len(s_t))
        doblado = bool(d_t) and sum(1 for t in d_t if t in doblaje["pulsos_doblados"]) >= 0.5 * len(d_t)
        melodica = (len(set(alts)) >= 4 and _pasos(alts) >= 0.4 and acordes_v <= 0.5 * max(1, len(gr_v))
                    and not homorritmo and not doblado)
        # imitación: una célula de la cuerda que el piano repite después, o al revés
        imita = False
        for cel, ts in p_cel.items():
            for t in ts:
                if not (t0c - EPS <= t < t1c - EPS):
                    continue
                if any(a.unidad - EPS <= abs(x - t) <= 4 * largo_tipico + EPS for x in s_cel.get(cel, [])):
                    imita = True
                    break
            if imita:
                break
        if c in plan_piano and not doblado:
            # El plan da la melodía al piano (`secciones[].melodia = "piano"`): el piano lleva el tema aunque su voz
            # superior no lo parezca (notas largas que cruzan la barra bajo la díada de la m.i., vals de m29).
            clase[c], motivo[c] = "socio", "tema en el piano (plan)"
        elif imita and not doblado:
            clase[c], motivo[c] = "socio", "imitación"
        elif melodica and acomp[c]:
            clase[c], motivo[c] = "socio", "tema en el piano"
        elif melodica and f is None:
            clase[c], motivo[c] = "socio", "contracanto"
        elif f is not None:
            clase[c], motivo[c] = "formula", f
        elif n_at >= 3 and not melodica and (parecida(firmas[c], firmas.get(c - 1)) or parecida(firmas[c], firmas.get(c + 1))
                                             or parecida(firmas[c], firmas.get(c - 2))):
            clase[c], motivo[c] = "formula", "figura repetida"
        else:
            clase[c], motivo[c] = "neutro", ""
    duo = [c for c in clase]
    socio = [c for c in duo if clase[c] == "socio"]
    formula = [c for c in duo if clase[c] == "formula"]
    oompah = [c for c in formula if motivo[c] == "acordes a contratiempo"]
    return {"instrumento": instrumento, "doblaje": doblaje, "enmascaramiento": enmasc,
            "socio_pct": 100 * len(socio) / len(duo) if duo else 0.0,
            "oompah": oompah, "oompah_pct": 100 * len(oompah) / len(duo) if duo else 0.0,
            "formula_pct": 100 * len(formula) / len(duo) if duo else 0.0,
            "socio": socio, "formula": formula, "clase": clase, "motivo": motivo,
            "duo": len(duo), "acompana": sorted(c for c in a.compases if acomp[c]),
            "motivos": Counter(motivo[c] for c in socio + formula),
            "plan_piano": sorted(plan_piano)}


# --------------------------------------------------------------------------- aviso

def _rango(cs) -> str:
    from herramientas.analisis_global import _rango as r
    return r(cs)


def _tramos(cs, minimo: int = 2, hueco: int = 1) -> list[list[int]]:
    from herramientas.analisis_global import _agrupar
    return [g for g in _agrupar(cs, hueco) if g[-1] - g[0] + 1 >= minimo]


def _caracter(a) -> str:
    from herramientas import analisis_global as gl
    _, negras = gl.negras_por_minuto(a, None)
    return gl.caracter(negras)


def _desglose(m: dict, clase: str) -> str:
    cuenta = Counter(m["motivo"][c] for c in m[clase])
    return (" (" + ", ".join(f"{k} {v}" for k, v in cuenta.most_common()) + ")") if cuenta else ""


def _tr(gs) -> str:
    return ", ".join(_rango(g) for g in gs)


def comprobar(a, caracter: str | None = None) -> None:
    """Añade los avisos `[piano socio]` y su tabla a `a` (con la cuerda y el piano)."""
    m = medir(a)
    if m is None or m["duo"] < 8:
        return
    caracter = caracter or _caracter(a)
    u = UMBRALES.get(caracter, UMBRALES["lento"])
    d, e = m["doblaje"], m["enmascaramiento"]
    t_dob = [list(range(x, y + 1)) for x, y in d["tramos"]]
    t_masc = _tramos(e["compases"], 2)
    t_oom = _tramos(m["oompah"], 2)
    otras = [c for c in m["formula"] if c not in set(m["oompah"])]
    t_form = [g for g in _tramos(m["formula"], TRAMO_FORMULA) if any(c in otras for c in g)]
    rapido = caracter == "rapido"
    violin = m["instrumento"] == "violin"
    lineas = ["## Piano socio", "",
              f"Cuerda: {m['instrumento']}; {m['duo']} compases con la cuerda y el piano; obra "
              f"{'rápida' if rapido else 'lenta'}. Umbrales: `docs/investigacion/calibracion-h9.md`, «Piano socio».", "",
              f"- «Oom-pah» (m.d. en acordes a contratiempo, bajo en el pulso): **{m['oompah_pct']:.0f} %** de los "
              f"compases (umbral {u['oompah']:.0f} %)" + (f": c. {_tr(t_oom)}." if t_oom else "."),
              f"- Piano socio (línea propia, imitación o el tema): **{m['socio_pct']:.0f} %** de los compases"
              + (f" (mínimo {u['socio_min']:.0f} %)" if u["socio_min"] else " (sin mínimo en lo lento)")
              + _desglose(m, "socio") + f"; fórmula de cualquier tipo: {m['formula_pct']:.0f} %" + _desglose(m, "formula") + ".",
              f"- Doblaje (m.d. al unísono o a la 8.ª, en el mismo ritmo, ≥ {TRAMO_DOBLAJE} compases): "
              f"**{d['pct']:.0f} %** de los pulsos (umbral {u['doblaje']:.0f} %)"
              + (f": c. {_tr(t_dob)}." if t_dob else "."),
              f"- Enmascaramiento (el acompañamiento a ≤ {FRANJA} semitonos de la melodía"
              + (" o por encima del violín" if violin else "") + f", con la dinámica): **{e['pct']:.0f} %** de "
              f"{e['pulsos']} pulsos (sin la dinámica {e['crudo']:.0f} %; umbral {u['enmascaramiento']:.0f} %)"
              + (f"; tramos: c. {_tr(t_masc)}" if t_masc else "")
              + (f" (la cuerda tapa el canto del piano en c. {_rango(e['invertido'])})" if e["invertido"] else "") + "."]
    if t_form:
        lineas.append(f"  - Otras fórmulas, ≥ {TRAMO_FORMULA} compases seguidos: c. {_tr(t_form)}.")
    if m["socio"]:
        lineas.append(f"  - Compases de socio: c. {_rango(m['socio'])}.")
    a.tablas.append("\n".join(lineas) + "\n")

    oom = m["oompah_pct"] > u["oompah"]
    poco = u["socio_min"] and m["socio_pct"] < u["socio_min"]
    if oom or poco:
        que = []
        if oom:
            que.append(f"acordes a contratiempo en el {m['oompah_pct']:.0f} % de los compases (umbral {u['oompah']:.0f} %)")
        if poco:
            que.append(f"socio (línea propia, imitación o el tema) solo en el {m['socio_pct']:.0f} % "
                       f"(mínimo {u['socio_min']:.0f} %)")
        donde = []
        if t_oom:
            donde.append(f"«oom-pah» en c. {_tr(t_oom)}")
        if t_form:
            donde.append(f"otras fórmulas (trémolo, arpegio, figura repetida) en c. {_tr(t_form)}")
        if t_masc:
            donde.append(f"tapa la melodía en c. {_tr(t_masc)}")
        if t_dob:
            donde.append(f"dobla a la cuerda en c. {_tr(t_dob)}")
        a.aviso("piano socio", "El piano acompaña con fórmula: " + " y ".join(que) + ". Dónde: "
                + "; ".join(donde) + ". Dale material temático propio (un contracanto, la respuesta a la "
                "célula de la cuerda, el tema mientras la cuerda acompaña) y saca el acompañamiento del "
                "registro de la melodía.", [c for g in t_oom + t_form + t_masc + t_dob for c in g])
    if d["pct"] > u["doblaje"]:
        a.aviso("piano socio", f"Doblaje: la m.d. va al unísono o a la 8.ª con la cuerda, en su mismo ritmo, en el "
                f"{d['pct']:.0f} % de los pulsos (umbral {u['doblaje']:.0f} %): c. {_tr(t_dob)}. Un doblaje largo "
                f"engorda la línea y le quita al piano su voz: déjalo para un clímax.", [c for g in t_dob for c in g])
    if e["pct"] > u["enmascaramiento"]:
        a.aviso("piano socio", f"Enmascaramiento: el acompañamiento ataca a ≤ {FRANJA} semitonos de la melodía"
                + (" o por encima del violín" if violin else "") + f" en el {e['pct']:.0f} % de los pulsos, con "
                f"la dinámica (umbral {u['enmascaramiento']:.0f} %): c. {_tr(t_masc)}. Sácalo del registro de "
                f"la melodía (una 8.ª abajo, o el hueco entre el bajo y la melodía) o bájale la dinámica.",
                [c for g in t_masc for c in g])
