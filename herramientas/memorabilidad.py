"""Memorabilidad: ¿qué rasgos medibles de una melodía separan un tema célebre de una frase olvidable?

Estudio preregistrado sobre `repertorio/temas/temas.toml`: 22 temas célebres frente a 24 frases de
control de los mismos compositores (sin las piezas con `en_corpus = true`). Hipótesis, método y
resultados: `docs/investigacion/memorabilidad-temas.md`.

    python -m herramientas.memorabilidad rasgos <obra.ly|manifiesto.toml> [...] [--notas 32]
    python -m herramientas.memorabilidad validar [--permutaciones 10000] [--salida informe.md]

`rasgos` mide los rasgos de una obra nuestra (la melodía del plan, desde la primera sección que no
es del piano, como hace `expectativa.melodia_de_obra`) o de las piezas de un manifiesto, sobre sus
primeras N notas (32 por defecto, la longitud del contraste principal) y los sitúa frente a los dos
grupos de temas. `validar` reproduce el estudio entero: AUC con intervalo por *bootstrap*, p por
permutación, Holm, réplica en dos mitades por compositor, regresión logística dejando una pieza
fuera y la comparación con nuestras obras y con el corpus.

Rasgos (H = familia principal, preregistrada, que entra en Holm; E = exploratorios). Los que usan
el IC salen de `expectativa.predecir` con el modelo guardado (`repertorio/perfiles/expectativa-
modelo.json`); las medianas de IC y de entropía del corpus, de su validación cruzada.
    H1  rep_literal    ventanas de 4 notas cuyo m-type exacto (intervalos y cocientes de IOI) se repite
    H2  rep_variada    ventanas de 4 notas cuyo contorno y ritmo se repiten con otros intervalos
    H3  ganancia_stm   IC LTM − IC LTM+STM en la segunda mitad (F6)
    H4  culminacion    1 si la nota más aguda es única y cae entre el 50 % y el 85 % de la duración (F7)
    H5  contorno_tipico densidad de step.cont.glob.dir frente a fragmentos del corpus (F7, FANTASTIC)
    H6  conjuntos      fracción de intervalos de 1–2 semitonos
    H7  sorpresa_pos   picos con entropía previa baja y las 2 notas siguientes de IC bajo (F4)
    H8  cierre_ic      IC de las 2 últimas notas de cada frase (F5)
    H9  regresion      vuelta hacia la media tras un salto que lleva lejos de ella (F10)
    H10 entropia_int   entropía de los intervalos (FANTASTIC i.entropy)
    H11 distintividad  media de log DF de los m-types frente al corpus (FANTASTIC mtcf.mean.log.DF)
    H12 entropia_dur   entropía de las duraciones
    E1 npvi, E2 ambito, E3 notas_pulso, E4 pendiente_giros, E0 ic_medio
Solo biblioteca estándar.
"""
from __future__ import annotations

import argparse
import glob
import math
import random
import statistics
import sys
import tomllib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import expectativa as ex  # noqa: E402

TEMAS = RAIZ / "repertorio" / "temas" / "temas.toml"
EPS = 1e-6
N_PRINCIPAL = 32           # notas del contraste principal (control de la longitud)
SEMILLA = 20261214

OBRAS = [
    "obras/2026-12-13-romanza-en-sol/romanza-en-sol.ly",
    "obras/2026-12-13-largo-en-do/largo-en-do.ly",
    "obras/2026-12-13-arioso-en-re/arioso-en-re.ly",
    "obras/2026-12-13-romanza-en-vela/romanza-en-vela.ly",
    "obras/2026-12-13-lamento-camino-alto/lamento-camino-alto.ly",
    "obras/2026-12-13-intermezzo-primera-luz/intermezzo-primera-luz.ly",
]

# (clave, nombre, dirección preregistrada: +1 = más alto en las célebres, −1 = más bajo)
PRINCIPALES = [
    ("rep_literal", "H1 repetición literal (m-types de 4 notas)", +1),
    ("rep_variada", "H2 repetición variada (contorno y ritmo)", +1),
    ("ganancia_stm", "H3 ganancia del STM, 2.ª mitad (F6)", +1),
    ("culminacion", "H4 culminación única y en 50–85 % (F7)", +1),
    ("contorno_tipico", "H5 contorno global típico (F7)", +1),
    ("conjuntos", "H6 grados conjuntos", +1),
    ("sorpresa_pos", "H7 sorpresa positiva (F4)", +1),
    ("cierre_ic", "H8 IC del cierre de frase (F5)", -1),
    ("regresion", "H9 regresión tras el salto (F10)", +1),
    ("entropia_int", "H10 entropía de intervalos", -1),
    ("distintividad", "H11 log DF de los m-types (distintividad)", -1),
    ("entropia_dur", "H12 entropía de duraciones", -1),
]
EXPLORATORIOS = [
    ("npvi", "E1 nPVI de los IOI", +1),
    ("ambito", "E2 ámbito (semitonos)", -1),
    ("notas_pulso", "E3 notas por pulso", -1),
    ("pendiente_giros", "E4 pendiente entre puntos de giro", -1),
    ("ic_medio", "E0 IC medio (control de la tubería)", +1),
]
TODOS = PRINCIPALES + EXPLORATORIOS
NOMBRE = {k: n for k, n, _ in TODOS}
DIRECCION = {k: d for k, _, d in TODOS}
MODELO_PREREG = ["rep_literal", "contorno_tipico", "distintividad"]


# --------------------------------------------------------------------------- melodías

def recortar(mel: ex.Melodia, a: int, b: int) -> ex.Melodia:
    """Las notas [a, b) de la melodía, con sus cortes desplazados (la primera no tiene previa)."""
    notas = [ex.Nota(n.t, n.dur, n.midi) for n in mel.notas[a:b]]
    cortes = {c - a for c in mel.cortes if a < c < b}
    return ex.Melodia(mel.id, notas, mel.tonica, mel.mayor, mel.u, dict(mel.inicio), cortes)


def cargar_temas(ruta: Path = TEMAS) -> list[tuple[dict, ex.Melodia]]:
    """(pieza, melodía) de los temas, sin las que están en el corpus de entrenamiento."""
    piezas = tomllib.loads(ruta.read_text(encoding="utf-8"))["pieza"]
    return [(p, ex.melodia_de_pieza(p)) for p in piezas if not p.get("en_corpus")]


