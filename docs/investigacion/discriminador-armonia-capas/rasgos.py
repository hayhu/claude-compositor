"""Rasgos de armonía y de capas por fragmento: maestros (los 30 originales y el resto del corpus),
pastiches de acompañamiento (AC01–AC30) y nuestras obras.

    python -I docs/investigacion/discriminador-armonia-capas/rasgos.py          # → datos/rasgos.json

Todo se mide igual en los tres grupos: la melodía es la línea de arriba con sostenido de los pentagramas de
la melodía; el acompañamiento, todo lo demás; los acordes se estiman solo con el acompañamiento
(`comun.acordes`, copia del de la superficie). Como la melodía de cada par es la misma nota a nota, no hay
artefacto de etiquetas: los dos miembros se miden con acordes estimados de su propio acompañamiento.
"""
from __future__ import annotations

import bisect
import json
import math
import statistics
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capas as K  # noqa: E402
import comun as C  # noqa: E402

EPS = C.EPS
N = C.N
DATOS = K.AQUI / "datos"
NAN = float("nan")

NUESTRAS = [  # carpeta, slug, tonalidad, pulso (las mismas que la superficie)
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


# --------------------------------------------------------------------------- utilidades

def corr(xs, ys) -> float:
    if len(xs) < 3:
        return NAN
    mx, my = statistics.mean(xs), statistics.mean(ys)
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx < 1e-9 or sy < 1e-9:
        return NAN
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)


def entropia(c: Counter) -> float:
    tot = sum(c.values())
    return -sum(v / tot * math.log2(v / tot) for v in c.values() if v > 0) if tot else 0.0


def lz76(seq: list) -> int:
    n, i, c = len(seq), 0, 0
    while i < n:
        k = 1
        while i + k <= n and any(seq[j:j + k] == seq[i:i + k] for j in range(i)):
            k += 1
        c += 1
        i += k
    return c


def frac(a, b) -> float:
    return a / b if b else NAN


def rejilla(u: float) -> float:
    """Paso de la rejilla de ataques: semicorcheas (el sexto del pulso en compás compuesto)."""
    return u / 6 if round(u * 16) % 3 == 0 else u / 4


def sonando(ns: list[N], t: float) -> list[N]:
    return [n for n in ns if n.t <= t + EPS and n.fin > t + EPS]


def escala_de(f: C.Pieza) -> set[int]:
    base = C.MAYOR if f.mayor else C.MENOR
    s = {(f.tonica + i) % 12 for i in base}
    if not f.mayor:
        s |= {(f.tonica + 9) % 12, (f.tonica + 11) % 12}
    return s


DIAT_MAYOR = {(0, "I"), (2, "ii"), (4, "iii"), (5, "IV"), (7, "V"), (9, "vi"), (11, "vii")}


def grado(r: int, q: str, mayor: bool) -> str:
    """Clase del acorde respecto a la tónica principal: P (I, IV, V), D (otro diatónico), S (dominante
    secundaria), X (otro cromático: préstamo, napolitana, sexta aumentada estimada…)."""
    tri = "M" if q in ("", "7", "maj7", "aug") else ("m" if q in ("m", "m7") else "d")
    if mayor:
        diat = {0: "M", 2: "m", 4: "m", 5: "M", 7: "M", 9: "m", 11: "d"}
        prim = {0, 5, 7}
    else:
        diat = {0: "m", 2: "d", 3: "M", 5: "m", 7: "M", 8: "M", 10: "M", 11: "d"}
        prim = {0, 5, 7}
    if r == 7 and tri in ("M", "m"):
        return "P"
    if r in diat and diat[r] == tri:
        if q == "7" and r not in (7,):
            pass                          # una 7.ª de dominante sobre otro grado: secundaria
        else:
            return "P" if r in prim else "D"
    raices = set(diat)
    if tri == "M" and q in ("", "7") and (r + 5) % 12 in raices and r != 7:
        return "S"
    if tri == "d" and (r + 1) % 12 in raices:
        return "S"
    return "X"


# --------------------------------------------------------------------------- frases y compases

