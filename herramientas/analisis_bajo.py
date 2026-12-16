"""Avisos de banda del bajo: el bajo como línea (`docs/investigacion/bajo-como-linea.md`, §5).

El bajo del maestro está **en una banda**: el del LLM se mueve de más (cambia de nota en cada pulso,
va en contrario de manual, salta por tritonos y 6.as) y el del menor se queda de más (repite, sin
línea). Cada aviso se dispara solo **fuera de la banda de los maestros del corpus**, con umbrales
por carácter (lento o rápido, como `analisis_global`). Los umbrales y las tasas de aviso en cada
grupo (maestros, menores, pastiches LLM y nuestras obras) están en
`docs/investigacion/calibracion-bajo.md`; se rehacen con `python -m herramientas.calibrar_bajo`.

- `[bajo inquieto]` (el lado del LLM): el bajo cambia de clase de altura en demasiados pulsos, o
  casi nunca repite la nota, o va en movimiento contrario con la melodía de más y casi sin oblicuo.
- `[bajo clavado]` (el lado del menor): el bajo repite la nota del pulso anterior de más, o casi
  no cambia de clase de altura: sin línea. Las secciones que el plan declara `bajo.tipo = "pedal"`
  no cuentan.
- `[bajo saltarín]`: demasiados saltos de tritono, 6.ª, 7.ª o compuestos (no la 8.ª). Las
  secciones con `bajo.tipo` «saltos» o «arpegio» no cuentan.
- `[plantilla de bajo]`: el mismo diseño, la progresión lineal por grados del bajo estructural
  (la bajada del lamento, o la subida), en casi todas las frases distintas. Las frases que repiten
  la melodía de otra anterior no cuentan: repetir el bloque es de maestro.
- `[repetición rearmonizada]`: cuando la melodía repite (compases literales o transportados, agrupados
  en pasajes), el acompañamiento cambia de armonía en lugar de repetirse, y eso en la mayoría de los
  pasajes repetidos. Otra figura sobre la misma armonía no cuenta, ni un solo compás cambiado en un
  pasaje de 3 o más («el cambio en un solo sitio»). El maestro repite el acompañamiento con la
  melodía (`discriminador-armonia-capas.md`). Se compara el bajo de cada pulso y las notas de acorde
  (sin las de paso ni las bordaduras): una nota de paso no rearmoniza (`_pulso`, `_misma_armonia`;
  `docs/investigacion/fricciones-analizador.md`).

**Cómo se mide.** El bajo por pulso es la nota más grave del bajo (`m.i.` del piano o la parte más
grave) que suena o se ataca en el pulso; la melodía por pulso, la que suena al empezar el pulso (la
del instrumento que la lleva según el plan). El bajo estructural, la nota más grave de cada medio
compás (compases de 4 pulsos o más) o de cada compás. Una frase es una ventana de 8 unidades
estructurales. Las medidas son las de `docs/investigacion/bajo-como-linea/medidas_bajo.py`, copiadas
aquí sin depender de `docs/`.
"""
from __future__ import annotations

import statistics
from bisect import bisect_left
from collections import Counter, defaultdict

EPS = 1e-6
Q = 1 / 64

TIPOS_BAJO = ("grados", "pedal", "arpegio", "cromatico", "saltos", "mixto")
MIN_PARES = 40             # pares de pulsos con bajo: por debajo, la obra es demasiado corta para la banda
MIN_FRASES = 4             # frases distintas para mirar la plantilla
MIN_PLANTILLA = 2          # frases con el mismo diseño: el maestro usa la progresión lineal una vez
MIN_PASAJES = 3            # pasajes de melodía repetida para mirar la rearmonización
FRASE_UNIDADES = 8         # unidades estructurales de una frase; el período son dos (repetición inmediata)

