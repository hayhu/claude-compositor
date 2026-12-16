"""Medidas de la línea del bajo y de su contrapunto con la melodía (anatomía, §2 del informe).

Todas se toman sobre el **bajo por pulso** (la nota más grave que suena o se ataca en cada pulso) y la
**melodía por pulso** (la que suena al empezar el pulso), salvo donde se dice. Son proporciones o tasas
por cada 8 compases, comparables entre piezas.

Actividad
- `b_repite`: pulsos en que el bajo repite la nota del anterior (sobre los pulsos con bajo en los dos).
- `b_cambia_pc`: pulsos en que cambia la clase de altura (una 8.ª no cuenta como cambio).
Intervalos (sobre los cambios de nota del bajo por pulso)
- `iv_grado` (1–2 st), `iv_tercera` (3–4), `iv_45` (4.ª o 5.ª justas, también compuestas), `iv_octava`,
  `iv_otro` (tritono, 6.ª, 7.ª y mayores). `iv_grado_pc`: por grado como clase de altura (ignora la 8.ª).
Ámbito y contorno, por períodos de 4 compases
- `ambito`: ámbito total (st); `ambito_4c`: mediana del ámbito por período.
- `grave_al_final`: períodos cuya nota más grave cae en su último cuarto; `agudo_en_medio`: su nota
  más aguda en la mitad central.
- `meta_1o5`: períodos cuyo último bajo es 1 o 5 del tono local.
Progresiones lineales
- `prog_pulso`: tiradas de ≥ 3 pasos por grado en la misma dirección en la sucesión de notas distintas
  del bajo por pulso, por cada 8 compases; `prog_frac`: cambios del bajo que están en una tirada así;
  `prog_max`: la tirada más larga (en pasos); `octava_desc`: alguna bajada por grados de ≥ 7 pasos.
- `prog_compas`: lo mismo con el bajo del primer pulso de cada compás (el bajo estructural), tiradas de
  ≥ 3 pasos (4 compases), por cada 8 compases.
Contrapunto con la melodía (pulsos con las dos voces, melodía por encima)
- `v_imperfecta` (3.ª/6.ª/10.ª…), `v_perfecta` (8.ª/5.ª), `v_disonante`.
- movimiento entre pulsos en que algo se mueve: `m_contrario`, `m_directo` (misma dirección), `m_oblicuo`;
  `m_paralelo_imp`: directo que mantiene una 3.ª/10.ª o una 6.ª.
- `decimas`: pulsos dentro de tiradas de ≥ 3 pulsos en 3.as/10.as (o 6.as) paralelas.
- `intercambio`: intercambios de voces (la melodía va de a a b y el bajo de b a a, en ≤ 2 compases,
  con a y b a distancia de 3.ª o más), por cada 8 compases.
Pedales (sobre el bajo por pulso y los acordes estimados del acompañamiento)
- `pedal_frac`: tiempo en pedal (la misma clase de altura ≥ 1,5 compases con ≥ 2 acordes encima).
- `pedal_n8`: pedales por cada 8 compases; `pedal_largo`: duración media en compases;
  `pedal_grado`: grados de los pedales (1, 5, otro); `pedal_pos`: dónde empieza (0 = inicio, 1 = final).
Cadencias (la llegada del bajo a 1 en un tiempo fuerte desde 5, en el tono local o en el principal)
- `cad_n8`; `cad_prep`: Counter de lo que precede al 5: «4», «6», «♭6», «♯4», «2», «1», «3», «otro».
- `semicad_prep`: lo mismo para las llegadas a 5 de final de frase (nota larga de la melodía).
Motivo e imitación (sobre la línea de ataques del bajo)
- `imita`: 4-gramas de intervalos del bajo (con algún movimiento) que también están en la melodía.
- `imita_r`: igual, con el ritmo (razones de duración).
- `motivo_propio`: 4-gramas de intervalos y ritmo del bajo que vuelven en el bajo (≥ 2 veces).
"""
from __future__ import annotations

import statistics
from collections import Counter

import sys as _sys
from pathlib import Path as _P
_sys.path.insert(0, str(_P(__file__).resolve().parent))
import comun_bajo as CB  # noqa: E402

