"""Rasgos globales de los temas (estructura, cabeza, cierre a mitad, cima) — célebres frente a control."""
from __future__ import annotations

import json
import statistics
import sys
import tomllib
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import anatomia as an  # noqa: E402
from anatomia import RAIZ, pe, construir_partes, Analisis, Hallazgo  # noqa: E402

TON = {"do": 0, "do sostenido": 1, "re bemol": 1, "re": 2, "mi bemol": 3, "mi": 4, "fa": 5, "fa sostenido": 6,
       "sol": 7, "la bemol": 8, "la": 9, "si bemol": 10, "si": 11}


def tonica(txt):
    txt = txt.replace("#", " sostenido").strip()
    for modo in (" mayor", " menor"):
        if txt.endswith(modo):
            return TON[txt[: -len(modo)].strip()], modo == " mayor"
    raise ValueError(txt)


GRADO_MAY = {0: 1, 2: 2, 4: 3, 5: 4, 7: 5, 9: 6, 11: 7}
GRADO_MEN = {0: 1, 2: 2, 3: 3, 5: 4, 7: 5, 8: 6, 10: 7, 11: 7, 9: 6}


def grado(midi, ton):
    t, may = ton
    return (GRADO_MAY if may else GRADO_MEN).get((midi - t) % 12, 0)