def finales_de_frase(f: C.Pieza) -> list[N]:
    """Notas que cierran frase: nota ≥ 2 pulsos o seguida de un silencio ≥ ½ pulso (y la última)."""
    res = []
    mel = f.mel
    for i, n in enumerate(mel):
        sig = mel[i + 1] if i + 1 < len(mel) else None
        if sig is None or n.dur >= 2 * f.u - EPS or sig.t - n.fin >= f.u / 2 - EPS:
            res.append(n)
    return res


def inicios_de_frase(f: C.Pieza) -> set[int]:
    cs = set()
    fins = {id(n) for n in finales_de_frase(f)}
    prev_fin = True
    for n in f.mel:
        if prev_fin:
            cs.add(f.compas_de(n.t))
        prev_fin = id(n) in fins
    return cs


def ataques(ns: list[N]) -> list[float]:
    return sorted({round(n.t, 5) for n in ns})


def firma_compas(f: C.Pieza, c: int, ns: list[N], pasos: float) -> tuple:
    ini, fin = f.inicio[c], f.inicio[c] + f.largo[c]
    return tuple(sorted((round((n.t - ini) / pasos), n.midi, round(n.dur / pasos)) for n in ns
                        if ini - EPS <= n.t < fin - EPS))


def acordes_en_compas(f: C.Pieza, acs: list[C.Acorde], c: int) -> list[C.Acorde]:
    ini, fin = f.inicio[c], f.inicio[c] + f.largo[c]
    return [a for a in acs if a.t < fin - EPS and a.fin > ini + EPS]


# --------------------------------------------------------------------------- rasgos

