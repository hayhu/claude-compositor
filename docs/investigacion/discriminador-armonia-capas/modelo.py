"""Aprendizaje: ¿qué separa el acompañamiento del maestro del de su pastiche, con la misma melodía?

    python -I docs/investigacion/discriminador-armonia-capas/modelo.py      # → datos/resultados.json

1. Rasgo a rasgo, en los 30 pares (maestro − pastiche): signos, permutación de signos; Holm sobre H1–H12.
2. Logística condicional (L2, sin intercepto, diferencias estandarizadas), dejando un par fuera; por
   familias de rasgos; prueba de permutación del procedimiento entero; el mejor rasgo en cada pliegue.
3. Maestros del corpus (todos los que tienen melodía acompañada) frente a pastiches, CV por obra: AUC.
4. Puntuación de nuestras obras con el modelo de pares, frente a los maestros que el modelo no vio.

Las funciones de logística son copia de `discriminador-superficie/modelo.py`.
"""
from __future__ import annotations

import json
import math
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
DATOS = AQUI / "datos"
sys.stdout.reconfigure(encoding="utf-8")

HIP = {  # rasgo, dirección registrada (+1: M > P); ver hipotesis.md
    "H1": ("hr_cambios_compas", -1), "H2": ("hr_corr_melodia", -1), "H3": ("rearmonizacion", +1),
    "H4": ("inversiones", +1), "H5": ("bajo_grados", +1), "H6": ("voc_primarios", +1),
    "H7": ("voc_dom_secundarias", -1), "H8": ("pedal", +1), "H9": ("comp_phi", -1),
    "H10": ("mv_contrario", +1), "H11": ("fig_duracion", +1), "H12": ("mel_notas_acorde", -1),
}

FAMILIAS = {
    "armonía": ["hr_cambios_compas", "hr_cv_duracion", "hr_compas_sostenido", "hr_corr_melodia", "hr_lz",
                "hr_distintos_compas", "rearmonizacion", "inversiones", "pedal", "voc_primarios",
                "voc_diatonicos_sec", "voc_dom_secundarias", "voc_cromaticos", "voc_V", "voc_tonica",
                "voc_septimas", "voc_entropia", "acomp_cromatico", "mel_notas_acorde", "mel_disonancia_en_pulso",
                "acomp_notas_acorde", "cad_autentica", "cad_semicadencia", "cad_rota", "cad_plagal", "cad_otra",
                "cad_preparada"],
    "bajo": ["bajo_grados", "bajo_cromatico", "bajo_cuartas_quintas", "bajo_octavas", "bajo_repite_pulso",
             "bajo_ambito", "mv_contrario", "mv_directo", "mv_oblicuo", "decimas_paralelas", "bajo_ataques_propios",
             "bajo_contramelodia", "corr_intervalos_mel_bajo"],
    "capas": ["comp_phi", "comp_coinciden", "comp_corr_pulso", "comp_rellena", "fig_duracion", "fig_tipos_compas",
              "fig_cambia_en_frase", "fig_dominante", "acomp_repite_con_melodia", "dens_acomp_ataques",
              "dens_acomp_notas", "dens_bajo", "dens_acomp_sobre_mel", "voces_acomp"],
    "registro": ["hueco_medio", "hueco_de", "duplica_melodia", "acomp_ambito", "acomp_bajo_a_melodia",
                 "espacio_sobre_bajo"],
}