# Umbrales por carácter: los fija `calibrar_bajo.py` con los maestros de `repertorio/corpus.toml`
# (186 piezas, corpus corregido); ver docs/investigacion/calibracion-bajo.md.
UMBRALES = {
    "lento": {
        "cambia_max": 0.82,    # b_cambia_pc (P90): cambia de clase de altura en más pulsos, y…
        "repite_min": 0.11,    # …b_repite (P10): repite la nota en menos → inquieto
        "contrario_max": 0.54, # e_contrario (P95), con…
        "oblicuo_min": 0.12,   # …e_oblicuo (P5) por debajo: dúo de manual → inquieto
        "repite_max": 0.68,    # b_repite (P95) por encima → clavado
        "cambia_min": 0.26,    # b_cambia_pc (P5) por debajo → clavado
        "otro_max": 0.23,      # iv_otro (P95): tritono, 6.ª, 7.ª, compuestos → saltarín
        "plantilla_max": 0.22, # frases distintas con la misma progresión lineal (P90) → plantilla
        "rearm_max": 0.60,     # pasajes de melodía repetida rearmonizados → rearmonizada; 0,60 = P90 con el bajo por pulso
                               # (16-12-2026; con el 0,50 de antes avisaba en el 9 % de los maestros lentos; antes del cambio,
                               # con las clases de altura, P90 = 0,40; docs/investigacion/fricciones-analizador.md)
    },
    # Nocturnos, barcarolas y canciones lentas (`analisis_global.familia` «canto»): en la barcarola el bajo de
    # cada pulso salta a la 6.ª y vuelve (el Gondellied op. 30 n.º 6, 0,25). P95 de los 15 maestros de la
    # familia; lo demás, como en lento. docs/investigacion/calibracion-caracter.md.
    "lento-canto": {
        "cambia_max": 0.82, "repite_min": 0.11, "contrario_max": 0.54, "oblicuo_min": 0.12, "repite_max": 0.68,
        "cambia_min": 0.26,
        "otro_max": 0.29,      # iv_otro (P95 de la familia; P90 0,26)
        "plantilla_max": 0.22, "rearm_max": 0.60,
    },
    "rapido": {
        "cambia_max": 0.84,
        "repite_min": 0.10,
        "contrario_max": 0.47,
        "oblicuo_min": 0.13,
        "repite_max": 0.58,
        "cambia_min": 0.37,
        "otro_max": 0.25,
        "plantilla_max": 0.18,
        "rearm_max": 0.50,     # P90 = 0,31 (0,33 con el bajo por pulso)
    },
}


def _frac(a: float, b: float) -> float:
    return a / b if b else float("nan")


def _ok(x) -> bool:
    return isinstance(x, (int, float)) and x == x


def _q(x: float) -> int:
    return round(x / Q)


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

class _Ventanas:
    """Búsqueda rápida de las notas que suenan o se atacan en [t0, t1)."""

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
            if n.t + n.dur > t0 + EPS:
                res.append(n)
        return res

    def grave(self, t0: float, t1: float):
        ns = self.en(t0, t1)
        return min(n.midi for n in ns) if ns else None


def _pentagramas(a, mel, bajo):
    from herramientas import analisis_oficio as of
    return of.pentagramas(a, mel, bajo)


def datos(a, mel=None, bajo=None) -> dict:
    """Series por pulso y por unidad estructural, y la melodía y el acompañamiento por compás."""
    from herramientas import analisis_global as gl
    from herramientas import analisis_oficio as of
    mel_p, _, bajo_p = _pentagramas(a, mel, bajo)
    linea = gl.linea_melodia(a, mel_p)                         # [(t, fin, midi, compás)]
    clave_mel = {(round(t, 5), m) for t, _, m, _ in linea}
    todas = [n for p in a.partes for n in p.notas]
    acomp = [n for n in todas if (round(n.t, 5), n.midi) not in clave_mel]
    vb = _Ventanas([n for p in bajo_p for n in of._notas(a, p)])
    va = _Ventanas(acomp)
    lts = [x[0] for x in linea]
    u = a.unidad

    def mel_en(t0: float, t1: float):
        i = bisect_left(lts, t0 + EPS) - 1
        if i >= 0 and linea[i][1] > t0 + EPS:
            return linea[i][2]
        j = i + 1
        if j < len(linea) and linea[j][0] < t1 - EPS:
            return linea[j][2]
        return None

    P = []                      # (t, compás, bajo, melodía) por pulso
    E = []                      # (t, compás, bajo, melodía) por unidad estructural
    for c in a.compases:
        t0, largo = a.inicio[c], a.largo[c]
        n = max(1, round(largo / u))
        for k in range(n):
            t = t0 + k * u
            P.append((t, c, vb.grave(t, t + u), mel_en(t, t + u)))
        ue = largo / 2 if n >= 4 and n % 2 == 0 else largo
        t = t0
        while t < t0 + largo - EPS:
            E.append((t, c, vb.grave(t, t + ue), mel_en(t, t + EPS * 10)))
            t += ue
    por_compas_mel: dict[int, list] = defaultdict(list)
    for t, fin, m, c in linea:
        por_compas_mel[c].append((t, fin, m))
    return {"P": P, "E": E, "mel": por_compas_mel, "acomp": va, "bajo": vb, "linea": linea, "u": u}


# --------------------------------------------------------------------------- medidas

def _movimientos(seq) -> Counter:
    """Contrario, directo y oblicuo entre pares de (bajo, melodía) en que algo se mueve."""
    mov = Counter()
    for (b0, m0), (b1, m1) in zip(seq, seq[1:]):
        if None in (b0, b1, m0, m1):
            continue
        dm, db = m1 - m0, b1 - b0
        if dm == 0 and db == 0:
            continue
        if dm == 0 or db == 0:
            mov["oblicuo"] += 1
        elif (dm > 0) == (db > 0):
            mov["directo"] += 1
        else:
            mov["contrario"] += 1
    return mov


