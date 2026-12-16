"""Rasgos de superficie por fragmento: maestros (corpus), pastiches «sin alma» y nuestras obras.

    python -I docs/investigacion/discriminador-superficie/rasgos.py          # → datos/rasgos.json

Grupos:
- «maestro»: un fragmento por pieza del corpus con melodía y acompañamiento separados (el comienzo,
  donde entra la melodía; 12–32 compases según el compás). Si la pieza tiene pastiche, el mismo
  fragmento que recibió el compositor.
- «pastiche»: PS01–PS26 (este estudio) y SA1–SA3 (experimento 1). La armonía y los tonos locales
  con los que se miden son los de su original: el plan que recibió el compositor.
- «nuestra»: las obras de obras/, en su versión de git (HEAD); todos los fragmentos seguidos de la
  misma longitud en los que la melodía (el solista) suena.
"""
from __future__ import annotations

import bisect
import json
import math
import random
import statistics
import subprocess
import sys
import zlib
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import preparar as PR  # noqa: E402

EPS = C.EPS
N = C.N
DATOS = C.AQUI / "datos"

SA = [  # código, ly, melodía, bajo, original (id del corpus o extra), compases del original
    ("SA1", "docs/calibracion-discriminacion/sin-alma/SA1/SA1.ly", ["cello"], ["piano-izq"], "arioso-bach", (1, 20)),
    ("SA2", "docs/calibracion-discriminacion/sin-alma/SA2/SA2.ly", ["cello"], ["piano-izq"], "sicilienne-faure", (1, 25)),
    ("SA3", "docs/calibracion-discriminacion/sin-alma/SA3/SA3.ly", ["violin"], ["piano-izq"], "dvorak-op75-1", (1, 32)),
]

NUESTRAS = [  # carpeta, slug, tonalidad, pulso
    ("2026-12-13-arioso-en-re", "arioso-en-re", "re mayor", "4"),
    ("2026-12-13-intermezzo-primera-luz", "intermezzo-primera-luz", "si menor", "4"),
    ("2026-12-13-lamento-camino-alto", "lamento-camino-alto", "re menor", "4."),
    ("2026-12-13-largo-en-do", "largo-en-do", "do menor", "4"),
    ("2026-12-13-romanza-en-sol", "romanza-en-sol", "sol mayor", "4"),
    ("2026-12-13-romanza-en-vela", "romanza-en-vela", "la menor", "4"),
    ("2026-12-14-humoresque-en-fa", "humoresque-en-fa", "fa mayor", "4"),
    ("2026-12-14-rondo-brillante", "rondo-brillante", "la mayor", "4"),
    ("2026-12-14-tarantela-en-mi", "tarantela-en-mi", "mi menor", "4."),
    ("2026-12-14-csardas", "csardas", "sol menor", "4"),
]
SOLISTAS = ["violin", "cello", "viola"]


# --------------------------------------------------------------------------- tonos locales

def claves_locales(f: C.Pieza, acs: list[C.Acorde]) -> dict[int, tuple[int, bool]]:
    """Tono de cada compás (Krumhansl-Kessler sobre la armonía y el bajo de 3 compases), entre los
    tonos vecinos del principal. Se calcula en el original y se aplica al pastiche."""
    from herramientas.esquemas import _kk, vecinas
    hist = {c: [0.0] * 12 for c in f.compases}
    for n in f.armonia + f.bajo:
        c = f.compas_de(n.t)
        if c in hist:
            hist[c][n.midi % 12] += n.dur
    cand = vecinas(f.tonica, f.mayor)
    res = {}
    cs = f.compases
    for i, c in enumerate(cs):
        ps = [sum(hist[cs[j]][k] for j in range(max(0, i - 1), min(len(cs), i + 2))) for k in range(12)]
        if sum(ps) == 0:
            res[c] = (f.tonica, f.mayor)
        else:
            res[c] = max(cand, key=lambda k: _kk(ps, k) + (0.02 if k == (f.tonica, f.mayor) else 0))
    return res


