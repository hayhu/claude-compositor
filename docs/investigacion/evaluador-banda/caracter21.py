"""Evaluador v2.1: las bandas y el modelo condicionados por el carácter (o por otra división del corpus).

    python -I docs/investigacion/evaluador-banda/caracter21.py cv          # → datos/cv21.json (solo entrenamiento)
    python -I docs/investigacion/evaluador-banda/caracter21.py final       # → datos/modelo21.json y el congelado

Por qué: con las bandas globales, el propio Scherzo op. 69 de Beethoven cae fuera de la banda en ~13 rasgos
(metodo-2-1.md, §4). En lo rápido, el maestro sorprende menos nota a nota que el menor; la banda global mezcla
caracteres que se comportan distinto.

**Esta parte no lee la prueba**: se elige con la misma validación cruzada por compositor que la v2 (5 pliegues de
`datos/pliegues.json`), con las mismas sondas de sobrerrepetición dentro del pliegue (guardia de la v2: sondas
como «menor» en superficie y forma, peso 1, recorte a P1–P99) y los mismos hiperparámetros por familia que eligió
la v2 (`cv.json`), para medir solo el efecto del condicionamiento.

Divisiones (el grupo de cada fila):
- `global`: una sola (la v2);
- `caracter`: lento, moderado y rápido (`caracter` de corpus.toml y corpus-pedagogico.toml);
- `rapido`: rápido frente al resto; `lento`: lento frente al resto;
- `metro`: compuesto (pulso con puntillo) frente a simple.

Variantes del modelo, por familia:
- `G`: la v2 (preparación global, escala global);
- `Ge`: la v2, con la escala z de cada grupo (0 = maestro típico de su carácter);
- `C`: preparación por grupo (cada rasgo centrado en la mediana de los maestros de su grupo y dividido por su
  rango intercuartílico; bisagras respecto a P25–P75 de los maestros del grupo; recorte P1–P99 del grupo) y un
  solo multinomial para todos: el modelo aprende desviaciones respecto al maestro de su carácter;
- `Cs`: C con el centro y la escala de cada grupo encogidos hacia los globales (n / (n + 30));
- `Cd`: C más un intercepto por grupo (interacción grupo × clase);
- `Gd`: la v2 más un intercepto por grupo;
- `S`: un multinomial por grupo (preparación del grupo), con las filas de otros grupos a peso 0,25.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import modelos as MO  # noqa: E402

DATOS = AQUI / "datos"
RAIZ = AQUI.parents[2]
CLASES = MO.CLASES
FAMS_AUG = {"superficie", "forma"}     # guardia de la v2 («melodia y forma», w = 1, λ = 0)
W_AUG = 1.0
MIN_GRUPO = 8                          # maestros mínimos para dar parámetros propios a un grupo
W_OTROS = 0.25
VARIANTES = ["G", "Ge", "C", "Cs", "Cd", "Gd", "S"]
K_ENCOGER = 30                         # Cs: centro y escala del grupo encogidos hacia los globales, n / (n + 30)
DIVISIONES = ["global", "caracter", "rapido", "lento", "metro"]
T4, T3, T2 = ["superficie", "bajo", "capas", "forma"], ["superficie", "bajo", "forma"], ["bajo", "capas"]


# --------------------------------------------------------------------------- grupos

def _pulsos() -> dict:
    return {x["id"]: str(x.get("pulso", "4")) for x in json.loads((DATOS / "grupos.json").read_text(encoding="utf-8"))}


PULSO = _pulsos()


def grupo_de(f: dict, division: str) -> str:
    car = f.get("caracter") or "moderado"
    if division == "global":
        return "todo"
    if division == "caracter":
        return car
    if division == "rapido":
        return "rapido" if car == "rapido" else "resto"
    if division == "lento":
        return "lento" if car == "lento" else "resto"
    if division == "metro":
        return "compuesto" if PULSO.get(f["id"], "4").endswith(".") else "simple"
    raise ValueError(division)


# --------------------------------------------------------------------------- preparación por grupo

class PrepC:
    """Como `modelos.Prep`, pero con centro, escala y bisagras de los maestros de cada grupo (los grupos con
    menos de MIN_GRUPO maestros usan los globales)."""

    def __init__(self, X, y, g, por_grupo: bool = True, encoger: float = 0.0):
        self.med = np.nanmedian(X, 0)
        Xi = np.where(np.isnan(X), self.med, X)
        self.usar = Xi.std(0) > 1e-9
        self.par = {"*": self._par(Xi[y == 0], Xi)}
        if por_grupo:
            for gr in sorted(set(g)):
                Mg = Xi[(y == 0) & (g == gr)]
                if len(Mg) >= MIN_GRUPO:
                    p = self._par(Mg, Xi[g == gr], base=self.par["*"])
                    if encoger:
                        a = len(Mg) / (len(Mg) + encoger)
                        p = {k: self.par["*"][k] + a * (v - self.par["*"][k]) for k, v in p.items()}
                    self.par[gr] = p

    @staticmethod
    def _par(M, Xall, base=None):
        c = np.median(M, 0)
        q25, q75 = np.percentile(M, 25, 0), np.percentile(M, 75, 0)
        sd = Xall.std(0)
        if base is None:
            s = np.where(q75 - q25 > 1e-9, q75 - q25, np.where(sd > 1e-9, sd, 1.0))
        else:   # un grupo pequeño con IQR nulo hereda la escala global
            s = np.where(q75 - q25 > 1e-9, q75 - q25, base["s"])
        return {"c": c, "s": s, "lo": q25, "hi": q75}

    def _filas(self, g):
        claves = [gr if gr in self.par else "*" for gr in g]
        return {k: np.array([self.par[c][k] for c in claves]) for k in ("c", "s", "lo", "hi")}

    def z(self, X, g):
        Xi = np.where(np.isnan(X), self.med, X)
        p = self._filas(g)
        return ((Xi - p["c"]) / p["s"])[:, self.usar]

    def bisagras(self, X, g):
        Xi = np.where(np.isnan(X), self.med, X)
        p = self._filas(g)
        return np.hstack([(np.maximum(0, p["lo"] - Xi) / p["s"])[:, self.usar],
                          (np.maximum(0, Xi - p["hi"]) / p["s"])[:, self.usar]])


def recorte_par(X, g, y=None, por_grupo=True):
    """P1–P99 de todas las filas (global y, si se pide, de cada grupo)."""
    out = {"*": (np.nanpercentile(X, 1, 0), np.nanpercentile(X, 99, 0))}
    if por_grupo:
        for gr in sorted(set(g)):
            Xg = X[g == gr]
            if len(Xg) >= 2 * MIN_GRUPO:
                out[gr] = (np.nanpercentile(Xg, 1, 0), np.nanpercentile(Xg, 99, 0))
    return out


def recortar(X, g, rc):
    lo = np.array([rc.get(gr, rc["*"])[0] for gr in g])
    hi = np.array([rc.get(gr, rc["*"])[1] for gr in g])
    return np.where(np.isnan(X), X, np.clip(X, lo, hi))


# --------------------------------------------------------------------------- un modelo

class ModeloC:
    def __init__(self, nombre: str, variante: str, grupos: list[str]):
        self.tipo, self.lam, _, self.k = MO.desnombrar(nombre)
        self.variante = variante
        self.grupos = grupos

    def _dummies(self, g):
        return np.array([[float(gr == x) for x in self.grupos[1:]] for gr in g]).reshape(len(g), -1)

    def _feat(self, X, g, prep):
        Z = prep.z(X, g)
        F = [Z]
        if self.tipo == "c1":
            F.append(prep.bisagras(X, g))
        if self.variante in ("Cd", "Gd"):
            F.append(self._dummies(g))
        return np.hstack(F)

    def ajustar(self, X, y, g, w):
        self.cols = MO.Modelo(self.tipo, self.lam, k=self.k)._seleccion(X, y)
        X = X[:, self.cols]
        por_grupo = self.variante in ("C", "Cs", "Cd", "S")
        self.prep = PrepC(X, y, g, por_grupo, K_ENCOGER if self.variante == "Cs" else 0.0)
        self.rc = None
        w = np.asarray(w, float)
        if self.variante == "S":
            self.W = {}
            for gr in self.grupos:
                wg = w * np.where(g == gr, 1.0, W_OTROS)
                wg = wg * len(wg) / wg.sum()
                self.W[gr] = MO.multinomial(self._feat(X, g, self.prep), y, self.lam, wg)
        else:
            w = w * len(w) / w.sum()
            self.W = MO.multinomial(self._feat(X, g, self.prep), y, self.lam, w)
        return self

    def puntuar(self, X, g):
        X = X[:, self.cols]
        F = self._feat(X, g, self.prep)
        if self.variante == "S":
            P = np.vstack([MO.predecir_multi(self.W[gr if gr in self.W else self.grupos[0]], F[i:i + 1])
                           for i, gr in enumerate(g)])
        else:
            P = MO.predecir_multi(self.W, F)
        return MO.logit_m(P), P


# --------------------------------------------------------------------------- datos

def datos():
    fam, val, filas = MO.filas_entrenamiento()
    sd = json.loads((DATOS / "sondas.json").read_text(encoding="utf-8"))
    g = {f["id"]: f for f in filas}
    for s in sd:
        o = g.get(s["id"])
        if o:
            s["caracter"] = o["caracter"]
            s["tipo_llm"] = o["tipo_llm"]
    sd = [s for s in sd if s["id"] in g]
    return fam, val, filas, sd


def pesos(fs, kped, y, n_sondas):
    w = MO.pesos_clase(y[: len(fs)]) * MO.peso_ped(fs, kped)
    wm = float(np.mean(w[y[: len(fs)] == 1])) if (y[: len(fs)] == 1).any() else 1.0
    return np.concatenate([w, np.full(n_sondas, W_AUG * wm)])


def ajustar_familia(fa, claves, nombre, variante, division, fs_tr, ss_tr):
    """Ajusta un modelo de la familia con filas reales y sondas (como «menor»)."""
    tipo, lam, kped, k = MO.desnombrar(nombre)
    X, y = MO.matriz(fs_tr, claves)
    g = np.array([grupo_de(f, division) for f in fs_tr])
    usa_s = fa in FAMS_AUG and len(ss_tr)
    if usa_s:
        Xs, _ = MO.matriz(ss_tr, claves)
        gs = np.array([grupo_de(s, division) for s in ss_tr])
        Xa, ya, ga = np.vstack([X, Xs]), np.concatenate([y, np.ones(len(ss_tr), int)]), np.concatenate([g, gs])
    else:
        Xa, ya, ga = X, y, g
    w = pesos(fs_tr, kped, ya, len(ya) - len(fs_tr))
    grupos = sorted(set(g))
    m = ModeloC(nombre, variante, grupos).ajustar(Xa, ya, ga, w)
    m.rc = recorte_par(X, g, por_grupo=variante in ("C", "Cs", "Cd", "S"))
    return m


def puntuar_filas(m, filas, claves, division):
    X, _ = MO.matriz(filas, claves)
    g = np.array([grupo_de(f, division) for f in filas])
    Xr = recortar(X, g, m.rc) if m.rc else X
    return m.puntuar(Xr, g)


# --------------------------------------------------------------------------- validación cruzada

def cv(variante: str, division: str, fam, val, filas, sd, eleccion) -> dict:
    """Fuera de pliegue: logit de P(maestro) del modelo de puntuación y log P del de clases, para las filas y las
    sondas (cada sonda con el modelo que no vio su pieza)."""
    oof = defaultdict(dict)       # fa → id → logit
    oofp = defaultdict(dict)      # fa → id → logP (3)
    oofs = defaultdict(dict)      # fa → (id, tipo) → logit
    gd = {f["id"]: f for f in filas}
    for fa, claves in fam.items():
        fs = [f for f in filas if MO.valida(f, fa, val)]
        ss = [s for s in sd if MO.valida(gd[s["id"]], fa, val)]
        pl = np.array([f["pliegue"] for f in fs])
        pls = np.array([s["pliegue"] for s in ss])
        for uso in ("puntuacion", "clases"):
            nombre = eleccion[uso][fa]
            for pq in sorted(set(pl)):
                tr = [f for f, p in zip(fs, pl) if p != pq]
                te = [f for f, p in zip(fs, pl) if p == pq]
                s_tr = [s for s, p in zip(ss, pls) if p != pq]
                s_te = [s for s, p in zip(ss, pls) if p == pq]
                m = ajustar_familia(fa, claves, nombre, variante, division, tr, s_tr)
                lg, P = puntuar_filas(m, te, claves, division)
                for f, a, p in zip(te, lg, P):
                    if uso == "puntuacion":
                        oof[fa][f["id"]] = float(a)
                    else:
                        oofp[fa][f["id"]] = np.log(np.clip(p, 1e-9, 1)).tolist()
                if uso == "puntuacion" and s_te:
                    lg2, _ = puntuar_filas(m, s_te, claves, division)
                    for s, a in zip(s_te, lg2):
                        oofs[fa][(s["id"], s["tipo"])] = float(a)
    return {"oof": oof, "oofp": oofp, "oofs": oofs}


def escalas(oof, filas, division, por_grupo: bool) -> dict:
    """(mediana, desviación) de las puntuaciones fuera de pliegue de los maestros, por familia y grupo."""
    gd = {f["id"]: f for f in filas}
    out = {}
    for fa, d in oof.items():
        M = [(grupo_de(gd[i], division), v) for i, v in d.items() if gd[i]["grupo"] == "maestro"]
        todos = np.array([v for _, v in M])
        out[fa] = {"*": (float(np.median(todos)), float(np.std(todos)) + 1e-9)}
        if por_grupo:
            for gr in sorted({x for x, _ in M}):
                v = np.array([b for a, b in M if a == gr])
                if len(v) >= MIN_GRUPO:
                    out[fa][gr] = (float(np.median(v)), float(np.std(v)) + 1e-9)
    return out


def zeta(esc, fa, gr, v):
    m, s = esc[fa].get(gr, esc[fa]["*"])
    return (v - m) / s


def metricas(res, variante, division, fam, filas, sd, pm, pl) -> dict:
    gd = {f["id"]: f for f in filas}
    esc = escalas(res["oof"], filas, division, variante != "G")
    zt = defaultdict(dict)
    for fa, d in res["oof"].items():
        for i, v in d.items():
            zt[i][fa] = zeta(esc, fa, grupo_de(gd[i], division), v)

    def comb(tab, i, fams):
        return sum(tab[i][f] for f in fams) if i in tab and all(f in tab[i] for f in fams) else None

    def grupo_ids(gr, tipo_llm=None):
        return [i for i in zt if gd[i]["grupo"] == gr and (tipo_llm is None or gd[i]["tipo_llm"] == tipo_llm)]
    Mi, mi = grupo_ids("maestro"), grupo_ids("menor")
    Lm, La = grupo_ids("llm", "melodia"), grupo_ids("llm", "acompanamiento")
    r = {"auc_menor": MO.auc([comb(zt, i, T4) for i in Mi], [comb(zt, i, T4) for i in mi]),
         "auc_menor_melodia": MO.auc([comb(zt, i, T3) for i in Mi], [comb(zt, i, T3) for i in mi]),
         "auc_menor_textura": MO.auc([comb(zt, i, T2) for i in Mi], [comb(zt, i, T2) for i in mi]),
         "auc_llm_mel": MO.auc([comb(zt, i, T3) for i in Mi], [comb(zt, i, T3) for i in Lm]),
         "auc_llm_ac": MO.auc([comb(zt, i, T2) for i in Mi], [comb(zt, i, T2) for i in La])}
    # dentro de cada carácter (maestro frente a menor del mismo carácter), media ponderada por pares
    num = den = 0.0
    for car in ("lento", "moderado", "rapido"):
        a = [comb(zt, i, T4) for i in Mi if gd[i]["caracter"] == car]
        b = [comb(zt, i, T4) for i in mi if gd[i]["caracter"] == car]
        if len(a) and len(b):
            num += MO.auc(a, b) * len(a) * len(b)
            den += len(a) * len(b)
    r["auc_menor_mismo_caracter"] = num / den if den else float("nan")
    r["auc_familia"] = {fa: MO.auc([zt[i][fa] for i in Mi if fa in zt[i]], [zt[i][fa] for i in mi if fa in zt[i]])
                        for fa in fam}
    r["pares_menor"] = [int(sum(comb(zt, a, T4) > comb(zt, b, T4) for a, b in pm)), len(pm)]
    okl = []
    for a, b in pl:
        aj = T3 if gd[b]["tipo_llm"] == "melodia" else T2
        if comb(zt, a, aj) is not None and comb(zt, b, aj) is not None:
            okl.append(comb(zt, a, aj) > comb(zt, b, aj))
    r["pares_llm"] = [int(sum(okl)), len(okl)]
    # sondas: bajan respecto a su pieza (melodía)
    zs = defaultdict(dict)
    for fa, d in res["oofs"].items():
        for key, v in d.items():
            zs[key][fa] = zeta(esc, fa, grupo_de(gd[key[0]], division), v)
    baja = [comb(zs, key, T3) < comb(zt, key[0], T3) for key in zs
            if comb(zs, key, T3) is not None and comb(zt, key[0], T3) is not None]
    r["sondas_bajan"] = [int(sum(baja)), len(baja)]
    # tres clases, producto de expertos
    for aj, fams, tipo_llm in (("melodia", T3, "melodia"), ("textura", T2, "acompanamiento")):
        cu = {c: [0, 0] for c in CLASES}
        for i, f in gd.items():
            if f["grupo"] == "llm" and f["tipo_llm"] != tipo_llm:
                continue
            if not all(i in res["oofp"][fa] for fa in fams):
                continue
            lp = sum(np.array(res["oofp"][fa][i]) for fa in fams)
            cu[f["grupo"]][1] += 1
            cu[f["grupo"]][0] += int(CLASES[int(np.argmax(lp))] == f["grupo"])
        r[f"tres_clases_{aj}"] = float(np.mean([v[0] / v[1] for v in cu.values() if v[1]]))
        r[f"tres_clases_{aj}_detalle"] = cu
    # cuántos rasgos de los maestros caen fuera de su banda P10–P90 (bandas del pliegue)
    # la frontera con el menor, dentro de cada carácter: el AUC global mezcla el carácter (casi no hay menores
    # lentos) con la calidad
    r["nota"] = float(np.mean([r["auc_menor_mismo_caracter"], r["auc_llm_mel"], r["auc_llm_ac"], r["tres_clases_melodia"],
                               r["tres_clases_textura"]]))
    r["escala"] = {fa: {k: list(v) for k, v in d.items()} for fa, d in esc.items()}
    return r


def fuera_banda_cv(fam, filas, division) -> dict:
    """Rasgos de cada maestro fuera de P10–P90 de los maestros de su grupo (bandas del pliegue que no lo ve)."""
    claves = sorted({c for cl in fam.values() for c in cl})
    X, y = MO.matriz(filas, claves)
    g = np.array([grupo_de(f, division) for f in filas])
    pl = np.array([f["pliegue"] for f in filas])
    cuenta = []
    for pq in sorted(set(pl)):
        tr = pl != pq
        bandas = {}
        for gr in set(g):
            Mg = X[tr & (y == 0) & (g == gr)]
            if len(Mg) < MIN_GRUPO:
                Mg = X[tr & (y == 0)]
            bandas[gr] = (np.nanpercentile(Mg, 10, 0), np.nanpercentile(Mg, 90, 0))
        for i in np.where((pl == pq) & (y == 0))[0]:
            lo, hi = bandas[g[i]]
            x = X[i]
            cuenta.append(int(np.nansum((x < lo - 1e-12) | (x > hi + 1e-12))))
    return {"media": float(np.mean(cuenta)), "mediana": float(np.median(cuenta)), "n_rasgos": len(claves)}


def main_cv() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    fam, val, filas, sd = datos()
    assert all(f["prueba"] is False for f in filas)
    cvv2 = json.loads((DATOS / "cv.json").read_text(encoding="utf-8"))
    eleccion = {"puntuacion": cvv2["eleccion"], "clases": cvv2["eleccion_tres_clases"]}
    pm, pl = MO.pares_entrenamiento(filas)
    tabla = {}
    for division in DIVISIONES:
        for variante in VARIANTES:
            if division == "global" and variante != "G":
                continue
            if division != "global" and variante == "G":
                continue
            res = cv(variante, division, fam, val, filas, sd, eleccion)
            r = metricas(res, variante, division, fam, filas, sd, pm, pl)
            clave = f"{division}/{variante}"
            tabla[clave] = r
            print(f"{clave:16} nota {r['nota']:.3f}  AUC M–m {r['auc_menor']:.3f} (mismo car. "
                  f"{r['auc_menor_mismo_caracter']:.3f}; tex {r['auc_menor_textura']:.3f})  M–Lmel {r['auc_llm_mel']:.3f}  "
                  f"M–Lac {r['auc_llm_ac']:.3f}  pares m {r['pares_menor']}  L {r['pares_llm']}  sondas "
                  f"{r['sondas_bajan']}  3cl {r['tres_clases_melodia']:.3f}/{r['tres_clases_textura']:.3f}  fam "
                  + " ".join(f"{k[:3]} {v:.2f}" for k, v in r["auc_familia"].items()), flush=True)
    bandas = {d: fuera_banda_cv(fam, filas, d) for d in DIVISIONES}
    for d, v in bandas.items():
        print(f"rasgos fuera de P10–P90 de su grupo (maestros, CV), {d:9}: media {v['media']:.1f}, mediana "
              f"{v['mediana']:.0f} de {v['n_rasgos']}")
    base = tabla["global/G"]
    ok = {k: v for k, v in tabla.items()
          if v["sondas_bajan"][0] >= 0.9 * v["sondas_bajan"][1]
          and v["auc_llm_mel"] >= base["auc_llm_mel"] - 0.02 and v["auc_llm_ac"] >= base["auc_llm_ac"] - 0.02}
    elegido = max(ok, key=lambda k: ok[k]["nota"])
    print("elegido:", elegido, f"(nota {tabla[elegido]['nota']:.3f}; v2 {base['nota']:.3f})")
    (DATOS / "cv21.json").write_text(json.dumps({"tabla": tabla, "bandas_cv": bandas, "elegido": elegido,
                                                 "criterio": "máx. media de AUC M–m (dentro de cada carácter), M–Lmel, M–Lac y 3 clases "
                                                             "(melodía, textura), con ≥ 90 % de sondas que bajan y "
                                                             "sin perder más de 0,02 de AUC frente al LLM"},
                                                ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    return 0


# --------------------------------------------------------------------------- modelo final (congelado en JSON)

MODELO21 = RAIZ / "repertorio" / "perfiles" / "evaluador-banda-caracter-modelo.json"


def exportar_modelo(m: ModeloC, claves: list[str], nombre: str, esc: dict) -> dict:
    cl = [c for c, s in zip(claves, m.cols) if s]
    p = m.prep
    return {"nombre": nombre, "tipo": m.tipo, "variante": m.variante, "claves": cl, "grupos": m.grupos,
            "med": p.med.tolist(), "usar": p.usar.tolist(),
            "par": {gr: {k: v.tolist() for k, v in d.items()} for gr, d in p.par.items()},
            "W": ({gr: W.tolist() for gr, W in m.W.items()} if isinstance(m.W, dict) else m.W.tolist()),
            "recorte": {gr: [lo[m.cols].tolist(), hi[m.cols].tolist()] for gr, (lo, hi) in m.rc.items()},
            "escala": {gr: list(v) for gr, v in esc.items()}}


def main_final(clave: str | None = None, destino: Path | None = None) -> Path:
    """Ajusta la variante `clave` («division/variante»; por defecto, la elegida en cv21.json) con todo el
    entrenamiento y la guarda en `destino` (por defecto, datos/modelo21-<division>-<variante>.json)."""
    c21 = json.loads((DATOS / "cv21.json").read_text(encoding="utf-8"))
    division, variante = (clave or c21["elegido"]).split("/")
    fam, val, filas, sd = datos()
    cvv2 = json.loads((DATOS / "cv.json").read_text(encoding="utf-8"))
    eleccion = {"puntuacion": cvv2["eleccion"], "clases": cvv2["eleccion_tres_clases"]}
    esc = c21["tabla"][f"{division}/{variante}"]["escala"]
    gd = {f["id"]: f for f in filas}
    out = {"version": "2.1", "division": division, "variante": variante, "familias": {}, "claves": fam,
           "valida": {k: sorted(v) for k, v in val.items()}, "clases": CLASES, "ajustes": {"melodia": T3,
           "textura": T2, "todas": T4}, "banda": {}, "medianas": {}}
    for fa, claves in fam.items():
        fs = [f for f in filas if MO.valida(f, fa, val)]
        ss = [s for s in sd if MO.valida(gd[s["id"]], fa, val)]
        for uso in ("puntuacion", "clases"):
            m = ajustar_familia(fa, claves, eleccion[uso][fa], variante, division, fs, ss)
            out["familias"].setdefault(fa, {})[uso] = exportar_modelo(m, claves, eleccion[uso][fa],
                                                                        {k: v for k, v in esc[fa].items()})
    # bandas P10–P90 de los maestros del entrenamiento, por grupo y globales; medianas de cada clase por grupo
    claves = sorted({c for cl in fam.values() for c in cl})
    grupos = sorted({grupo_de(f, division) for f in filas})
    for gr in ["*"] + grupos:
        out["banda"][gr], out["medianas"][gr] = {}, {}
        sel = [f for f in filas if gr == "*" or grupo_de(f, division) == gr]
        for c in claves:
            col = [f["rasgos"][c] for f in sel if f["grupo"] == "maestro" and isinstance(f["rasgos"].get(c), (int, float))
                   and f["rasgos"][c] == f["rasgos"][c]]
            if len(col) >= MIN_GRUPO:
                out["banda"][gr][c] = [float(np.percentile(col, q)) for q in (10, 25, 50, 75, 90)]
            out["medianas"][gr][c] = {}
            for cl_ in CLASES:
                v = [f["rasgos"][c] for f in sel if f["grupo"] == cl_ and isinstance(f["rasgos"].get(c), (int, float))
                     and f["rasgos"][c] == f["rasgos"][c]]
                out["medianas"][gr][c][cl_] = float(np.median(v)) if len(v) >= 3 else None
    destino = destino or DATOS / f"modelo21-{division}-{variante}.json"
    destino.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print("->", destino, division, variante)
    return destino


# --------------------------------------------------------------------------- puntuar con un modelo congelado v2.1

def _v(r, k):
    v = r.get(k)
    return np.nan if v is None or (isinstance(v, float) and v != v) else float(v)


def _prob21(r: dict, u: dict, gr: str) -> np.ndarray:
    x = np.array([_v(r, k) for k in u["claves"]], float)
    lo, hi = (np.array(a) for a in u["recorte"].get(gr, u["recorte"]["*"]))
    x = np.where(np.isnan(x), x, np.clip(x, lo, hi))
    xi = np.where(np.isnan(x), np.array(u["med"]), x)
    p = u["par"].get(gr, u["par"]["*"])
    c, s, a, b = (np.array(p[k]) for k in ("c", "s", "lo", "hi"))
    usar = np.array(u["usar"], bool)
    F = [((xi - c) / s)[usar]]
    if u["tipo"] == "c1":
        F += [(np.maximum(0, a - xi) / s)[usar], (np.maximum(0, xi - b) / s)[usar]]
    if u["variante"] in ("Cd", "Gd"):
        F.append(np.array([float(gr == g) for g in u["grupos"][1:]]))
    W = u["W"][gr if gr in u["W"] else u["grupos"][0]] if isinstance(u["W"], dict) else u["W"]
    zz = np.concatenate([[1.0], np.concatenate(F)]) @ np.array(W)
    zz = zz - zz.max()
    e = np.exp(zz)
    return e / e.sum()


def grupo_de_caracter(caracter: str | None, division: str, pulso: str = "4") -> str:
    return grupo_de({"id": "", "caracter": caracter or "moderado"}, division) if division != "metro" else         ("compuesto" if str(pulso).endswith(".") else "simple")


def puntuar21(r: dict, mod: dict, caracter: str | None = None, pulso: str = "4") -> dict:
    """Como `banda.puntuar`, con el grupo (carácter) de la pieza."""
    gr = grupo_de_caracter(caracter, mod["division"], pulso)
    res = {"familias": {}, "ajustes": {}, "grupo": gr}
    for fa, u in mod["familias"].items():
        p = _prob21(r, u["puntuacion"], gr)
        lg = float(np.log(max(p[0], 1e-9) / max(1 - p[0], 1e-9)))
        m, s = u["puntuacion"]["escala"].get(gr, u["puntuacion"]["escala"]["*"])
        pc = _prob21(r, u["clases"], gr)
        res["familias"][fa] = {"z": (lg - m) / s, "p_puntuacion": p.tolist(), "p_clases": pc.tolist(),
                               "logp_clases": np.log(np.clip(pc, 1e-9, 1)).tolist(),
                               "lado": "menor" if p[1] >= p[2] else "llm"}
    for aj, fams in mod["ajustes"].items():
        lp = sum(np.array(res["familias"][f]["logp_clases"]) for f in fams)
        res["ajustes"][aj] = {"z": sum(res["familias"][f]["z"] for f in fams), "clase": CLASES[int(np.argmax(lp))],
                              "logp": lp.tolist()}
    return res


if __name__ == "__main__":
    accion = sys.argv[1] if len(sys.argv) > 1 else "cv"
    if accion == "cv":
        raise SystemExit(main_cv())
    for clave in (sys.argv[2:] or [None]):
        main_final(clave)
