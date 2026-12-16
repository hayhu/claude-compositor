"""Avisos de forma: `[forma de catálogo]` y `[un solo ritmo]`.

Salen de la v3 del Vals del último baile (`obras/2026-12-15-vals-del-ultimo-baile/evaluacion-v3.md` y sus dos
críticas): 10 secciones en 2 minutos con el tema entero solo dos veces («catálogo de secciones»), y un solo pie
rítmico (blanca–negra) en toda la obra, también en la sección contrastante. Cada aviso se dispara solo **fuera de la
banda de los maestros del corpus**; umbrales y tasas por grupo en `docs/investigacion/calibracion-forma.md`
(`python -I herramientas/calibrar_forma.py`).

- `[forma de catálogo]`: demasiados materiales que suenan una sola vez, por minuto. El número de secciones por
  minuto no separa (el rápido del maestro cambia de sección cada 13 s) y el tema que suena entero pocas veces salta
  en un 4 % de los maestros y en ninguna obra nuestra: los dos se dan en la tabla, sin aviso.
- `[un solo ritmo]`: la célula rítmica dominante de la melodía ocupa demasiados compases (P95), **o** la sección B
  casi no cambia el perfil rítmico del tema **y** la célula del tema llena los compases fuera del tema.

**Cómo se mide.** Todo sale de las notas, sin el plan (el plan solo dice qué instrumento lleva la melodía en cada
compás, como en `analisis_economia`), para medir igual el corpus y nuestras obras:

- **Segmentación por novedad de material** (Foote, 2000): una matriz de parecido entre compases (ritmo, intervalos
  y densidad de la melodía, ataques del acompañamiento, armonía y tonalidad local; `PESOS`) y un núcleo de tablero
  de ajedrez de `VENTANA` compases a cada lado. Una frontera es un pico de novedad ≥ `UMBRAL_NOVEDAD`, con secciones de
  `MIN_SECCION` compases como mínimo. Cada sección recibe una **letra**: la de una sección anterior cuya música
  repite (alineada compás a compás, parecido medio ≥ `UMBRAL_MATERIAL`), o una nueva.
- **El tema**: `Economia.tema` (8 compases con melodía y sus regresos de ≥ 4 compases, en cualquier pentagrama),
  empezando en el compás, de los 12 primeros con melodía, que más veces vuelve entero. Suena «entero o casi» cuando
  un regreso cubre ≥ 6 de sus 8 compases.
- **Ritmo de la melodía**: la célula de cada compás (los ataques de la melodía en el compás) y, por sección, el
  perfil de duraciones (cuánto tiempo suena cada clase de duración). El contraste entre dos secciones es la
  distancia de variación total entre sus perfiles (0, el mismo ritmo; 1, ninguna duración en común).
"""
from __future__ import annotations

import math
import statistics
from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher

EPS = 1e-6
Q = 96                       # cuantización: 1/96 de redonda
VENTANA = 6                  # compases a cada lado del núcleo de novedad…
VENTANA_NEGRAS = 24          # …y no más de 24 negras (en 12/8, 4 compases)
MIN_SECCION = 4              # compases mínimos de una sección…
MIN_SECCION_NEGRAS = 12      # …y no más de 12 negras
UMBRAL_NOVEDAD = 0.08        # novedad mínima de una frontera
UMBRAL_MATERIAL = 0.62       # parecido medio para que una sección repita la letra de otra
MIN_COMPASES = 24            # por debajo, no se mira la forma
PESOS = {"ritmo": 1.0, "intervalos": 2.0, "registro": 0.0, "densidad": 0.5, "acomp": 1.0, "acomp_reg": 0.0,
         "acomp_dens": 0.0, "armonia": 1.0, "tono": 1.0}
# Para la letra de cada sección (el material es la melodía): ritmo, intervalos, densidad y tonalidad.
PESOS_MATERIAL = {"ritmo": 1.0, "intervalos": 2.0, "densidad": 0.5, "tono": 0.5}
# Clases de duración (en negras) del perfil rítmico.
CLASES_DUR = (0.125, 0.25, 1 / 3, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0)

