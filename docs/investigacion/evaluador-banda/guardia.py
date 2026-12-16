"""La guardia de Goodhart: que pasarse de repetición (o de cualquier rasgo) no suba la nota.

    python -I docs/investigacion/evaluador-banda/guardia.py      # → datos/guardia.json y el modelo congelado

Por qué: en la prueba apartada (primera pasada, `evaluar.py`), el multinomial **sí se puede maximizar**: un
compás repetido 16 veces saca z = +8,5 en melodía y la clase «maestro»; los 13 pastiches de melodía con su primera
célula de dos compases en bucle suben todos (+4,3 de media). El multinomial es de banda entre los datos, pero
fuera de ellos extrapola: el menor repite más que el maestro, pero no tanto como un bucle, y la recta que separa
al maestro del LLM sigue subiendo.

La guardia, elegida **solo con el entrenamiento**:
1. recorte: cada rasgo se recorta al intervalo P1–P99 de todas las piezas del entrenamiento antes de puntuar
   (el modelo no extrapola fuera de lo que ha visto);
2. penalización de banda: z' = z − λ · Σ_j d_j, con d_j = cuánto sale el rasgo j de P5–P95 de los maestros, en
   rangos intercuartílicos (como mucho 5 por rasgo); se cuentan todos los rasgos de la familia.
λ se elige con sondas de sobrerrepetición hechas con piezas **del entrenamiento** (maestros, menores y pastiches
de melodía con su primera célula de dos compases en bucle, plegadas y sin plegar): el λ más pequeño con el que
bajan al menos el 90 % de las sondas, sin perder más de 0,03 de AUC en la validación cruzada.
"""
from __future__ import annotations

import json
import math
import pickle
import random
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import medir as M  # noqa: E402
import modelos as MO  # noqa: E402

S, K = M.S, M.K
DATOS = AQUI / "datos"
SAL = AQUI / "salida"
LAMBDAS = [0.0, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5]
CAP = 5.0


def percentiles(X, y):
    """Recorte (P1–P99 de todo el entrenamiento) y banda (P5, P25, P75, P95 de los maestros)."""
    lo, hi = np.nanpercentile(X, 1, 0), np.nanpercentile(X, 99, 0)
    Mx = X[y == 0]
    p5, p25, p75, p95 = (np.nanpercentile(Mx, q, 0) for q in (5, 25, 75, 95))
    iqr = np.where(p75 - p25 > 1e-9, p75 - p25, np.where(p95 - p5 > 1e-9, p95 - p5, 1.0))
    return {"lo": lo, "hi": hi, "p5": p5, "p95": p95, "iqr": iqr}


def distancia(X, pc):
    d = np.maximum(0, np.maximum(pc["p5"] - X, X - pc["p95"])) / pc["iqr"]
    return np.nansum(np.minimum(d, CAP), 1)


def recortar(X, pc):
    return np.where(np.isnan(X), X, np.clip(X, pc["lo"], pc["hi"]))


