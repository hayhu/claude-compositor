"""Modelos del evaluador de banda, elegidos con validación cruzada por compositor (sin tocar la prueba).

    python -I docs/investigacion/evaluador-banda/modelos.py            # → datos/cv.json y datos/modelo.json

Este script **no lee las filas de la prueba**: `filas_entrenamiento()` las quita al cargar.

Tres clases de modelo, por familia de rasgos (`medir.FAMILIAS`), cada una con los grupos que la representan
(`medir.VALIDA`):

- **(a) banda**: cada rasgo se puntúa por su percentil en los maestros del entrenamiento, por los dos lados:
  s = log(2 · min(F, 1 − F)), 0 en la mediana del maestro y cada vez más negativo hacia los dos extremos. La
  puntuación es la media de los rasgos que separan al maestro del resto (AUC de s ≥ 0,6 en el pliegue). No se
  puede maximizar: pasarse del maestro cuesta lo mismo que quedarse corto.
- **(b) multinomial** en tres clases (maestro, menor, LLM), L2, con pesos de clase equilibrados. Si el maestro está
  entre los otros dos en un rasgo, log P(M)/P(menor) y log P(M)/P(LLM) tiran en sentidos contrarios y P(M) tiene
  un máximo interior: también es de banda en esos rasgos.
- **(c) bisagra**: (c1) el multinomial con, además de cada rasgo, sus dos bisagras respecto a la banda del maestro
  (cuánto queda por debajo de su P25 y por encima de su P75); (c2) maestro frente al resto solo con bisagras y
  pesos ≤ 0 (salir de la banda nunca sube), más un término cuadrático por rasgo (z²) con peso ≤ 0.

La puntuación de «maestro» de una pieza es logit P(M) (b, c1) o la puntuación de banda (a, c2). La combinación
de familias es la suma de sus puntuaciones estandarizadas (cada una dividida por su desviación en los maestros).
"""
from __future__ import annotations

import json
import math
import pickle
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
DATOS = AQUI / "datos"
CLASES = ["maestro", "menor", "llm"]
LAMBDAS = [1.0, 3.0, 10.0, 30.0, 100.0]


# --------------------------------------------------------------------------- datos

def cargar():
    d = json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))
    return d["familias"], {k: set(v) for k, v in d["valida"].items()}, d["filas"]


def filas_entrenamiento():
    fam, val, filas = cargar()
    man = {x["id"]: x.get("manifiesto") for x in json.loads((DATOS / "grupos.json").read_text(encoding="utf-8"))}
    filas = [f for f in filas if f["prueba"] is False]
    for f in filas:
        f["ped"] = man.get(f["id"]) == "corpus-pedagogico.toml"
    return fam, val, filas


def valida(f: dict, familia: str, val: dict) -> bool:
    return f["grupo"] != "llm" or f.get("tipo_llm") in val[familia]


def matriz(filas, claves):
    X = np.array([[np.nan if f["rasgos"].get(k) is None else f["rasgos"][k] for k in claves] for f in filas], float)
    y = np.array([CLASES.index(f["grupo"]) if f["grupo"] in CLASES else -1 for f in filas])
    return X, y


# --------------------------------------------------------------------------- preparación

class Prep:
    """Imputación por la mediana del entrenamiento, estandarización por mediana e IQR de los maestros (la escala
    de la banda) y bisagras respecto a P25–P75 de los maestros."""

    def __init__(self, X, y):
        self.med = np.nanmedian(X, 0)
        Xi = np.where(np.isnan(X), self.med, X)
        M = Xi[y == 0]
        self.c = np.median(M, 0)
        q25, q75 = np.percentile(M, 25, 0), np.percentile(M, 75, 0)
        sd = Xi.std(0)
        self.s = np.where(q75 - q25 > 1e-9, q75 - q25, np.where(sd > 1e-9, sd, 1.0))
        self.lo, self.hi = q25, q75
        self.usar = (Xi.std(0) > 1e-9)

    def z(self, X):
        Xi = np.where(np.isnan(X), self.med, X)
        return ((Xi - self.c) / self.s)[:, self.usar]

    def bisagras(self, X):
        Xi = np.where(np.isnan(X), self.med, X)
        b_lo = np.maximum(0, self.lo - Xi) / self.s
        b_hi = np.maximum(0, Xi - self.hi) / self.s
        return np.hstack([b_lo[:, self.usar], b_hi[:, self.usar]])