# Umbrales por carácter, de `calibrar_forma.py` con los maestros de `repertorio/corpus.toml` (174 piezas de ≥ 24
# compases; docs/investigacion/calibracion-forma.md):
# - `unicas_max`: P90 de los materiales que suenan una sola vez, por minuto (`[forma de catálogo]`);
# - `celula_max`: P95 de la célula dominante (con el P90 saltaba en los preludios y *moto perpetuo* de Bach, Chopin
#   y Schubert, y en ninguna obra nuestra);
# - `contraste_min` y `fuera_max`: la sección B casi sin contraste rítmico (P10–P20 del maestro) **y** la célula del
#   tema en más de un tercio de los compases fuera del tema (P90 del maestro; mediana 4–7 %);
# - `tema_veces_ref` y `tema_pct_ref`: P10 del tema; solo informan (como aviso saltaba en un 4 % de los maestros y en
#   ninguna obra nuestra).
UMBRALES: dict[str, dict[str, float]] = {
    "lento": {"unicas_max": 1.50, "celula_max": 0.56, "contraste_min": 0.25, "fuera_max": 0.35,
              "tema_veces_ref": 1, "tema_pct_ref": 11.0},
    "rapido": {"unicas_max": 2.07, "celula_max": 0.70, "contraste_min": 0.25, "fuera_max": 0.35,
               "tema_veces_ref": 2, "tema_pct_ref": 9.2},
}


# --------------------------------------------------------------------------- compases

@dataclass
class Compas:
    c: int
    largo: float                      # en redondas
    ataques: frozenset                # posiciones de los ataques de la melodía (1/96 de redonda)
    alturas: tuple                    # alturas de la melodía
    durs: tuple                       # duraciones de la melodía (en negras), sin cortar en la barra
    suena: bool                       # suena melodía en el compás (aunque sea una nota ligada)
    registro: float | None            # altura media de la melodía
    acomp: frozenset                  # ataques del acompañamiento
    acomp_reg: float | None           # altura media del acompañamiento
    acomp_dens: float                 # notas del acompañamiento por negra
    pcs: tuple                        # perfil de clases de altura (por duración), normalizado
    tono: tuple | None = None         # tonalidad local (tónica, mayor)

    @property
    def intervalos(self) -> tuple:
        return tuple(y - x for x, y in zip(self.alturas, self.alturas[1:]))

    @property
    def mel_dens(self) -> float:
        return len(self.alturas) / max(4 * self.largo, EPS)


def compases(e) -> list[Compas]:
    """Los rasgos de cada compás, de una `analisis_economia.Economia`."""
    from herramientas.analisis_economia import linea
    from herramientas.analisis_gramatica import tonalidades
    a = e.a
    # línea de la melodía por portador, sin cortar en la barra
    por_portador: dict[tuple, list] = {}
    for c in e.cs:
        pents = e.mel_de[c]
        if pents not in por_portador:
            por_portador[pents] = linea([n for p in pents for n in e.notas.get(p, [])])
    mel_c: dict[int, list] = defaultdict(list)
    suena: set[int] = set()
    for pents, ns in por_portador.items():
        for n in ns:
            c = a.compas_de(n.t)
            if e.mel_de.get(c) == pents:
                mel_c[c].append(n)
            c1 = a.compas_de(n.fin - EPS)
            for k in range(c, c1 + 1):
                if e.mel_de.get(k) == pents:
                    suena.add(k)
    clave_mel = {(round(n.t, 5), n.midi) for ns in mel_c.values() for n in ns}
    acc_c: dict[int, set] = defaultdict(set)
    acc_alt: dict[int, list] = defaultdict(list)
    pcs_c: dict[int, list] = {c: [0.0] * 12 for c in e.cs}
    todas = []
    for p, ns in e.notas.items():
        for n in ns:
            todas.append(n)
            c = a.compas_de(n.t)
            if c not in pcs_c:
                continue
            pcs_c[c][n.midi % 12] += min(n.dur, a.largo[c])
            if (round(n.t, 5), n.midi) in clave_mel:
                continue
            acc_c[c].add(round((n.t - a.inicio[c]) * Q))
            acc_alt[c].append(n.midi)
    try:
        tons = tonalidades(a, todas, None)
    except Exception:
        tons = {}
    res = []
    for c in e.cs:
        ns = sorted(mel_c.get(c, []), key=lambda n: n.t)
        ini = a.inicio[c]
        v = pcs_c[c]
        s = math.sqrt(sum(x * x for x in v)) or 1.0
        reg = (sum(n.midi * n.dur for n in ns) / sum(n.dur for n in ns)) if ns and sum(n.dur for n in ns) > EPS else None
        alts = acc_alt.get(c, [])
        res.append(Compas(c, a.largo[c], frozenset(round((n.t - ini) * Q) for n in ns),
                          tuple(n.midi for n in ns), tuple(4 * n.dur for n in ns), c in suena or bool(ns),
                          reg, frozenset(acc_c.get(c, ())), (sum(alts) / len(alts)) if alts else None,
                          len(alts) / max(4 * a.largo[c], EPS), tuple(x / s for x in v), tons.get(c)))
    return res