def rasgos(f: C.Pieza) -> dict:
    mel, acomp, bajo = f.mel, f.armonia, f.bajo
    if len(mel) < 8 or len(acomp) < 8:
        return {}
    acs = C.acordes(f)
    if not acs:
        return {}
    u, L = f.u, f.L
    cs = [c for c in f.compases if f.largo[c] > L / 2]
    nb = len(cs)
    T = f.t1 - f.t0
    npulsos = T / u
    g = rejilla(u)
    r: dict[str, float] = {}

    # ---- ritmo armónico
    dur_ac = [a.fin - a.t for a in acs]
    r["hr_cambios_compas"] = (len(acs) - 1) / nb
    r["hr_cv_duracion"] = statistics.pstdev(dur_ac) / statistics.mean(dur_ac) if len(dur_ac) > 1 else 0.0
    por_compas = {c: acordes_en_compas(f, acs, c) for c in cs}
    sost = 0
    for i, c in enumerate(cs[1:], 1):
        a = por_compas[c]
        if len(a) == 1 and a[0].t < f.inicio[c] - EPS:
            sost += 1
    r["hr_compas_sostenido"] = sost / max(1, nb - 1)
    dens_mel = [sum(1 for n in mel if f.compas_de(n.t) == c) for c in cs]
    cambios = [sum(1 for a in acs if f.inicio[c] - EPS <= a.t < f.inicio[c] + f.largo[c] - EPS
                   and a.t > f.inicio[c] + EPS) for c in cs]
    r["hr_corr_melodia"] = corr(dens_mel, cambios)
    rel = lambda a: ((a.raiz - f.tonica) % 12, a.calidad)  # noqa: E731
    seq = []
    for a, b in C.ventanas(f):
        x = C.acorde_en(acs, a + EPS)
        seq.append(rel(x) if x else None)
    r["hr_lz"] = lz76(seq) / max(1, len(seq)) * math.log2(max(2, len(seq)))
    r["hr_distintos_compas"] = len({rel(a) for a in acs}) / nb

    # ---- rearmonización: compases de melodía repetida (literal o transportada)
    vistos: dict = {}
    pares_lit = rearm = acomp_igual = 0
    pasos = g
    for c in cs:
        fm = firma_compas(f, c, mel, pasos)
        if len(fm) < 2:
            continue
        base = fm[0][1]
        forma = tuple((p, m - base, d) for p, m, d in fm)
        if forma in vistos:
            c0, base0 = vistos[forma]
            k = base - base0
            h0 = [((a.raiz + k - f.tonica) % 12, a.calidad, round((max(a.t, f.inicio[c0]) - f.inicio[c0]) / pasos))
                  for a in por_compas[c0]]
            h1 = [((a.raiz - f.tonica) % 12, a.calidad, round((max(a.t, f.inicio[c]) - f.inicio[c]) / pasos))
                  for a in por_compas[c]]
            pares_lit += 1
            if [x[:2] for x in h0] != [x[:2] for x in h1]:
                rearm += 1
            a0 = tuple((p, m + k, d) for p, m, d in firma_compas(f, c0, acomp, pasos))
            a1 = firma_compas(f, c, acomp, pasos)
            if a0 == a1:
                acomp_igual += 1
        vistos[forma] = (c, base)
    r["rearmonizacion"] = frac(rearm, pares_lit)
    r["acomp_repite_con_melodia"] = frac(acomp_igual, pares_lit)

    # ---- bajo: inversiones y movimiento (bajo por pulso)
    tot_t = sum(dur_ac)
    r["inversiones"] = sum(a.fin - a.t for a in acs if a.bajo is not None and a.bajo != a.raiz) / tot_t
    bp = []
    for a, b in C.ventanas(f):
        cand = [n.midi for n in acomp if (n.t <= a + EPS < n.fin) or (a - EPS <= n.t < a + (b - a) / 2 - EPS)]
        bp.append(min(cand) if cand else None)
    bpn = [x for x in bp if x is not None]
    rep = sum(1 for x, y in zip(bpn, bpn[1:]) if x == y)
    col = [x for i, x in enumerate(bpn) if i == 0 or x != bpn[i - 1]]
    ivs = [y - x for x, y in zip(col, col[1:])]
    r["bajo_grados"] = frac(sum(1 for i in ivs if abs(i) in (1, 2)), len(ivs))
    r["bajo_cromatico"] = frac(sum(1 for i in ivs if abs(i) == 1), len(ivs))
    r["bajo_cuartas_quintas"] = frac(sum(1 for i in ivs if abs(i) in (5, 7)), len(ivs))
    r["bajo_octavas"] = frac(sum(1 for i in ivs if abs(i) == 12), len(ivs))
    r["bajo_repite_pulso"] = frac(rep, len(bpn) - 1)
    r["bajo_ambito"] = (max(bpn) - min(bpn)) if bpn else 0.0
    # pedales: tramos con la misma clase de bajo ≥ max(1,5 compases, 4 pulsos) y ≥ 2 acordes encima
    ventanas = C.ventanas(f)
    ped = 0.0
    i = 0
    while i < len(bp):
        if bp[i] is None:
            i += 1
            continue
        j = i
        while j + 1 < len(bp) and bp[j + 1] is not None and bp[j + 1] % 12 == bp[i] % 12:
            j += 1
        dur = ventanas[j][1] - ventanas[i][0]
        if dur >= max(1.5 * L, 4 * u) - EPS:
            dist = {(a.raiz, a.calidad) for a in acs if a.t < ventanas[j][1] - EPS and a.fin > ventanas[i][0] + EPS}
            if len(dist) >= 2:
                ped += dur
        i = j + 1
    r["pedal"] = ped / T

    # ---- vocabulario
    clases = Counter()
    for a in acs:
        clases[grado((a.raiz - f.tonica) % 12, a.calidad, f.mayor)] += a.fin - a.t
    for k, nombre in (("P", "voc_primarios"), ("D", "voc_diatonicos_sec"), ("S", "voc_dom_secundarias"),
                      ("X", "voc_cromaticos")):
        r[nombre] = clases[k] / tot_t
    r["voc_V"] = sum(a.fin - a.t for a in acs if (a.raiz - f.tonica) % 12 == 7) / tot_t
    r["voc_tonica"] = sum(a.fin - a.t for a in acs if (a.raiz - f.tonica) % 12 == 0) / tot_t
    r["voc_septimas"] = sum(a.fin - a.t for a in acs if "7" in a.calidad) / tot_t
    pesos_ac = Counter()
    for a in acs:
        pesos_ac[rel(a)] += a.fin - a.t
    r["voc_entropia"] = entropia(pesos_ac)
    esc = escala_de(f)
    da = sum(n.dur for n in acomp)
    r["acomp_cromatico"] = sum(n.dur for n in acomp if n.midi % 12 not in esc) / da

    # ---- notas del acorde y disonancias
    def es_ct(n):
        a = C.acorde_en(acs, n.t + EPS)
        return a is not None and n.midi % 12 in a.pcs
    dm = sum(n.dur for n in mel)
    r["mel_notas_acorde"] = sum(n.dur for n in mel if es_ct(n)) / dm
    fuertes = [n for n in mel if abs(f.pos(n.t) - round(f.pos(n.t))) < 1e-3]
    r["mel_disonancia_en_pulso"] = frac(sum(1 for n in fuertes if not es_ct(n)), len(fuertes))
    r["acomp_notas_acorde"] = sum(n.dur for n in acomp if es_ct(n)) / da

    # ---- complementariedad rítmica entre capas
    k0 = math.floor(f.t0 / g + 1e-6)
    k1 = math.ceil(f.t1 / g - 1e-6)
    am = {round(n.t / g) for n in mel}
    aa = {round(n.t / g) for n in acomp}
    vm = [1.0 if k in am else 0.0 for k in range(k0, k1)]
    va = [1.0 if k in aa else 0.0 for k in range(k0, k1)]
    r["comp_phi"] = corr(vm, va)
    r["comp_coinciden"] = frac(len(am & aa), len(am))
    # por pulso: densidades
    mp, ap, quieto, rell = [], [], 0, 0
    for a, b in ventanas:
        x = sum(1 for n in mel if a - EPS <= n.t < b - EPS)
        y = len({round(n.t, 4) for n in acomp if a - EPS <= n.t < b - EPS})
        mp.append(x)
        ap.append(y)
        if x == 0:
            quieto += 1
            rell += 1 if y > 0 else 0
    r["comp_corr_pulso"] = corr(mp, ap)
    r["comp_rellena"] = frac(rell, quieto)

    # ---- melodía frente al bajo
    ts = sorted({round(n.t, 5) for n in mel} | {round(n.t, 5) for n in bajo})
    muestras = []
    for t in ts:
        m = sonando(mel, t)
        b = sonando(bajo, t)
        if m and b:
            muestras.append((m[-1].midi, b[0].midi))
    contr = direc = obli = par10 = ambos = 0
    for (m0, b0), (m1, b1) in zip(muestras, muestras[1:]):
        dm_, db_ = m1 - m0, b1 - b0
        if dm_ == 0 and db_ == 0:
            continue
        if dm_ == 0 or db_ == 0:
            obli += 1
            continue
        ambos += 1
        if (dm_ > 0) != (db_ > 0):
            contr += 1
        else:
            direc += 1
            if (m0 - b0) % 12 in (3, 4) and (m1 - b1) % 12 in (3, 4):
                par10 += 1
    mov = contr + direc + obli
    r["mv_contrario"] = frac(contr, mov)
    r["mv_directo"] = frac(direc, mov)
    r["mv_oblicuo"] = frac(obli, mov)
    r["decimas_paralelas"] = frac(par10, ambos)
    tm = {round(n.t, 4) for n in mel}
    propios = [n for n in bajo if round(n.t, 4) not in tm]
    r["bajo_ataques_propios"] = frac(len(propios), len(bajo))
    ivb = {id(y): abs(y.midi - x.midi) for x, y in zip(bajo, bajo[1:])}
    r["bajo_contramelodia"] = frac(sum(1 for n in propios if ivb.get(id(n), 0) in (1, 2)), len(bajo))
    pm, pb = [], []
    for a, b in ventanas:
        m = sonando(mel, a)
        bb = sonando(bajo, a)
        pm.append(m[-1].midi if m else None)
        pb.append(bb[0].midi if bb else None)
    im, ib = [], []
    for i in range(1, len(pm)):
        if None not in (pm[i], pm[i - 1], pb[i], pb[i - 1]):
            im.append(pm[i] - pm[i - 1])
            ib.append(pb[i] - pb[i - 1])
    r["corr_intervalos_mel_bajo"] = corr(im, ib)

    # ---- figura de acompañamiento
    pats = []
    for c in cs:
        ini, fin = f.inicio[c], f.inicio[c] + f.largo[c]
        cnt = Counter(round((n.t - ini) / g) for n in acomp if ini - EPS <= n.t < fin - EPS)
        pats.append(tuple(sorted((p, min(k, 3)) for p, k in cnt.items())))
    corridas = []
    for p in pats:
        if corridas and corridas[-1][0] == p:
            corridas[-1][1] += 1
        else:
            corridas.append([p, 1])
    r["fig_duracion"] = statistics.mean(x[1] for x in corridas)
    r["fig_tipos_compas"] = len(set(pats)) / nb
    inis = inicios_de_frase(f)
    camb = [cs[i] for i in range(1, nb) if pats[i] != pats[i - 1]]
    base = frac(len([c for c in cs[1:] if c in inis]), nb - 1)
    r["fig_cambia_en_frase"] = (frac(len([c for c in camb if c in inis]), len(camb)) - base) if camb else 0.0
    # la figura del primer compás, ¿vuelve? (proporción de compases con el patrón más común)
    r["fig_dominante"] = Counter(pats).most_common(1)[0][1] / nb

    # ---- registro y espacio
    huecos, dup = [], 0
    ta = {}
    for n in acomp:
        ta.setdefault(round(n.t, 4), []).append(n)
    for n in mel:
        s = sonando(acomp, n.t)
        if s:
            huecos.append(n.midi - max(x.midi for x in s))
        if any(x.midi % 12 == n.midi % 12 for x in ta.get(round(n.t, 4), [])):
            dup += 1
    r["hueco_medio"] = statistics.mean(huecos) if huecos else NAN
    r["hueco_de"] = statistics.pstdev(huecos) if len(huecos) > 1 else NAN
    r["duplica_melodia"] = dup / len(mel)
    r["acomp_ambito"] = max(n.midi for n in acomp) - min(n.midi for n in acomp)
    r["acomp_bajo_a_melodia"] = statistics.mean(n.midi for n in mel) - statistics.mean(n.midi for n in bajo)
    esp = []
    for b in bajo:
        s = [x.midi for x in sonando(acomp, b.t) if x.midi > b.midi]
        if s:
            esp.append(min(s) - b.midi)
    r["espacio_sobre_bajo"] = statistics.mean(esp) if esp else NAN
    voces = []
    for k in range(k0, k1, 2):
        s = sonando(acomp, k * g)
        if s:
            voces.append(len({x.midi for x in s}))
    r["voces_acomp"] = statistics.mean(voces) if voces else 0.0

    # ---- densidad
    r["dens_acomp_ataques"] = len(ataques(acomp)) / npulsos
    r["dens_acomp_notas"] = len(acomp) / npulsos
    r["dens_bajo"] = len(bajo) / npulsos
    r["dens_acomp_sobre_mel"] = len(ataques(acomp)) / max(1, len(ataques(mel)))

    # ---- cadencias (en los finales de frase de la melodía)
    tipos = Counter()
    prep = n_aut = 0
    for n in finales_de_frase(f):
        i = bisect.bisect_right([a.t for a in acs], n.t + EPS) - 1
        if i < 1:
            continue
        a1, a0 = acs[i], acs[i - 1]
        g1 = (a1.raiz - f.tonica) % 12
        tri1 = a1.calidad in ("", "m")
        if (a0.raiz - a1.raiz) % 12 == 7 and a0.calidad in ("", "7") and tri1:
            if True:
                tipos["autentica"] += 1
                n_aut += 1
                if i >= 2:
                    a_2 = acs[i - 2]
                    if (a_2.raiz - a1.raiz) % 12 in (2, 5) or (a_2.raiz == a1.raiz and a_2.bajo not in (None, a_2.raiz)):
                        prep += 1
        elif (a0.raiz - f.tonica) % 12 == 7 and ((g1 == 9 and f.mayor) or (g1 == 8 and not f.mayor)):
            tipos["rota"] += 1
        elif g1 == 7 and a1.calidad in ("", "7"):
            tipos["semicadencia"] += 1
        elif (a0.raiz - a1.raiz) % 12 == 5 and tri1:
            tipos["plagal"] += 1
        else:
            tipos["otra"] += 1
    tot = sum(tipos.values())
    for k in ("autentica", "semicadencia", "rota", "plagal", "otra"):
        r[f"cad_{k}"] = frac(tipos[k], tot)
    r["cad_preparada"] = frac(prep, n_aut)
    return r