def _tiradas(seq: list[int]) -> list[tuple[int, bool]]:
    """Tiradas por grado (1–2 semitonos) en la misma dirección: [(pasos, sube)]."""
    res, i = [], 0
    while i < len(seq) - 1:
        d = seq[i + 1] - seq[i]
        if not 1 <= abs(d) <= 2:
            i += 1
            continue
        j = i + 1
        while j < len(seq) - 1 and 1 <= abs(seq[j + 1] - seq[j]) <= 2 and (seq[j + 1] - seq[j] > 0) == (d > 0):
            j += 1
        res.append((j - i, d > 0))
        i = j
    return res


def diseno(bajos: list[int | None]) -> str:
    """Diseño de una frase por su bajo estructural: «bajada» o «subida» (progresión lineal de ≥ 3
    pasos por grado), «pedal» (la misma clase de altura en ≥ 75 %) u «otro»."""
    bs = [b for b in bajos if b is not None]
    if len(bs) < 4:
        return "—"
    seq = [b for i, b in enumerate(bs) if i == 0 or b != bs[i - 1]]
    largas = [(n, sube) for n, sube in _tiradas(seq) if n >= 3]
    if largas:
        n, sube = max(largas)
        return "subida" if sube else "bajada"
    if Counter(b % 12 for b in bs).most_common(1)[0][1] >= 0.75 * len(bs):
        return "pedal"
    return "otro"


def _firma_mel(notas, t0: float):
    if len(notas) < 2:
        return None, None
    base = notas[0][2]
    return tuple((_q(t - t0), m - base, _q(f - t)) for t, f, m in notas), base


def frases(a, d: dict) -> list[dict]:
    """Ventanas de 8 unidades estructurales, con su diseño y si su melodía repite otra anterior."""
    E = d["E"]
    res, vistas = [], {}
    for i in range(0, len(E) - 7, 8):
        tramo = E[i:i + 8]
        cs = sorted({c for _, c, _, _ in tramo})
        t0 = tramo[0][0]
        t1 = tramo[-1][0] + (tramo[1][0] - tramo[0][0] if len(tramo) > 1 else 0)
        notas = [(t, f, m) for c in cs for t, f, m in d["mel"].get(c, []) if t0 - EPS <= t < t1 - EPS]
        firma, _ = _firma_mel(notas, t0)
        repite = firma is not None and firma in vistas
        if firma is not None and not repite:
            vistas[firma] = cs[0]
        res.append({"compases": cs, "diseno": diseno([b for _, _, b, _ in tramo]), "repite": repite,
                    "de": vistas.get(firma) if repite else None})
    return res


def periodo_compases(a, c: int) -> int:
    """Compases de un período (2 frases de 8 unidades estructurales) medido desde el compás `c`: 8 en 4/4 y
    2/2 (la unidad es medio compás), 16 en 3/4, 2/4 y 6/8 con pulso de negra con puntillo."""
    n = max(1, round(a.largo[c] / a.unidad))
    por_compas = 2 if n >= 4 and n % 2 == 0 else 1
    return 2 * FRASE_UNIDADES // por_compas


def _compases_regreso_licencia(a) -> set[int]:
    """Compases que el plan declara regreso (regla 9) en `[[licencias]]`: «regreso» o «regla 9» en la regla o
    la justificación. Una licencia por compás, para separar los regresos de la repetición dentro del tema
    (`references/escalas.md`, «El choque de la regla 9 con [repetición rearmonizada]»)."""
    res = set()
    for l in a.plan.get("licencias", []):
        texto = f"{l.get('regla', '')} {l.get('justificacion', '')}".lower()
        if "compas" in l and ("regla 9" in texto or "regreso" in texto):
            res.add(int(l["compas"]))
    return res