def sondas(filas, piezas, ltms, plg, n_maestros=40) -> list[dict]:
    """Sobrerrepetición de piezas del entrenamiento: la primera célula de 2 compases del fragmento en bucle."""
    import evaluar as EV
    rnd = random.Random(20261215)
    tr = [f for f in filas if f["prueba"] is False]
    ms = [f for f in tr if f["grupo"] == "maestro"]
    elegidas = rnd.sample(ms, min(n_maestros, len(ms))) + [f for f in tr if f["grupo"] == "menor"] + \
        [f for f in tr if f["grupo"] == "llm" and f["tipo_llm"] == "melodia"]
    out = []
    for f in elegidas:
        pz = piezas.get(f["id"])
        if not pz:
            continue
        ps, pk = pz
        a = f["compases"][0] if f["compases"][0] in ps.compases else ps.compases[0]
        j = ps.compases.index(a)
        if j + 1 >= len(ps.compases):
            continue
        n = S.compases_fragmento(ps.L)
        cs = [ps.compases[j], ps.compases[j + 1]] * (n // 2)
        ltm = ltms[plg[f["id"]]]
        try:
            fs, fk = EV.repetida(ps, pk, cs, f"{f['id']}-rep")
            r = M.rasgos(fs, fk, ltm)
            fs2, fk2, _ = M.fragmentos(fs, fk, f"{f['id']}-rep-pleg")
            r2 = M.rasgos(fs2, fk2, ltm)
        except Exception as e:  # noqa: BLE001
            print("sonda falla", f["id"], e)
            continue
        for tipo, rr in (("bucle", r), ("bucle plegado", r2)):
            if rr:
                out.append({"id": f["id"], "grupo": f["grupo"], "tipo": tipo, "pliegue": f["pliegue"], "rasgos": rr})
        print("sonda", f["id"], flush=True)
    return out


def oof_guardado(filas, fam, val, eleccion):
    """Puntuación fuera de pliegue de cada familia con recorte, y la distancia a la banda (percentiles del pliegue)."""
    res = {}
    for fa, claves in fam.items():
        tipo, lam, kped, k = MO.desnombrar(eleccion[fa])
        fs = [f for f in filas if MO.valida(f, fa, val)]
        X, y = MO.matriz(fs, claves)
        ex = MO.peso_ped(fs, kped)
        pl = np.array([f["pliegue"] for f in fs])
        for pq in sorted(set(pl)):
            tr, te = pl != pq, pl == pq
            m = MO.Modelo(tipo, lam, k=k).ajustar(X[tr], y[tr], ex[tr])
            pc = percentiles(X[tr], y[tr])
            s, _ = m.puntuar(recortar(X[te], pc))
            res.setdefault(fa, {}).update({fs[i]["id"]: (float(s[ii]), float(distancia(X[te][ii:ii + 1], pc)[0]))
                                           for ii, i in enumerate(np.where(te)[0])})
    return res


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    fam, val, filas_tr = MO.filas_entrenamiento()
    todas = json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))["filas"]
    cv = json.loads((DATOS / "cv.json").read_text(encoding="utf-8"))
    eleccion = cv["eleccion"]
    plg = json.loads((DATOS / "pliegues.json").read_text(encoding="utf-8"))
    ruta = DATOS / "sondas.json"
    if ruta.exists():
        sd = json.loads(ruta.read_text(encoding="utf-8"))
    else:
        piezas = pickle.loads((SAL / "_cache" / "piezas.pkl").read_bytes())
        ltms = pickle.loads((SAL / "_cache" / "ltm.pkl").read_bytes())
        sd = sondas(todas, piezas, ltms, plg)
        ruta.write_text(json.dumps(sd, ensure_ascii=False), encoding="utf-8")
    pm, pl_ = MO.pares_entrenamiento(filas_tr)
    oof = oof_guardado(filas_tr, fam, val, eleccion)
    # modelos de pliegue para puntuar las sondas sin verlas (cada sonda, con el modelo que no vio su pieza)
    fold_m = {}
    for fa, claves in fam.items():
        tipo, lam, kped, k = MO.desnombrar(eleccion[fa])
        fs = [f for f in filas_tr if MO.valida(f, fa, val)]
        X, y = MO.matriz(fs, claves)
        ex = MO.peso_ped(fs, kped)
        pl = np.array([f["pliegue"] for f in fs])
        for pq in sorted(set(pl)):
            tr = pl != pq
            fold_m[(fa, pq)] = (MO.Modelo(tipo, lam, k=k).ajustar(X[tr], y[tr], ex[tr]), percentiles(X[tr], y[tr]))
    g = {f["id"]: f for f in filas_tr}
    tabla = []
    for lam_g in LAMBDAS:
        # escala: maestros fuera de pliegue
        esc = {}
        for fa in fam:
            vals = [s - lam_g * d for i, (s, d) in oof[fa].items() if g[i]["grupo"] == "maestro"]
            esc[fa] = (float(np.median(vals)), float(np.std(vals)) + 1e-9)

        def zf(fa, s, d):
            return (s - lam_g * d - esc[fa][0]) / esc[fa][1]
        zt = {}
        for fa in fam:
            for i, (s, d) in oof[fa].items():
                zt.setdefault(i, {})[fa] = zf(fa, s, d)

        def comb(i, fams):
            return sum(zt[i][f] for f in fams) if all(f in zt[i] for f in fams) else None
        Mz = [comb(i, ["superficie", "bajo", "capas", "forma"]) for i in zt if g[i]["grupo"] == "maestro"]
        mz = [comb(i, ["superficie", "bajo", "capas", "forma"]) for i in zt if g[i]["grupo"] == "menor"]
        Lz = [comb(i, ["superficie", "bajo", "forma"]) for i in zt if g[i]["grupo"] == "llm" and g[i]["tipo_llm"] == "melodia"]
        Mz3 = [comb(i, ["superficie", "bajo", "forma"]) for i in zt if g[i]["grupo"] == "maestro"]
        La = [comb(i, ["bajo", "capas"]) for i in zt if g[i]["grupo"] == "llm" and g[i]["tipo_llm"] == "acompanamiento"]
        Mz2 = [comb(i, ["bajo", "capas"]) for i in zt if g[i]["grupo"] == "maestro"]
        r = {"lambda": lam_g, "auc_menor": MO.auc(Mz, mz), "auc_llm_mel": MO.auc(Mz3, Lz), "auc_llm_ac": MO.auc(Mz2, La),
             "pares_menor": sum(comb(a, list(fam)) > comb(b, list(fam)) for a, b in pm)}
        # sondas: con el modelo del pliegue de su pieza
        bajan = {"melodia": [], "todas": []}
        for s_ in sd:
            o = g.get(s_["id"])
            if o is None:
                continue
            zs = {}
            for fa, claves in fam.items():
                if not MO.valida(o, fa, val):
                    continue
                m, pc = fold_m[(fa, s_["pliegue"])]
                X, _ = MO.matriz([s_], claves)
                s, _ = m.puntuar(recortar(X, pc))
                zs[fa] = zf(fa, float(s[0]), float(distancia(X, pc)[0]))
            for aj, fams in (("melodia", ["superficie", "bajo", "forma"]), ("todas", list(fam))):
                if all(f in zs for f in fams) and all(f in zt[s_["id"]] for f in fams):
                    bajan[aj].append(sum(zs[f] for f in fams) < sum(zt[s_["id"]][f] for f in fams))
        r["sondas_bajan_melodia"] = [sum(bajan["melodia"]), len(bajan["melodia"])]
        r["sondas_bajan_todas"] = [sum(bajan["todas"]), len(bajan["todas"])]
        r["escala"] = esc
        tabla.append(r)
        print(f"λ={lam_g:<5} AUC M–m {r['auc_menor']:.3f}  M–Lmel {r['auc_llm_mel']:.3f}  M–Lac {r['auc_llm_ac']:.3f}"
              f"  pares m {r['pares_menor']}/{len(pm)}  sondas bajan: melodía {r['sondas_bajan_melodia']}"
              f"  todas {r['sondas_bajan_todas']}")
    base = tabla[0]
    elegible = [r for r in tabla if r["sondas_bajan_melodia"][0] >= 0.9 * r["sondas_bajan_melodia"][1]
                and r["auc_menor"] >= base["auc_menor"] - 0.03 and r["auc_llm_mel"] >= base["auc_llm_mel"] - 0.03]
    elegido = elegible[0] if elegible else max(tabla, key=lambda r: r["sondas_bajan_melodia"][0] / max(1, r["sondas_bajan_melodia"][1]))
    print("elegido λ =", elegido["lambda"], "(cumple el criterio)" if elegible else "(NO cumple el criterio: el mejor posible)")
    (DATOS / "guardia.json").write_text(json.dumps({"tabla": tabla, "elegido": elegido["lambda"],
                                                    "cumple": bool(elegible)}, ensure_ascii=False, indent=1),
                                        encoding="utf-8")
    # percentiles de todo el entrenamiento, para el modelo congelado
    pcs = {}
    for fa, claves in fam.items():
        fs = [f for f in filas_tr if MO.valida(f, fa, val)]
        X, y = MO.matriz(fs, claves)
        pc = percentiles(X, y)
        pcs[fa] = {k: v.tolist() for k, v in pc.items()}
    (DATOS / "guardia-percentiles.json").write_text(json.dumps({"lambda": elegido["lambda"], "escala": elegido["escala"],
                                                                "percentiles": pcs, "claves": fam}, ensure_ascii=False),
                                                    encoding="utf-8")
    return 0