def cargar():
    filas = [f for f in json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8")) if f["rasgos"]]
    claves = sorted(set.intersection(*[set(f["rasgos"]) for f in filas]))
    return filas, claves


def holm(ps: dict[str, float]) -> dict[str, float]:
    orden = sorted(ps, key=ps.get)
    m, res, acum = len(orden), {}, 0.0
    for i, k in enumerate(orden):
        acum = max(acum, min(1.0, (m - i) * ps[k]))
        res[k] = acum
    return res


def perm_signos(d: np.ndarray, rng, n: int = 20000) -> float:
    obs = abs(d.mean())
    s = rng.choice([-1.0, 1.0], size=(n, len(d)))
    null = np.abs((s * d).mean(axis=1))
    return float((np.sum(null >= obs - 1e-12) + 1) / (n + 1))


def logistica(X, y, lam, intercepto, pesos=None, iters=50):
    n, p = X.shape
    Xb = np.hstack([X, np.ones((n, 1))]) if intercepto else X
    w = np.zeros(Xb.shape[1])
    pw = np.ones(n) if pesos is None else pesos
    reg = np.full(Xb.shape[1], lam)
    if intercepto:
        reg[-1] = 0.0
    for _ in range(iters):
        mu = 1 / (1 + np.exp(-np.clip(Xb @ w, -30, 30)))
        g = Xb.T @ (pw * (mu - y)) + reg * w
        H = (Xb * (pw * mu * (1 - mu))[:, None]).T @ Xb + np.diag(reg) + 1e-9 * np.eye(Xb.shape[1])
        paso = np.linalg.solve(H, g)
        w -= paso
        if np.max(np.abs(paso)) < 1e-8:
            break
    return w


def ajuste_pares(D, lam):
    X = np.vstack([D, -D])
    y = np.concatenate([np.ones(len(D)), np.zeros(len(D))])
    return logistica(X, y, lam, intercepto=False)


def loo_pares(D, lam, devolver=False):
    aciertos, margenes = 0, []
    for i in range(len(D)):
        tr = np.delete(D, i, axis=0)
        sd = tr.std(axis=0) + 1e-9
        w = ajuste_pares(tr / sd, lam)
        m = float((D[i] / sd) @ w)
        margenes.append(m)
        aciertos += m > 0
    return (aciertos / len(D), margenes) if devolver else aciertos / len(D)


def loo_mejor_rasgo(D):
    aciertos, elegidos = 0.0, []
    for i in range(len(D)):
        tr = np.delete(D, i, axis=0)
        fr = np.mean(tr > 0, axis=0) - np.mean(tr < 0, axis=0)
        j = int(np.argmax(np.abs(fr)))
        elegidos.append(j)
        s = np.sign(fr[j]) * np.sign(D[i, j])
        aciertos += 1.0 if s > 0 else (0.5 if s == 0 else 0.0)
    return aciertos / len(D), elegidos


def auc(pos, neg):
    tot = sum(1.0 if a > b else 0.5 if a == b else 0.0 for a in pos for b in neg)
    return tot / max(1, len(pos) * len(neg))


def matriz(filas, claves, medianas):
    X = np.array([[f["rasgos"][k] for k in claves] for f in filas], dtype=float)
    for j in range(X.shape[1]):
        X[np.isnan(X[:, j]), j] = medianas[j]
    return X


def main() -> int:
    filas, claves = cargar()
    rng = np.random.default_rng(20261215)
    maest = [f for f in filas if f["grupo"] == "maestro"]
    pasts = [f for f in filas if f["grupo"] == "pastiche"]
    nuestras = [f for f in filas if f["grupo"] == "nuestra"]
    pares = [(next(m for m in maest if m["par"] == p["id"]), p) for p in pasts]
    todos = np.array([[f["rasgos"][k] for k in claves] for f in maest + pasts], dtype=float)
    medianas = np.nanmedian(todos, axis=0)
    XM = matriz([m for m, _ in pares], claves, medianas)
    XP = matriz([p for _, p in pares], claves, medianas)
    RM = np.array([[m["rasgos"][k] for k in claves] for m, _ in pares], dtype=float)
    RP = np.array([[p["rasgos"][k] for k in claves] for _, p in pares], dtype=float)
    D = np.where(np.isnan(RM) | np.isnan(RP), 0.0, RM - RP)
    res: dict = {"n_pares": len(pares), "n_maestros": len(maest), "rasgos": claves}
    print(f"{len(maest)} maestros ({len(pares)} con par), {len(pasts)} pastiches, {len(nuestras)} fragmentos nuestros\n")

    # ---- 1. rasgo a rasgo
    uni = {}
    for j, k in enumerate(claves):
        ok = ~(np.isnan(RM[:, j]) | np.isnan(RP[:, j]))
        d = (RM[:, j] - RP[:, j])[ok]
        pos, neg = int(np.sum(d > 1e-12)), int(np.sum(d < -1e-12))
        uni[k] = {"M>P": pos, "M<P": neg, "n": int(ok.sum()), "p_perm": perm_signos(d, rng) if len(d) else 1.0,
                  "mediana_M": float(np.median(RM[ok, j])) if ok.any() else None,
                  "mediana_P": float(np.median(RP[ok, j])) if ok.any() else None,
                  "d_tipificada": float(d.mean() / (d.std(ddof=1) + 1e-12)) if len(d) > 1 else 0.0}
    ph = holm({h: uni[k]["p_perm"] for h, (k, _) in HIP.items()})
    print("Hipótesis registradas (pares; permutación de signos; Holm sobre 12)")
    hip = {}
    for h, (k, dr) in HIP.items():
        u = uni[k]
        en_dir = (u["M>P"] > u["M<P"]) == (dr > 0)
        hip[h] = {"rasgo": k, "direccion": dr, **u, "p_holm": ph[h], "en_la_direccion": en_dir}
        print(f"  {h:4} {k:26} {'M>P' if dr > 0 else 'M<P'}  {u['M>P']:2d}/{u['M<P']:2d}  p {u['p_perm']:.4f}"
              f"  Holm {ph[h]:.3f}  med {u['mediana_M']:.3f} / {u['mediana_P']:.3f}"
              f"{'' if en_dir else '  (AL REVÉS)'}")
    res["hipotesis"] = hip
    ph_all = holm({k: uni[k]["p_perm"] for k in claves})
    for k in claves:
        uni[k]["p_holm_todos"] = ph_all[k]
    print("\nLos 20 rasgos más consistentes (Holm sobre todos los rasgos)")
    for k in sorted(claves, key=lambda k: uni[k]["p_perm"])[:20]:
        u = uni[k]
        print(f"  {k:26} M>P {u['M>P']:2d} M<P {u['M<P']:2d}  p {u['p_perm']:.4f}  Holm {u['p_holm_todos']:.3f}"
              f"  med M {u['mediana_M']:.3f}  P {u['mediana_P']:.3f}")
    res["univariante"] = uni

    # ---- 2. logística condicional
    print("\nLogística condicional, dejando un par fuera")
    cols = {"todos": list(range(len(claves))), "H1–H12": [claves.index(k) for k, _ in HIP.values()]}
    for fam, ks in FAMILIAS.items():
        cols[fam] = [claves.index(k) for k in ks if k in claves]
    cols["sin registro"] = [j for j, k in enumerate(claves) if k not in FAMILIAS["registro"]]
    cols["armonía + bajo"] = cols["armonía"] + cols["bajo"]
    cond = {}
    for nombre, cc in cols.items():
        fila = {}
        for lam in (1.0, 3.0, 10.0):
            fila[str(lam)] = loo_pares(D[:, cc], lam)
        cond[nombre] = fila
        print(f"  {nombre:15} ({len(cc):2d} rasgos)  " + "  ".join(f"λ={l}: {a:.3f}" for l, a in fila.items()))
    acc_b, eleg = loo_mejor_rasgo(D)
    print(f"  un solo rasgo por pliegue: {acc_b:.3f}; elegidos {sorted(set(claves[j] for j in eleg))}")
    cond["mejor_rasgo"] = {"precision": acc_b, "elegidos": sorted(set(claves[j] for j in eleg))}
    n_perm = 300
    pruebas = {"todos": cols["todos"], "sin registro": cols["sin registro"], "armonía": cols["armonía"],
               "capas": cols["capas"]}
    perm = {}
    nulls = {k: [] for k in pruebas}
    nullb = []
    for _ in range(n_perm):
        s = rng.choice([-1.0, 1.0], size=(len(D), 1))
        Dp = D * s
        for k, cc in pruebas.items():
            nulls[k].append(loo_pares(Dp[:, cc], 3.0))
        nullb.append(loo_mejor_rasgo(Dp)[0])
    for k in pruebas:
        obs = cond[k]["3.0"]
        perm[k] = {"obs": obs, "p": (sum(x >= obs - 1e-9 for x in nulls[k]) + 1) / (n_perm + 1),
                   "nula_p95": float(np.percentile(nulls[k], 95))}
        print(f"  permutación {k:13} λ=3: {obs:.3f}, p = {perm[k]['p']:.3f} (nula p95 {perm[k]['nula_p95']:.2f})")
    perm["mejor_rasgo"] = {"obs": acc_b, "p": (sum(x >= acc_b - 1e-9 for x in nullb) + 1) / (n_perm + 1),
                           "nula_p95": float(np.percentile(nullb, 95))}
    print(f"  permutación mejor rasgo: p = {perm['mejor_rasgo']['p']:.3f}")
    cond["permutacion"] = perm
    sd_all = D.std(axis=0) + 1e-9
    w_all = ajuste_pares(D / sd_all, 3.0)
    signos = defaultdict(list)
    w_loo = []
    for i in range(len(D)):
        tr = np.delete(D, i, axis=0)
        sd = tr.std(axis=0) + 1e-9
        w = ajuste_pares(tr / sd, 3.0)
        w_loo.append((w, sd))
        for k, x in zip(claves, w):
            signos[k].append(x)
    pesos = sorted(zip(claves, w_all), key=lambda x: -abs(x[1]))
    print("  pesos (λ = 3, todos los pares), los 15 mayores; + = más alto en el maestro")
    for k, w in pesos[:15]:
        est = np.mean(np.sign(signos[k]) == np.sign(w))
        print(f"    {k:26} {w:+.3f}  estable {est:.2f}")
    cond["pesos"] = {k: float(w) for k, w in pesos}
    cond["estabilidad"] = {k: float(np.mean(np.sign(v) == np.sign(np.mean(v)))) for k, v in signos.items()}
    acc, margenes = loo_pares(D, 3.0, devolver=True)
    cond["margen_loo"] = {p["id"]: m for (_, p), m in zip(pares, margenes)}
    res["condicional"] = cond
    # por subgrupos (con el modelo LOO)
    rec = json.loads((DATOS / "reconocimiento.json").read_text(encoding="utf-8"))
    sub = defaultdict(list)
    for (m, p), mg in zip(pares, margenes):
        sub["reconocida" if rec[p["id"]].get("acierta") else "no reconocida"].append(mg > 0)
        sub[m["caracter"]].append(mg > 0)
        sub[m["textura"]].append(mg > 0)
    res["subgrupos"] = {k: [int(sum(v)), len(v)] for k, v in sub.items()}
    print("  por subgrupo:", {k: f"{sum(v)}/{len(v)}" for k, v in sub.items()})
    json.dump({"claves": claves, "medianas": medianas.tolist(), "w": w_all.tolist(), "sd": sd_all.tolist(),
               "loo": {p["id"]: {"w": w.tolist(), "sd": sd.tolist()} for (_, p), (w, sd) in zip(pares, w_loo)}},
              open(DATOS / "modelo-pares.json", "w", encoding="utf-8"))

    # ---- 3. todos los maestros frente a los pastiches (CV por obra)
    print("\nMaestros del corpus frente a pastiches (CV por obra, 5 pliegues × 10)")
    datos = maest + pasts
    X = matriz(datos, claves, medianas)
    y = np.array([1.0 if f["grupo"] == "maestro" else 0.0 for f in datos])
    grupos = [f["obra"] for f in datos]
    obras = sorted(set(grupos))
    pw = np.where(y == 1, 0.5 / y.mean(), 0.5 / (1 - y.mean()))
    full = {}
    for nombre in ("todos", "sin registro", "armonía", "capas"):
        cc = cols[nombre]
        aucs = []
        for rep in range(10):
            ob = obras[:]
            random.Random(rep).shuffle(ob)
            pl = {o: i % 5 for i, o in enumerate(ob)}
            sc = np.zeros(len(datos))
            for k in range(5):
                te = np.array([pl[g] == k for g in grupos])
                mu, sd = X[~te][:, cc].mean(0), X[~te][:, cc].std(0) + 1e-9
                w = logistica((X[~te][:, cc] - mu) / sd, y[~te], 10.0, True, pw[~te])
                sc[te] = np.hstack([(X[te][:, cc] - mu) / sd, np.ones((te.sum(), 1))]) @ w
            aucs.append(auc(list(sc[y == 1]), list(sc[y == 0])))
        full[nombre] = {"auc": float(np.mean(aucs)), "de": float(np.std(aucs))}
        print(f"  {nombre:13} AUC {np.mean(aucs):.3f} ± {np.std(aucs):.3f}")
    null_auc = []
    cc = cols["todos"]
    for it in range(100):
        rr = random.Random(1000 + it)
        frac_pos = len([o for o in obras if any(f["obra"] == o and f["grupo"] == "maestro" and not f["par"] for f in maest)]) / len(obras)
        ob_lab = {o: rr.random() < frac_pos for o in obras}
        yp = np.array([1.0 if ob_lab[g] else 0.0 for g in grupos])
        if yp.min() == yp.max():
            continue
        pwp = np.where(yp == 1, 0.5 / yp.mean(), 0.5 / (1 - yp.mean()))
        ob = obras[:]
        random.Random(it).shuffle(ob)
        pl = {o: i % 5 for i, o in enumerate(ob)}
        sc = np.zeros(len(datos))
        for k in range(5):
            te = np.array([pl[g] == k for g in grupos])
            mu, sd = X[~te][:, cc].mean(0), X[~te][:, cc].std(0) + 1e-9
            w = logistica((X[~te][:, cc] - mu) / sd, yp[~te], 10.0, True, pwp[~te])
            sc[te] = np.hstack([(X[te][:, cc] - mu) / sd, np.ones((te.sum(), 1))]) @ w
        null_auc.append(auc(list(sc[yp == 1]), list(sc[yp == 0])))
    full["perm_p"] = (sum(a >= full["todos"]["auc"] - 1e-9 for a in null_auc) + 1) / (len(null_auc) + 1)
    full["nula_p95"] = float(np.percentile(null_auc, 95))
    print(f"  permutación por obra: p = {full['perm_p']:.3f} (nula p95 {full['nula_p95']:.2f})")
    res["corpus_frente_a_pastiches"] = full

    # ---- 4. nuestras obras con el modelo de pares (λ = 3)
    def punt(Xr, w, sd):
        return (Xr / sd) @ w
    cols_sr = cols["sin registro"]
    w_sr = ajuste_pares(D[:, cols_sr] / sd_all[cols_sr], 3.0)
    print("\nNuestras obras (modelo de pares, λ = 3; maestros sin par = los que el modelo no vio)")
    otros = [f for f in maest if not f["par"]]
    XO, XN = matriz(otros, claves, medianas), matriz(nuestras, claves, medianas)
    sal = {}
    for nombre, cc, w in (("todos", cols["todos"], w_all), ("sin registro", cols_sr, w_sr)):
        so = punt(XO[:, cc], w, sd_all[cc])
        # maestros y pastiches de los pares, cada uno con el modelo que no vio su par
        sm, sp = [], []
        for i, ((m, p), (wl, sdl)) in enumerate(zip(pares, w_loo)):
            if nombre == "todos":
                sm.append(float(punt(XM[i], wl, sdl)))
                sp.append(float(punt(XP[i], wl, sdl)))
            else:
                tr = np.delete(D, i, axis=0)[:, cc]
                sdx = tr.std(axis=0) + 1e-9
                wx = ajuste_pares(tr / sdx, 3.0)
                sm.append(float(punt(XM[i, cc], wx, sdx)))
                sp.append(float(punt(XP[i, cc], wx, sdx)))
        sn = punt(XN[:, cc], w, sd_all[cc])
        por_obra = defaultdict(list)
        for f, s in zip(nuestras, sn):
            por_obra[f["obra"]].append(float(s))
        tabla = {}
        for ob, v in sorted(por_obra.items(), key=lambda x: -np.mean(x[1])):
            s = float(np.mean(v))
            tabla[ob] = {"puntuacion": s, "n": len(v), "maestros_debajo": float(np.mean(so < s)),
                         "pastiches_debajo": float(np.mean(np.array(sp) < s))}
        sal[nombre] = {"mediana_maestros_sin_par": float(np.median(so)), "mediana_maestros_par": float(np.median(sm)),
                       "mediana_pastiches": float(np.median(sp)), "obras": tabla,
                       "maestros_sin_par_sobre_mediana_pastiche": float(np.mean(so > np.median(sp))),
                       "auc_sin_par_frente_pastiches": auc(list(so), sp)}
        print(f"  [{nombre}] mediana maestros sin par {np.median(so):+.2f}, con par (LOO) {np.median(sm):+.2f},"
              f" pastiches (LOO) {np.median(sp):+.2f}; AUC maestros sin par / pastiches {sal[nombre]['auc_sin_par_frente_pastiches']:.3f}")
        for ob, t in tabla.items():
            print(f"    {ob:24} {t['puntuacion']:+.2f}  maestros debajo {t['maestros_debajo']:.0%}"
                  f"  pastiches debajo {t['pastiches_debajo']:.0%}  ({t['n']} fragm.)")
    # medias de rasgos clave por grupo
    clave_r = [k for k, _ in pesos[:15]]
    grupos_m = {"maestros (todos)": maest, "pastiches": pasts, "nuestras": nuestras}
    medias = {g: {k: float(np.nanmedian([f["rasgos"][k] for f in fs])) for k in clave_r} for g, fs in grupos_m.items()}
    sal["medianas_rasgos"] = medias
    print("  medianas de los rasgos con más peso: maestros / pastiches / nuestras")
    for k in clave_r:
        print(f"    {k:26} {medias['maestros (todos)'][k]:.3f} / {medias['pastiches'][k]:.3f} / {medias['nuestras'][k]:.3f}")
    res["nuestras"] = sal
    (DATOS / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