S = CB.S
EPS = CB.EPS
IMPERF = {3, 4, 8, 9}
PERF = {0, 7}


def ok(x):
    return isinstance(x, (int, float)) and x == x


def _frac(a, b):
    return a / b if b else float("nan")


def tono_local(f, acs):
    try:
        return S.claves_locales(f, acs)
    except Exception:  # noqa: BLE001
        return {c: (f.tonica, f.mayor) for c in f.compases}


def grado_pc(pc: int, clave) -> int:
    return (pc - clave[0]) % 12


def medir(f, acordes=None) -> dict:
    acordes = acordes or S.acordes
    ts = CB.pulsos(f)
    if len(ts) < 8 or not f.bajo or not f.mel:
        return {}
    B = CB.bajo_por_pulso(f, ts)
    M = CB.mel_por_pulso(f, ts)
    ncomp = len(f.compases)
    por8 = 8 / max(1, ncomp)
    r: dict = {}
    # ---- actividad
    pares = [(a, b) for a, b in zip(B, B[1:]) if a is not None and b is not None]
    r["b_repite"] = _frac(sum(a == b for a, b in pares), len(pares))
    r["b_cambia_pc"] = _frac(sum(a % 12 != b % 12 for a, b in pares), len(pares))
    # ---- intervalos
    cambios = [b - a for a, b in pares if a != b]
    n = len(cambios)
    ab = [abs(d) for d in cambios]
    r["iv_grado"] = _frac(sum(1 <= d <= 2 for d in ab), n)
    r["iv_tercera"] = _frac(sum(3 <= d <= 4 for d in ab), n)
    r["iv_45"] = _frac(sum(d % 12 in (5, 7) and d != 12 for d in ab), n)
    r["iv_octava"] = _frac(sum(d in (12, 24) for d in ab), n)
    r["iv_otro"] = _frac(sum(d % 12 in (6, 8, 9, 10, 11) or (d > 12 and d % 12 in (1, 2, 3, 4)) for d in ab), n)
    pcs = [(a % 12, b % 12) for a, b in pares if a % 12 != b % 12]
    r["iv_grado_pc"] = _frac(sum(min((b - a) % 12, (a - b) % 12) <= 2 for a, b in pcs), len(pcs))
    # ---- ámbito y contorno por períodos de 4 compases
    bs = [b for b in B if b is not None]
    r["ambito"] = max(bs) - min(bs)
    r["b_medio"] = statistics.mean(bs)
    acs = acordes(f)
    claves = tono_local(f, acs)
    cs = list(f.compases)
    amb, gf, am, meta = [], [], [], []
    for i in range(0, len(cs) - 3, 4):
        t0, t1 = f.inicio[cs[i]], f.inicio[cs[i + 3]] + f.largo[cs[i + 3]]
        idx = [k for k, t in enumerate(ts) if t0 - EPS <= t < t1 - EPS and B[k] is not None]
        if len(idx) < 4:
            continue
        vals = [B[k] for k in idx]
        amb.append(max(vals) - min(vals))
        kmin = idx[vals.index(min(vals))]
        kmax = idx[vals.index(max(vals))]
        rel = lambda k: (k - idx[0]) / max(1, idx[-1] - idx[0])  # noqa: E731
        gf.append(rel(kmin) >= 0.75)
        am.append(0.25 <= rel(kmax) <= 0.75)
        ult = B[idx[-1]]
        cl = claves.get(f.compas_de(ts[idx[-1]]), (f.tonica, f.mayor))
        meta.append(grado_pc(ult % 12, cl) in (0, 7) or grado_pc(ult % 12, (f.tonica, f.mayor)) in (0, 7))
    r["ambito_4c"] = statistics.median(amb) if amb else float("nan")
    r["grave_al_final"] = _frac(sum(gf), len(gf))
    r["agudo_en_medio"] = _frac(sum(am), len(am))
    r["meta_1o5"] = _frac(sum(meta), len(meta))
    # ---- progresiones lineales
    seq = []
    for b in B:
        if b is not None and (not seq or seq[-1] != b):
            seq.append(b)
    tir, en_tir, mx, oct_d = 0, 0, 0, False

    def tiradas(sq):
        res = []
        i = 0
        while i < len(sq) - 1:
            d = sq[i + 1] - sq[i]
            if not 1 <= abs(d) <= 2:
                i += 1
                continue
            j = i + 1
            while j < len(sq) - 1 and 1 <= abs(sq[j + 1] - sq[j]) <= 2 and (sq[j + 1] - sq[j] > 0) == (d > 0):
                j += 1
            res.append((j - i, d > 0))
            i = j
        return res
    for largo, sube in tiradas(seq):
        mx = max(mx, largo)
        if largo >= 3:
            tir += 1
            en_tir += largo
        if largo >= 7 and not sube:
            oct_d = True
    r["prog_pulso"] = tir * por8
    r["prog_frac"] = _frac(en_tir, max(1, len(seq) - 1))
    r["prog_max"] = mx
    r["octava_desc"] = float(oct_d)
    bc = []
    for c in cs:
        k = next((i for i, t in enumerate(ts) if abs(t - f.inicio[c]) < EPS), None)
        if k is not None and B[k] is not None:
            bc.append(B[k])
    bcs = [b for i, b in enumerate(bc) if i == 0 or b != bc[i - 1]]
    r["prog_compas"] = sum(1 for lg, _ in tiradas(bcs) if lg >= 3) * por8
    # ---- contrapunto con la melodía
    vert = [(m - b) % 12 for m, b in zip(M, B) if m is not None and b is not None and m > b]
    nv = len(vert)
    r["v_imperfecta"] = _frac(sum(v in IMPERF for v in vert), nv)
    r["v_perfecta"] = _frac(sum(v in PERF for v in vert), nv)
    r["v_disonante"] = _frac(sum(v not in IMPERF | PERF for v in vert), nv)
    mov = Counter()
    run, en_dec = 0, 0
    for i in range(1, len(ts)):
        m0, m1, b0, b1 = M[i - 1], M[i], B[i - 1], B[i]
        if None in (m0, m1, b0, b1):
            if run >= 2:
                en_dec += run + 1
            run = 0
            continue
        dm, db = m1 - m0, b1 - b0
        if dm == 0 and db == 0:
            continue                 # quietos los dos: no cuenta ni rompe
        if dm == 0 or db == 0:
            mov["oblicuo"] += 1
        elif (dm > 0) == (db > 0):
            mov["directo"] += 1
            v0, v1 = (m0 - b0) % 12, (m1 - b1) % 12
            if (v0 in (3, 4) and v1 in (3, 4)) or (v0 in (8, 9) and v1 in (8, 9)):
                mov["paralelo_imp"] += 1
                run += 1
                continue
        else:
            mov["contrario"] += 1
        if run >= 2:
            en_dec += run + 1
        run = 0
    if run >= 2:
        en_dec += run + 1
    tot = mov["oblicuo"] + mov["directo"] + mov["contrario"]
    r["m_contrario"] = _frac(mov["contrario"], tot)
    r["m_directo"] = _frac(mov["directo"], tot)
    r["m_oblicuo"] = _frac(mov["oblicuo"], tot)
    r["m_paralelo_imp"] = _frac(mov["paralelo_imp"], tot)
    r["decimas"] = _frac(en_dec, nv)
    # intercambio de voces
    pp = max(1, round(f.L / f.u))     # pulsos por compás
    ninter, i = 0, 0
    while i < len(ts):
        hallado = None
        if M[i] is not None and B[i] is not None:
            a, b = M[i] % 12, B[i] % 12
            if min((a - b) % 12, (b - a) % 12) >= 3:
                for j in range(i + 1, min(len(ts), i + 2 * pp + 1)):
                    if M[j] is not None and B[j] is not None and M[j] % 12 == b and B[j] % 12 == a                             and M[j] != M[i] and B[j] != B[i]:
                        hallado = j
                        break
        if hallado is not None:
            ninter += 1
            i = hallado + 1
        else:
            i += 1
    r["intercambio"] = ninter * por8
    # ---- pedales
    def acorde_en(t):
        for a in acs:
            if a.t - EPS <= t < a.fin - EPS:
                return (a.raiz, a.calidad)
        return None
    peds = []
    i = 0
    while i < len(ts):
        if B[i] is None:
            i += 1
            continue
        j = i
        while j + 1 < len(ts) and B[j + 1] is not None and B[j + 1] % 12 == B[i] % 12:
            j += 1
        largo = (j - i + 1) * f.u / f.L
        if largo >= 1.5 - EPS:
            arriba = {acorde_en(ts[k]) for k in range(i, j + 1)} - {None}
            if len(arriba) >= 2:
                cl = claves.get(f.compas_de(ts[i]), (f.tonica, f.mayor))
                g = grado_pc(B[i] % 12, cl)
                peds.append({"largo": largo, "grado": {0: "1", 7: "5"}.get(g, "otro"),
                             "pos": (ts[i] - ts[0]) / max(EPS, ts[-1] - ts[0])})
        i = j + 1
    r["pedal_frac"] = sum(p["largo"] for p in peds) / max(1, ncomp)
    r["pedal_n8"] = len(peds) * por8
    r["pedal_largo"] = statistics.mean(p["largo"] for p in peds) if peds else 0.0
    r["pedal_grado"] = dict(Counter(p["grado"] for p in peds))
    r["pedal_pos"] = [round(p["pos"], 2) for p in peds]
    # ---- cadencias: llegada a 1 (tiempo fuerte) desde 5, por la sucesión de notas distintas del bajo
    eventos = []   # (t, midi) del bajo por pulso, sin repeticiones
    for t, b in zip(ts, B):
        if b is not None and (not eventos or eventos[-1][1] != b):
            eventos.append((t, b))
    fuertes = set()
    for c in cs:
        fuertes.add(round(f.inicio[c], 4))
        if pp >= 4:
            fuertes.add(round(f.inicio[c] + f.L / 2, 4))
    prep, semi = Counter(), Counter()
    fins = [n for n in _finales(f)]
    tfin = [n.t for n in fins]

    def nombre_prev(gx):
        return {5: "4", 9: "6", 8: "♭6", 6: "♯4", 2: "2", 0: "1", 4: "3", 3: "♭3"}.get(gx, "otro")
    ncad = 0
    for k in range(2, len(eventos)):
        t, b = eventos[k]
        if round(t, 4) not in fuertes:
            continue
        tb, bb = eventos[k - 1]
        ta, ba = eventos[k - 2]
        for cl in {claves.get(f.compas_de(t), (f.tonica, f.mayor)), (f.tonica, f.mayor)}:
            if grado_pc(b % 12, cl) == 0 and grado_pc(bb % 12, cl) == 7:
                ncad += 1
                prep[nombre_prev(grado_pc(ba % 12, cl))] += 1
                break
        # semicadencia: llegada a 5 bajo una nota de final de frase de la melodía
        if any(abs(t - x) <= f.u + EPS for x in tfin):
            cl = claves.get(f.compas_de(t), (f.tonica, f.mayor))
            if grado_pc(b % 12, cl) == 7 and grado_pc(bb % 12, cl) != 0:
                semi[nombre_prev(grado_pc(bb % 12, cl))] += 1
    r["cad_n8"] = ncad * por8
    r["cad_prep"] = dict(prep)
    r["semicad_prep"] = dict(semi)
    # ---- motivo e imitación (líneas de ataques)
    bl = sorted(f.bajo, key=lambda x: x.t)
    ml = sorted(f.mel, key=lambda x: x.t)

    def gramas(linea, ritmo):
        res = []
        for i in range(len(linea) - 4):
            iv = tuple(linea[i + k + 1].midi - linea[i + k].midi for k in range(4))
            if all(x == 0 for x in iv) or any(abs(x) > 12 for x in iv):
                continue
            if ritmo:
                ds = [linea[i + k].dur for k in range(5)]
                iv = iv + tuple(round(d / ds[0], 2) for d in ds[1:])
            res.append(iv)
        return res
    gb, gm = gramas(bl, False), set(gramas(ml, False))
    r["imita"] = _frac(sum(g in gm for g in gb), len(gb))
    gbr, gmr = gramas(bl, True), set(gramas(ml, True))
    r["imita_r"] = _frac(sum(g in gmr for g in gbr), len(gbr))
    cnt = Counter(gbr)
    r["motivo_propio"] = _frac(sum(v for v in cnt.values() if v >= 2), len(gbr))
    # ---- nivel estructural: medio compás en 4/4 (y compases de 4 pulsos o más), un compás si no
    ue = f.L / 2 if pp >= 4 else f.L
    te = []
    t = f.inicio[cs[0]]
    fin = f.inicio[cs[-1]] + f.largo[cs[-1]]
    while t < fin - EPS:
        te.append(t)
        t += ue
    bajo_o = sorted(f.bajo, key=lambda x: x.t)
    BE, ME = [], []
    for t in te:
        cand = [x.midi for x in bajo_o if x.t < t + ue - EPS and x.t + x.dur > t + EPS]
        BE.append(min(cand) if cand else None)
        m = CB.sonando(ml, t)
        ME.append(m.midi if m else None)
    pe = [(a, b) for a, b in zip(BE, BE[1:]) if a is not None and b is not None]
    ce = [abs(b - a) for a, b in pe if a != b]
    r["e_repite"] = _frac(sum(a == b for a, b in pe), len(pe))
    r["e_grado"] = _frac(sum(1 <= d <= 2 for d in ce), len(ce))
    r["e_salto"] = _frac(sum(d >= 3 for d in ce), len(ce))
    ve = [(m - b) % 12 for m, b in zip(ME, BE) if m is not None and b is not None and m > b]
    r["e_imperfecta"] = _frac(sum(v in IMPERF for v in ve), len(ve))
    r["e_perfecta"] = _frac(sum(v in PERF for v in ve), len(ve))
    mv = Counter()
    for (m0, b0), (m1, b1) in zip(zip(ME, BE), zip(ME[1:], BE[1:])):
        if None in (m0, m1, b0, b1) or (m0 == m1 and b0 == b1):
            continue
        dm, db = m1 - m0, b1 - b0
        mv["o" if dm == 0 or db == 0 else ("d" if (dm > 0) == (db > 0) else "c")] += 1
    tv = sum(mv.values())
    r["e_contrario"] = _frac(mv["c"], tv)
    r["e_directo"] = _frac(mv["d"], tv)
    r["e_oblicuo"] = _frac(mv["o"], tv)
    # ---- «estructura» de sencillez-justa (cambios del bajo y del acorde por pulso)
    cb = sum(1 for a, b in zip(bl, bl[1:]) if a.midi % 12 != b.midi % 12)
    ca = sum(1 for a, b in zip(acs, acs[1:]) if (a.raiz, a.calidad) != (b.raiz, b.calidad))
    r["estructura"] = (cb + ca) / (2 * len(ts))
    return r


def _finales(f):
    res = []
    mel = sorted(f.mel, key=lambda x: x.t)
    for i, n in enumerate(mel):
        sig = mel[i + 1] if i + 1 < len(mel) else None
        if sig is None or n.dur >= 2 * f.u - EPS or sig.t - (n.t + n.dur) >= f.u / 2 - EPS:
            res.append(n)
    return res


ESCALARES = ["b_repite", "b_cambia_pc", "iv_grado", "iv_grado_pc", "iv_tercera", "iv_45", "iv_octava", "iv_otro",
             "ambito", "ambito_4c", "grave_al_final", "agudo_en_medio", "meta_1o5", "prog_pulso", "prog_frac",
             "prog_max", "octava_desc", "prog_compas", "v_imperfecta", "v_perfecta", "v_disonante", "m_contrario",
             "m_directo", "m_oblicuo", "m_paralelo_imp", "decimas", "intercambio", "pedal_frac", "pedal_n8",
             "pedal_largo", "cad_n8", "imita", "imita_r", "motivo_propio", "estructura",
             "e_repite", "e_grado", "e_salto", "e_imperfecta", "e_perfecta", "e_contrario", "e_directo", "e_oblicuo"]