def pesos_clase(y, k=3):
    n = len(y)
    cuenta = np.bincount(y, minlength=k).astype(float)
    return np.array([n / (k * cuenta[c]) if cuenta[c] else 0.0 for c in y])


# --------------------------------------------------------------------------- multinomial

def softmax(Z):
    Z = Z - Z.max(1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(1, keepdims=True)


def multinomial(X, y, lam, w=None, iters=60):
    """Regresión logística multinomial con L2 (sin penalizar los interceptos), por Newton."""
    n, d = X.shape
    k = 3
    w = np.ones(n) if w is None else w
    Xb = np.hstack([np.ones((n, 1)), X])
    D = d + 1
    W = np.zeros((D, k))
    Y = np.eye(k)[y]
    pen = np.full(D, lam)
    pen[0] = 1e-6
    for _ in range(iters):
        P = softmax(Xb @ W)
        G = Xb.T @ ((P - Y) * w[:, None]) + pen[:, None] * W
        H = np.zeros((D * k, D * k))
        for a in range(k):
            for b in range(k):
                r = w * P[:, a] * ((a == b) - P[:, b])
                H[a * D:(a + 1) * D, b * D:(b + 1) * D] = (Xb * r[:, None]).T @ Xb
        H += np.diag(np.tile(pen, k)) + 1e-6 * np.eye(D * k)
        paso = np.linalg.solve(H, G.T.reshape(-1)).reshape(k, D).T
        W -= paso
        if np.abs(paso).max() < 1e-7:
            break
    return W


def predecir_multi(W, X):
    return softmax(np.hstack([np.ones((len(X), 1)), X]) @ W)


def logit_m(P):
    p = np.clip(P[:, 0], 1e-9, 1 - 1e-9)
    return np.log(p / (1 - p))


# --------------------------------------------------------------------------- binario con pesos ≤ 0

def binario_negativo(X, t, lam, w=None, iters=3000):
    """Logística maestro (t = 1) frente al resto con todos los pesos ≤ 0 (gradiente proyectado)."""
    n, d = X.shape
    w = np.ones(n) if w is None else w
    b, v = 0.0, np.zeros(d)
    lr = 1.0 / (0.25 * (w[:, None] * X ** 2).sum(0).max() + lam + 1e-9)
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(X @ v + b)))
        g = X.T @ ((p - t) * w) + lam * v
        gb = ((p - t) * w).sum()
        v = np.minimum(0.0, v - lr * g)
        b -= 0.5 * gb / (0.25 * w.sum() + 1e-9)
    return b, v


# --------------------------------------------------------------------------- banda (a)

def banda_puntos(Xtr, ytr, X):
    """log(2 · min(F, 1 − F)) de cada rasgo con la distribución de los maestros de entrenamiento."""
    M = Xtr[ytr == 0]
    med = np.nanmedian(Xtr, 0)
    M = np.where(np.isnan(M), med, M)
    Xi = np.where(np.isnan(X), med, X)
    n = len(M)
    S = np.zeros_like(Xi)
    for j in range(Xi.shape[1]):
        col = np.sort(M[:, j])
        menos = np.searchsorted(col, Xi[:, j], "left")
        mas = np.searchsorted(col, Xi[:, j], "right")
        F = (menos + mas) / 2 / n
        F = np.clip(F, 0.5 / (n + 1), 1 - 0.5 / (n + 1))
        S[:, j] = np.log(2 * np.minimum(F, 1 - F))
    return S