def _jaccard(x: frozenset, y: frozenset) -> float:
    if not x and not y:
        return 1.0
    return len(x & y) / len(x | y)


def _cerca(x: float | None, y: float | None, escala: float) -> float:
    if x is None or y is None:
        return 0.5 if (x is None) != (y is None) else 1.0
    return 1 - min(abs(x - y), escala) / escala


def _dens(x: float, y: float) -> float:
    return 1 - min(abs(math.log2((x + 0.5) / (y + 0.5))), 2.0) / 2.0


def _tonos(x: tuple | None, y: tuple | None) -> float:
    if x is None or y is None:
        return 0.5
    if x == y:
        return 1.0
    (k1, m1), (k2, m2) = x, y
    rel1 = k1 if m1 else (k1 + 3) % 12          # la tónica del relativo mayor
    rel2 = k2 if m2 else (k2 + 3) % 12
    if rel1 == rel2 or k1 == k2 or (rel1 - rel2) % 12 in (5, 7):
        return 0.5
    return 0.0


def componentes(x: Compas, y: Compas) -> dict[str, float]:
    if x.ataques or y.ataques:
        r = _jaccard(x.ataques, y.ataques)
    else:
        r = 1.0 if x.suena == y.suena else 0.5
    ix, iy = x.intervalos, y.intervalos
    if ix and iy:
        m = SequenceMatcher(None, ix, iy, autojunk=False).ratio()
    else:
        m = 1.0 if len(x.alturas) == len(y.alturas) else 0.5
    return {"ritmo": r, "intervalos": m, "registro": _cerca(x.registro, y.registro, 12),
            "densidad": _dens(x.mel_dens, y.mel_dens),
            "acomp": _jaccard(x.acomp, y.acomp), "acomp_reg": _cerca(x.acomp_reg, y.acomp_reg, 12),
            "acomp_dens": _dens(x.acomp_dens, y.acomp_dens),
            "armonia": sum(p * q for p, q in zip(x.pcs, y.pcs)), "tono": _tonos(x.tono, y.tono)}


def parecido(x: Compas, y: Compas, pesos: dict | None = None) -> float:
    """Parecido de dos compases, de 0 a 1 (media de los rasgos con `PESOS`)."""
    pesos = pesos or PESOS
    comp = componentes(x, y)
    return sum(pesos.get(k, 0.0) * v for k, v in comp.items()) / sum(pesos.values())


# --------------------------------------------------------------------------- segmentación

def novedad(cs: list[Compas], ventana: int = VENTANA) -> list[float]:
    """Novedad en cada frontera b (entre el compás b−1 y el b, por índice): parecido medio dentro de cada lado
    menos parecido medio entre los dos lados (núcleo de tablero de ajedrez de `ventana` compases)."""
    n = len(cs)
    cache: dict[tuple[int, int], float] = {}

    def S(i: int, j: int) -> float:
        k = (i, j) if i < j else (j, i)
        if k not in cache:
            cache[k] = parecido(cs[k[0]], cs[k[1]])
        return cache[k]

    res = [0.0] * (n + 1)
    for b in range(1, n):
        w = min(ventana, b, n - b)
        if w < 2:
            continue
        antes, despues = range(b - w, b), range(b, b + w)
        dentro = [S(i, j) for lado in (antes, despues) for i in lado for j in lado if i < j]
        cruce = [S(i, j) for i in antes for j in despues]
        res[b] = statistics.mean(dentro) - statistics.mean(cruce)
    return res


def fronteras(nov: list[float], n: int, umbral: float = UMBRAL_NOVEDAD, minimo: int = MIN_SECCION) -> list[int]:
    """Índices de las fronteras: los picos de novedad ≥ umbral, de mayor a menor, a ≥ `minimo` compases de otra
    frontera y de los extremos."""
    cand = [b for b in range(1, n) if nov[b] >= umbral
            and nov[b] >= max(nov[max(1, b - 1): min(n, b + 2)])]
    elegidas: list[int] = []
    for b in sorted(cand, key=lambda b: -nov[b]):
        if b < minimo or n - b < minimo:
            continue
        if all(abs(b - x) >= minimo for x in elegidas):
            elegidas.append(b)
    return sorted(elegidas)