def repeticiones(a, d: dict) -> list[dict]:
    """Compases cuya melodía repite (literal o transportada) la de uno anterior, con lo que hace el
    acompañamiento: «igual» (el mismo, transportado si hace falta), «misma armonía» (otra figura sobre
    el mismo bajo y acordes compatibles, `_misma_armonia`) o «rearmonizada».

    Cada repetición lleva su escala (`references/escalas.md`): «frase» si repite un compás a un período o
    menos (la repetición inmediata dentro del tema: el consecuente, la segunda vuelta del período), y
    «regreso» si el compás anterior más cercano con la misma melodía está más lejos (un regreso, donde la
    regla 9 pide cambiar una capa), o si el plan lo declara regreso en `[[licencias]]`. El aviso solo cuenta
    las de escala «frase»."""
    va = d["acomp"]
    vb = d.get("bajo") or va
    u = d.get("u") or a.unidad
    licencia = _compases_regreso_licencia(a)

    def huella(c: int, k: int):
        """La figura exacta del acompañamiento y, por pulso, el bajo y las notas de acorde (`_pulso`),
        transportados por la nota de partida de la melodía `k`; y qué pulsos empiezan unidad estructural."""
        t0, t1 = a.inicio[c], a.inicio[c] + a.largo[c]
        ns = [n for n in va.en(t0, t1) if n.t >= t0 - EPS]
        fig = tuple(sorted((_q(n.t - t0), n.midi - k, _q(n.dur)) for n in ns))
        n = max(1, round(a.largo[c] / u))
        mitad = n // 2 if n >= 4 and n % 2 == 0 else None
        pulsos = tuple(_pulso(vb, va, t0 + j * u, u, k) for j in range(n))
        return fig, pulsos, frozenset({0} | ({mitad} if mitad else set()))

    vistos: dict[tuple, list[tuple[int, int]]] = defaultdict(list)
    res = []
    for c in a.compases:
        notas = sorted(d["mel"].get(c, []))
        firma, base = _firma_mel(notas, a.inicio[c])
        if firma is None or (len(set(x[1] for x in firma)) == 1 and len(firma) < 3):
            continue
        clave = (firma, _q(a.largo[c]))
        if clave in vistos:
            h1 = huella(c, base)
            # la escala, por la fuente más cercana; la clase, frente a todas (volver a la armonía del
            # original, aunque esté lejos, no es rearmonizar)
            cerca = any(c - x[0] <= periodo_compases(a, c) for x in vistos[clave])
            escala = "frase" if cerca and c not in licencia else "regreso"
            clase = "rearmonizada"
            de = vistos[clave][-1][0]
            for c0, b0 in vistos[clave]:
                h0 = huella(c0, b0)
                if h0[0] == h1[0]:
                    clase, de = "igual", c0
                    break
                if _misma_armonia(h0, h1):
                    clase, de = "misma armonía", c0
            res.append({"compas": c, "de": de, "clase": clase, "escala": escala})
        vistos[clave].append((c, base))
    return res


def pasajes(reps: list[dict]) -> list[dict]:
    """Las repeticiones agrupadas en pasajes (compases repetidos seguidos). Un pasaje está
    rearmonizado si cambia la armonía en la mitad de sus compases o más: un solo compás cambiado en
    un pasaje de 3 o más es «el cambio en un solo sitio», que es de maestro."""
    res: list[dict] = []
    for x in sorted(reps, key=lambda x: x["compas"]):
        if res and x["compas"] == res[-1]["compases"][-1] + 1:
            res[-1]["compases"].append(x["compas"])
            res[-1]["clases"].append(x["clase"])
            res[-1]["de"].append(x["de"])
        else:
            res.append({"compases": [x["compas"]], "clases": [x["clase"]], "de": [x["de"]]})
    for p in res:
        n = sum(c == "rearmonizada" for c in p["clases"])
        p["rearmonizado"] = n >= max(1, len(p["clases"]) / 2) if len(p["clases"]) != 1 else n == 1
    return res


def _pulso(vb: _Ventanas, va: _Ventanas, t: float, u: float, k: int) -> tuple[int | None, frozenset]:
    """El bajo y las notas de acorde del acompañamiento en el pulso [t, t + u), en clases de altura
    transportadas por `k` (16-12-2026, `docs/investigacion/fricciones-analizador.md`).

    - Bajo: la nota más grave del bajo que suena al empezar el pulso (atacada entonces o antes); si no
      suena ninguna (silencio en el pulso), la más grave que se ataca dentro. Una nota de paso grave a
      contratiempo no cambia el bajo del pulso.
    - Notas de acorde: las que suenan al empezar el pulso, más las que se atacan dentro salvo las de
      paso o bordadura: más cortas que el pulso y a 1–2 semitonos de una nota que suena al empezar este
      pulso o el siguiente (sin ser una clase de altura que ya está). Un arpegio o un bajo de Alberti
      siguen contando sus notas (saltan por 3.as y 4.as)."""
    def sonando(x: float):
        return [n for n in va.en(x, x + 10 * EPS) if n.t <= x + EPS]

    en_t = sonando(t)
    acorde = {n.midi % 12 for n in en_t}
    vecinas = en_t + sonando(t + u)
    for n in va.en(t, t + u):
        if n.t <= t + EPS or n.midi % 12 in acorde:
            continue
        de_paso = n.dur < u - EPS and any(1 <= abs(n.midi - m.midi) <= 2 for m in vecinas)
        if not de_paso:
            acorde.add(n.midi % 12)
    graves = [n for n in vb.en(t, t + 10 * EPS) if n.t <= t + EPS] or vb.en(t, t + u)
    bajo = min(n.midi for n in graves) if graves else None
    return (None if bajo is None else (bajo - k) % 12), frozenset((x - k) % 12 for x in acorde)