def auc(pos, neg):
    pos, neg = np.asarray(pos), np.asarray(neg)
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    gt = (pos[:, None] > neg[None, :]).sum() + 0.5 * (pos[:, None] == neg[None, :]).sum()
    return float(gt / (len(pos) * len(neg)))


# --------------------------------------------------------------------------- un modelo

class Modelo:
    """Un modelo de una familia: tipo ∈ {a, b, c1, c2} y su λ."""

    def __init__(self, tipo: str, lam: float = 10.0, umbral_auc: float = 0.6, k: int | None = None):
        self.tipo, self.lam, self.umbral, self.k = tipo, lam, umbral_auc, k

    def _seleccion(self, X, y):
        """Con `k`: los k/2 rasgos que mejor separan al maestro del menor y los k/2 que mejor lo separan del
        LLM (|AUC − 0,5| en el entrenamiento del pliegue), juntos."""
        d = X.shape[1]
        if not self.k:
            return np.ones(d, bool)
        med = np.nanmedian(X, 0)
        Xi = np.where(np.isnan(X), med, X)
        sel = np.zeros(d, bool)
        for otra in (1, 2):
            if not (y == otra).any():
                continue
            a = np.array([abs(auc(Xi[y == 0, j], Xi[y == otra, j]) - 0.5) for j in range(d)])
            sel[np.argsort(-a)[: max(1, self.k // 2)]] = True
        return sel

    def ajustar(self, X, y, extra=None, pesos=None):
        """`extra` multiplica los pesos de clase equilibrados; `pesos` (si se da) los sustituye."""
        self.cols = self._seleccion(X, y)
        X = X[:, self.cols]
        self.prep = Prep(X, y)
        if pesos is not None:
            w = np.asarray(pesos, float)
        else:
            w = pesos_clase(y) if extra is None else pesos_clase(y) * extra
        w = w * len(w) / w.sum()
        if self.tipo == "a":
            S = banda_puntos(X, y, X)
            self.Xtr, self.ytr = X, y
            aucs = np.array([auc(S[y == 0, j], S[y != 0, j]) for j in range(S.shape[1])])
            sel = aucs >= self.umbral
            if sel.sum() < 3:
                sel = aucs >= np.sort(aucs)[-3]
            self.sel, self.aucs = sel, aucs
            sc = S[:, sel].mean(1)
            self.escala = sc[y == 0].std() + 1e-9
        elif self.tipo == "b":
            self.W = multinomial(self.prep.z(X), y, self.lam, w)
        elif self.tipo == "c1":
            self.W = multinomial(np.hstack([self.prep.z(X), self.prep.bisagras(X)]), y, self.lam, w)
        elif self.tipo == "c2":
            Z = self.prep.z(X)
            F = np.hstack([self.prep.bisagras(X), np.minimum(Z ** 2, 25)])
            self.b, self.v = binario_negativo(F, (y == 0).astype(float), self.lam, w)
        return self

    def puntuar(self, X):
        """(puntuación de maestro, probabilidades de las tres clases o None)."""
        X = X[:, self.cols]
        if self.tipo == "a":
            S = banda_puntos(self.Xtr, self.ytr, X)
            return S[:, self.sel].mean(1) / self.escala, None
        if self.tipo == "b":
            P = predecir_multi(self.W, self.prep.z(X))
            return logit_m(P), P
        if self.tipo == "c1":
            P = predecir_multi(self.W, np.hstack([self.prep.z(X), self.prep.bisagras(X)]))
            return logit_m(P), P
        Z = self.prep.z(X)
        F = np.hstack([self.prep.bisagras(X), np.minimum(Z ** 2, 25)])
        return F @ self.v + self.b, None


# --------------------------------------------------------------------------- validación cruzada

def pares_entrenamiento(filas):
    """Pares con verdad conocida dentro del entrenamiento: maestro–menor de bueno-frente-a-simple y
    original–pastiche."""
    ids = {f["id"] for f in filas}
    bfs_p = tomllib.loads((RAIZ / "docs/investigacion/bueno-frente-a-simple/pares.toml").read_text(encoding="utf-8"))["par"]
    pm = [(p["maestro"], p["menor"]) for p in bfs_p if p["maestro"] in ids and p["menor"] in ids]
    pl = [(f["original"], f["id"]) for f in filas if f["grupo"] == "llm" and f["original"] in ids]
    return pm, pl


def peso_ped(fs, k: float):
    """Los maestros del corpus pedagógico (escritos sencillo, de la dificultad del menor) pesan k veces más."""
    return np.array([k if (f["grupo"] == "maestro" and f.get("ped")) else 1.0 for f in fs])


def cv_familia(filas, claves, tipo, lam, val, familia, kped: float = 1.0, k: int | None = None):
    fs = [f for f in filas if valida(f, familia, val)]
    X, y = matriz(fs, claves)
    ex = peso_ped(fs, kped)
    pl = np.array([f["pliegue"] for f in fs])
    punt = np.full(len(fs), np.nan)
    prob = np.full((len(fs), 3), np.nan)
    for pq in sorted(set(pl)):
        tr, te = pl != pq, pl == pq
        m = Modelo(tipo, lam, k=k).ajustar(X[tr], y[tr], ex[tr])
        s, P = m.puntuar(X[te])
        punt[te] = s
        if P is not None:
            prob[te] = P
    return {f["id"]: (float(punt[i]), None if np.isnan(prob[i]).any() else prob[i].tolist()) for i, f in enumerate(fs)}


def metricas(oof: dict, filas, pm, pl) -> dict:
    g = {f["id"]: f for f in filas}
    def s(i):
        return oof[i][0] if i in oof else None
    M = [s(f["id"]) for f in filas if f["grupo"] == "maestro" and f["id"] in oof]
    m = [s(f["id"]) for f in filas if f["grupo"] == "menor" and f["id"] in oof]
    L = [s(f["id"]) for f in filas if f["grupo"] == "llm" and f["id"] in oof]
    Mp = [s(f["id"]) for f in filas if f["grupo"] == "maestro" and f.get("ped") and f["id"] in oof]
    r = {"auc_menor": auc(M, m), "auc_menor_ped": auc(Mp, m), "auc_llm": auc(M, L) if L else float("nan")}
    ok = [s(a) > s(b) for a, b in pm if a in oof and b in oof]
    r["pares_menor"] = [int(sum(ok)), len(ok)]
    ok = [s(a) > s(b) for a, b in pl if a in oof and b in oof and s(a) != s(b)]
    r["pares_llm"] = [int(sum(ok)), len(ok)]
    # tres clases (si hay probabilidades)
    con_p = [(g[i]["grupo"], v[1]) for i, v in oof.items() if v[1] is not None]
    if con_p:
        aciertos = defaultdict(lambda: [0, 0])
        for grupo, P in con_p:
            aciertos[grupo][1] += 1
            aciertos[grupo][0] += int(CLASES[int(np.argmax(P))] == grupo)
        r["tres_clases"] = {k: v for k, v in aciertos.items()}
        r["exactitud_equilibrada"] = float(np.mean([v[0] / v[1] for v in aciertos.values()]))
    return r


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    fam, val, filas = filas_entrenamiento()
    assert all(f["prueba"] is False for f in filas)
    pm, pl = pares_entrenamiento(filas)
    print(f"entrenamiento: {len(filas)} fragmentos; pares maestro–menor {len(pm)}, original–pastiche {len(pl)}")
    res = {"familias": {}, "combinacion": {}}
    oofs = {}
    candidatos = [("a", None, 1.0, None)] + [(t, l, kp, None) for t in ("b", "c1", "c2") for l in LAMBDAS
                                             for kp in (1.0, 4.0)]
    candidatos += [(t, l, kp, k) for t in ("b", "c1") for l in (1.0, 10.0) for kp in (1.0, 4.0) for k in (4, 8, 12)]
    for familia, claves in fam.items():
        res["familias"][familia] = {}
        for tipo, lam, kped, k in candidatos:
            if k and k >= len(claves):
                continue
            oof = cv_familia(filas, claves, tipo, lam or 0.0, val, familia, kped, k)
            met = metricas(oof, [f for f in filas if valida(f, familia, val)], pm, pl)
            nombre = (tipo if lam is None else f"{tipo}-{lam:g}") + ("" if kped == 1.0 else f"-p{kped:g}") +                 (f"-k{k}" if k else "")
            res["familias"][familia][nombre] = met
            oofs[(familia, nombre)] = oof
            tc = met.get("exactitud_equilibrada")
            print(f"{familia:10} {nombre:10} AUC M–m {met['auc_menor']:.3f} ped {met['auc_menor_ped']:.3f}  M–L {met['auc_llm']:.3f}  "
                  f"pares m {met['pares_menor']}  L {met['pares_llm']}" + (f"  3cl {tc:.3f}" if tc else ""))
    # elección por familia: la media de AUC M–m y M–L (los dos frentes por igual)
    eleccion = {}
    for familia, tabla in res["familias"].items():
        def nota(k):
            v = tabla[k]
            return np.nanmean([v["auc_menor"], v["auc_llm"]])
        eleccion[familia] = max(tabla, key=nota)
    # la mejor con probabilidades (para tres clases)
    eleccion_p = {}
    for familia, tabla in res["familias"].items():
        con = [k for k in tabla if "exactitud_equilibrada" in tabla[k]]
        eleccion_p[familia] = max(con, key=lambda k: tabla[k]["exactitud_equilibrada"] + np.nanmean(
            [tabla[k]["auc_menor"], tabla[k]["auc_llm"]]))
    res["eleccion"], res["eleccion_tres_clases"] = eleccion, eleccion_p
    print("elección (AUC):", eleccion)
    print("elección (tres clases):", eleccion_p)
    # combinación de familias (fuera de pliegue): suma de puntuaciones divididas por su desviación en los maestros
    res["combinacion"] = combinaciones(filas, fam, val, oofs, eleccion, pm, pl)
    res["tres_clases"] = tres_clases_cv(filas, oofs, eleccion_p)
    (DATOS / "cv.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    final = ajustar_final(fam, val, filas, eleccion, eleccion_p, oofs)
    with open(DATOS / "modelo.pkl", "wb") as fh:
        pickle.dump(final, fh)
    print("modelo final →", DATOS / "modelo.pkl")
    return 0


AJUSTES = {"melodia": ["superficie", "bajo", "forma"], "textura": ["bajo", "capas"]}


def tres_clases_cv(filas, oofs, eleccion_p) -> dict:
    """Producto de expertos: suma de log P de las familias de cada ajuste (con pesos de clase equilibrados, las
    probabilidades a priori son iguales). Melodía: superficie, bajo y forma, LLM = pastiches de melodía.
    Textura: bajo y capas, LLM = pastiches de acompañamiento."""
    res = {}
    for ajuste, usar in AJUSTES.items():
        tipo_llm = "melodia" if ajuste == "melodia" else "acompanamiento"
        aciertos = defaultdict(lambda: [0, 0])
        for f in filas:
            if f["grupo"] == "llm" and f["tipo_llm"] != tipo_llm:
                continue
            ps = [oofs[(fa, eleccion_p[fa])].get(f["id"]) for fa in usar]
            if any(p is None or p[1] is None for p in ps):
                continue
            lp = sum(np.log(np.clip(np.array(p[1]), 1e-9, 1)) for p in ps)
            aciertos[f["grupo"]][1] += 1
            aciertos[f["grupo"]][0] += int(CLASES[int(np.argmax(lp))] == f["grupo"])
        res[ajuste] = {"por_clase": dict(aciertos),
                       "exactitud_equilibrada": float(np.mean([v[0] / v[1] for v in aciertos.values()]))}
        print("tres clases (CV)", ajuste, res[ajuste])
    return res


def ajustar_final(fam, val, filas, eleccion, eleccion_p, oofs) -> dict:
    """Cada familia con su modelo elegido, ajustado en todo el entrenamiento; la escala de combinación con las
    puntuaciones fuera de pliegue de los maestros; la banda de cada rasgo (P10–P90 de los maestros)."""
    out = {"familias": {}, "eleccion": eleccion, "eleccion_tres_clases": eleccion_p, "claves": fam,
           "valida": {k: sorted(v) for k, v in val.items()}, "banda": {}}
    for familia, claves in fam.items():
        fs = [f for f in filas if valida(f, familia, val)]
        X, y = matriz(fs, claves)
        for uso, nombre in (("puntuacion", eleccion[familia]), ("clases", eleccion_p[familia])):
            tipo, lam, kped, k = desnombrar(nombre)
            m = Modelo(tipo, lam, k=k).ajustar(X, y, peso_ped(fs, kped))
            esc = escala_maestros(oofs[(familia, nombre)], filas)
            out["familias"].setdefault(familia, {})[uso] = {"nombre": nombre, "modelo": m, "escala": esc}
        M = X[y == 0]
        for j, c in enumerate(claves):
            col = M[:, j][~np.isnan(M[:, j])]
            if len(col):
                out["banda"][c] = [float(np.percentile(col, q)) for q in (10, 25, 50, 75, 90)]
    return out


def desnombrar(nombre: str):
    partes = nombre.split("-")
    tipo = partes[0]
    lam, kped, k = 0.0, 1.0, None
    for x in partes[1:]:
        if x.startswith("p"):
            kped = float(x[1:])
        elif x.startswith("k"):
            k = int(x[1:])
        else:
            lam = float(x)
    return tipo, lam, kped, k


def escala_maestros(oof, filas):
    xs = [oof[f["id"]][0] for f in filas if f["grupo"] == "maestro" and f["id"] in oof]
    return float(np.std(xs)) + 1e-9, float(np.median(xs))


def combinar(oofs_sel: dict, filas, familias_usar: list[str]) -> dict:
    out = {}
    esc = {fa: escala_maestros(oofs_sel[fa], filas) for fa in familias_usar}
    for f in filas:
        if all(f["id"] in oofs_sel[fa] for fa in familias_usar):
            out[f["id"]] = (sum((oofs_sel[fa][f["id"]][0] - esc[fa][1]) / esc[fa][0] for fa in familias_usar), None)
    return out


def combinaciones(filas, fam, val, oofs, eleccion, pm, pl) -> dict:
    sel = {fa: oofs[(fa, eleccion[fa])] for fa in fam}
    res = {}
    grupos_fam = {"todas": list(fam), "superficie+bajo+forma": ["superficie", "bajo", "forma"],
                  "bajo+capas": ["bajo", "capas"], "sin_superficie": ["bajo", "capas", "forma"]}
    g = {f["id"]: f for f in filas}
    for nombre, usar in grupos_fam.items():
        comb = combinar(sel, filas, usar)
        M = [v[0] for i, v in comb.items() if g[i]["grupo"] == "maestro"]
        m = [v[0] for i, v in comb.items() if g[i]["grupo"] == "menor"]
        Lm = [v[0] for i, v in comb.items() if g[i]["grupo"] == "llm" and g[i]["tipo_llm"] == "melodia"]
        La = [v[0] for i, v in comb.items() if g[i]["grupo"] == "llm" and g[i]["tipo_llm"] == "acompanamiento"]
        okm = [comb[a][0] > comb[b][0] for a, b in pm if a in comb and b in comb]
        okl = [comb[a][0] > comb[b][0] for a, b in pl if a in comb and b in comb]
        res[nombre] = {"auc_menor": auc(M, m), "auc_llm_melodia": auc(M, Lm), "auc_llm_acomp": auc(M, La),
                       "pares_menor": [int(sum(okm)), len(okm)], "pares_llm": [int(sum(okl)), len(okl)]}
        print("combinación", nombre, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in res[nombre].items()})
    return res


if __name__ == "__main__":
    raise SystemExit(main())