# --------------------------------------------------------------------------- utilidades de rasgos

def entropia(cuentas: Counter) -> float:
    tot = sum(cuentas.values())
    if not tot:
        return 0.0
    return -sum(v / tot * math.log2(v / tot) for v in cuentas.values() if v)


def lz76(seq: list) -> int:
    """Complejidad de Lempel-Ziv (1976): número de frases nuevas al recorrer la secuencia."""
    n = len(seq)
    if n == 0:
        return 0
    i, c = 0, 0
    while i < n:
        k = 1
        # la frase más larga que empieza en i y ya apareció antes (puede solapar)
        while i + k <= n and _aparece(seq, i, k):
            k += 1
        c += 1
        i += k
    return c


def _aparece(seq, i, k) -> bool:
    sub = seq[i:i + k]
    for j in range(0, i):
        if seq[j:j + k] == sub:
            return True
    return False


def spearman(xs, ys) -> float:
    from herramientas.expectativa import spearman as sp
    if len(xs) < 3:
        return 0.0
    v = sp(xs, ys)
    return 0.0 if v is None or (isinstance(v, float) and math.isnan(v)) else v


def corr(xs, ys) -> float:
    if len(xs) < 3:
        return 0.0
    mx, my = statistics.mean(xs), statistics.mean(ys)
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx < 1e-9 or sy < 1e-9:
        return 0.0
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)


def clase_ioi(r: float) -> int:
    if r <= 0:
        return 0
    return max(-3, min(3, round(math.log2(r) * 2)))


# --------------------------------------------------------------------------- rasgos