def _misma_armonia(h0, h1) -> bool:
    """La misma armonía con otra figura (16-12-2026; antes, clases de altura por unidad estructural, y una nota
    de paso bastaba para rearmonizar). Con `_pulso` (el bajo y las notas de acorde, sin las de paso ni las
    bordaduras):
    - el bajo de cada pulso es el mismo; en los pulsos que no empiezan unidad estructural (medio compás en
      compases de 4 pulsos o más, si no el compás) vale otra nota si cada bajo está en el acorde del otro (el
      bajo de Alberti o el arpegio que sube desde la fundamental no se leen como bajo que se mueve);
    - y las notas de acorde de cada unidad estructural (la unión de las de sus pulsos, para que una apoyatura
      del acompañamiento en un pulso no cuente) de una contienen las de la otra, o comparten al menos dos
      tercios.
    Otra disposición, otra figura o una nota de paso no rearmonizan; otro bajo en el tiempo fuerte (otra
    inversión) o I frente a vi, sí. `docs/investigacion/fricciones-analizador.md`."""
    p0, p1, fuertes = h0[1], h1[1], h0[2]
    if len(p0) != len(p1):
        return False
    inicios = sorted(fuertes) + [len(p0)]

    def por_unidad(p):
        res = list(p)
        for a, b in zip(inicios, inicios[1:]):
            acorde = frozenset().union(*(x for _, x in p[a:b]))
            for j in range(a, b):
                res[j] = (p[j][0], acorde)
        return res

    for j, ((bx, x), (by, y)) in enumerate(zip(por_unidad(p0), por_unidad(p1))):
        if bx is not None and by is not None and bx != by and (j in fuertes or bx not in y or by not in x):
            return False
        if not x or not y or x <= y or y <= x:     # una es la otra con menos notas
            continue
        if len(x & y) < 2 / 3 * len(x | y):
            return False
    return True


def _secciones_tipo(a) -> dict[int, str]:
    """Compás → `bajo.tipo` declarado en el plan."""
    res = {}
    for s in a.secciones:
        tipo = str((s.get("bajo") or {}).get("tipo", "")).lower()
        if tipo:
            for c in range(int(s["inicio"]), int(s["fin"]) + 1):
                res[c] = tipo
    return res


def _medidas_serie(P, E, excluir: set[int] = frozenset()) -> dict:
    """Las medidas de banda sobre las series (sin los pulsos de los compases de `excluir`)."""
    r: dict = {}
    pares = [(x[2], y[2]) for x, y in zip(P, P[1:])
             if x[2] is not None and y[2] is not None and x[1] not in excluir and y[1] not in excluir]
    r["n_pares"] = len(pares)
    r["b_repite"] = _frac(sum(p == q for p, q in pares), len(pares))
    r["b_cambia_pc"] = _frac(sum(p % 12 != q % 12 for p, q in pares), len(pares))
    ab = [abs(q - p) for p, q in pares if p != q]
    r["iv_grado"] = _frac(sum(1 <= x <= 2 for x in ab), len(ab))
    r["iv_otro"] = _frac(sum(x % 12 in (6, 8, 9, 10, 11) or (x > 12 and x % 12 in (1, 2, 3, 4)) for x in ab), len(ab))
    mov = _movimientos([(x[2], x[3]) for x in P if x[1] not in excluir])
    tot = sum(mov.values())
    for k in ("contrario", "directo", "oblicuo"):
        r[f"m_{k}"] = _frac(mov[k], tot)
    pe = [(x[2], y[2]) for x, y in zip(E, E[1:]) if x[2] is not None and y[2] is not None
          and x[1] not in excluir and y[1] not in excluir]
    r["e_repite"] = _frac(sum(p == q for p, q in pe), len(pe))
    mv = _movimientos([(x[2], x[3]) for x in E if x[1] not in excluir])
    tv = sum(mv.values())
    r["e_contrario"] = _frac(mv["contrario"], tv)
    r["e_oblicuo"] = _frac(mv["oblicuo"], tv)
    return r


