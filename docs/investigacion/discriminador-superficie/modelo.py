"""Aprendizaje: ¿qué separa la superficie del maestro de la de su pastiche «sin alma»?

    python -I docs/investigacion/discriminador-superficie/modelo.py      # → datos/resultados.json y tablas por pantalla

1. Rasgo a rasgo, en los pares (maestro − pastiche): proporción de pares con el signo registrado,
   prueba de signos y permutación de signos (20 000); Holm sobre H1–H12.
2. Logística condicional (L2, sin intercepto, sobre las diferencias estandarizadas), dejando un par
   fuera; precisión en pares y prueba por permutación del procedimiento entero (signos al azar).
   Y el «mejor rasgo» elegido dentro de cada pliegue (un árbol de un nivel).
3. Logística con todos los maestros del corpus frente a los pastiches (clases equilibradas),
   validación cruzada por obra (el pastiche y su original, en el mismo pliegue): AUC y precisión en pares.
4. Nuestras obras con los modelos entrenados con todo.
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

HIP = {  # rasgo, dirección registrada (+1: M > P)
    "H1": ("ct_dur", +1), "H2": ("saltos", +1), "H3": ("disonancia_acentuada_por_compas", +1),
    "H4": ("cima_en_centro", -1), "H5": ("arco_frase", -1), "H6": ("lz_complejidad", -1),
    "H7": ("entropia_duraciones", -1), "H8": ("sincopas_por_compas", +1), "H9": ("mov_contrario", +1),
    "H10": ("entropia_intervalos", -1), "H11": ("final_estable_largo", -1), "H12": ("ic_medio", +1),
}


def cargar():
    filas = json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))
    filas = [f for f in filas if f["rasgos"]]
    claves = sorted(set.intersection(*[set(f["rasgos"]) for f in filas]))
    return filas, claves


def holm(ps: dict[str, float]) -> dict[str, float]:
    orden = sorted(ps, key=ps.get)
    m = len(orden)
    res, acum = {}, 0.0
    for i, k in enumerate(orden):
        acum = max(acum, min(1.0, (m - i) * ps[k]))
        res[k] = acum
    return res


def binom_bilateral(k: int, n: int) -> float:
    if n == 0:
        return 1.0
    pk = [math.comb(n, i) / 2 ** n for i in range(n + 1)]
    obs = pk[k]
    return min(1.0, sum(p for p in pk if p <= obs + 1e-12))


def perm_signos(d: np.ndarray, rng: np.random.Generator, n: int = 20000) -> float:
    obs = abs(d.mean())
    s = rng.choice([-1.0, 1.0], size=(n, len(d)))
    null = np.abs((s * d).mean(axis=1))
    return float((np.sum(null >= obs - 1e-12) + 1) / (n + 1))


# --------------------------------------------------------------------------- logística

def logistica(X: np.ndarray, y: np.ndarray, lam: float, intercepto: bool, pesos: np.ndarray | None = None,
              iters: int = 50) -> np.ndarray:
    """Newton con L2 (sin penalizar el intercepto)."""
    n, p = X.shape
    Xb = np.hstack([X, np.ones((n, 1))]) if intercepto else X
    w = np.zeros(Xb.shape[1])
    pw = np.ones(n) if pesos is None else pesos
    reg = np.full(Xb.shape[1], lam)
    if intercepto:
        reg[-1] = 0.0
    for _ in range(iters):
        z = Xb @ w
        mu = 1 / (1 + np.exp(-np.clip(z, -30, 30)))
        g = Xb.T @ (pw * (mu - y)) + reg * w
        H = (Xb * (pw * mu * (1 - mu))[:, None]).T @ Xb + np.diag(reg) + 1e-9 * np.eye(Xb.shape[1])
        paso = np.linalg.solve(H, g)
        w -= paso
        if np.max(np.abs(paso)) < 1e-8:
            break
    return w


def ajuste_pares(D: np.ndarray, lam: float) -> np.ndarray:
    """Logística condicional: cada par aporta (d, 1) y (−d, 0); sin intercepto."""
    X = np.vstack([D, -D])
    y = np.concatenate([np.ones(len(D)), np.zeros(len(D))])
    return logistica(X, y, lam, intercepto=False)


def loo_pares(D: np.ndarray, lam: float) -> float:
    aciertos = 0
    for i in range(len(D)):
        tr = np.delete(D, i, axis=0)
        sd = tr.std(axis=0) + 1e-9          # escala de las diferencias del pliegue de entrenamiento
        w = ajuste_pares(tr / sd, lam)
        aciertos += float((D[i] / sd) @ w > 0)
    return aciertos / len(D)


def loo_mejor_rasgo(D: np.ndarray) -> tuple[float, list[int]]:
    aciertos, elegidos = 0, []
    for i in range(len(D)):
        tr = np.delete(D, i, axis=0)
        frac = np.mean(tr > 0, axis=0) - np.mean(tr < 0, axis=0)
        j = int(np.argmax(np.abs(frac)))
        elegidos.append(j)
        s = np.sign(frac[j]) * np.sign(D[i, j])
        aciertos += 1.0 if s > 0 else (0.5 if s == 0 else 0.0)
    return aciertos / len(D), elegidos


def auc(pos: list[float], neg: list[float]) -> float:
    tot = 0.0
    for a in pos:
        for b in neg:
            tot += 1.0 if a > b else 0.5 if a == b else 0.0
    return tot / max(1, len(pos) * len(neg))


# --------------------------------------------------------------------------- principal

def main() -> int:
    filas, claves = cargar()
    rng = np.random.default_rng(20261214)
    por_id = {f["id"]: f for f in filas}
    pasts = [f for f in filas if f["grupo"] == "pastiche"]
    maest = [f for f in filas if f["grupo"] == "maestro"]
    nuestras = [f for f in filas if f["grupo"] == "nuestra"]
    pares = []
    for p in pasts:
        m = next((x for x in maest if x["par"] == p["id"]), None)
        if m:
            pares.append((m, p))
    print(f"{len(maest)} maestros, {len(pasts)} pastiches, {len(pares)} pares, {len(nuestras)} fragmentos nuestros\n")
    vec = lambda f: np.array([f["rasgos"][k] for k in claves], dtype=float)  # noqa: E731
    D = np.array([vec(m) - vec(p) for m, p in pares])
    res: dict = {"n_pares": len(pares), "n_maestros": len(maest), "rasgos": claves}

    # ---- 1. rasgo a rasgo
    uni = {}
    for j, k in enumerate(claves):
        d = D[:, j]
        pos, neg = int(np.sum(d > 1e-12)), int(np.sum(d < -1e-12))
        uni[k] = {"M>P": pos, "M<P": neg, "empates": len(d) - pos - neg,
                  "p_signos": binom_bilateral(min(pos, neg), pos + neg) if pos + neg else 1.0,
                  "p_perm": perm_signos(d, rng),
                  "media_M": float(np.mean([m["rasgos"][k] for m, _ in pares])),
                  "media_P": float(np.mean([p["rasgos"][k] for _, p in pares])),
                  "d_tipificada": float(d.mean() / (d.std(ddof=1) + 1e-12))}
    ph = holm({h: uni[k]["p_perm"] for h, (k, _) in HIP.items()})
    print("Hipótesis registradas (pares; p por permutación de signos; Holm sobre 12)")
    print(f"{'':4} {'rasgo':34} {'dir':>3} {'M>P':>4} {'M<P':>4} {'p':>7} {'Holm':>6}  media M / P")
    hip_res = {}
    for h, (k, dr) in HIP.items():
        u = uni[k]
        ok = (u["M>P"] > u["M<P"]) == (dr > 0)
        hip_res[h] = {"rasgo": k, "direccion": dr, **u, "p_holm": ph[h], "en_la_direccion": ok}
        print(f"{h:4} {k:34} {'+' if dr > 0 else '−':>3} {u['M>P']:4d} {u['M<P']:4d} {u['p_perm']:7.4f} {ph[h]:6.3f}"
              f"  {u['media_M']:.3f} / {u['media_P']:.3f}{'' if ok else '  (dirección contraria)'}")
    res["hipotesis"] = hip_res
    print("\nExploratorio: los 15 rasgos más consistentes en los pares (sin corrección)")
    orden = sorted(claves, key=lambda k: uni[k]["p_perm"])
    for k in orden[:15]:
        u = uni[k]
        print(f"  {k:34} M>P {u['M>P']:2d}  M<P {u['M<P']:2d}  p {u['p_perm']:.4f}  d {u['d_tipificada']:+.2f}"
              f"  M {u['media_M']:.3f}  P {u['media_P']:.3f}")
    # Holm sobre todos (exploratorio)
    ph_all = holm({k: uni[k]["p_perm"] for k in claves})
    for k in claves:
        uni[k]["p_holm_todos"] = ph_all[k]
    res["univariante"] = uni

    # ---- 2. logística condicional
    print("\nLogística condicional, dejando un par fuera (precisión en pares)")
    idx12 = [claves.index(k) for k, _ in HIP.values()]
    cond = {}
    for nombre, cols in (("H1–H12", idx12), ("todos", list(range(len(claves))))):
        for lam in (0.3, 1.0, 3.0, 10.0):
            acc = loo_pares(D[:, cols], lam)
            cond[f"{nombre}|{lam}"] = acc
            print(f"  {nombre:7} λ={lam:<5} {acc:.3f}  ({round(acc * len(D))}/{len(D)})")
    acc_best, eleg = loo_mejor_rasgo(D)
    cond["mejor_rasgo"] = acc_best
    print(f"  un solo rasgo elegido en cada pliegue: {acc_best:.3f}; elegido: "
          f"{sorted(set(claves[j] for j in eleg))}")
    # permutación del procedimiento (todos, λ = 3)
    n_perm = 300
    obs = cond["todos|3.0"]
    obs12 = cond["H1–H12|3.0"]
    null, null12, nullb = [], [], []
    for _ in range(n_perm):
        s = rng.choice([-1.0, 1.0], size=(len(D), 1))
        Dp = D * s
        null.append(loo_pares(Dp, 3.0))
        null12.append(loo_pares(Dp[:, idx12], 3.0))
        nullb.append(loo_mejor_rasgo(Dp)[0])
    p_all = (sum(x >= obs - 1e-9 for x in null) + 1) / (n_perm + 1)
    p_12 = (sum(x >= obs12 - 1e-9 for x in null12) + 1) / (n_perm + 1)
    p_b = (sum(x >= acc_best - 1e-9 for x in nullb) + 1) / (n_perm + 1)
    print(f"  permutación ({n_perm}): todos λ=3 p = {p_all:.3f} (nula media {np.mean(null):.2f}, p95 "
          f"{np.percentile(null, 95):.2f}); H1–H12 p = {p_12:.3f}; mejor rasgo p = {p_b:.3f} (p95 {np.percentile(nullb, 95):.2f})")
    cond.update({"p_perm_todos": p_all, "p_perm_H": p_12, "p_perm_mejor": p_b,
                 "nula_p95_todos": float(np.percentile(null, 95)), "nula_p95_mejor": float(np.percentile(nullb, 95))})
    sd_all = D.std(axis=0) + 1e-9
    w_all = ajuste_pares(D / sd_all, 3.0)
    print("  pesos (todos los pares, λ = 3), los 12 mayores:")
    pesos = sorted(zip(claves, w_all), key=lambda x: -abs(x[1]))
    for k, w in pesos[:12]:
        print(f"    {k:34} {w:+.3f}  ({'maestro' if w > 0 else 'pastiche'} más alto)")
    cond["pesos"] = {k: float(w) for k, w in pesos}
    # estabilidad: frecuencia del signo de cada peso en los pliegues LOO
    signos = defaultdict(list)
    for i in range(len(D)):
        tr = np.delete(D, i, axis=0)
        sd = tr.std(axis=0) + 1e-9
        w = ajuste_pares(tr / sd, 3.0)
        for k, x in zip(claves, w):
            signos[k].append(x)
    cond["estabilidad"] = {k: float(np.mean(np.sign(v) == np.sign(np.mean(v)))) for k, v in signos.items()}
    res["condicional"] = cond

    # ---- 3. todos los maestros frente a los pastiches
    print("\nLogística maestros del corpus frente a pastiches (CV por obra, 5 pliegues × 20)")
    datos = maest + pasts
    X = np.array([vec(f) for f in datos])
    y = np.array([1.0 if f["grupo"] == "maestro" else 0.0 for f in datos])
    grupos = [f["obra"] for f in datos]
    obras = sorted(set(grupos))
    pw = np.where(y == 1, 0.5 / y.mean(), 0.5 / (1 - y.mean()))
    full = {}
    for nombre, cols in (("H1–H12", idx12), ("todos", list(range(len(claves))))):
        for lam in (1.0, 10.0):
            aucs, accp = [], []
            puntos = defaultdict(list)
            for rep in range(20):
                r2 = random.Random(rep)
                ob = obras[:]
                r2.shuffle(ob)
                pl = {o: i % 5 for i, o in enumerate(ob)}
                sc = np.zeros(len(datos))
                for k in range(5):
                    te = np.array([pl[g] == k for g in grupos])
                    mu, sd = X[~te][:, cols].mean(0), X[~te][:, cols].std(0) + 1e-9
                    w = logistica((X[~te][:, cols] - mu) / sd, y[~te], lam, True, pw[~te])
                    sc[te] = np.hstack([(X[te][:, cols] - mu) / sd, np.ones((te.sum(), 1))]) @ w
                aucs.append(auc(list(sc[y == 1]), list(sc[y == 0])))
                pos = {f["id"]: s for f, s in zip(datos, sc)}
                accp.append(np.mean([pos[m["id"]] > pos[p["id"]] for m, p in pares]))
                for f, s in zip(datos, sc):
                    puntos[f["id"]].append(s)
            full[f"{nombre}|{lam}"] = {"auc": float(np.mean(aucs)), "auc_de": float(np.std(aucs)),
                                       "pares": float(np.mean(accp))}
            print(f"  {nombre:7} λ={lam:<4} AUC {np.mean(aucs):.3f} ± {np.std(aucs):.3f}; precisión en pares {np.mean(accp):.3f}")
            if nombre == "todos" and lam == 10.0:
                cv_scores = {k: float(np.mean(v)) for k, v in puntos.items()}
    # permutación: etiquetas barajadas por obra (todos, λ = 10), 100 veces, 1 repetición de CV
    null_auc = []
    for it in range(100):
        r2 = random.Random(1000 + it)
        # baraja el papel maestro/pastiche dentro de cada obra con pastiche y entre obras sin pastiche
        yp = y.copy()
        idx = list(range(len(datos)))
        r2.shuffle(idx)
        yp = y[idx]
        ob = obras[:]
        r2.shuffle(ob)
        pl = {o: i % 5 for i, o in enumerate(ob)}
        sc = np.zeros(len(datos))
        pwp = np.where(yp == 1, 0.5 / yp.mean(), 0.5 / (1 - yp.mean()))
        for k in range(5):
            te = np.array([pl[g] == k for g in grupos])
            mu, sd = X[~te].mean(0), X[~te].std(0) + 1e-9
            w = logistica((X[~te] - mu) / sd, yp[~te], 10.0, True, pwp[~te])
            sc[te] = np.hstack([(X[te] - mu) / sd, np.ones((te.sum(), 1))]) @ w
        null_auc.append(auc(list(sc[yp == 1]), list(sc[yp == 0])))
    p_auc = (sum(a >= full["todos|10.0"]["auc"] for a in null_auc) + 1) / 101
    full["p_perm_auc"] = p_auc
    full["nula_auc_p95"] = float(np.percentile(null_auc, 95))
    print(f"  permutación de etiquetas (100): p = {p_auc:.3f} (AUC nula p95 {np.percentile(null_auc, 95):.2f})")
    mu, sd = X.mean(0), X.std(0) + 1e-9
    w_full = logistica((X - mu) / sd, y, 10.0, True, pw)
    pf = sorted(zip(claves, w_full[:-1]), key=lambda x: -abs(x[1]))
    print("  pesos (todo, λ = 10), los 12 mayores:")
    for k, w in pf[:12]:
        print(f"    {k:34} {w:+.3f}  ({'maestro' if w > 0 else 'pastiche'} más alto)")
    full["pesos"] = {k: float(w) for k, w in pf}
    res["completo"] = full

    # ---- 4. nuestras obras
    print("\nNuestras obras (modelo completo, todos los rasgos, λ = 10, entrenado con todo)")
    m_sc = [cv_scores[f["id"]] for f in maest]
    p_sc = [cv_scores[f["id"]] for f in pasts]
    def pct(x, ref):
        return 100 * sum(1 for r in ref if r < x) / len(ref)
    nos = {}
    obra_sc = defaultdict(list)
    for f in nuestras:
        s = float(np.hstack([(vec(f) - mu) / sd, [1.0]]) @ w_full)
        obra_sc[f["obra"]].append(s)
        nos[f["id"]] = s
    # proyección sobre el eje de los pares
    eje = lambda f: float((vec(f) / sd_all) @ w_all)  # noqa: E731
    eje_m = [eje(m) for m, _ in pares]
    eje_p = [eje(p) for _, p in pares]
    print(f"  puntuación CV: maestros mediana {statistics.median(m_sc):+.2f}; pastiches mediana {statistics.median(p_sc):+.2f}")
    print(f"  {'obra':24} {'n':>2} {'punt.':>6} {'P(maestro)':>10} {'pct. maestros':>13} {'pct. pastiches':>14} {'eje pares':>9}")
    res_nos = {}
    for o, ss in obra_sc.items():
        s = statistics.mean(ss)
        ej = statistics.mean(eje(f) for f in nuestras if f["obra"] == o)
        res_nos[o] = {"n": len(ss), "puntuacion": s, "p_maestro": 1 / (1 + math.exp(-s)),
                      "pct_maestros": pct(s, m_sc), "pct_pastiches": pct(s, p_sc), "eje_pares": ej,
                      "pct_eje_maestros": pct(ej, eje_m), "pct_eje_pastiches": pct(ej, eje_p)}
        print(f"  {o:24} {len(ss):2d} {s:+6.2f} {1 / (1 + math.exp(-s)):10.2f} {pct(s, m_sc):12.0f}% {pct(s, p_sc):13.0f}% {ej:+9.2f}")
    allnos = list(nos.values())
    print(f"  todas: mediana {statistics.median(allnos):+.2f}; por debajo de la mediana de los maestros: "
          f"{sum(1 for x in allnos if x < statistics.median(m_sc))}/{len(allnos)}; por encima de la de los pastiches: "
          f"{sum(1 for x in allnos if x > statistics.median(p_sc))}/{len(allnos)}")
    print(f"  eje de los pares: maestros mediana {statistics.median(eje_m):+.2f}, pastiches {statistics.median(eje_p):+.2f}, "
          f"nuestras {statistics.median([eje(f) for f in nuestras]):+.2f}")
    res["nuestras"] = res_nos
    res["nuestras_fragmentos"] = nos
    res["referencias"] = {"maestros_cv_mediana": statistics.median(m_sc), "pastiches_cv_mediana": statistics.median(p_sc),
                          "eje_maestros_mediana": statistics.median(eje_m), "eje_pastiches_mediana": statistics.median(eje_p)}
    # rasgos clave en los tres grupos (medianas)
    print("\nMedianas por grupo (pares maestro / pastiche / nuestras / todos los maestros)")
    clave_r = [k for k, _ in pesos[:8]] + [k for k in orden[:8] if k not in [x for x, _ in pesos[:8]]]
    grupos_med = {}
    for k in clave_r:
        a = statistics.median(m["rasgos"][k] for m, _ in pares)
        b = statistics.median(p["rasgos"][k] for _, p in pares)
        c = statistics.median(f["rasgos"][k] for f in nuestras)
        d = statistics.median(f["rasgos"][k] for f in maest)
        grupos_med[k] = [a, b, c, d]
        print(f"  {k:34} {a:8.3f} {b:8.3f} {c:8.3f} {d:8.3f}")
    res["medianas"] = grupos_med
    (DATOS / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