def tema_de_obra(ly: Path) -> ex.Melodia:
    """La melodía de una obra nuestra desde el comienzo del tema: la primera sección del plan cuya
    melodía no es del piano (se salta la introducción o el ritornello del piano)."""
    mel = ex.melodia_de_obra(ly)
    plan_ruta = ly.parent / "plan.toml"
    plan = tomllib.loads(plan_ruta.read_text(encoding="utf-8")) if plan_ruta.exists() else {}
    secs = [s for s in plan.get("secciones", []) if "inicio" in s]
    c0 = next((int(s["inicio"]) for s in secs if s.get("melodia") and s["melodia"] != "piano"), None)
    if c0 is None:
        return mel
    k = next((i for i, n in enumerate(mel.notas) if mel.compas_y_pos(n.t)[0] >= c0), 0)
    return recortar(mel, k, len(mel.notas))


# --------------------------------------------------------------------------- referencia del corpus

@dataclass
class Referencia:
    umbral_alto: float                # IC alto (percentil 90 del corpus, del modelo guardado)
    mediana_ic: float                 # mediana del IC nota a nota del corpus (LOO)
    mediana_h: float                  # mediana de la entropía previa del corpus (LOO)
    df: dict[tuple, int]              # m-type de clases → nº de piezas del corpus que lo contienen
    n_docs: int
    corpus: list[ex.Melodia]          # representantes (una pieza por familia)
    loo: dict[str, list[ex.Prediccion]]
    ltm_loo: dict[str, ex.Modelo]
    globdir: dict[int, list[float]]   # longitud del fragmento → step.cont.glob.dir de los fragmentos


def referencia(ltm_datos: dict, avisar=print) -> Referencia:
    avisar("corpus: validación cruzada para las medianas de IC y entropía…")
    mels, _ = ex.cargar_corpus(avisar=lambda *_: None)
    fam = ex.familias(mels)
    reps = ex.representantes(mels, fam)
    par = ltm_datos["parametros"]
    sesgos = (par["sesgo_puntos"], par["sesgo_ltm_stm"])
    loo, ltms = {}, {}
    for m in reps:
        ltm = ex.Modelo(par["orden"]).entrenar([x for x in reps if x.id not in fam[m.id]])
        ltms[m.id] = ltm
        loo[m.id] = ex.predecir(m, ltm, par["orden"], par["ventana"], sesgos=sesgos)
    todas = [p for m in reps for p in ex.validas(loo[m.id])]
    df: Counter = Counter()
    for m in reps:
        df.update(set(mtypes_clase(m)))
    return Referencia(ltm_datos["referencia"]["umbral_ic_alto"], statistics.median(p.ic for p in todas),
                      statistics.median(p.h for p in todas), dict(df), len(reps), reps, loo, ltms, {})


def globdir_referencia(ref: Referencia, largo: int) -> list[float]:
    """step.cont.glob.dir de los fragmentos consecutivos de `largo` notas de las piezas del corpus."""
    if largo not in ref.globdir:
        vals = []
        for m in ref.corpus:
            for a, b in m.segmentos():
                for k in range(a, b - largo + 1, largo):
                    vals.append(glob_dir(recortar(m, k, k + largo)))
        ref.globdir[largo] = vals
    return ref.globdir[largo]


# --------------------------------------------------------------------------- rasgos

def _pares(mel: ex.Melodia) -> list[int]:
    """Índices k con un intervalo k → k+1 dentro de la misma línea."""
    return [k for k in range(len(mel.notas) - 1) if mel.previa(k + 1)]


def _iois(mel: ex.Melodia) -> list[float]:
    """IOI de cada nota (hasta el ataque siguiente; la última, su duración)."""
    ns = mel.notas
    return [max(ns[k + 1].t - ns[k].t, EPS) for k in range(len(ns) - 1)] + ([max(ns[-1].dur, EPS)] if ns else [])


def _clase_int(iv: int) -> int:
    """Clase de intervalo con signo: 0; 1–2; 3–4; 5; 6; 7; 8–9; 10–11; 12 o más (17 clases)."""
    a = abs(iv)
    c = 0 if a == 0 else 1 if a <= 2 else 2 if a <= 4 else 3 if a == 5 else 4 if a == 6 else \
        5 if a == 7 else 6 if a <= 9 else 7 if a <= 11 else 8
    return c if iv >= 0 else -c


def _clase_ioi(r: float) -> str:
    return "q" if r < 0.8 else "l" if r > 1.25 else "e"


def _simbolos(mel: ex.Melodia) -> list[tuple | None]:
    """Por cada nota k con intervalo hacia k+1: (intervalo, cociente de IOI exacto, clase de
    intervalo, clase de IOI, contorno). None si el par cruza un corte."""
    ns, io = mel.notas, _iois(mel)
    res: list[tuple | None] = []
    for k in range(len(ns) - 1):
        if not mel.previa(k + 1):
            res.append(None)
            continue
        iv = ns[k + 1].midi - ns[k].midi
        r = io[k + 1] / io[k]
        res.append((iv, round(r, 3), _clase_int(iv), _clase_ioi(r), (iv > 0) - (iv < 0)))
    return res


def _ventanas(sims: list, largo: int):
    for k in range(len(sims) - largo + 1):
        w = sims[k:k + largo]
        if all(s is not None for s in w):
            yield w


def mtypes_clase(mel: ex.Melodia, n_max: int = 5) -> list[tuple]:
    """m-types de 1 a n_max pares de notas (clase de intervalo × clase de IOI), uno por aparición."""
    sims = _simbolos(mel)
    res = []
    for largo in range(1, n_max + 1):
        res += [tuple((s[2], s[3]) for s in w) for w in _ventanas(sims, largo)]
    return res