def rasgos(f: C.Pieza, acs: list[C.Acorde], claves: dict[int, tuple[int, bool]]) -> dict:
    mel = [n for n in f.mel]
    u, L = f.u, f.L
    n_comp = max(1, len(f.compases))
    beats_tot = sum(f.largo[c] for c in f.compases) / u
    r: dict[str, float] = {}
    if len(mel) < 8:
        return {}
    acs_t = [a.t for a in acs]

    def acorde(t):
        i = bisect.bisect_right(acs_t, t + EPS) - 1
        return acs[i] if i >= 0 else (acs[0] if acs else None)

    def metrica(t):
        c = f.compas_de(t)
        pos = (t - f.inicio[c]) / u
        if pos < -EPS:          # anacrusa
            pos = (t - (f.inicio[c] - L)) / u
        if abs(pos) < 1e-4 or abs(pos - L / u) < 1e-4:
            return "fuerte"
        if abs(pos - round(pos)) < 1e-4:
            return "pulso"
        return "debil"

    # frases: silencio ≥ ½ pulso o nota ≥ 2 pulsos
    frase = []
    k = 0
    for i, n in enumerate(mel):
        frase.append(k)
        if i + 1 < len(mel):
            sig = mel[i + 1]
            if sig.t - n.fin >= u / 2 - EPS or n.dur >= 2 * u - EPS:
                k += 1
    misma = [i + 1 < len(mel) and frase[i] == frase[i + 1] for i in range(len(mel))]   # i → i+1 en la frase
    met = [metrica(n.t) for n in mel]
    acento = [m in ("fuerte", "pulso") for m in met]

    # ---- notas del acorde y adornos
    tipo = []
    for i, n in enumerate(mel):
        ac = acorde(n.t)
        if ac is None or n.midi % 12 in ac.pcs:
            tipo.append("ct")
            continue
        a = n.midi - mel[i - 1].midi if i > 0 and misma[i - 1] else None
        b = mel[i + 1].midi - n.midi if misma[i] else None
        paso_a = a is not None and 1 <= abs(a) <= 2
        paso_b = b is not None and 1 <= abs(b) <= 2
        if acento[i] and a == 0 and b is not None and -2 <= b <= -1:
            tipo.append("retardo")
        elif acento[i] and paso_b:
            tipo.append("apoyatura" if not paso_a or (a is not None and b is not None and (a > 0) != (b > 0))
                        else "paso_acentuada")
        elif paso_a and paso_b and (a > 0) == (b > 0):
            tipo.append("paso")
        elif paso_a and paso_b:
            tipo.append("bordadura")
        elif paso_a and b is not None and abs(b) >= 3 and (a > 0) != (b > 0):
            tipo.append("escapada")
        elif b == 0 and i + 1 < len(mel) and (acorde(mel[i + 1].t) is not ac):
            tipo.append("anticipacion")
        else:
            tipo.append("otra")
    durs = [n.dur for n in mel]
    dtot = sum(durs)
    nn = len(mel)
    ct = [t == "ct" for t in tipo]
    r["ct_dur"] = sum(d for d, c in zip(durs, ct) if c) / dtot
    r["ct_notas"] = sum(ct) / nn
    ac_idx = [i for i in range(nn) if acento[i]]
    deb_idx = [i for i in range(nn) if not acento[i]]
    r["ct_en_tiempo"] = sum(ct[i] for i in ac_idx) / max(1, len(ac_idx))
    r["ct_fuera_tiempo"] = sum(ct[i] for i in deb_idx) / max(1, len(deb_idx))
    fue = [i for i in range(nn) if met[i] == "fuerte"]
    r["ct_en_parte_fuerte"] = sum(ct[i] for i in fue) / max(1, len(fue))
    for t in ("paso", "bordadura", "apoyatura", "retardo", "paso_acentuada", "escapada", "anticipacion", "otra"):
        r[f"nct_{t}"] = tipo.count(t) / nn
    r["disonancia_acentuada_por_compas"] = sum(tipo[i] in ("apoyatura", "retardo", "paso_acentuada") for i in ac_idx) / n_comp
    r["nct_acentuadas_frac"] = sum(1 for i in ac_idx if not ct[i]) / max(1, sum(1 for t in tipo if t != "ct"))
    # arpegio: tres o más notas seguidas del mismo acorde por saltos de 3.ª o más
    arp = 0
    for i in range(nn - 2):
        if misma[i] and misma[i + 1] and ct[i] and ct[i + 1] and ct[i + 2]:
            a1 = mel[i + 1].midi - mel[i].midi
            a2 = mel[i + 2].midi - mel[i + 1].midi
            if 3 <= abs(a1) <= 9 and 3 <= abs(a2) <= 9 and (a1 > 0) == (a2 > 0):
                arp += 1
    r["arpegio_frac"] = arp / nn

    # ---- intervalos y contorno
    ints = [mel[i + 1].midi - mel[i].midi for i in range(nn - 1) if misma[i]]
    absi = [abs(x) for x in ints]
    ni = max(1, len(ints))
    r["grados_conjuntos"] = sum(1 for x in absi if 1 <= x <= 2) / ni
    r["repeticion_nota"] = sum(1 for x in absi if x == 0) / ni
    r["saltos"] = sum(1 for x in absi if x >= 3) / ni
    r["saltos_grandes"] = sum(1 for x in absi if x >= 5) / ni
    r["intervalo_medio"] = statistics.mean(absi) if absi else 0.0
    r["entropia_intervalos"] = entropia(Counter(max(-12, min(12, x)) for x in ints))
    # recuperación del salto: tras ≥ 5 semitonos, el siguiente va en sentido contrario
    rec, tot = 0, 0
    for i in range(nn - 2):
        if misma[i] and misma[i + 1]:
            a = mel[i + 1].midi - mel[i].midi
            if abs(a) >= 5:
                tot += 1
                b = mel[i + 2].midi - mel[i + 1].midi
                rec += (b != 0 and (b > 0) != (a > 0))
    r["recuperacion_salto"] = rec / tot if tot else 0.5
    # cambios de dirección por nota
    dirs = [1 if x > 0 else -1 for x in ints if x != 0]
    r["cambios_direccion"] = sum(1 for a, b in zip(dirs, dirs[1:]) if a != b) / max(1, len(dirs) - 1)
    alturas = [n.midi for n in mel]
    r["ambito"] = max(alturas) - min(alturas)
    # frases
    grupos = defaultdict(list)
    for i, k in enumerate(frase):
        grupos[k].append(i)
    arcos, cimas_centro, pos_cima, estables, largas_fin, fr_dur = [], [], [], [], [], []
    for k, idx in grupos.items():
        if len(idx) < 5:
            continue
        t0, t1 = mel[idx[0]].t, mel[idx[-1]].fin
        span = max(t1 - t0, EPS)
        xs = [(mel[i].t + mel[i].dur / 2 - t0) / span for i in idx]
        ys = [mel[i].midi for i in idx]
        arcos.append(corr(ys, [-(x - 0.5) ** 2 for x in xs]))
        im = max(idx, key=lambda i: (mel[i].midi, -mel[i].t))
        pc = (mel[im].t - t0) / span
        pos_cima.append(pc)
        cimas_centro.append(1.0 if 0.4 <= pc <= 0.8 else 0.0)
        ult = mel[idx[-1]]
        clv = claves.get(f.compas_de(ult.t), (f.tonica, f.mayor))
        grado = (ult.midi - clv[0]) % 12
        est = grado in (0, 7, 4 if clv[1] else 3)
        larga = ult.dur >= u - EPS
        estables.append(1.0 if (est and larga) else 0.0)
        largas_fin.append(ult.dur / u)
        fr_dur.append(span / u)
    r["arco_frase"] = statistics.mean(arcos) if arcos else 0.0
    r["cima_en_centro"] = statistics.mean(cimas_centro) if cimas_centro else 0.0
    r["posicion_cima_frase"] = statistics.mean(pos_cima) if pos_cima else 0.5
    r["final_estable_largo"] = statistics.mean(estables) if estables else 0.0
    r["final_duracion"] = statistics.mean(largas_fin) if largas_fin else 0.0
    r["frase_pulsos"] = statistics.mean(fr_dur) if fr_dur else 0.0
    r["frases_por_compas"] = len(grupos) / n_comp
    # cima global
    tg0, tg1 = f.t0, f.t1
    im = max(range(nn), key=lambda i: (mel[i].midi, -mel[i].t))
    r["posicion_cima_global"] = (mel[im].t - tg0) / max(EPS, tg1 - tg0)
    r["cima_repetida"] = sum(1 for n in mel if n.midi == mel[im].midi) / nn
    # notas largas como metas: notas ≥ 2× la duración mediana
    med = statistics.median(durs)
    largas = [i for i in range(nn) if durs[i] >= 2 * med - EPS and durs[i] >= u / 2 - EPS]
    r["largas_frac"] = len(largas) / nn
    if largas:
        r["largas_acorde"] = sum(ct[i] for i in largas) / len(largas)
        r["largas_en_tiempo"] = sum(acento[i] for i in largas) / len(largas)
        lleg = [i for i in largas if i > 0 and misma[i - 1]]
        r["largas_por_grado"] = sum(1 for i in lleg if 1 <= abs(mel[i].midi - mel[i - 1].midi) <= 2) / max(1, len(lleg))
    else:
        r["largas_acorde"] = r["largas_en_tiempo"] = r["largas_por_grado"] = 0.0
    # ¿la nota larga es más aguda que su entorno? (meta = punto de llegada)
    alt_l = [mel[i].midi - statistics.mean(alturas) for i in largas]
    r["largas_altura_rel"] = statistics.mean(alt_l) / 12 if alt_l else 0.0

    # ---- grados
    grados = []
    for n in mel:
        clv = claves.get(f.compas_de(n.t), (f.tonica, f.mayor))
        grados.append((n.midi - clv[0]) % 12)
    r["entropia_grados"] = entropia(Counter(grados))
    escala = set(C.MAYOR)
    r["cromatismo"] = sum(1 for g, n in zip(grados, mel)
                          if g not in (C.MAYOR if claves.get(f.compas_de(n.t), (0, True))[1] else C.MENOR + [11, 9])) / nn

    # ---- ritmo
    q = [round(d / u * 12) for d in durs]           # duración en doceavos de pulso
    r["entropia_duraciones"] = entropia(Counter(q))
    r["notas_por_pulso"] = nn / max(1, beats_tot)
    iois = [mel[i + 1].t - mel[i].t for i in range(nn - 1)]
    pv = [abs(a - b) / ((a + b) / 2) for a, b in zip(iois, iois[1:]) if a + b > 0]
    r["npvi"] = 100 * statistics.mean(pv) if pv else 0.0
    sinc = 0
    for i, n in enumerate(mel):
        c = f.compas_de(n.t)
        pos = (n.t - f.inicio[c]) / u
        sig_pulso = math.floor(pos + 1e-6) + 1
        if met[i] == "debil" and pos + n.dur / u > sig_pulso + 1e-6:
            sinc += 1
        elif met[i] == "pulso" and n.t + n.dur > f.inicio[c] + f.largo[c] + EPS:
            sinc += 1
    r["sincopas_por_compas"] = sinc / n_comp
    r["puntillo_frac"] = sum(1 for a, b in zip(iois, iois[1:]) if b > 0 and abs(a / b - 3) < 0.05) / max(1, len(iois) - 1)
    r["rho_duracion_altura"] = spearman(durs, alturas)
    # ritmo–contorno: ¿el salto cae en nota larga?
    r["rho_salto_duracion"] = spearman([abs(mel[i].midi - mel[i - 1].midi) for i in range(1, nn)], durs[1:])
    # variedad rítmica por compás: patrones de ataque distintos
    patrones = []
    for c in f.compases:
        ini = f.inicio[c]
        pat = tuple(round((n.t - ini) / u * 12) for n in mel if ini - EPS <= n.t < ini + f.largo[c] - EPS)
        if pat:
            patrones.append(pat)
    r["ritmo_compases_distintos"] = len(set(patrones)) / max(1, len(patrones))
    cp = Counter(patrones)
    r["ritmo_compas_repetido"] = sum(v for v in cp.values() if v > 1) / max(1, len(patrones))

    # ---- repetición y compresibilidad
    sims = []
    for i in range(1, nn):
        a = max(-12, min(12, mel[i].midi - mel[i - 1].midi))
        rr = clase_ioi(iois[i - 1] / iois[i - 2]) if i >= 2 and iois[i - 2] > 0 else 0
        sims.append((a, rr))
    if len(sims) > 4:
        c76 = lz76(sims)
        n_s = len(sims)
        r["lz_complejidad"] = c76 * math.log2(n_s) / n_s
        raw = ",".join(f"{a}:{b}" for a, b in sims).encode()
        r["zlib_razon"] = len(zlib.compress(raw, 9)) / len(raw)
        cont = [(1 if a > 0 else -1 if a < 0 else 0, b) for a, b in sims]
        r["lz_contorno"] = lz76(cont) * math.log2(n_s) / n_s
    else:
        r["lz_complejidad"] = r["zlib_razon"] = r["lz_contorno"] = 0.0
    # m-types de 4 notas: exacto y variado (contorno + ritmo)
    w = 3
    exact = [tuple(sims[i:i + w]) for i in range(len(sims) - w + 1)]
    ce = Counter(exact)
    r["motivo_literal"] = sum(1 for x in exact if ce[x] > 1) / max(1, len(exact))
    var = [tuple((1 if a > 0 else -1 if a < 0 else 0, b) for a, b in x) for x in exact]
    cv = Counter(var)
    r["motivo_variado"] = sum(1 for x, y in zip(exact, var) if cv[y] > 1 and ce[x] == 1) / max(1, len(exact))
    # autosimilitud por compases: secuencia de intervalos del compás igual a la de otro compás (transporte)
    perf = []
    for c in f.compases:
        ini = f.inicio[c]
        ns = [n for n in mel if ini - EPS <= n.t < ini + f.largo[c] - EPS]
        perf.append(tuple((ns[j + 1].midi - ns[j].midi, round((ns[j].t - ini) / u * 12)) for j in range(len(ns) - 1)))
    cpf = Counter(p for p in perf if p)
    r["compas_transportado"] = sum(v for v in cpf.values() if v > 1) / max(1, sum(cpf.values()))

    # ---- melodía y bajo
    grid = []
    t = f.t0
    while t < f.t1 - EPS:
        grid.append(t)
        t += u
    def suena(linea, ts, t):
        i = bisect.bisect_right(ts, t + EPS) - 1
        return linea[i].midi if i >= 0 and linea[i].fin > t + EPS else None
    mt = [n.t for n in mel]
    bt = [n.t for n in f.bajo]
    pares = [(suena(mel, mt, t), suena(f.bajo, bt, t), metrica(t)) for t in grid]
    contr = paral = obl = mismo_dir = 0
    paralelas_perf = 0
    for (m0, b0, _), (m1, b1, _) in zip(pares, pares[1:]):
        if None in (m0, b0, m1, b1):
            continue
        dm, db = m1 - m0, b1 - b0
        if dm == 0 and db == 0:
            continue
        if dm == 0 or db == 0:
            obl += 1
        elif (dm > 0) != (db > 0):
            contr += 1
        else:
            mismo_dir += 1
            iv0, iv1 = (m0 - b0) % 12, (m1 - b1) % 12
            if iv0 == iv1 and iv1 in (0, 7):
                paralelas_perf += 1
    mov = max(1, contr + mismo_dir + obl)
    r["mov_contrario"] = contr / mov
    r["mov_directo"] = mismo_dir / mov
    r["mov_oblicuo"] = obl / mov
    r["paralelas_perfectas_por_compas"] = paralelas_perf / n_comp
    verts = [((m - b) % 12, me) for m, b, me in pares if m is not None and b is not None]
    fuertes = [v for v, me in verts if me == "fuerte"]
    tiempos = [v for v, me in verts if me in ("fuerte", "pulso")]
    r["perfecta_en_fuerte"] = sum(1 for v in fuertes if v in (0, 7)) / max(1, len(fuertes))
    r["imperfecta_en_tiempo"] = sum(1 for v in tiempos if v in (3, 4, 8, 9)) / max(1, len(tiempos))
    r["disonante_en_tiempo"] = sum(1 for v in tiempos if v not in (0, 3, 4, 7, 8, 9)) / max(1, len(tiempos))
    r["relleno_mel_por_bajo"] = nn / max(1, len(f.bajo))
    r["bajo_notas_por_pulso"] = len(f.bajo) / max(1, beats_tot)
    r["sincronia_ataques"] = len({round(t, 4) for t in mt} & {round(t, 4) for t in bt}) / nn
    distancia = [m - b for m, b, _ in pares if m is not None and b is not None]
    r["distancia_mel_bajo"] = statistics.mean(distancia) / 12 if distancia else 0.0
    return r


