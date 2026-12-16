"""Causa frente a síntoma: lesiones de un solo tipo en el acompañamiento de los maestros.

    python -I docs/investigacion/discriminador-armonia-capas/lesiones.py           # → datos/lesiones.json
    python -I docs/investigacion/discriminador-armonia-capas/lesiones.py --ver AC27 L1 1 8   # texto, original y lesión

Cada lesión cambia una sola cosa del acompañamiento del maestro y deja la melodía:
- L1 un acorde por compás: las notas del acorde secundario del compás pasan a la nota más cercana del acorde
  principal (el que más dura); las notas de paso y los adornos del acompañamiento se quedan.
- L2 sin rearmonización: si un compás repite la melodía de otro anterior (literal o transportada) con otra
  armonía, sus notas del acompañamiento pasan a la armonía de aquel compás, sin cambiar la figura.
- L3 bajo en fundamental: cada nota del bajo pasa a la fundamental de su acorde (la más cercana).
- L4 sin complementariedad: el acompañamiento ataca solo cuando ataca la melodía, con las notas que sonaban.
- L5 repetición variada (lesión de control para el rasgo de más peso): donde el maestro repite el
  acompañamiento con la melodía, se invierte el orden de las alturas de la figura (misma armonía y ritmo).

Cada lesionado se puntúa con el modelo de pares que no vio ese par (LOO). La caída se expresa como
fracción de la distancia maestro–pastiche del par: 1 = la lesión deja al maestro a la altura de su pastiche.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capas as K  # noqa: E402
import comprobar as CO  # noqa: E402
import comun as C  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

EPS = C.EPS
N = C.N
DATOS = K.AQUI / "datos"
DETALLE = ["AC27", "AC03", "AC29", "AC10", "AC14", "AC21", "AC26", "AC20"]


def mas_cercana(midi: int, pcs: set[int]) -> int:
    for d in range(0, 7):
        for x in (midi - d, midi + d):
            if x % 12 in pcs:
                return x
    return midi


def principal(f: C.Pieza, acs, c):
    ini, fin = f.inicio[c], f.inicio[c] + f.largo[c]
    sol = Counter()
    for a in acs:
        s = min(a.fin, fin) - max(a.t, ini)
        if s > EPS:
            sol[(a.raiz, a.calidad)] += s
    return sol.most_common(1)[0][0] if sol else None


def l1(f: C.Pieza, acs) -> tuple[list[N], int]:
    res, cambios = [], 0
    for n in f.armonia:
        c = f.compas_de(n.t)
        pr = principal(f, acs, c)
        a = C.acorde_en(acs, n.t + EPS)
        if pr and a and (a.raiz, a.calidad) != pr and n.midi % 12 in a.pcs:
            pcs = {(pr[0] + i) % 12 for i in C.CALIDADES[pr[1]][0]}
            m = mas_cercana(n.midi, pcs)
            cambios += m != n.midi
            res.append(N(n.t, n.dur, m, n.pent))
        else:
            res.append(N(n.t, n.dur, n.midi, n.pent))
    return res, cambios


def repeticiones(f: C.Pieza, acs):
    """(c0, c, k): el compás c repite la melodía de c0 transportada k semitonos."""
    g = R.rejilla(f.u)
    vistos, res = {}, []
    for c in f.compases:
        fm = R.firma_compas(f, c, f.mel, g)
        if len(fm) < 2:
            continue
        base = fm[0][1]
        forma = tuple((p, m - base, d) for p, m, d in fm)
        if forma in vistos:
            c0, b0 = vistos[forma]
            res.append((c0, c, base - b0))
        vistos[forma] = (c, base)
    return res


def l2(f: C.Pieza, acs) -> tuple[list[N], int]:
    reemplazo = {}
    for c0, c, k in repeticiones(f, acs):
        h0 = [((a.raiz + k) % 12, a.calidad) for a in R.acordes_en_compas(f, acs, c0)]
        h1 = [(a.raiz, a.calidad) for a in R.acordes_en_compas(f, acs, c)]
        if h0 != h1:
            reemplazo[c] = (c0, k)
    res, cambios = [], 0
    for n in f.armonia:
        c = f.compas_de(n.t)
        if c in reemplazo and f.inicio[c] - EPS <= n.t:
            c0, k = reemplazo[c]
            t0 = n.t - f.inicio[c] + f.inicio[c0]
            a0 = C.acorde_en(acs, t0 + EPS)
            if a0:
                pcs = {(a0.raiz + k + i) % 12 for i in C.CALIDADES[a0.calidad][0]}
                m = mas_cercana(n.midi, pcs) if n.midi % 12 not in pcs else n.midi
                cambios += m != n.midi
                res.append(N(n.t, n.dur, m, n.pent))
                continue
        res.append(N(n.t, n.dur, n.midi, n.pent))
    return res, cambios


def l3(f: C.Pieza, acs) -> tuple[list[N], int]:
    # el bajo de cada pulso (la nota más grave atacada en su primera mitad), no cada nota de la línea de
    # abajo: en un bajo de Alberti solo cambia la nota del pulso, y la figura se queda
    claves = set()
    for a, b in C.ventanas(f):
        cand = [n for n in f.armonia if a - EPS <= n.t < a + (b - a) / 2 - EPS]
        if cand:
            m = min(cand, key=lambda n: n.midi)
            claves.add((round(m.t, 5), m.midi))
    res, cambios = [], 0
    for n in f.armonia:
        if (round(n.t, 5), n.midi) in claves:
            a = C.acorde_en(acs, n.t + EPS)
            if a and n.midi % 12 != a.raiz:
                m = mas_cercana(n.midi, {a.raiz})
                cambios += 1
                res.append(N(n.t, n.dur, m, n.pent))
                continue
        res.append(N(n.t, n.dur, n.midi, n.pent))
    return res, cambios


def l4(f: C.Pieza, acs) -> tuple[list[N], int]:
    ts = sorted({round(n.t, 5) for n in f.mel})
    fin_mel = {round(n.t, 5): n.fin for n in f.mel}
    res = []
    for i, t in enumerate(ts):
        t1 = ts[i + 1] if i + 1 < len(ts) else f.t1
        t1 = max(fin_mel[t], min(t1, f.t1)) if i + 1 == len(ts) else t1
        alturas = {n.midi for n in f.armonia if (n.t <= t + EPS < n.fin) or (t - EPS <= n.t < t1 - EPS)}
        for m in sorted(alturas):
            res.append(N(t, t1 - t, m, "acomp"))
    return res, len(f.armonia)


def l5(f: C.Pieza, acs) -> tuple[list[N], int]:
    g = R.rejilla(f.u)
    variar = set()
    for c0, c, k in repeticiones(f, acs):
        a0 = tuple((p, m + k, d) for p, m, d in R.firma_compas(f, c0, f.armonia, g))
        if a0 == R.firma_compas(f, c, f.armonia, g):
            variar.add(c)
    res, cambios = [], 0
    for c in f.compases:
        ns = [n for n in f.armonia if f.compas_de(n.t) == c and n.t >= f.inicio[c] - EPS]
        if c in variar and len({n.midi for n in ns}) > 1:
            alt = [n.midi for n in sorted(ns, key=lambda n: (n.t, n.midi))][::-1]
            for n, m in zip(sorted(ns, key=lambda n: (n.t, n.midi)), alt):
                cambios += m != n.midi
                res.append(N(n.t, n.dur, m, n.pent))
        else:
            res.extend(N(n.t, n.dur, n.midi, n.pent) for n in ns)
    otros = [n for n in f.armonia if n.t < f.inicio[f.compases[0]] - EPS]
    return otros + res, cambios


def l6(f: C.Pieza, acs) -> tuple[list[N], int]:
    """Lesión de control para los rasgos de disonancia: las notas del acompañamiento que no son del acorde
    pasan a la nota del acorde más cercana (acompañamiento «limpio»)."""
    res, cambios = [], 0
    for n in f.armonia:
        a = C.acorde_en(acs, n.t + EPS)
        if a and n.midi % 12 not in a.pcs:
            m = mas_cercana(n.midi, a.pcs)
            cambios += 1
            res.append(N(n.t, n.dur, m, n.pent))
        else:
            res.append(N(n.t, n.dur, n.midi, n.pent))
    return res, cambios


def combinada(*fns):
    def fn(f: C.Pieza, acs):
        tot = 0
        for g in fns:
            acomp, n = g(f, C.acordes(f))
            tot += n
            f = K.con_capas(f, acomp, f.id)
        return f.armonia, tot
    return fn


LESIONES = {"L1": l1, "L2": l2, "L3": l3, "L4": l4, "L5": l5, "L6": l6, "L3+L5+L6": combinada(l3, l5, l6),
            "todas": combinada(l1, l2, l3, l5, l6, l4)}


def vector(r: dict, mod: dict) -> np.ndarray:
    x = np.array([r.get(k, np.nan) for k in mod["claves"]], dtype=float)
    med = np.array(mod["medianas"])
    x[np.isnan(x)] = med[np.isnan(x)]
    return x


def maestro(cod: str, clave: dict, cfgs: dict) -> C.Pieza:
    info = clave[cod]
    p = PR.cargar_cfg(cfgs[info["original"]])
    return p.fragmento(*info["compases"], cod + "-M")


def texto(f: C.Pieza, a: int, b: int) -> list[str]:
    orto = C.ortografia(f.tonica, f.mayor)
    acs = C.acordes(f)
    lin = []
    for i, c in enumerate(f.compases):
        if not (a <= i + 1 <= b):
            continue
        ini, fin = f.inicio[c], f.inicio[c] + f.largo[c]
        mel = " ".join(C.nombre_nota(n.midi, orto) for n in f.mel if ini - EPS <= n.t < fin - EPS)
        ac = " ".join(C.nombre_acorde(x, orto) for x in R.acordes_en_compas(f, acs, c))
        bj = " ".join(C.nombre_nota(n.midi, orto) for n in f.bajo if ini - EPS <= n.t < fin - EPS)
        lin.append(f"c. {i + 1:2d} | mel {mel:40s} | acordes {ac:24s} | bajo {bj}")
    return lin


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    clave = json.loads((DATOS / "clave.json").read_text(encoding="utf-8"))
    cfgs = PR.corpus_cfgs()
    if args and args[0] == "--ver":
        cod, les, a, b = args[1], args[2], int(args[3]), int(args[4])
        f = maestro(cod, clave, cfgs)
        print(f"== {cod} ({clave[cod]['original']}) original")
        print("\n".join(texto(f, a, b)))
        acomp, n = LESIONES[les](f, C.acordes(f))
        g = K.con_capas(f, acomp, cod + les)
        print(f"== {les} ({n} notas cambiadas)")
        print("\n".join(texto(g, a, b)))
        if les in ("L4", "L5"):
            orto = C.ortografia(f.tonica, f.mayor)
            for i, c in enumerate(f.compases):
                if a <= i + 1 <= b:
                    ini = f.inicio[c]
                    for nom, h in (("orig", f), (les, g)):
                        ns = sorted((x for x in h.armonia if ini - EPS <= x.t < ini + f.largo[c] - EPS),
                                    key=lambda x: (x.t, x.midi))
                        print(f"  c. {i + 1} {nom:4} " + " ".join(f"{(x.t - ini) / f.u + 1:g}:{C.nombre_nota(x.midi, orto)}"
                                                                for x in ns))
        return 0
    mod = json.loads((DATOS / "modelo-pares.json").read_text(encoding="utf-8"))
    filas = {x["id"]: x for x in json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))}
    res = {}
    huecos = []
    for cod in sorted(clave):
        w = np.array(mod["loo"][cod]["w"])
        sd = np.array(mod["loo"][cod]["sd"])
        xm = vector(R.rasgos(maestro(cod, clave, cfgs)), mod)
        xp = vector(filas[cod]["rasgos"], mod)
        huecos.append(float(xm / sd @ w - xp / sd @ w))
    hueco_tipico = float(np.median(huecos))
    print(f"distancia maestro–pastiche típica (mediana, LOO): {hueco_tipico:.2f}")
    for cod in sorted(clave):
        f = maestro(cod, clave, cfgs)
        acs = C.acordes(f)
        w = np.array(mod["loo"][cod]["w"])
        sd = np.array(mod["loo"][cod]["sd"])
        xm = vector(R.rasgos(f), mod)
        xp = vector(filas[cod]["rasgos"], mod)
        sm, sp = float(xm / sd @ w), float(xp / sd @ w)
        fila = {"original": clave[cod]["original"], "maestro": sm, "pastiche": sp}
        for nom, fn in LESIONES.items():
            acomp, n = fn(f, acs)
            if n == 0:
                fila[nom] = {"cambios": 0}
                continue
            g = K.con_capas(f, acomp, cod + nom)
            r = R.rasgos(g)
            if not r:
                fila[nom] = {"cambios": n, "error": "sin rasgos"}
                continue
            xl = vector(r, mod)
            sl = float(xl / sd @ w)
            contrib = (xl - xm) / sd * w
            top = sorted(zip(mod["claves"], contrib), key=lambda z: z[1])[:4]
            fila[nom] = {"cambios": n, "puntuacion": sl, "caida": (sm - sl) / hueco_tipico, "caida_del_par": (sm - sl) / (sm - sp) if sm != sp else None,
                         "por_debajo_del_pastiche": sl < sp,
                         "rasgos_que_bajan": [(k, float(v)) for k, v in top],
                         "delta": {k: float(b - a) for k, a, b in zip(mod["claves"], xm, xl) if abs(b - a) > 1e-9}}
        res[cod] = fila
        print(cod, f"{fila['original']:22s}", " ".join(
            f"{k}:{fila[k]['caida']:+.2f}" if fila[k].get("caida") is not None else f"{k}:—" for k in LESIONES))
    resumen = {}
    for nom in LESIONES:
        v = [x[nom] for x in res.values() if x[nom].get("caida") is not None]
        det = [res[c][nom] for c in DETALLE if res[c][nom].get("caida") is not None]
        cont = Counter()
        for x in v:
            for k, c in x["rasgos_que_bajan"][:2]:
                if c < 0:
                    cont[k] += 1
        resumen[nom] = {"aplicable": len(v), "caida_mediana": float(np.median([x["caida"] for x in v])) if v else None,
                        "caida_media": float(np.mean([x["caida"] for x in v])) if v else None,
                        "bajan": int(sum(x["caida"] > 0 for x in v)),
                        "por_debajo_del_pastiche": int(sum(x["por_debajo_del_pastiche"] for x in v)),
                        "detalle_8_mediana": float(np.median([x["caida"] for x in det])) if det else None,
                        "rasgos_que_mas_bajan": cont.most_common(6)}
        print(nom, resumen[nom])
    (DATOS / "lesiones.json").write_text(json.dumps({"hueco_tipico": hueco_tipico, "resumen": resumen, "piezas": res}, ensure_ascii=False, indent=1),
                                         encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