def glob_dir(mel: ex.Melodia, puntos: int = 64) -> float:
    """step.cont.glob.dir (FANTASTIC): la altura remuestreada en `puntos` instantes, ponderada por la
    duración, correlacionada con el tiempo."""
    ns = mel.notas
    if len(ns) < 2:
        return 0.0
    t0, t1 = ns[0].t, ns[-1].t + ns[-1].dur
    alt = []
    for j in range(puntos):
        t = t0 + (t1 - t0) * (j + 0.5) / puntos
        k = max(i for i, n in enumerate(ns) if n.t <= t + EPS) if t >= ns[0].t else 0
        alt.append(ns[k].midi)
    xs = list(range(puntos))
    mx, my = statistics.mean(xs), statistics.mean(alt)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, alt))
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in alt))
    return sxy / (sx * sy) if sx and sy else 0.0


def densidad(x: float, vals: list[float]) -> float:
    """Densidad de x con un núcleo gaussiano sobre vals (ancho de Silverman)."""
    if len(vals) < 2:
        return float("nan")
    s = statistics.pstdev(vals) or 1.0
    h = 1.06 * s * len(vals) ** -0.2
    return sum(math.exp(-0.5 * ((x - v) / h) ** 2) for v in vals) / (len(vals) * h * math.sqrt(2 * math.pi))


def _entropia(xs) -> float:
    c = Counter(xs)
    n = sum(c.values())
    return -sum(v / n * math.log2(v / n) for v in c.values()) if n else float("nan")


def _pendiente_giros(mel: ex.Melodia) -> float:
    """int.cont.grad.mean (aprox.): media del |Δaltura/Δtiempo| (semitonos por pulso) entre puntos de
    giro, sin las bordaduras (giro de 1–2 semitonos entre dos notas iguales)."""
    ns = []
    for n in mel.notas:                      # notas repetidas seguidas: una sola
        if not ns or ns[-1].midi != n.midi:
            ns.append(n)
    if len(ns) < 2:
        return 0.0
    giros = [0]
    for k in range(1, len(ns) - 1):
        a, b, c = ns[k - 1].midi, ns[k].midi, ns[k + 1].midi
        if (b - a) * (c - b) < 0:
            bordadura = a == c and abs(b - a) <= 2
            if not bordadura:
                giros.append(k)
    giros.append(len(ns) - 1)
    pend = [abs(ns[j].midi - ns[i].midi) / max((ns[j].t - ns[i].t) / mel.u, EPS) for i, j in zip(giros, giros[1:])]
    return statistics.mean(pend) if pend else 0.0


def rasgos(mel: ex.Melodia, preds: list[ex.Prediccion], ref: Referencia,
           ultima_abierta: bool = False) -> dict[str, float]:
    """Rasgos de una melodía. `ultima_abierta`: la melodía es un recorte que corta su última frase
    (esa frase no cierra y no cuenta para el cierre, H8)."""
    nan = float("nan")
    ns, u = mel.notas, mel.u
    sims = _simbolos(mel)
    r: dict[str, float] = {"notas": len(ns)}

    # H1, H2: repetición de motivos de 4 notas
    vent = list(_ventanas(sims, 3))
    exactos = Counter(tuple((s[0], s[1]) for s in w) for w in vent)
    forma: dict[tuple, set] = {}
    for w in vent:
        forma.setdefault(tuple((s[4], s[3]) for s in w), set()).add(tuple((s[0], s[1]) for s in w))
    if vent:
        r["rep_literal"] = sum(exactos[tuple((s[0], s[1]) for s in w)] >= 2 for w in vent) / len(vent)
        r["rep_variada"] = sum(len(forma[tuple((s[4], s[3]) for s in w)]) >= 2 for w in vent) / len(vent)
    else:
        r["rep_literal"] = r["rep_variada"] = nan

    val = ex.validas(preds)
    por_i = {p.i: p for p in val}
    # H3: ganancia del STM en la segunda mitad
    seg = [p for p in val if p.i >= len(ns) / 2]
    r["ganancia_stm"] = statistics.mean(p.ic_ltm - p.ic for p in seg) if seg else nan

    # H4: culminación única y tardía
    alt = [n.midi for n in ns]
    mx = max(alt)
    rachas = [k for k in range(len(ns)) if alt[k] == mx and (k == 0 or alt[k - 1] != mx)]
    t0, t1 = ns[0].t, ns[-1].t + ns[-1].dur
    pos = (ns[rachas[0]].t - t0) / max(t1 - t0, EPS)
    r["culminacion"] = float(len(rachas) == 1 and 0.5 <= pos <= 0.85)
    r["pos_culminacion"] = pos

    # H5: contorno global típico
    r["glob_dir"] = glob_dir(mel)
    r["contorno_tipico"] = densidad(r["glob_dir"], globdir_referencia(ref, len(ns)))

    # H6: grados conjuntos (sin cruzar silencios de un pulso o más)
    ivs = [ns[k + 1].midi - ns[k].midi for k in _pares(mel) if ns[k + 1].t - ns[k].fin < u - EPS]
    r["conjuntos"] = sum(1 <= abs(x) <= 2 for x in ivs) / len(ivs) if ivs else nan

    # H7: sorpresa positiva
    picos = [p for p in val if p.ic >= ref.umbral_alto and p.i + 2 < len(ns)]
    if picos:
        def resuelve(p):
            sig = [por_i.get(p.i + 1), por_i.get(p.i + 2)]
            return p.h < ref.mediana_h and all(q is not None and q.ic < ref.mediana_ic for q in sig)
        r["sorpresa_pos"] = sum(resuelve(p) for p in picos) / len(picos)
    else:
        r["sorpresa_pos"] = nan
    r["picos"] = len([p for p in val if p.ic >= ref.umbral_alto])

    # H8: cierre de frase
    frase = mel.frases()
    ultimas = []
    for f in set(frase) - ({frase[-1]} if ultima_abierta and frase else set()):
        idx = [k for k, x in enumerate(frase) if x == f]
        if len(idx) >= 3:
            ultimas += [por_i[k].ic for k in idx[-2:] if k in por_i]
    r["cierre_ic"] = statistics.mean(ultimas) if ultimas else nan

    # H9: regresión tras el salto
    mu, sd = statistics.mean(alt), statistics.pstdev(alt)
    casos = []
    for k in _pares(mel):
        if abs(alt[k + 1] - alt[k]) >= 5 and sd and abs(alt[k + 1] - mu) >= sd and k + 2 < len(ns) and mel.previa(k + 2):
            sig = alt[k + 2] - alt[k + 1]
            casos.append(sig != 0 and (sig > 0) == (mu > alt[k + 1]))
    r["regresion"] = sum(casos) / len(casos) if casos else nan

    # H10, H11, H12
    r["entropia_int"] = _entropia(s[0] for s in sims if s is not None)
    mt = mtypes_clase(mel)
    r["distintividad"] = (statistics.mean(math.log((ref.df.get(m, 0) + 0.5) / (ref.n_docs + 1)) for m in mt)
                          if mt else nan)
    r["entropia_dur"] = _entropia(round(n.dur / u, 3) for n in ns)

    # exploratorios
    io = _iois(mel)[:-1]
    r["npvi"] = (100 * statistics.mean(abs(a - b) / ((a + b) / 2) for a, b in zip(io, io[1:]))
                 if len(io) > 1 else nan)
    r["ambito"] = mx - min(alt)
    r["notas_pulso"] = len(ns) / max((t1 - t0) / u, EPS)
    r["pendiente_giros"] = _pendiente_giros(mel)
    r["ic_medio"] = statistics.mean(p.ic for p in val) if val else nan
    return r