# --------------------------------------------------------------------------- expectativa

def melodia_exp(f: C.Pieza, id_: str):
    from herramientas.expectativa import Melodia, Nota
    return Melodia(id_, [Nota(n.t, n.dur, n.midi) for n in f.mel], f.tonica, f.mayor, f.u,
                   {c: f.inicio[c] for c in f.compases})


# --------------------------------------------------------------------------- carga de grupos

def fragmento_maestro(p: C.Pieza, compases=None) -> C.Pieza:
    a, b = compases or PR.elegir_fragmento(p)
    return p.fragmento(a, b)


def alinear(past: C.Pieza, orig: C.Pieza) -> tuple[list[C.Acorde], dict[int, tuple[int, bool]]]:
    """Acordes y tonos del original, llevados a los tiempos y compases del pastiche."""
    acs = C.acordes(orig)
    claves = claves_locales(orig, acs)
    co, cp = orig.compases, past.compases
    if len(co) != len(cp):
        print(f"  aviso: {past.id} tiene {len(cp)} compases y su original {len(co)}")
    mapa = {}
    for x, y in zip(co, cp):
        mapa[x] = y
    res = []
    for a in acs:
        c = orig.compas_de(a.t)
        if c not in mapa:
            continue
        off = past.inicio[mapa[c]] - orig.inicio[c]
        res.append(C.Acorde(a.t + off, a.fin + off, a.raiz, a.calidad, a.bajo))
    if orig.t0 < orig.inicio[co[0]] - EPS and res:     # anacrusa
        pass
    return res, {mapa[c]: k for c, k in claves.items() if c in mapa}