# --------------------------------------------------------------------------- carga de los grupos

def git_ly(carpeta: str, slug: str) -> Path:
    destino = K.AQUI / "nuestras" / slug
    destino.mkdir(parents=True, exist_ok=True)
    ly = destino / f"{slug}.ly"
    texto = subprocess.run(["git", "show", f"HEAD:obras/{carpeta}/{slug}.ly"], cwd=C.RAIZ, capture_output=True,
                           text=True, encoding="utf-8").stdout
    if not ly.exists() or ly.read_text(encoding="utf-8") != texto:
        ly.write_text(texto, encoding="utf-8")
    return ly


def fragmentos_nuestra(p: C.Pieza, slug: str) -> list[C.Pieza]:
    n = max(16, C.compases_fragmento(p.L))
    cs = p.compases
    res = []
    i = cs.index(C.primer_compas_con_melodia(p))
    while i + n - 1 < len(cs):
        a, b = cs[i], cs[i + n - 1]
        f = p.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(i == 0))
        con_mel = len({f.compas_de(x.t) for x in f.mel})
        if con_mel >= 0.7 * n and len(f.mel) >= 2 * n and len(f.armonia) >= 2 * n:
            res.append(f)
        i += n
    if not res:                     # obra corta o con el solista en silencio: el mejor tramo de n compases
        mejor = None
        for j in range(0, max(1, len(cs) - n + 1), 2):
            a, b = cs[j], cs[min(j + n - 1, len(cs) - 1)]
            f = p.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(j == 0))
            k = len({f.compas_de(x.t) for x in f.mel})
            if len(f.armonia) >= 2 * n and (mejor is None or k > mejor[0]):
                mejor = (k, f)
        if mejor:
            res.append(mejor[1])
    return res