def medir(a, mel=None, bajo=None, compases: tuple[int, int] | None = None) -> dict:
    """Todas las medidas de banda del bajo (para el aviso y para la calibración). `compases`, un
    tramo (a, b) para medir solo un fragmento (los pares con el pastiche)."""
    d = datos(a, mel, bajo)
    if compases:
        c0, c1 = compases
        d["P"] = [x for x in d["P"] if c0 <= x[1] <= c1]
        d["E"] = [x for x in d["E"] if c0 <= x[1] <= c1]
        d["mel"] = {c: v for c, v in d["mel"].items() if c0 <= c <= c1}
    tipos = _secciones_tipo(a)
    pedal = {c for c, t in tipos.items() if t == "pedal"}
    saltos = {c for c, t in tipos.items() if t in ("saltos", "arpegio")}
    r = _medidas_serie(d["P"], d["E"])
    r["clavado"] = _medidas_serie(d["P"], d["E"], pedal) if pedal else {k: r[k] for k in ("b_repite", "b_cambia_pc", "n_pares")}
    r["saltarin"] = _medidas_serie(d["P"], d["E"], saltos) if saltos else {k: r[k] for k in ("iv_otro", "n_pares")}
    fr = frases(a, d)
    if compases:
        fr = [f for f in fr if compases[0] <= f["compases"][0] <= compases[1]]
    distintas = [f for f in fr if not f["repite"] and f["diseno"] != "—"]
    cuenta = Counter(f["diseno"] for f in distintas)
    lineal = max(cuenta["bajada"], cuenta["subida"])
    r["frases"] = fr
    r["n_frases"] = len(distintas)
    r["plantilla"] = _frac(lineal, len(distintas))
    r["plantilla_diseno"] = "bajada" if cuenta["bajada"] >= cuenta["subida"] else "subida"
    r["plantilla_compases"] = sorted({c for f in distintas if f["diseno"] == r["plantilla_diseno"]
                                      for c in f["compases"]})
    todas = repeticiones(a, d) if not compases else [x for x in repeticiones(a, d)
                                                     if compases[0] <= x["compas"] <= compases[1]
                                                     and compases[0] <= x["de"] <= compases[1]]
    # Lo de antes del 15-12-2026 (todas las repeticiones, también los regresos), para la calibración.
    pas_todos = pasajes([dict(x) for x in todas])
    r["n_pasajes_todos"] = len(pas_todos)
    r["rearm_pasajes_todos"] = _frac(sum(p["rearmonizado"] for p in pas_todos), len(pas_todos))
    # El aviso mira solo la repetición inmediata dentro del tema (escala de frase); los regresos se informan.
    reps = [x for x in todas if x["escala"] == "frase"]
    regresos = [x for x in todas if x["escala"] == "regreso"]
    r["regresos"] = regresos
    r["n_regresos"] = len(regresos)
    r["regresos_rearm"] = sum(x["clase"] == "rearmonizada" for x in regresos)
    r["repeticiones"] = reps
    r["n_rep"] = len(reps)
    cl = Counter(x["clase"] for x in reps)
    r["rep_igual"] = _frac(cl["igual"], len(reps))
    r["rep_armonia"] = _frac(cl["misma armonía"], len(reps))
    r["rearm"] = _frac(cl["rearmonizada"], len(reps))
    pas = pasajes(reps)
    r["pasajes"] = pas
    r["n_pasajes"] = len(pas)
    r["rearm_pasajes"] = _frac(sum(p["rearmonizado"] for p in pas), len(pas))
    r["por_seccion"] = {}
    for s in a.secciones:
        cs = set(range(int(s["inicio"]), int(s["fin"]) + 1))
        fuera = {c for c in a.compases if c not in cs}
        r["por_seccion"][s.get("id", "?")] = (sorted(cs), _medidas_serie(d["P"], d["E"], fuera))
    return r


# --------------------------------------------------------------------------- avisos