def medir_tema(ly, staffs, ton_txt, n_compases=None, desde=None):
    ev = pe._eventos(ly)
    partes = construir_partes(ev)
    a = Analisis(partes, ev, None, Hallazgo)
    notas = pe._notas_con_ligaduras(ev, partes)
    mel = pe._linea([n for s in staffs for n in notas.get(s, [])], alta=True)
    cs = list(a.compases)
    largo_tipico = Counter(round(a.largo[c], 5) for c in cs).most_common(1)[0][0]
    completos = [c for c in cs if abs(a.largo[c] - largo_tipico) < 1e-6]
    if desde:
        completos = [c for c in completos if c >= desde]
    if n_compases:
        completos = completos[:n_compases]
    sel = set(completos)
    t_ini = a.inicio[completos[0]]
    t_fin = a.inicio[completos[-1]] + a.largo[completos[-1]]
    pre = [x for x in mel if x.t < t_ini and (desde is None)]  # anacrusa
    mel = [x for x in mel if t_ini - 1e-6 <= x.t < t_fin - 1e-6]
    q = lambda x: int(round(x * 96))  # noqa: E731
    por = {c: [] for c in completos}
    for x in mel:
        c = a.compas_de(x.t)
        if c in sel:
            por[c].append((q(x.t - a.inicio[c]), q(min(x.fin, a.inicio[c] + a.largo[c]) - x.t), x.midi))
    lit = {c: tuple(v) for c, v in por.items()}
    tra = {c: tuple((o, d, m - v[0][2]) for o, d, m in v) if v else () for c, v in por.items()}
    rit = {c: tuple((o, d) for o, d, _ in v) for c, v in por.items()}
    con = {c: rit[c] + tuple((b[2] > a_[2]) - (b[2] < a_[2]) for a_, b in zip(v, v[1:])) for c, v in por.items()}
    n = len(completos)
    ton = tonica(ton_txt)

    def nivel(i, j):  # bar index i vs j (0-based)
        ci, cj = completos[i], completos[j]
        if not lit[ci] or not lit[cj]:
            return 0
        if tra[ci] == tra[cj]:
            return 2
        if con[ci] == con[cj] or rit[ci] == rit[cj]:
            return 1
        return 0

    def unidad(i, j):  # 2 compases
        if j + 1 >= n:
            return 0
        return min(nivel(i, j), nivel(i + 1, j + 1))

    h = n // 2
    r = {"compases": n}
    r["u_3_4"] = unidad(0, 2) if n >= 4 else 0
    r["u_mitad"] = max(unidad(0, h) if n >= 6 else 0, unidad(0, n // 4) if n >= 12 else 0)
    est = ("periodo" if r["u_mitad"] >= 1 else "") + ("+" if r["u_mitad"] >= 1 and r["u_3_4"] >= 1 else "") + (
        "oracion" if r["u_3_4"] >= 1 else "")
    r["estructura"] = est or "libre"
    r["cabeza_vuelve"] = sum(1 for j in range(1, n - 1) if unidad(0, j) >= 1)
    r["cabeza_vuelve_exacta"] = sum(1 for j in range(1, n - 1) if unidad(0, j) == 2)
    r["pct_compases_ritmo_c1"] = round(100 * sum(1 for c in completos[1:] if rit[c] == rit[completos[0]]) / max(1, n - 1), 1)
    r["ritmos_distintos_pct"] = round(100 * len({rit[c] for c in completos if rit[c]}) / n, 1)
    # cierre a la mitad: la nota más larga de los compases h-1..h (índices h-2..h-1)
    def cierre(idxs):
        xs = [x for i in idxs for x in por[completos[i]]]
        if not xs:
            return None, None
        o, d, m = max(xs, key=lambda z: (z[1], z[0]))
        return grado(m, ton), d
    gm, dm = cierre([h - 1]) if h >= 1 else (None, None)
    r["grado_mitad"] = gm
    ultima = [x for x in mel][-1]
    r["grado_final"] = grado(ultima.midi, ton)
    r["mitad_abierta"] = gm not in (1, None)
    r["final_cerrado"] = r["grado_final"] == 1
    durs = [d for v in por.values() for _, d, _ in v]
    med = statistics.median(durs)
    r["nota_larga_mitad"] = round(dm / med, 2) if dm else None
    ms = [x.midi for x in mel]
    hi, lo = max(ms), min(ms)
    tot = t_fin - t_ini
    r["cima_pct"] = round(100 * (next(x.t for x in mel if x.midi == hi) - t_ini) / tot)
    r["cima_ataques"] = sum(1 for i, x in enumerate(mel) if x.midi == hi and (i == 0 or mel[i - 1].midi != hi))
    r["grave_pct"] = round(100 * (next(x.t for x in mel if x.midi == lo) - t_ini) / tot)
    m1 = [x.midi for x in mel if x.t < t_ini + tot / 2]
    m2 = [x.midi for x in mel if x.t >= t_ini + tot / 2]
    r["mitades_dif"] = round(statistics.mean(m2) - statistics.mean(m1), 1) if m1 and m2 else None
    r["pc_distintas"] = len({m % 12 for m in ms})
    r["ambito"] = hi - lo
    r["primera_grado"] = grado((pre or mel)[0].midi, ton)
    # notas por compás: ¿la segunda mitad acelera? (oración: continuación más densa)
    n1 = sum(len(por[c]) for c in completos[:h]) / max(1, h)
    n2 = sum(len(por[c]) for c in completos[h:]) / max(1, n - h)
    r["densidad_2a_1a"] = round(n2 / n1, 2) if n1 else None
    return r


def mann_whitney(x, y):
    """AUC (P(x > y)) con empates a 0,5, y p bilateral por aproximación normal."""
    import math
    nx, ny = len(x), len(y)
    s = sum((1 if a > b else 0.5 if a == b else 0) for a in x for b in y)
    auc = s / (nx * ny)
    u = s
    mu = nx * ny / 2
    sd = math.sqrt(nx * ny * (nx + ny + 1) / 12)
    z = (u - mu) / sd if sd else 0
    p = math.erfc(abs(z) / math.sqrt(2))
    return auc, p


if __name__ == "__main__":
    temas = tomllib.loads((RAIZ / "repertorio/temas/temas.toml").read_text(encoding="utf-8"))["pieza"]
    res = []
    for t in temas:
        try:
            r = medir_tema(RAIZ / t["ly"], t["melodia"], t["tonalidad"], t.get("compases_tema"))
        except Exception as e:  # noqa: BLE001
            print("FALLO", t["id"], repr(e), file=sys.stderr)
            continue
        r["id"], r["grupo"] = t["id"], t["grupo"]
        res.append(r)
    # temas de nuestras obras (sección A, primeros 8–16 compases de la melodía)
    nuestras = {
        "rondo-brillante": ("violin", "la mayor", 16, 1), "tarantela-en-mi": ("violin", "mi menor", 16, 5),
        "humoresque-en-fa": ("cello", "fa mayor", 8, 3), "csardas": ("cello", "sol menor", 8, 1),
        "romanza-en-sol": ("violin", "sol mayor", 8, 3), "arioso-en-re": ("cello", "re mayor", 4, 1),
        "largo-en-do": ("cello", "do menor", 4, 1),
    }
    for pid, (st, ton, nc, desde) in nuestras.items():
        carpeta = an.OBRAS[pid][0]
        ly = RAIZ / "obras" / carpeta / f"{carpeta[11:]}.ly"
        r = medir_tema(ly, [st], ton, nc, desde)
        r["id"], r["grupo"] = pid, "nuestra"
        res.append(r)
    claves = ["compases", "estructura", "cabeza_vuelve", "cabeza_vuelve_exacta", "pct_compases_ritmo_c1",
              "ritmos_distintos_pct", "grado_mitad", "grado_final", "nota_larga_mitad", "cima_pct", "cima_ataques",
              "grave_pct", "mitades_dif", "pc_distintas", "ambito", "primera_grado", "densidad_2a_1a"]
    print("id\tgrupo\t" + "\t".join(claves))
    for r in res:
        print(f"{r['id'][:24]}\t{r['grupo']}\t" + "\t".join(str(r.get(k)) for k in claves))
    print()
    cel = [r for r in res if r["grupo"] == "celebre"]
    ctl = [r for r in res if r["grupo"] == "control"]
    nue = [r for r in res if r["grupo"] == "nuestra"]
    for k in ["cabeza_vuelve", "cabeza_vuelve_exacta", "pct_compases_ritmo_c1", "ritmos_distintos_pct", "nota_larga_mitad",
              "cima_pct", "cima_ataques", "grave_pct", "mitades_dif", "pc_distintas", "densidad_2a_1a",
              "mitad_abierta", "final_cerrado", "u_3_4", "u_mitad", "ambito"]:
        x = [float(r[k]) for r in cel if r.get(k) is not None]
        y = [float(r[k]) for r in ctl if r.get(k) is not None]
        z = [float(r[k]) for r in nue if r.get(k) is not None]
        auc, p = mann_whitney(x, y)
        print(f"{k}\tcel med {statistics.median(x):.2f} ({min(x):.1f}–{max(x):.1f})\tctl med {statistics.median(y):.2f}"
              f"\tnuestras med {statistics.median(z):.2f}\tAUC {auc:.2f} p {p:.3f}\tmedia cel {statistics.mean(x):.2f} ctl {statistics.mean(y):.2f}")
    print("estructura célebres:", Counter(r["estructura"] for r in cel))
    print("estructura control:", Counter(r["estructura"] for r in ctl))
    print("estructura nuestras:", Counter(r["estructura"] for r in nue))
    (Path(__file__).parent / "temas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