# --------------------------------------------------------------------------- medición

class Medidor:
    """Predicciones con el modelo guardado y rasgos de una melodía, entera o en sus primeras N notas."""

    def __init__(self, avisar=print):
        self.ltm, self.datos = ex.cargar_modelo()
        par = self.datos["parametros"]
        self.orden, self.ventana = par["orden"], par["ventana"]
        self.sesgos = (par["sesgo_puntos"], par["sesgo_ltm_stm"])
        self.ref = referencia(self.datos, avisar)

    def medir(self, mel: ex.Melodia, n: int | None = None, ltm: ex.Modelo | None = None) -> dict[str, float]:
        m = recortar(mel, 0, n) if n else mel
        abierta = False
        if n and n < len(mel.notas):
            fr = mel.frases()
            abierta = fr[n - 1] == fr[n]          # el recorte cae dentro de una frase
        preds = ex.predecir(m, ltm or self.ltm, self.orden, self.ventana, sesgos=self.sesgos)
        return rasgos(m, preds, self.ref, abierta)


# --------------------------------------------------------------------------- estadística

def rangos(xs: list[float]) -> list[float]:
    orden = sorted(range(len(xs)), key=lambda k: xs[k])
    r = [0.0] * len(xs)
    k = 0
    while k < len(orden):
        j = k
        while j + 1 < len(orden) and xs[orden[j + 1]] == xs[orden[k]]:
            j += 1
        for q in range(k, j + 1):
            r[orden[q]] = (k + j) / 2 + 1
        k = j + 1
    return r