def evaluar(r: dict, caracter: str, u: dict | None = None) -> dict[str, list[str]]:
    """{aviso: [razones]} con los avisos que dispara `r` (las medidas de `medir`). Lo usan el
    analizador y la calibración, para que las tasas de aviso sean las del analizador."""
    u = u or UMBRALES.get(caracter, UMBRALES["lento"])
    res: dict[str, list[str]] = {}
    if r.get("n_pares", 0) >= MIN_PARES:
        q = []
        if (_ok(r["b_cambia_pc"]) and _ok(r["b_repite"]) and r["b_cambia_pc"] > u["cambia_max"]
                and r["b_repite"] < u["repite_min"]):
            q.append(f"cambia de nota (clase de altura) en el {100 * r['b_cambia_pc']:.0f} % de los pulsos "
                     f"(banda del maestro ≤ {100 * u['cambia_max']:.0f} %) y repite la del pulso anterior solo en "
                     f"el {100 * r['b_repite']:.0f} % (banda ≥ {100 * u['repite_min']:.0f} %)")
        if (_ok(r["e_contrario"]) and _ok(r["e_oblicuo"]) and r["e_contrario"] > u["contrario_max"]
                and r["e_oblicuo"] < u["oblicuo_min"]):
            q.append(f"en la estructura va en movimiento contrario con la melodía el {100 * r['e_contrario']:.0f} % "
                     f"(banda ≤ {100 * u['contrario_max']:.0f} %) y en oblicuo solo el {100 * r['e_oblicuo']:.0f} % "
                     f"(banda ≥ {100 * u['oblicuo_min']:.0f} %)")
        if q:
            res["bajo inquieto"] = q
    cl = r.get("clavado", {})
    if cl.get("n_pares", 0) >= MIN_PARES:
        q = []
        if _ok(cl["b_repite"]) and cl["b_repite"] > u["repite_max"]:
            q.append(f"repite la nota del pulso anterior en el {100 * cl['b_repite']:.0f} % de los pulsos "
                     f"(banda ≤ {100 * u['repite_max']:.0f} %)")
        if _ok(cl["b_cambia_pc"]) and cl["b_cambia_pc"] < u["cambia_min"]:
            q.append(f"cambia de clase de altura solo en el {100 * cl['b_cambia_pc']:.0f} % "
                     f"(banda ≥ {100 * u['cambia_min']:.0f} %)")
        if q:
            res["bajo clavado"] = q
    sa = r.get("saltarin", {})
    if sa.get("n_pares", 0) >= MIN_PARES and _ok(sa.get("iv_otro")) and sa["iv_otro"] > u["otro_max"]:
        res["bajo saltarín"] = [f"el {100 * sa['iv_otro']:.0f} % de sus cambios de nota son tritonos, 6.as, 7.as "
                                f"o saltos compuestos (banda ≤ {100 * u['otro_max']:.0f} %)"]
    if (r.get("n_frases", 0) >= MIN_FRASES and _ok(r.get("plantilla")) and r["plantilla"] > u["plantilla_max"]
            and round(r["plantilla"] * r["n_frases"]) >= MIN_PLANTILLA):
        res["plantilla de bajo"] = [f"la {'bajada' if r['plantilla_diseno'] == 'bajada' else 'subida'} por grados "
                                    f"en {round(r['plantilla'] * r['n_frases'])} de {r['n_frases']} frases distintas "
                                    f"({100 * r['plantilla']:.0f} %; banda ≤ {100 * u['plantilla_max']:.0f} %)"]
    if (r.get("n_pasajes", 0) >= MIN_PASAJES and _ok(r.get("rearm_pasajes"))
            and r["rearm_pasajes"] > u["rearm_max"]):
        res["repetición rearmonizada"] = [f"{round(r['rearm_pasajes'] * r['n_pasajes'])} de {r['n_pasajes']} pasajes "
                                          f"de melodía repetida cambian la armonía ({100 * r['rearm_pasajes']:.0f} %; "
                                          f"banda ≤ {100 * u['rearm_max']:.0f} %; compases: "
                                          f"{round(r['rearm'] * r['n_rep'])} de {r['n_rep']})"]
    return res


def _caracter(a) -> str:
    from herramientas import analisis_global as gl
    _, negras = gl.negras_por_minuto(a, None)
    return gl.caracter(negras)


def _secciones_fuera(r: dict, clave: str, mayor: bool, umbral: float) -> list[tuple[str, list[int], float]]:
    res = []
    for sid, (cs, m) in r.get("por_seccion", {}).items():
        v = m.get(clave)
        if m.get("n_pares", 0) >= 12 and _ok(v) and ((v > umbral) if mayor else (v < umbral)):
            res.append((sid, cs, v))
    return res


def _pct(x) -> str:
    return f"{100 * x:.0f} %" if _ok(x) else "—"