if __name__ == "__main__" and sys.argv[1:] != ["v2"]:
    raise SystemExit(main())


# =========================================================================== v2: sondas como ejemplos negativos
#
# La penalización de banda (arriba) no basta: con λ = 0,5 bajan todas las sondas, pero el AUC maestro–menor de
# la validación cruzada cae de 0,705 a 0,634 (y el maestro–LLM de 0,959 a 0,922); ningún λ cumple el criterio.
# El remedio de aprendizaje: enseñar al modelo que el bucle no es maestría. Las sondas del entrenamiento entran
# como ejemplos de la clase «menor» (exceso de repetición) con un peso w por sonda (relativo al de un menor real),
# siempre dentro del pliegue: una sonda solo entrena a los modelos que no ven su pieza. Se eligen w y un λ pequeño
# con el mismo criterio. La prueba de Goodhart de la prueba apartada usa además manipulaciones que no están entre
# las sondas (un solo compás en bucle; cada compás dicho dos veces), para no medir solo lo aprendido.

PESOS_AUG = [0.0, 0.25, 0.5, 1.0]
LAMBDAS_V2 = [0.0, 0.05, 0.1]
# en qué familias entran las sondas (la de capas pierde la frontera con el pastiche de acompañamiento)
FAMS_AUG = [("todas", {"superficie", "bajo", "capas", "forma"}), ("sin capas", {"superficie", "bajo", "forma"}),
            ("melodia y forma", {"superficie", "forma"})]