def main() -> int:
    import comprobar as CO
    import preparar as PR
    cfgs = PR.corpus_cfgs()
    clave = json.loads((DATOS / "clave.json").read_text(encoding="utf-8"))
    orig_de = {v["original"]: k for k, v in clave.items()}
    filas = []
    # ---- maestros: los originales de los pares, con el fragmento exacto; el resto del corpus, su comienzo
    for pid, c in cfgs.items():
        if set(c["melodia"]) & set(c["bajo"]):
            continue                      # cuerda sola
        try:
            p = PR.cargar_cfg(c)
        except SystemExit as e:
            print("falla", pid, e)
            continue
        if not p.armonia:
            continue
        if pid in orig_de:
            comp = clave[orig_de[pid]]["compases"]
        else:
            comp = PR.elegir_fragmento(p)
        f = p.fragmento(*comp)
        r = rasgos(f)
        if not r:
            continue
        filas.append({"id": pid, "grupo": "maestro", "obra": pid, "par": orig_de.get(pid),
                      "caracter": c.get("caracter"), "compositor": c.get("compositor"),
                      "textura": PR.tipo_textura(c), "compases": list(comp), "rasgos": r})
        print("maestro", pid, len(f.compases), "par" if pid in orig_de else "")
    # ---- pastiches
    for cod, info in sorted(clave.items()):
        p, _ = CO.cargar_pastiche(cod)
        f = p.fragmento(p.compases[0], p.compases[-1], cod)
        r = rasgos(f)
        c = cfgs[info["original"]]
        filas.append({"id": cod, "grupo": "pastiche", "obra": info["original"], "par": cod,
                      "caracter": c.get("caracter"), "compositor": c.get("compositor"),
                      "textura": info["textura"], "compases": info["compases"], "rasgos": r})
        print("pastiche", cod, info["original"])
    # ---- nuestras
    for carpeta, slug, ton, pulso in NUESTRAS:
        ly = git_ly(carpeta, slug)
        p = K.cargar(ly, ton, pulso, SOLISTAS, slug, carpeta=K.AQUI / "salida" / f"nuestra-{slug}")
        k = 0
        for f in fragmentos_nuestra(p, slug):
            r = rasgos(f)
            if r:
                filas.append({"id": f.id, "grupo": "nuestra", "obra": slug, "par": None, "orden": k,
                              "compases": list(f.meta["compases"]), "rasgos": r})
                k += 1
        print("nuestra", slug, k)
    DATOS.mkdir(exist_ok=True)
    (DATOS / "rasgos.json").write_text(json.dumps(filas, ensure_ascii=False, indent=0, allow_nan=True),
                                       encoding="utf-8")
    print(len(filas), "fragmentos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