def auc(pos: list[float], neg: list[float]) -> float:
    """P(pos > neg), empates a ½ (Mann-Whitney)."""
    pos = [x for x in pos if not math.isnan(x)]
    neg = [x for x in neg if not math.isnan(x)]
    if not pos or not neg:
        return float("nan")
    r = rangos(pos + neg)
    return (sum(r[:len(pos)]) - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def auc_ic(pos, neg, rng: random.Random, reps: int = 2000) -> tuple[float, float]:
    pos = [x for x in pos if not math.isnan(x)]
    neg = [x for x in neg if not math.isnan(x)]
    vals = sorted(auc([rng.choice(pos) for _ in pos], [rng.choice(neg) for _ in neg]) for _ in range(reps))
    return vals[int(0.025 * reps)], vals[int(0.975 * reps) - 1]


def p_permutacion(pos, neg, rng: random.Random, reps: int = 10000) -> float:
    """p bilateral: |AUC permutado − ½| ≥ |AUC observado − ½|."""
    pos = [x for x in pos if not math.isnan(x)]
    neg = [x for x in neg if not math.isnan(x)]
    n1, n2 = len(pos), len(neg)
    if not n1 or not n2:
        return float("nan")
    r = rangos(pos + neg)
    obs = abs((sum(r[:n1]) - n1 * (n1 + 1) / 2) / (n1 * n2) - 0.5)
    idx = list(range(n1 + n2))
    cuenta = 0
    for _ in range(reps):
        s = sum(r[k] for k in rng.sample(idx, n1))
        if abs((s - n1 * (n1 + 1) / 2) / (n1 * n2) - 0.5) >= obs - 1e-12:
            cuenta += 1
    return (cuenta + 1) / (reps + 1)


def p_normal(pos, neg, unilateral: int = 0) -> float:
    """p de Mann-Whitney por aproximación normal, con corrección por empates. unilateral = +1 (AUC > ½),
    −1 (AUC < ½) o 0 (bilateral)."""
    pos = [x for x in pos if not math.isnan(x)]
    neg = [x for x in neg if not math.isnan(x)]
    n1, n2 = len(pos), len(neg)
    if n1 < 2 or n2 < 2:
        return float("nan")
    todos = pos + neg
    r = rangos(todos)
    u = sum(r[:n1]) - n1 * (n1 + 1) / 2
    n = n1 + n2
    t = sum(c ** 3 - c for c in Counter(todos).values())
    var = n1 * n2 / 12 * ((n + 1) - t / (n * (n - 1)))
    if var <= 0:
        return 1.0
    z = (u - n1 * n2 / 2) / math.sqrt(var)
    cola = lambda x: 0.5 * math.erfc(x / math.sqrt(2))  # noqa: E731
    if unilateral > 0:
        return cola(z)
    if unilateral < 0:
        return cola(-z)
    return min(1.0, 2 * cola(abs(z)))


def holm(ps: list[float]) -> list[float]:
    orden = sorted(range(len(ps)), key=lambda k: ps[k])
    m, res, acum = len(ps), [1.0] * len(ps), 0.0
    for j, k in enumerate(orden):
        acum = max(acum, min(1.0, (m - j) * ps[k]))
        res[k] = acum
    return res


# --------------------------------------------------------------------------- regresión logística

def _logistica(X: list[list[float]], y: list[int], ridge: float = 1.0, iters: int = 50) -> list[float]:
    """Regresión logística con penalización L2 (sin penalizar la constante), por Newton-Raphson."""
    d = len(X[0]) + 1
    w = [0.0] * d
    Z = [[1.0, *x] for x in X]
    for _ in range(iters):
        g = [0.0] * d
        H = [[0.0] * d for _ in range(d)]
        for z, t in zip(Z, y):
            s = sum(a * b for a, b in zip(w, z))
            p = 1 / (1 + math.exp(-max(-30, min(30, s))))
            for a in range(d):
                g[a] += (p - t) * z[a]
                for b in range(d):
                    H[a][b] += p * (1 - p) * z[a] * z[b]
        for a in range(1, d):
            g[a] += ridge * w[a]
            H[a][a] += ridge
        paso = _resolver(H, g)
        w = [a - b for a, b in zip(w, paso)]
        if max(abs(x) for x in paso) < 1e-8:
            break
    return w


def _resolver(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[piv] = M[piv], M[c]
        if abs(M[c][c]) < 1e-12:
            M[c][c] = 1e-12
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]


def _estandarizar(filas: list[dict], claves: list[str], ent: list[int]):
    """Medias, DE y medianas (para imputar) calculadas solo con las filas de entrenamiento."""
    med = {k: statistics.median([filas[i][k] for i in ent if not math.isnan(filas[i][k])]) for k in claves}
    def valor(i, k):
        v = filas[i][k]
        return med[k] if math.isnan(v) else v
    mu = {k: statistics.mean(valor(i, k) for i in ent) for k in claves}
    sd = {k: statistics.pstdev([valor(i, k) for i in ent]) or 1.0 for k in claves}
    return lambda i: [(valor(i, k) - mu[k]) / sd[k] for k in claves]


def loo_logistica(filas: list[dict], y: list[int], claves: list[str] | None = None,
                  elegir: int = 0, candidatas: list[str] | None = None) -> tuple[list[float], list[list[str]]]:
    """Probabilidad de «célebre» de cada pieza con un modelo entrenado sin ella. Si `elegir` > 0, los
    rasgos se eligen dentro de cada pliegue: los `elegir` de `candidatas` con mayor |AUC − ½| en el
    entrenamiento."""
    probs, elegidos = [], []
    n = len(filas)
    for i in range(n):
        ent = [j for j in range(n) if j != i]
        cl = claves
        if elegir:
            def fuerza(k):
                a = auc([filas[j][k] for j in ent if y[j]], [filas[j][k] for j in ent if not y[j]])
                return -1 if math.isnan(a) else abs(a - 0.5)
            cl = sorted(candidatas, key=fuerza, reverse=True)[:elegir]
        elegidos.append(cl)
        f = _estandarizar(filas, cl, ent)
        w = _logistica([f(j) for j in ent], [y[j] for j in ent])
        s = w[0] + sum(a * b for a, b in zip(w[1:], f(i)))
        probs.append(1 / (1 + math.exp(-max(-30, min(30, s)))))
    return probs, elegidos


# --------------------------------------------------------------------------- réplica

def estratos(piezas: list[dict]) -> dict[str, str]:
    """id → estrato: los compositores unidos por las parejas célebre–control (la célebre i va con el
    control i del manifiesto), para que un compositor no quede en las dos mitades. `piezas` debe ser
    el manifiesto completo (con las piezas en_corpus), o las parejas se desalinean."""
    cel = [p for p in piezas if p["grupo"] == "celebre"]
    con = [p for p in piezas if p["grupo"] == "control"]
    padre: dict[str, str] = {}

    def raiz(x):
        padre.setdefault(x, x)
        while padre[x] != x:
            x = padre[x]
        return x
    for a, b in zip(cel, con):
        padre[raiz(a["compositor"])] = raiz(b["compositor"])
    for p in piezas:
        raiz(p["compositor"])
    grupos: dict[str, list[str]] = {}
    for c in padre:
        grupos.setdefault(raiz(c), []).append(c)
    nombre = {r: " + ".join(sorted(cs)) for r, cs in grupos.items()}
    return {p["id"]: nombre[raiz(p["compositor"])] for p in piezas}


# --------------------------------------------------------------------------- informe

def _f(x, d=2) -> str:
    return "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}".replace(".", ",")


def _p(x) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "—"
    return "< 0,001" if x < 0.001 else f"{x:.3f}".replace(".", ",")


def validar(permutaciones: int = 10000, bootstrap: int = 2000, particiones: int = 500,
            perm_modelo: int = 200, avisar=print) -> str:
    rng = random.Random(SEMILLA)
    med = Medidor(avisar)
    temas = cargar_temas()
    piezas = [p for p, _ in temas]
    y = [int(p["grupo"] == "celebre") for p in piezas]
    largos = [len(m.notas) for _, m in temas]
    n_min = min(largos)
    avisar(f"{len(temas)} temas ({sum(y)} célebres, {len(y) - sum(y)} controles); longitud mínima {n_min} notas")
    filas = {"entero": [med.medir(m) for _, m in temas],
             "N32": [med.medir(m, N_PRINCIPAL) for _, m in temas],
             "Nmin": [med.medir(m, n_min) for _, m in temas]}
    claves = [k for k, _, _ in TODOS]
    principales = [k for k, _, _ in PRINCIPALES]

    def grupos(fs, k, idx=None):
        idx = range(len(fs)) if idx is None else idx
        return [fs[i][k] for i in idx if y[i]], [fs[i][k] for i in idx if not y[i]]

    res: dict[str, dict[str, dict]] = {}
    for nombre, fs in filas.items():
        res[nombre] = {}
        for k in claves:
            pos, neg = grupos(fs, k)
            a = auc(pos, neg)
            reg = {"auc": a, "n": sum(not math.isnan(x) for x in pos + neg),
                   "cel": statistics.median([x for x in pos if not math.isnan(x)] or [float("nan")]),
                   "con": statistics.median([x for x in neg if not math.isnan(x)] or [float("nan")])}
            if nombre != "Nmin" or k in principales:
                reg["ic"] = auc_ic(pos, neg, rng, bootstrap)
                reg["p"] = p_permutacion(pos, neg, rng, permutaciones)
            res[nombre][k] = reg
        avisar(f"  AUC calculados: {nombre}")
    for nombre in ("N32", "entero"):
        hp = holm([res[nombre][k]["p"] for k in principales])
        for k, h in zip(principales, hp):
            res[nombre][k]["holm"] = h
    sobreviven = [k for k in principales if res["N32"][k]["holm"] < 0.05
                  and (res["N32"][k]["auc"] - 0.5) * DIRECCION[k] > 0]

    # ---- réplica: partición fijada (orden alfabético de estratos, alternando)
    est = estratos(tomllib.loads(TEMAS.read_text(encoding="utf-8"))["pieza"])
    lista = sorted(set(est.values()))
    mitad_fija = {s: i % 2 for i, s in enumerate(lista)}
    fs = filas["N32"]

    def mitades(asig):
        A = [i for i, p in enumerate(piezas) if asig[est[p["id"]]] == 0]
        B = [i for i, p in enumerate(piezas) if asig[est[p["id"]]] == 1]
        return A, B
    A, B = mitades(mitad_fija)
    replica = {}
    for k in principales:
        fila = {}
        for nom, d, c in (("A→B", A, B), ("B→A", B, A)):
            pd_, nd_ = grupos(fs, k, d)
            pc_, nc_ = grupos(fs, k, c)
            a_d, a_c = auc(pd_, nd_), auc(pc_, nc_)
            p_d = p_permutacion(pd_, nd_, rng, 5000)
            signo = 1 if a_d > 0.5 else -1
            p_c = p_normal(pc_, nc_, signo)
            fila[nom] = (a_d, p_d, a_c, p_c, p_d < 0.05 and p_c < 0.05 and (a_c - 0.5) * signo > 0)
        replica[k] = fila
    # ---- réplica: particiones aleatorias por estrato
    tasa = {k: [0, 0] for k in principales}     # [descubiertos, confirmados] en la dirección preregistrada
    hechas = 0
    while hechas < particiones:
        asig = {s: rng.randint(0, 1) for s in lista}
        A2, B2 = mitades(asig)
        if min(sum(y[i] for i in A2), sum(1 - y[i] for i in A2), sum(y[i] for i in B2), sum(1 - y[i] for i in B2)) < 8:
            continue
        hechas += 1
        for k in principales:
            d = DIRECCION[k]
            for d_idx, c_idx in ((A2, B2), (B2, A2)):
                if p_normal(*grupos(fs, k, d_idx), d) < 0.05:
                    tasa[k][0] += 1
                    if p_normal(*grupos(fs, k, c_idx), d) < 0.05:
                        tasa[k][1] += 1

    # ---- modelo combinado
    avisar("  regresión logística (LOO)…")
    prob_pre, _ = loo_logistica(fs, y, MODELO_PREREG)
    a_pre = auc([p for p, t in zip(prob_pre, y) if t], [p for p, t in zip(prob_pre, y) if not t])
    prob_sel, eleg = loo_logistica(fs, y, elegir=3, candidatas=principales)
    a_sel = auc([p for p, t in zip(prob_sel, y) if t], [p for p, t in zip(prob_sel, y) if not t])
    ic_pre = auc_ic([p for p, t in zip(prob_pre, y) if t], [p for p, t in zip(prob_pre, y) if not t], rng, bootstrap)
    ic_sel = auc_ic([p for p, t in zip(prob_sel, y) if t], [p for p, t in zip(prob_sel, y) if not t], rng, bootstrap)
    nulos_pre, nulos_sel = [], []
    for _ in range(perm_modelo):
        yp = y[:]
        rng.shuffle(yp)
        pp, _ = loo_logistica(fs, yp, MODELO_PREREG)
        nulos_pre.append(auc([p for p, t in zip(pp, yp) if t], [p for p, t in zip(pp, yp) if not t]))
        ps, _ = loo_logistica(fs, yp, elegir=3, candidatas=principales)
        nulos_sel.append(auc([p for p, t in zip(ps, yp) if t], [p for p, t in zip(ps, yp) if not t]))
    p_pre = (sum(x >= a_pre for x in nulos_pre) + 1) / (perm_modelo + 1)
    p_sel = (sum(x >= a_sel for x in nulos_sel) + 1) / (perm_modelo + 1)
    elegidos = Counter(k for e in eleg for k in e)

    # ---- nuestras obras y el corpus (primeras 32 notas del tema)
    avisar("  nuestras obras y el corpus…")
    obras = []
    for ruta in OBRAS:
        mel = tema_de_obra(RAIZ / ruta)
        obras.append((Path(ruta).stem, med.medir(mel, N_PRINCIPAL)))
    corpus = [(m.id, med.medir(m, N_PRINCIPAL, med.ref.ltm_loo[m.id])) for m in med.ref.corpus]
    w_todos = None
    f_todos = _estandarizar(fs, MODELO_PREREG, list(range(len(fs))))
    w_todos = _logistica([f_todos(i) for i in range(len(fs))], y)

    return informe(res, filas, piezas, y, n_min, largos, sobreviven, est, mitad_fija, A, B, replica, tasa,
                   hechas, (a_pre, ic_pre, p_pre), (a_sel, ic_sel, p_sel), elegidos, obras, corpus, fs, w_todos,
                   permutaciones, bootstrap, perm_modelo)


def _prob(w, fs, fila):
    """Probabilidad de «célebre» del modelo preregistrado entrenado con los 46 temas."""
    idx = list(range(len(fs)))
    med_ = {k: statistics.median([fs[i][k] for i in idx if not math.isnan(fs[i][k])]) for k in MODELO_PREREG}
    def v(f, k):
        return med_[k] if math.isnan(f[k]) else f[k]
    mu = {k: statistics.mean(v(fs[i], k) for i in idx) for k in MODELO_PREREG}
    sd = {k: statistics.pstdev([v(fs[i], k) for i in idx]) or 1.0 for k in MODELO_PREREG}
    s = w[0] + sum(b * (v(fila, k) - mu[k]) / sd[k] for b, k in zip(w[1:], MODELO_PREREG))
    return 1 / (1 + math.exp(-s))


def _percentil_en(x, vals):
    vals = [v for v in vals if not math.isnan(v)]
    if math.isnan(x) or not vals:
        return float("nan")
    return 100 * (sum(v < x for v in vals) + 0.5 * sum(v == x for v in vals)) / len(vals)


def informe(res, filas, piezas, y, n_min, largos, sobreviven, est, mitad_fija, A, B, replica, tasa, hechas,
            pre, sel, elegidos, obras, corpus, fs, w_todos, permutaciones, bootstrap, perm_modelo) -> str:
    L = []
    cortos = sum(n < N_PRINCIPAL for n in largos)
    L += ["## Resultados (generado por `python -m herramientas.memorabilidad validar`)", "",
          f"- {len(piezas)} temas: {sum(y)} célebres y {len(y) - sum(y)} controles. Longitud: célebres "
          f"{_f(statistics.mean(n for n, t in zip(largos, y) if t), 1)} notas de media, controles "
          f"{_f(statistics.mean(n for n, t in zip(largos, y) if not t), 1)}; mínimo común {n_min}.",
          f"- N = {N_PRINCIPAL}: {cortos} temas tienen menos notas y entran enteros "
          f"({sum(1 for n, t in zip(largos, y) if n < N_PRINCIPAL and t)} célebres, "
          f"{sum(1 for n, t in zip(largos, y) if n < N_PRINCIPAL and not t)} controles).",
          f"- AUC = P(célebre > control). IC al 95 % por *bootstrap* estratificado ({bootstrap}); p bilateral por "
          f"permutación ({permutaciones}); Holm sobre los 12 principales. Dirección: la preregistrada "
          f"(«>» = más alto en las célebres, «<» = más bajo).", "",
          f"### Contraste principal: primeras {N_PRINCIPAL} notas", "",
          "| Rasgo | Dir. | AUC | IC 95 % | p | p Holm | mediana célebres | mediana controles | n | AUC tema entero | AUC N = "
          f"{n_min} |", "|---|:-:|---:|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k, nombre, d in TODOS:
        r, e, m = res["N32"][k], res["entero"][k], res["Nmin"][k]
        holm_txt = _p(r["holm"]) if "holm" in r else "(expl.)"
        L.append(f"| {nombre} | {'>' if d > 0 else '<'} | {_f(r['auc'])} | {_f(r['ic'][0])}–{_f(r['ic'][1])} | "
                 f"{_p(r['p'])} | {holm_txt} | {_f(r['cel'], 3)} | {_f(r['con'], 3)} | {r['n']} | {_f(e['auc'])} | "
                 f"{_f(m['auc'])} |")
    L += ["", "### Tema entero (sin control de la longitud)", "",
          "| Rasgo | AUC | IC 95 % | p | p Holm | mediana célebres | mediana controles |",
          "|---|---:|---|---:|---:|---:|---:|"]
    for k, nombre, d in TODOS:
        r = res["entero"][k]
        L.append(f"| {nombre} | {_f(r['auc'])} | {_f(r['ic'][0])}–{_f(r['ic'][1])} | {_p(r['p'])} | "
                 f"{_p(r['holm']) if 'holm' in r else '(expl.)'} | {_f(r['cel'], 3)} | {_f(r['con'], 3)} |")
    L += ["", "**Dependencia de la longitud** (|AUC entero − AUC N = 32| ≥ 0,08): " +
          (", ".join(f"{NOMBRE[k]} ({_f(res['entero'][k]['auc'])} → {_f(res['N32'][k]['auc'])})" for k, _, _ in TODOS
                     if abs(res['entero'][k]['auc'] - res['N32'][k]['auc']) >= 0.08) or "ninguno"), "",
          "**Sobreviven a Holm en N = 32, en la dirección preregistrada:** " +
          (", ".join(NOMBRE[k] for k in sobreviven) or "**ninguno**"), ""]
    sob_ent = [k for k, _, _ in PRINCIPALES if res["entero"][k]["holm"] < 0.05
               and (res["entero"][k]["auc"] - 0.5) * DIRECCION[k] > 0]
    L += ["**Con el tema entero:** " + (", ".join(NOMBRE[k] for k in sob_ent) or "ninguno"), ""]

    # réplica
    mA = sorted(s for s, h in mitad_fija.items() if h == 0)
    mB = sorted(s for s, h in mitad_fija.items() if h == 1)
    L += ["### Réplica en dos mitades por compositor (N = 32)", "",
          f"- Mitad A ({sum(y[i] for i in A)} célebres, {len(A) - sum(y[i] for i in A)} controles): " + "; ".join(mA) + ".",
          f"- Mitad B ({sum(y[i] for i in B)} célebres, {len(B) - sum(y[i] for i in B)} controles): " + "; ".join(mB) + ".",
          "- Descubrir: p < 0,05 por permutación (5000) en una mitad; confirmar: misma dirección y p unilateral < 0,05 "
          "(Mann-Whitney, aproximación normal) en la otra.", "",
          "| Rasgo | A: AUC (p) | B: AUC | ¿se replica A→B? | B: AUC (p) | A: AUC | ¿se replica B→A? | "
          f"{hechas} particiones al azar: descubierto / confirmado |",
          "|---|---:|---:|:-:|---:|---:|:-:|---:|"]
    for k, nombre, _ in PRINCIPALES:
        ab, ba = replica[k]["A→B"], replica[k]["B→A"]
        desc, conf = tasa[k]
        L.append(f"| {nombre} | {_f(ab[0])} ({_p(ab[1])}) | {_f(ab[2])} | {'sí' if ab[4] else 'no'} | "
                 f"{_f(ba[0])} ({_p(ba[1])}) | {_f(ba[2])} | {'sí' if ba[4] else 'no'} | "
                 f"{100 * desc / (2 * hechas):.0f} % / {100 * conf / max(1, desc):.0f} % |".replace(".", ","))
    L += ["", "La última columna cuenta las dos direcciones de cada partición (descubrir en una mitad, confirmar en "
          "la otra), siempre en la dirección preregistrada: qué fracción de mitades «descubre» el rasgo con "
          "p unilateral < 0,05 y, de esas, cuántas veces lo confirma la otra mitad.", ""]

    # modelo combinado
    L += ["### Modelo combinado (regresión logística, L2 = 1, dejando una pieza fuera; N = 32)", "",
          "| Modelo | AUC (LOO) | IC 95 % | p (permutación del procedimiento entero, "
          f"{perm_modelo}) |", "|---|---:|---|---:|",
          f"| Preregistrado: {' + '.join(NOMBRE[k] for k in MODELO_PREREG)} | {_f(pre[0])} | "
          f"{_f(pre[1][0])}–{_f(pre[1][1])} | {_p(pre[2])} |",
          f"| Los 3 mejores de los 12, elegidos dentro de cada pliegue | {_f(sel[0])} | {_f(sel[1][0])}–{_f(sel[1][1])} "
          f"| {_p(sel[2])} |", "",
          "Rasgos elegidos en los pliegues (veces de 46): " +
          ", ".join(f"{NOMBRE[k]} ({v})" for k, v in elegidos.most_common()), "",
          "Coeficientes del modelo preregistrado con los 46 temas (rasgos estandarizados): " +
          ", ".join(f"{NOMBRE[k]} {_f(b)}" for k, b in zip(MODELO_PREREG, w_todos[1:])), ""]

    # obras
    destacados = sobreviven or [k for k, _ in sorted(((k, abs(res['N32'][k]['auc'] - 0.5)) for k, _, _ in PRINCIPALES),
                                                     key=lambda x: -x[1])[:4]]
    cel = {k: [f[k] for f, t in zip(fs, y) if t] for k in claves_de(TODOS)}
    con = {k: [f[k] for f, t in zip(fs, y) if not t] for k in claves_de(TODOS)}
    L += [f"### Nuestras obras y el corpus (primeras {N_PRINCIPAL} notas del tema)", "",
          ("Rasgos que sobreviven: " + ", ".join(NOMBRE[k] for k in sobreviven)) if sobreviven else
          ("Ningún rasgo sobrevive; se muestran, **solo como descripción**, los 4 de mayor |AUC − ½|: " +
           ", ".join(f"{NOMBRE[k]} (AUC {_f(res['N32'][k]['auc'])})" for k in destacados) + "."), "",
          "Cada celda: valor (percentil entre las célebres / entre los controles). Última columna: probabilidad "
          "de «célebre» del modelo preregistrado entrenado con los 46 temas.", "",
          "| Melodía | " + " | ".join(NOMBRE[k].split(" ", 1)[0] for k in destacados) + " | P(célebre) |",
          "|---|" + "---:|" * (len(destacados) + 1)]
    for nombre, f in obras + [("—", None)] + corpus:
        if f is None:
            L.append("| *corpus (LOO)* |" + " |" * (len(destacados) + 1))
            continue
        celdas = [f"{_f(f[k], 3)} ({_f(_percentil_en(f[k], cel[k]), 0)} / {_f(_percentil_en(f[k], con[k]), 0)})"
                  for k in destacados]
        L.append(f"| {nombre} | " + " | ".join(celdas) + f" | {_f(_prob(w_todos, fs, f))} |")
    L += ["", "Medianas de referencia: " + "; ".join(
        f"{NOMBRE[k].split(' ', 1)[0]} célebres {_f(res['N32'][k]['cel'], 3)}, controles {_f(res['N32'][k]['con'], 3)}"
        for k in destacados), ""]
    # tabla de datos por pieza
    L += ["### Datos por tema (N = 32)", "", "| Tema | Grupo | Notas | " +
          " | ".join(NOMBRE[k].split(" ", 1)[0] for k, _, _ in TODOS) + " |",
          "|---|---|---:|" + "---:|" * len(TODOS)]
    for p, f, n in zip(piezas, fs, largos):
        L.append(f"| {p['id']} | {p['grupo']} | {n} | " + " | ".join(_f(f[k], 3) for k, _, _ in TODOS) + " |")
    return "\n".join(L) + "\n"


def claves_de(lista):
    return [k for k, _, _ in lista]


# --------------------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="orden", required=True)
    r = sub.add_parser("rasgos", help="rasgos de obras (.ly) o de las piezas de un manifiesto (.toml)")
    r.add_argument("ruta", type=Path, nargs="+")
    r.add_argument("--notas", type=int, default=N_PRINCIPAL, help="primeras N notas (0 = enteras)")
    v = sub.add_parser("validar", help="reproduce el estudio entero")
    v.add_argument("--permutaciones", type=int, default=10000)
    v.add_argument("--bootstrap", type=int, default=2000)
    v.add_argument("--particiones", type=int, default=500)
    v.add_argument("--perm-modelo", type=int, default=200)
    v.add_argument("--salida", type=Path, help="markdown con las tablas (si no, por pantalla)")
    a = ap.parse_args(argv)
    avisar = lambda *x: print(*x, file=sys.stderr, flush=True)  # noqa: E731

    if a.orden == "validar":
        texto = validar(a.permutaciones, a.bootstrap, a.particiones, a.perm_modelo, avisar)
        if a.salida:
            a.salida.write_text(texto, encoding="utf-8")
            avisar(f"→ {a.salida}")
        else:
            print(texto)
        return 0

    med = Medidor(avisar)
    temas = cargar_temas()
    fs = [med.medir(m, a.notas or None) for _, m in temas]
    y = [p["grupo"] == "celebre" for p, _ in temas]
    mels = []
    for ruta in a.ruta:
        if ruta.suffix == ".toml":
            mels += [m for _, m in ((p, ex.melodia_de_pieza(p)) for p in
                                    tomllib.loads(ruta.read_text(encoding="utf-8"))["pieza"])]
        else:
            mels += [tema_de_obra(Path(x)) for x in (glob.glob(str(ruta)) or [str(ruta)])]
    n_txt = f"primeras {a.notas} notas" if a.notas else "enteras"
    print(f"Rasgos ({n_txt}); entre paréntesis, percentil entre las 22 célebres / entre los 24 controles.\n")
    print("| Rasgo | Dir. | " + " | ".join(m.id for m in mels) + " | mediana célebres | mediana controles |")
    print("|---|:-:|" + "---:|" * (len(mels) + 2))
    medidas = [med.medir(m, a.notas or None) for m in mels]
    for k, nombre, d in TODOS:
        cel = [f[k] for f, t in zip(fs, y) if t]
        con = [f[k] for f, t in zip(fs, y) if not t]
        celdas = [f"{_f(x[k], 3)} ({_f(_percentil_en(x[k], cel), 0)} / {_f(_percentil_en(x[k], con), 0)})" for x in medidas]
        mc = statistics.median([x for x in cel if not math.isnan(x)])
        mk = statistics.median([x for x in con if not math.isnan(x)])
        print(f"| {nombre} | {'>' if d > 0 else '<'} | " + " | ".join(celdas) + f" | {_f(mc, 3)} | {_f(mk, 3)} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