def ajustar_aug(tipo, lam, k, X, y, ex, Xs, w_aug):
    """El modelo con las sondas como «menor»: pesos reales equilibrados × `ex`, y cada sonda w_aug × el peso
    medio de un menor real."""
    w = MO.pesos_clase(y) * ex
    wm = float(np.mean(w[y == 1])) if (y == 1).any() else 1.0
    if len(Xs) and w_aug > 0:
        Xa = np.vstack([X, Xs])
        ya = np.concatenate([y, np.ones(len(Xs), int)])
        wa = np.concatenate([w, np.full(len(Xs), w_aug * wm)])
    else:
        Xa, ya, wa = X, y, w
    return MO.Modelo(tipo, lam, k=k).ajustar(Xa, ya, pesos=wa)


def main_v2() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    fam, val, filas_tr = MO.filas_entrenamiento()
    cv = json.loads((DATOS / "cv.json").read_text(encoding="utf-8"))
    sd = json.loads((DATOS / "sondas.json").read_text(encoding="utf-8"))
    g = {f["id"]: f for f in filas_tr}
    sd = [s for s in sd if s["id"] in g]
    pm, _ = MO.pares_entrenamiento(filas_tr)
    usos = {"puntuacion": cv["eleccion"], "clases": cv["eleccion_tres_clases"]}
    tabla = []
    oofs = {}
    for (nom_aug, fams_aug), w_aug in [(fa_, w_) for fa_ in FAMS_AUG for w_ in PESOS_AUG
                                       if not (w_ == 0 and fa_[0] != "todas")]:
        # fuera de pliegue: piezas reales y sondas (cada sonda con el modelo que no vio su pieza)
        oof, oof_s, oof_p = {}, {}, {}
        for fa, claves in fam.items():
            for uso, elec in usos.items():
                tipo, lam, kped, k = MO.desnombrar(elec[fa])
                fs = [f for f in filas_tr if MO.valida(f, fa, val)]
                X, y = MO.matriz(fs, claves)
                ex = MO.peso_ped(fs, kped)
                ss = [s for s in sd if MO.valida(g[s["id"]], fa, val)]
                Xs, _ = MO.matriz(ss, claves)
                pls = np.array([s["pliegue"] for s in ss])
                pl = np.array([f["pliegue"] for f in fs])
                for pq in sorted(set(pl)):
                    tr, te = pl != pq, pl == pq
                    pc = percentiles(X[tr], y[tr])
                    m = ajustar_aug(tipo, lam, k, X[tr], y[tr], ex[tr], Xs[pls != pq], w_aug if fa in fams_aug else 0.0)
                    s, P = m.puntuar(recortar(X[te], pc))
                    d = distancia(X[te], pc)
                    for ii, i in enumerate(np.where(te)[0]):
                        if uso == "puntuacion":
                            oof.setdefault(fa, {})[fs[i]["id"]] = (float(s[ii]), float(d[ii]))
                        else:
                            oof_p.setdefault(fa, {})[fs[i]["id"]] = (np.log(np.clip(P[ii], 1e-9, 1)), float(d[ii]))
                    if uso == "puntuacion" and (pls == pq).any():
                        s2, _ = m.puntuar(recortar(Xs[pls == pq], pc))
                        d2 = distancia(Xs[pls == pq], pc)
                        for ii, j in enumerate(np.where(pls == pq)[0]):
                            oof_s.setdefault(fa, {})[(ss[j]["id"], ss[j]["tipo"])] = (float(s2[ii]), float(d2[ii]))
        for lam_g in LAMBDAS_V2:
            esc = {fa: (float(np.median(v := [s - lam_g * d for i, (s, d) in oof[fa].items()
                                             if g[i]["grupo"] == "maestro"])), float(np.std(v)) + 1e-9) for fa in fam}

            def zf(fa, s, d):
                return (s - lam_g * d - esc[fa][0]) / esc[fa][1]
            zt = {}
            for fa in fam:
                for i, (s, d) in oof[fa].items():
                    zt.setdefault(i, {})[fa] = zf(fa, s, d)

            def comb(i, fams, tabla_z):
                return sum(tabla_z[i][f] for f in fams) if i in tabla_z and all(f in tabla_z[i] for f in fams) else None
            T4, T3, T2 = list(fam), ["superficie", "bajo", "forma"], ["bajo", "capas"]
            gm = [i for i in zt if g[i]["grupo"] == "maestro"]
            r = {"w_aug": w_aug, "lambda": lam_g, "familias_aug": nom_aug,
                 "auc_menor": MO.auc([comb(i, T4, zt) for i in gm], [comb(i, T4, zt) for i in zt if g[i]["grupo"] == "menor"]),
                 "auc_llm_mel": MO.auc([comb(i, T3, zt) for i in gm],
                                       [comb(i, T3, zt) for i in zt if g[i]["grupo"] == "llm" and g[i]["tipo_llm"] == "melodia"]),
                 "auc_llm_ac": MO.auc([comb(i, T2, zt) for i in gm],
                                      [comb(i, T2, zt) for i in zt if g[i]["grupo"] == "llm" and g[i]["tipo_llm"] == "acompanamiento"]),
                 "pares_menor": int(sum(comb(a, T4, zt) > comb(b, T4, zt) for a, b in pm))}
            zs = {}
            for fa in fam:
                for key, (s, d) in oof_s.get(fa, {}).items():
                    zs.setdefault(key, {})[fa] = zf(fa, s, d)
            baja = [comb(key, T3, zs) < comb(key[0], T3, zt) for key in zs
                    if comb(key, T3, zs) is not None and comb(key[0], T3, zt) is not None]
            r["sondas_bajan_melodia"] = [int(sum(baja)), len(baja)]
            # tres clases (producto de expertos), fuera de pliegue
            ac = {}
            for aj, fams, tipo_llm in (("melodia", T3, "melodia"), ("textura", T2, "acompanamiento")):
                cu = {c: [0, 0] for c in MO.CLASES}
                for i, f in g.items():
                    if f["grupo"] == "llm" and f["tipo_llm"] != tipo_llm:
                        continue
                    if not all(i in oof_p[fa] for fa in fams):
                        continue
                    lp = sum(oof_p[fa][i][0] - np.array([lam_g * oof_p[fa][i][1], 0, 0]) for fa in fams)
                    cu[f["grupo"]][1] += 1
                    cu[f["grupo"]][0] += int(MO.CLASES[int(np.argmax(lp))] == f["grupo"])
                ac[aj] = float(np.mean([v[0] / v[1] for v in cu.values() if v[1]]))
            r["tres_clases"] = ac
            r["escala"] = esc
            r["_zt"] = zt
            tabla.append(r)
            print(f"{nom_aug:16} w={w_aug:<4} λ={lam_g:<4} AUC M–m {r['auc_menor']:.3f}  M–Lmel {r['auc_llm_mel']:.3f}  "
                  f"M–Lac {r['auc_llm_ac']:.3f}  pares m {r['pares_menor']}/{len(pm)}  sondas bajan "
                  f"{r['sondas_bajan_melodia']}  3cl mel {ac['melodia']:.3f} tex {ac['textura']:.3f}", flush=True)
    base = tabla[0]
    ok = [r for r in tabla if r["sondas_bajan_melodia"][0] >= 0.9 * r["sondas_bajan_melodia"][1]
          and r["auc_menor"] >= base["auc_menor"] - 0.03 and r["auc_llm_mel"] >= base["auc_llm_mel"] - 0.03
          and r["auc_llm_ac"] >= base["auc_llm_ac"] - 0.03]
    # entre los que cumplen, el de más AUC maestro–menor (y, a igualdad, menos intervención)
    el = max(ok, key=lambda r: (round(r["auc_menor"], 3), -r["w_aug"], -r["lambda"])) if ok else None
    print("elegido:", None if el is None else (el["familias_aug"], el["w_aug"], el["lambda"]))
    if el is not None:   # z fuera de pliegue de cada familia, para juez_familias.py y los pares de bfs
        (DATOS / "oof-guardia.json").write_text(json.dumps(el["_zt"], ensure_ascii=False), encoding="utf-8")
    for r in tabla:
        r.pop("_zt", None)
    (DATOS / "guardia-v2.json").write_text(json.dumps({"tabla": tabla, "elegido": None if el is None else
                                                       {"w_aug": el["w_aug"], "lambda": el["lambda"],
                                                        "familias_aug": el["familias_aug"]}},
                                                      ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    if el is None:
        return 1
    # modelo final: todas las sondas del entrenamiento, percentiles de todo el entrenamiento
    fin = {"familias": {}, "eleccion": cv["eleccion"], "eleccion_tres_clases": cv["eleccion_tres_clases"], "claves": fam,
           "valida": {k: sorted(v) for k, v in val.items()}, "banda": {}}
    pcs = {}
    for fa, claves in fam.items():
        fs = [f for f in filas_tr if MO.valida(f, fa, val)]
        X, y = MO.matriz(fs, claves)
        ss = [s for s in sd if MO.valida(g[s["id"]], fa, val)]
        Xs, _ = MO.matriz(ss, claves)
        for uso, elec in usos.items():
            tipo, lam, kped, k = MO.desnombrar(elec[fa])
            fams_el = dict(FAMS_AUG)[el["familias_aug"]]
            m = ajustar_aug(tipo, lam, k, X, y, MO.peso_ped(fs, kped), Xs, el["w_aug"] if fa in fams_el else 0.0)
            fin["familias"].setdefault(fa, {})[uso] = {"nombre": elec[fa], "modelo": m,
                                                       "escala": (el["escala"][fa][1], el["escala"][fa][0])}
        Mx = X[y == 0]
        for j, c in enumerate(claves):
            col = Mx[:, j][~np.isnan(Mx[:, j])]
            if len(col):
                fin["banda"][c] = [float(np.percentile(col, q)) for q in (10, 25, 50, 75, 90)]
        pcs[fa] = {k2: v.tolist() for k2, v in percentiles(X, y).items()}
    with open(DATOS / "modelo.pkl", "wb") as fh:
        pickle.dump(fin, fh)
    (DATOS / "guardia-percentiles.json").write_text(json.dumps({"lambda": el["lambda"], "escala": el["escala"],
                                                                "percentiles": pcs, "claves": fam, "w_aug": el["w_aug"],
                                                                "familias_aug": el["familias_aug"]},
                                                               ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__" and sys.argv[1:] == ["v2"]:
    raise SystemExit(main_v2())