def comprobar(a, caracter: str | None = None) -> None:
    """Añade los avisos de banda del bajo y su tabla a `a` (analisis_musical.Analisis)."""
    r = medir(a)
    if r.get("n_pares", 0) < MIN_PARES:
        return
    caracter = caracter or _caracter(a)
    from herramientas import analisis_global as gl
    u = UMBRALES.get(gl.casilla(a, caracter), UMBRALES.get(caracter, UMBRALES["lento"]))
    rap = caracter == "rapido"
    tabla = ["## Bajo como línea", "",
             f"Carácter: **{'rápido' if rap else 'lento'}**. Bandas del maestro (P10–P90 del corpus): "
             f"`docs/investigacion/calibracion-bajo.md`. Bajo por pulso: la nota más grave del bajo en cada pulso.", "",
             "| Medida | Obra | Banda del maestro |", "|---|---:|---|",
             f"| Repite la nota del pulso anterior | {_pct(r['b_repite'])} | {_pct(u['repite_min'])}–{_pct(u['repite_max'])} |",
             f"| Cambia de clase de altura | {_pct(r['b_cambia_pc'])} | {_pct(u['cambia_min'])}–{_pct(u['cambia_max'])} |",
             f"| Por grado (de los cambios) | {_pct(r['iv_grado'])} | — |",
             f"| Tritono, 6.ª, 7.ª o compuesto (de los cambios) | {_pct(r['iv_otro'])} | ≤ {_pct(u['otro_max'])} |",
             f"| Con la melodía: contrario · directo · oblicuo | {_pct(r['m_contrario'])} · {_pct(r['m_directo'])} · "
             f"{_pct(r['m_oblicuo'])} | — |",
             f"| En la estructura: contrario · oblicuo | {_pct(r['e_contrario'])} · {_pct(r['e_oblicuo'])} | "
             f"contrario ≤ {_pct(u['contrario_max'])} u oblicuo ≥ {_pct(u['oblicuo_min'])} |",
             f"| Frases distintas con la misma progresión lineal | {_pct(r['plantilla'])} de {r['n_frases']} | "
             f"≤ {_pct(u['plantilla_max'])} |",
             f"| Melodía repetida dentro del tema (a ≤ un período): acompañamiento igual · misma armonía · "
             f"rearmonizada | {_pct(r['rep_igual'])} · {_pct(r['rep_armonia'])} · {_pct(r['rearm'])} de "
             f"{r['n_rep']} compases | — |",
             f"| Pasajes de melodía repetida rearmonizados (la mitad de sus compases o más) | "
             f"{_pct(r['rearm_pasajes'])} de {r['n_pasajes']} | ≤ {_pct(u['rearm_max'])} |",
             f"| Regresos (más lejos que un período, o declarados en las licencias): no cuentan; la regla 9 pide "
             f"cambiar una capa | {r['regresos_rearm']} de {r['n_regresos']} compases rearmonizados"
             + (f" (c. {_rango([x['compas'] for x in r['regresos']])})" if r["regresos"] else "") + " | — |"]
    fr = r["frases"]
    if fr:
        tabla.append("")
        tabla.append("Diseño del bajo por frase (8 unidades estructurales; «=» repite la melodía de otra): "
                     + "; ".join(f"c. {_rango(f['compases'])} {f['diseno']}" + (" =" if f["repite"] else "") for f in fr) + ".")
    a.tablas.append("\n".join(tabla) + "\n")

    av = evaluar(r, caracter, u)
    if "bajo inquieto" in av:
        secs = (_secciones_fuera(r, "b_cambia_pc", True, u["cambia_max"])
                + _secciones_fuera(r, "b_repite", False, u["repite_min"]))
        donde = sorted({s for s, _, _ in secs})
        a.aviso("bajo inquieto", "El bajo se mueve de más (el lado del LLM): " + "; ".join(av["bajo inquieto"])
                + (f". Sobre todo en {', '.join(donde)}" if donde else "")
                + ". Que se quede: una nota común o un pedal mientras la armonía cambia encima, el oblicuo frente "
                  "a una melodía que se mueve; el bajo cambia por compás o por medio compás, no en cada pulso.",
                sorted({c for _, cs, _ in secs for c in cs}))
    if "bajo clavado" in av:
        secs = (_secciones_fuera(r, "b_repite", True, u["repite_max"])
                + _secciones_fuera(r, "b_cambia_pc", False, u["cambia_min"]))
        donde = sorted({s for s, _, _ in secs})
        a.aviso("bajo clavado", "El bajo se queda de más, sin línea (el lado del menor): " + "; ".join(av["bajo clavado"])
                + (f". Sobre todo en {', '.join(donde)}" if donde else "")
                + ". Dale una salida y una meta por frase (por grados hacia la cadencia); si es un pedal, "
                  "decláralo en el plan (`bajo.tipo = \"pedal\"`) y que otra capa se mueva encima.",
                sorted({c for _, cs, _ in secs for c in cs}))
    if "bajo saltarín" in av:
        secs = _secciones_fuera(r, "iv_otro", True, u["otro_max"])
        donde = sorted({s for s, _, _ in secs})
        a.aviso("bajo saltarín", "El bajo salta de más: " + "; ".join(av["bajo saltarín"])
                + (f". Sobre todo en {', '.join(donde)}" if donde else "")
                + ". El maestro va por grado o por 4.ª/5.ª; tras un salto grande, vuelta por grado.",
                sorted({c for _, cs, _ in secs for c in cs}))
    if "plantilla de bajo" in av:
        a.aviso("plantilla de bajo", "El mismo diseño de bajo en casi todas las frases: " + "; ".join(av["plantilla de bajo"])
                + f" (c. {_rango(r['plantilla_compases'])}). El maestro usa un tipo de línea por frase y lo cambia en "
                  "la siguiente: pedal, grados hacia la meta, un salto de 4.ª a la cadencia.",
                r["plantilla_compases"])
    if "repetición rearmonizada" in av:
        malos = [p for p in r["pasajes"] if p["rearmonizado"]]
        malas = [c for p in malos for c, k in zip(p["compases"], p["clases"]) if k == "rearmonizada"]
        a.aviso("repetición rearmonizada", "Cuando la melodía repite dentro del tema (a un período o menos), "
                "el acompañamiento cambia: "
                + "; ".join(av["repetición rearmonizada"]) + ": "
                + ", ".join(f"c. {_rango(p['compases'])} (= c. {_rango(p['de'])})" for p in malos[:10])
                + ("…" if len(malos) > 10 else "")
                + ". El maestro repite el bloque: la misma armonía, el mismo bajo y la misma figura, y coloca el "
                  "cambio en un solo sitio (hacia la cadencia). Los regresos no cuentan (la regla 9 pide cambiar "
                  "una capa): si alguno de estos compases lo es, decláralo en `[[licencias]]` con «regreso, "
                  "regla 9», compás a compás.", malas)