def _parecido_secciones(cs: list[Compas], s: tuple[int, int], t: tuple[int, int]) -> float:
    """Parecido medio de la sección s con la t, alineadas compás a compás con el mejor desfase."""
    xs, ys = cs[s[0]:s[1]], cs[t[0]:t[1]]
    if not xs or not ys:
        return 0.0
    mejor = 0.0
    for off in range(-(len(xs) - 2), len(ys) - 1):
        pares = [(x, ys[i + off]) for i, x in enumerate(xs) if 0 <= i + off < len(ys)]
        if len(pares) < min(4, len(xs), len(ys)):
            continue
        mejor = max(mejor, statistics.mean(parecido(x, y, PESOS_MATERIAL) for x, y in pares))
    return mejor


def escala(cs: list[Compas]) -> tuple[int, int]:
    """(ventana, sección mínima) en compases: `VENTANA` y `MIN_SECCION`, sin pasar de `VENTANA_NEGRAS` y
    `MIN_SECCION_NEGRAS` negras con el compás más frecuente (en 12/8, 4 y 2 compases)."""
    largos = Counter(round(x.largo, 4) for x in cs)
    negras = 4 * (largos.most_common(1)[0][0] if largos else 1.0)
    return (max(2, min(VENTANA, int(VENTANA_NEGRAS // negras))),
            max(2, min(MIN_SECCION, int(MIN_SECCION_NEGRAS // negras))))


def secciones(cs: list[Compas], umbral: float = UMBRAL_NOVEDAD) -> list[dict]:
    """[{i, j (índices, j excluido), inicio, fin (compases), letra, de}] de la obra."""
    n = len(cs)
    ventana, minimo = escala(cs)
    nov = novedad(cs, ventana)
    bs = [0] + fronteras(nov, n, umbral, minimo) + [n]
    res: list[dict] = []
    letras = 0
    for x, y in zip(bs, bs[1:]):
        letra, de = None, None
        mejor = 0.0
        for k, s in enumerate(res):
            p = _parecido_secciones(cs, (x, y), (s["i"], s["j"]))
            if p > mejor:
                mejor, de = p, k
        if de is not None and mejor >= UMBRAL_MATERIAL:
            letra = res[de]["letra"]
        else:
            letra = chr(ord("A") + letras) if letras < 26 else f"Z{letras}"
            letras += 1
            de = None
        res.append({"i": x, "j": y, "inicio": cs[x].c, "fin": cs[y - 1].c, "letra": letra, "de": de,
                    "parecido": mejor, "novedad": nov[x] if x else None})
    return res


# --------------------------------------------------------------------------- ritmo

def _clase_dur(d: float) -> int:
    d = max(d, 1e-3)
    return min(range(len(CLASES_DUR)), key=lambda k: abs(math.log2(d) - math.log2(CLASES_DUR[k])))


def perfil(cs: list[Compas]) -> list[float]:
    """Perfil rítmico de un tramo: qué parte del tiempo de la melodía suena en cada clase de duración."""
    v = [0.0] * len(CLASES_DUR)
    for x in cs:
        for d in x.durs:
            v[_clase_dur(d)] += d
    s = sum(v)
    return [y / s for y in v] if s else v


def distancia(p: list[float], q: list[float]) -> float:
    if not sum(p) or not sum(q):
        return float("nan")
    return 0.5 * sum(abs(x - y) for x, y in zip(p, q))


def celula(x: Compas) -> tuple:
    return (round(x.largo * Q), tuple(sorted(x.ataques)))


def _nombre_clase(k: int) -> str:
    return {0: "fusa", 1: "semicorchea", 2: "tresillo de corchea", 3: "corchea", 4: "corchea con puntillo",
            5: "negra", 6: "negra con puntillo", 7: "blanca", 8: "blanca con puntillo", 9: "redonda o más"}[k]


def celula_txt(cel: tuple) -> str:
    largo, ats = cel
    return "ataques en " + ", ".join(f"{p / (Q / 4):g}" for p in ats) + f" (de {largo / (Q / 4):g} negras)"


# --------------------------------------------------------------------------- el tema

CANDIDATOS_TEMA = 12         # compases desde el primero con melodía en que puede empezar el tema


def enteros(t: dict) -> list[dict]:
    """Regresos del tema «enteros o casi»: cubren ≥ 6 de sus 8 compases."""
    largo = max(1, (t.get("fin") or 0) - (t.get("inicio") or 0) + 1) if t.get("inicio") is not None else 8
    return [r for r in t["regresos"] if r["fin"] - r["inicio"] + 1 >= math.ceil(0.75 * min(largo, 8))]


def _peso_tema(t: dict) -> float:
    return 100 * len(enteros(t)) + t["pct"]


def buscar_tema(e) -> dict:
    """El tema: de los comienzos posibles (los `CANDIDATOS_TEMA` primeros compases con melodía), el que más veces
    vuelve entero y, a igualdad, el que más obra ocupa con sus regresos (`Economia.tema`, sin el plan). Así una
    introducción no pasa por tema."""
    con_plan = e.con_plan
    e.con_plan = False
    original = e._parecido

    def parecido_tema(c: int, j: int):
        # `Economia._parecido` no reconoce un compás de una sola nota (la blanca con puntillo de la cadencia) y
        # corta ahí el regreso: aquí vale si algún pentagrama tiene en c una sola nota con el mismo ritmo.
        if len(e.lit[j]) == 1:
            o, d, m = e.lit[j][0]
            for por in e._tops().values():
                xs = por.get(c, ())
                if len(xs) == 1 and xs[0][:2] == (o, d):
                    return "L" if (xs[0][2] - m) % 12 == 0 else "T"
            return False
        return original(c, j)

    e._parecido = parecido_tema
    try:
        primeros = [c for c in e.cs if e.lit[c]][:CANDIDATOS_TEMA]
        mejor = None
        for c in primeros:
            e.inicio_tema = (lambda c=c: c)
            t = e.tema()
            if mejor is None or _peso_tema(t) > _peso_tema(mejor) + EPS:
                mejor = t
        if mejor is None:
            e.__dict__.pop("inicio_tema", None)
            mejor = e.tema()
    finally:
        e.con_plan = con_plan
        e.__dict__.pop("inicio_tema", None)
        e.__dict__.pop("_parecido", None)
    return mejor


# --------------------------------------------------------------------------- todo

def caracter_de(a, tempo_negra: float | None = None) -> str:
    """«rapido» con 100 negras/min o más (`analisis_global.caracter`), como en `analisis_gramatica`."""
    from herramientas import analisis_global as gl
    if tempo_negra:
        return gl.caracter(float(tempo_negra))
    return gl.caracter(gl.negras_por_minuto(a, None)[1])


def medir(a, mel=None, minutos: float | None = None, tempo_negra: float | None = None, pulso: str | None = None,
          umbral: float = UMBRAL_NOVEDAD) -> dict:
    """Todas las medidas de forma (para el aviso y para la calibración)."""
    from herramientas.analisis_economia import Economia
    e = Economia(a, mel=mel, minutos=minutos, tempo_negra=tempo_negra, pulso=pulso)
    con_plan = e.con_plan
    tema = buscar_tema(e)
    cs = compases(e)
    n = len(cs)
    largo_total = sum(x.largo for x in cs) or 1.0
    segundos = e.minutos * 60
    secs = secciones(cs, umbral)
    for s in secs:
        s["compases"] = s["j"] - s["i"]
        s["segundos"] = segundos * sum(x.largo for x in cs[s["i"]:s["j"]]) / largo_total
        s["perfil"] = perfil(cs[s["i"]:s["j"]])
    letras = Counter(s["letra"] for s in secs)
    # tema: veces que suena entero o casi (≥ 6 de sus 8 compases)
    t_ini, t_fin = tema.get("inicio"), tema.get("fin")
    vueltas = enteros(tema)
    # ritmo: célula dominante
    con_mel = [x for x in cs if x.ataques]
    celulas = Counter(celula(x) for x in con_mel)
    top = celulas.most_common(3)
    dom = top[0][1] / len(con_mel) if con_mel else float("nan")
    top3 = sum(k for _, k in top) / len(con_mel) if con_mel else float("nan")
    # contraste rítmico: la sección del tema frente a las de otra letra
    letra_tema = None                      # la de la sección que contiene más compases del tema
    if t_ini is not None:
        solape = Counter()
        for s in secs:
            solape[s["letra"]] += max(0, min(s["fin"], t_fin) - max(s["inicio"], t_ini) + 1)
        letra_tema = solape.most_common(1)[0][0] if solape else None
    tema_cs = [x for s in secs if s["letra"] == letra_tema for x in cs[s["i"]:s["j"]]]
    p_tema = perfil(tema_cs)
    otras = defaultdict(list)
    for s in secs:
        if s["letra"] != letra_tema:
            otras[s["letra"]].extend(cs[s["i"]:s["j"]])
    contrastes = {}
    for l, xs in otras.items():
        if sum(1 for x in xs if x.ataques) >= 6:
            contrastes[l] = (distancia(p_tema, perfil(xs)), len(xs))
    contraste_max = max((d for d, _ in contrastes.values() if d == d), default=float("nan"))
    principal_b = max(contrastes.items(), key=lambda kv: kv[1][1])[0] if contrastes else None
    contraste_b = contrastes[principal_b][0] if principal_b else float("nan")
    # la célula del tema fuera de sus secciones: ¿las demás secciones siguen en el pie del tema?
    cel_tema = Counter(celula(x) for x in tema_cs if x.ataques).most_common(1)
    fuera = [x for l, xs in otras.items() for x in xs if x.ataques]
    cel_fuera = (sum(celula(x) == cel_tema[0][0] for x in fuera) / len(fuera)
                 if cel_tema and len(fuera) >= 6 else float("nan"))
    # materiales que se oyen una sola vez y parte de la obra en secciones que vuelven
    unicas = [l for l, k in letras.items() if k == 1]
    vistos: set[str] = set()
    en_regreso = 0
    for s in secs:
        if s["letra"] in vistos:
            en_regreso += s["compases"]
        vistos.add(s["letra"])
    return {
        "n_compases": n, "minutos": e.minutos, "secciones": secs, "n_secciones": len(secs),
        "secciones_min": len(secs) / e.minutos, "materiales": len(letras), "materiales_min": len(letras) / e.minutos,
        "unicas": len(unicas), "unicas_min": len(unicas) / e.minutos, "regreso_pct": 100 * en_regreso / max(1, n),
        "celula_tema": cel_tema[0][0] if cel_tema else None, "celula_tema_fuera": cel_fuera,
        "largo_medio_c": n / len(secs), "largo_medio_s": segundos / len(secs),
        "tema_inicio": t_ini, "tema_fin": t_fin, "tema_pct": tema["pct"], "tema_regresos": len(tema["regresos"]),
        "tema_veces": 1 + len(vueltas), "tema_enteros": [(r["inicio"], r["fin"]) for r in vueltas],
        "celula_dom": dom, "celula_top3": top3, "celula": top[0][0] if top else None,
        "n_compases_mel": len(con_mel), "letra_tema": letra_tema,
        "contraste_max": contraste_max, "contraste_b": contraste_b, "letra_b": principal_b,
        "perfil_tema": p_tema, "con_plan": con_plan, "n_contrastes": len(contrastes),
        "contrastes": {l: d for l, (d, _) in contrastes.items()}, "caracter": caracter_de(a, tempo_negra),
    }


# --------------------------------------------------------------------------- avisos

AVISOS = ["forma de catálogo", "un solo ritmo"]


def _ok(x) -> bool:
    return isinstance(x, (int, float)) and x == x


def evaluar(r: dict, caracter: str, u: dict | None = None) -> dict[str, list[str]]:
    """{aviso: [razones]} con los avisos que dispara `r` (las medidas de `medir`, o su versión plana de la
    calibración). Lo usan el analizador y la calibración, para que las tasas de aviso sean las del analizador."""
    u = u or UMBRALES.get(caracter, UMBRALES["lento"])
    res: dict[str, list[str]] = {}
    if (r.get("n_compases") or 0) < MIN_COMPASES:
        return res
    cat = []
    if _ok(r.get("unicas_min")) and r["unicas_min"] > u["unicas_max"]:
        cat.append(f"{r['unicas']} materiales suenan una sola vez en {r['minutos']:.1f} min ({r['unicas_min']:.1f} por "
                   f"minuto; banda del maestro ≤ {u['unicas_max']:.1f}), en {r['n_secciones']} secciones")
    if cat:
        res["forma de catálogo"] = cat
    rit = []
    if (r.get("n_compases_mel") or 0) >= MIN_COMPASES and _ok(r.get("celula_dom")) and r["celula_dom"] > u["celula_max"]:
        rit.append(f"la misma célula rítmica en el {100 * r['celula_dom']:.0f} % de los compases de la melodía "
                   f"(banda del maestro ≤ {100 * u['celula_max']:.0f} %)")
    if (_ok(r.get("contraste_b")) and _ok(r.get("celula_tema_fuera")) and r["contraste_b"] < u["contraste_min"]
            and r["celula_tema_fuera"] > u["fuera_max"]):
        rit.append(f"la sección contrastante casi no cambia el ritmo de la melodía (distancia {r['contraste_b']:.2f}; "
                   f"banda del maestro ≥ {u['contraste_min']:.2f}) y el {100 * r['celula_tema_fuera']:.0f} % de los "
                   f"compases fuera del tema lleva su célula (banda ≤ {100 * u['fuera_max']:.0f} %)")
    if rit:
        res["un solo ritmo"] = rit
    return res


def comprobar(a) -> None:
    """Añade los avisos de forma y su tabla a `a` (analisis_musical.Analisis)."""
    if len(a.compases) < MIN_COMPASES:
        return
    r = medir(a)
    car = r["caracter"]
    u = UMBRALES.get(car, UMBRALES["lento"])
    secs = "; ".join(f"{s['letra']} {s['inicio']}–{s['fin']}" for s in r["secciones"])
    cel = celula_txt(r["celula"]) if r.get("celula") else "—"
    f = lambda x, d=2: f"{x:.{d}f}" if _ok(x) else "—"  # noqa: E731
    tabla = ["## Forma", "",
             f"Carácter **{'rápido' if car == 'rapido' else 'lento'}**. Segmentación por novedad de material, sin el plan; "
             f"bandas del maestro: `docs/investigacion/calibracion-forma.md`.", "",
             f"Secciones (letra = material): {secs}.", "",
             "| Medida | Obra | Banda del maestro |", "|---|---:|---|",
             f"| Secciones · por minuto · duración media | {r['n_secciones']} · {f(r['secciones_min'], 1)} · "
             f"{f(r['largo_medio_c'], 1)} c. ({f(r['largo_medio_s'], 0)} s) | — |",
             f"| Materiales distintos · que suenan una sola vez (por minuto) | {r['materiales']} · {r['unicas']} "
             f"({f(r['unicas_min'], 1)}) | una sola vez ≤ {f(u['unicas_max'], 1)} por minuto |",
             f"| Compases en secciones que vuelven | {f(r['regreso_pct'], 0)} % | — |",
             f"| El tema (c. {r['tema_inicio']}–{r['tema_fin']}): veces entero · con sus regresos | {r['tema_veces']} · "
             f"{f(r['tema_pct'], 0)} % | P10: {u['tema_veces_ref']} veces · {f(u['tema_pct_ref'], 0)} % (solo informa) |",
             f"| Célula rítmica dominante de la melodía ({cel}) | {f(100 * r['celula_dom'], 0)} % de los compases | "
             f"≤ {f(100 * u['celula_max'], 0)} % |",
             f"| Contraste rítmico con el tema: sección B ({r.get('letra_b') or '—'}) · máximo | "
             f"{f(r['contraste_b'])} · {f(r['contraste_max'])} | B ≥ {f(u['contraste_min'])}, o la célula del tema "
             f"≤ {f(100 * u['fuera_max'], 0)} % fuera de él |",
             f"| Compases fuera del tema con la célula del tema | {f(100 * r['celula_tema_fuera'], 0)} % | — |"]
    a.tablas.append("\n".join(tabla) + "\n")
    av = evaluar(r, car, u)
    if "forma de catálogo" in av:
        a.aviso("forma de catálogo", "La forma es un catálogo de secciones: " + "; ".join(av["forma de catálogo"])
                + ". El maestro trabaja con pocos materiales y los hace volver: deja que el tema suene entero otra "
                  "vez (otro portador, otra octava) antes de estrenar nada, y junta las secciones que solo cambian "
                  "de color en una que vuelve.", [])
    if "un solo ritmo" in av:
        a.aviso("un solo ritmo", "La melodía vive en un solo pie rítmico: " + "; ".join(av["un solo ritmo"])
                + ". Guarda la célula del tema para el tema y da a la sección contrastante su propio pie (notas que "
                  "cruzan la barra, una anacrusa, valores más largos o más cortos).", [])