def git_ly(carpeta: str, slug: str) -> Path:
    destino = C.AQUI / "nuestras" / slug
    destino.mkdir(parents=True, exist_ok=True)
    ly = destino / f"{slug}.ly"
    texto = subprocess.run(["git", "show", f"HEAD:obras/{carpeta}/{slug}.ly"], cwd=C.RAIZ, capture_output=True,
                           text=True, encoding="utf-8").stdout
    if not ly.exists() or ly.read_text(encoding="utf-8") != texto:
        ly.write_text(texto, encoding="utf-8")
    return ly


def main() -> int:
    cfgs = PR.corpus_cfgs()
    clave = json.loads((DATOS / "clave.json").read_text(encoding="utf-8"))
    pares_orig = {v["original"]: (k, tuple(v["compases"])) for k, v in clave.items()}
    for cod, ly, m, b, orig, comp in SA:
        pares_orig[orig] = (cod, comp)
    filas = []
    piezas_mel = {}          # id de pieza → melodía entera (para el LTM)
    frag_cache = {}
    # ---- maestros
    for pid, c in cfgs.items():
        try:
            p = PR.cargar_cfg(c)
        except SystemExit as e:
            print("falla", pid, e)
            continue
        if not p.armonia or set(c["melodia"]) & set(c["bajo"]):
            continue                    # sin acompañamiento separado (cuerda sola)
        piezas_mel[pid] = p
        comp = pares_orig.get(pid, (None, None))[1]
        f = fragmento_maestro(p, comp)
        acs = C.acordes(f)
        cl = claves_locales(f, acs)
        r = rasgos(f, acs, cl)
        if not r:
            continue
        frag_cache[pid] = f
        filas.append({"id": pid, "grupo": "maestro", "obra": pid, "par": pares_orig.get(pid, (None,))[0],
                      "caracter": c.get("caracter"), "compositor": c.get("compositor"),
                      "compases": list(f.meta["compases"]), "rasgos": r})
        print("maestro", pid, len(f.compases))
    # ---- pastiches
    pasts = [(k, C.AQUI / "pastiches" / k / f"{k}.ly", ["melodia"], ["bajo"], v["original"], tuple(v["compases"]),
              v["tonalidad"], v["pulso"]) for k, v in sorted(clave.items())]
    for cod, ly, m, b, orig, comp in SA:
        pasts.append((cod, C.RAIZ / ly, m, b, orig, comp, cfgs[orig]["tonalidad"], str(cfgs[orig].get("pulso", "4"))))
    for cod, ly, m, b, orig, comp, ton, pulso in pasts:
        carpeta = C.AQUI / "salida" / cod if cod.startswith("PS") else None
        p = C.cargar(ly, ton, pulso, m, b, cod, carpeta=carpeta)
        po = piezas_mel[orig]
        fo = po.fragmento(*comp)
        fp = p.fragmento(p.compases[0], p.compases[-1], cod) if cod.startswith("PS") else p.fragmento(comp[0], comp[1], cod)
        acs, cl = alinear(fp, fo)
        r = rasgos(fp, acs, cl)
        filas.append({"id": cod, "grupo": "pastiche", "obra": orig, "par": cod, "caracter": cfgs[orig].get("caracter"),
                      "compositor": cfgs[orig].get("compositor"), "compases": list(comp), "rasgos": r})
        frag_cache[cod] = fp
        print("pastiche", cod, orig, len(fp.compases), len(fo.compases))
    # ---- nuestras
    for carpeta, slug, ton, pulso in NUESTRAS:
        ly = git_ly(carpeta, slug)
        p = C.cargar(ly, ton, pulso, SOLISTAS, ["piano-izq"], slug, carpeta=C.AQUI / "salida" / f"nuestra-{slug}")
        n = C.compases_fragmento(p.L)
        cs = p.compases
        k = 0
        i = cs.index(C.primer_compas_con_melodia(p))
        while i + n - 1 < len(cs):
            a, b = cs[i], cs[i + n - 1]
            f = p.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(i == 0))
            con_mel = len({f.compas_de(x.t) for x in f.mel})
            if con_mel >= 0.7 * n and len(f.mel) >= 2 * n:
                acs = C.acordes(f)
                cl = claves_locales(f, acs)
                r = rasgos(f, acs, cl)
                if r:
                    filas.append({"id": f.id, "grupo": "nuestra", "obra": slug, "par": None, "orden": k,
                                  "compases": [a, b], "rasgos": r})
                    frag_cache[f.id] = f
                    k += 1
            i += n
        if k == 0 and len(cs) >= n:       # obra corta: el último tramo de n compases
            a, b = cs[-n], cs[-1]
            f = p.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=False)
            acs = C.acordes(f)
            r = rasgos(f, acs, claves_locales(f, acs))
            if r:
                filas.append({"id": f.id, "grupo": "nuestra", "obra": slug, "par": None, "orden": 0,
                              "compases": [a, b], "rasgos": r})
                frag_cache[f.id] = f
                k = 1
        print("nuestra", slug, k)

    # ---- expectativa: LTM en 5 pliegues por pieza (cada fragmento, con el LTM que no vio su obra)
    from herramientas.expectativa import ORDEN_MAX, Modelo, predecir, validas
    ids = sorted(piezas_mel)
    rnd = random.Random(7)
    rnd.shuffle(ids)
    pliegue = {pid: i % 5 for i, pid in enumerate(ids)}
    mels_enteras = {pid: melodia_exp(p, pid) for pid, p in piezas_mel.items()}
    modelos = []
    for k in range(5):
        modelos.append(Modelo(ORDEN_MAX).entrenar([m for pid, m in mels_enteras.items() if pliegue[pid] != k]))
        print("LTM", k)
    for fila in filas:
        f = frag_cache.get(fila["id"])
        if f is None or not fila["rasgos"]:
            continue
        mel = melodia_exp(f, fila["id"])
        if fila["grupo"] == "nuestra":
            usados = modelos[:1]
        else:
            usados = [modelos[pliegue[fila["obra"]]]]
        ics, icss, hs = [], [], []
        for mo in usados:
            pr = validas(predecir(mel, mo))
            ics += [x.ic for x in pr]
            icss += [x.ic_stm for x in pr]
            hs += [x.h for x in pr]
        fila["rasgos"]["ic_medio"] = statistics.mean(ics) if ics else 0.0
        fila["rasgos"]["ic_stm"] = statistics.mean(icss) if icss else 0.0
        fila["rasgos"]["entropia_prediccion"] = statistics.mean(hs) if hs else 0.0
        fila["rasgos"]["ic_de"] = statistics.pstdev(ics) if len(ics) > 1 else 0.0
    DATOS.mkdir(exist_ok=True)
    (DATOS / "rasgos.json").write_text(json.dumps(filas, ensure_ascii=False, indent=0), encoding="utf-8")
    print(len(filas), "fragmentos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
