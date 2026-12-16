"""Modelos de banda de la familia «obra» (maestro frente a menor), elegidos solo con validación cruzada.

    python -I docs/investigacion/evaluador-obra/modelo_obra.py cv          # → datos/cv.json (y la tabla)
    python -I docs/investigacion/evaluador-obra/modelo_obra.py congelar    # → datos/modelo.json (variante elegida)

**Validación cruzada:** dejando fuera un compositor cada vez (14 compositores de entrenamiento), sin leer la prueba.
Las sondas de una obra solo entrenan a los modelos que no ven esa obra.

**Rasgos:** cada rasgo se escala con la mediana y el rango intercuartílico de los maestros del pliegue; lo que falta
(una obra sin regresos internos, por ejemplo) se imputa con la mediana de los maestros, es decir, dentro de la banda.

**Clases de modelo:**
- `L`: logística L2 sobre los rasgos escalados (lineal: se puede maximizar);
- `H`: logística L2 sobre bisagras alrededor de la banda de los maestros (P_lo–P_hi): `bajo = max(0, P_lo − x)` y
  `alto = max(0, x − P_hi)`, con pesos libres;
- `B`: las mismas bisagras con los pesos **≤ 0**: salir de la banda por cualquier lado solo puede restar. Es un modelo
  de banda puro: no hay rasgo que suba sin techo.

Cada una con o sin las sondas como ejemplos de «menor» (peso total 1 por obra, repartido entre sus sondas).

**Lado.** Cada rasgo tiene un sentido (`LADO`): +1 si alto quiere decir más repetición o más identidad, −1 si alto
quiere decir más cambio, 0 si no es de esa dimensión. El lado de una obra es el signo de la suma de sus penalizaciones
con ese sentido: «repetitivo» (del lado del menor y del bucle) o «sin identidad» (lo cambia todo).
"""
from __future__ import annotations

import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

AQUI = Path(__file__).resolve().parent
DATOS = AQUI / "datos"

LADO = {
    "reg_capas": -1, "reg_capas_bin": -1, "reg_capas_todos": -1, "reg_bajo": -1,
    "reg_sin_cambio": 1, "reg_lejos_sin": 1, "reg_inm_sin": 1, "reg_sin_todos": 1,
    "reg_cubierto": 1, "reg_por_32": 1, "reg_tirada_sin": 1, "dens_u4": 1, "dens_u8": 1,
    "eco_literal": 1, "eco_variado": -1, "eco_nuevo": -1, "eco_ret_lit4": 1, "eco_tirada": 1, "eco_tema_pct": 1,
    "eco_tema_lit": 1, "eco_ideas_32": -1, "eco_nuevo_60_80": -1, "eco_figura": 1,
    "fr_no_mult4": -1, "fr_distintas": -1, "bl_no_mult4": -1, "cima_ataques": 1,
    "ident_quieta": 1, "transp_cambio": -1,
}
# Conjuntos de rasgos (fijados antes de la validación cruzada; la dinámica queda fuera: 36 de 69 maestros de
# entrenamiento no tienen ni un signo en su fuente, frente a 1 de 29 menores: mediría la edición, no la obra).
NUCLEO = ["reg_capas_todos", "reg_capas", "reg_sin_todos", "dens_u4", "eco_literal", "eco_ret_lit4", "eco_tema_lit",
          "eco_nuevo", "eco_ideas_32", "fr_no_mult4", "bl_no_mult4", "coda_prop", "arco_reg_pos", "arco_reg_final",
          "cima_pos", "cima_ataques", "cima_ganada", "cima_climax"]
FORMA = ["reg_capas_todos", "reg_capas", "reg_sin_todos", "dens_u4", "eco_literal", "eco_ret_lit4", "eco_tema_lit",
         "eco_nuevo", "eco_ideas_32", "fr_no_mult4", "bl_no_mult4", "coda_prop"]
REGRESOS = ["reg_capas_todos", "reg_capas", "reg_sin_todos", "dens_u4", "eco_literal", "eco_ret_lit4", "eco_tema_lit"]
TODOS = ["reg_capas", "reg_capas_bin", "reg_sin_cambio", "reg_bajo", "reg_lejos_sin", "reg_inm_sin",
         "reg_capas_todos", "reg_sin_todos", "reg_cubierto", "reg_por_32", "reg_tirada_sin", "dens_u4", "dens_u8", "ident_cambio", "ident_quieta", "transp_cambio",
         "eco_literal", "eco_variado", "eco_nuevo", "eco_ret_lit4", "eco_tirada", "eco_tema_pct", "eco_tema_lit",
         "eco_ideas_32", "eco_nuevo_60_80", "eco_figura", "fr_no_mult4", "fr_distintas", "bl_no_mult4", "coda_prop",
         "arco_reg_pos", "arco_reg_amp", "arco_reg_final", "act_pos_max", "climax_pos", "cima_pos", "cima_ataques",
         "cima_ganada", "cima_climax"]
REGRESOS_MAS = REGRESOS + ["eco_variado", "eco_nuevo", "reg_cubierto"]
NUCLEO_MAS = NUCLEO + ["eco_variado"]
IDENTIDAD = NUCLEO_MAS + ["ident_cambio", "ident_quieta", "transp_cambio"]   # añadidos tras la 1.ª validación cruzada
CONJUNTOS = {"nucleo": NUCLEO, "nucleo+": NUCLEO_MAS, "forma": FORMA, "regresos": REGRESOS,
             "regresos+": REGRESOS_MAS, "identidad": IDENTIDAD, "todos": TODOS}
SONDAS = ("bucle8", "bucle4", "todo", "sin")
LADO_SONDA = {"bucle8": "repetitivo", "bucle4": "repetitivo", "todo": "sin identidad", "sin": "sin identidad"}


# --------------------------------------------------------------------------- preparación

class Prep:
    """Escala, imputación y bisagras con los maestros de un conjunto de entrenamiento."""

    def __init__(self, filas: list[dict], rasgos: list[str], q: float, qg: float = 0.0):
        self.rasgos, self.q = list(rasgos), q
        self.glo, self.ghi = {}, {}
        M = [f["rasgos"] for f in filas if f["grupo"] == "maestro" and f["tipo"] == "obra"]
        self.med, self.esc, self.lo, self.hi = {}, {}, {}, {}
        for k in rasgos:
            v = np.array(sorted(x[k] for x in M if x.get(k) is not None), dtype=float)
            if not len(v):
                v = np.array([0.0])
            self.med[k] = float(np.median(v))
            iqr = float(np.quantile(v, 0.75) - np.quantile(v, 0.25))
            self.esc[k] = max(iqr, 0.5 * float(np.std(v)), 1e-3)
            self.lo[k], self.hi[k] = float(np.quantile(v, q)), float(np.quantile(v, 1 - q))
            self.glo[k], self.ghi[k] = float(np.quantile(v, qg)), float(np.quantile(v, 1 - qg))

    def exceso(self, r: dict) -> list[tuple[str, str, float]]:
        """Guardia fija: lo que cada rasgo se sale del rango de los maestros (P_qg–P_1−qg), en escalas."""
        out = []
        for k in self.rasgos:
            x = self.valor(r, k)
            if x > self.ghi[k]:
                out.append((k, "alto", (x - self.ghi[k]) / self.esc[k]))
            elif x < self.glo[k]:
                out.append((k, "bajo", (self.glo[k] - x) / self.esc[k]))
        return out

    def valor(self, r: dict, k: str) -> float:
        x = r.get(k)
        return self.med[k] if x is None or (isinstance(x, float) and math.isnan(x)) else float(x)

    def lineal(self, r: dict) -> np.ndarray:
        return np.array([(self.valor(r, k) - self.med[k]) / self.esc[k] for k in self.rasgos])

    def bisagras(self, r: dict) -> np.ndarray:
        out = []
        for k in self.rasgos:
            x = self.valor(r, k)
            out += [max(0.0, self.lo[k] - x) / self.esc[k], max(0.0, x - self.hi[k]) / self.esc[k]]
        return np.array(out)

    def recorte(self, r: dict) -> np.ndarray:
        """Lineal dentro de la banda y plano fuera (clase C), seguido de las bisagras."""
        lin = [(min(max(self.valor(r, k), self.lo[k]), self.hi[k]) - self.med[k]) / self.esc[k] for k in self.rasgos]
        return np.concatenate([np.array(lin), self.bisagras(r)])

    def nombres_bisagras(self) -> list[tuple[str, str]]:
        return [(k, s) for k in self.rasgos for s in ("bajo", "alto")]

    def matriz(self, filas, clase):
        f = {"L": self.lineal, "C": self.recorte}.get(clase, self.bisagras)
        return np.array([f(x["rasgos"]) for x in filas])


def ajustar(X: np.ndarray, y: np.ndarray, w: np.ndarray, lam: float, banda: bool, libres: int = 0):
    n, d = X.shape
    sw = w.sum()

    def f(theta):
        b, beta = theta[0], theta[1:]
        z = b + X @ beta
        p = 1 / (1 + np.exp(-z))
        ll = np.sum(w * (np.logaddexp(0, z) - y * z)) / sw + lam * np.sum(beta ** 2) / n
        g = np.concatenate([[np.sum(w * (p - y)) / sw], X.T @ (w * (p - y)) / sw + 2 * lam * beta / n])
        return ll, g
    bounds = [(None, None)] + [(None, None)] * libres + ([(None, 0.0)] * (d - libres) if banda else [(None, None)] * (d - libres))
    res = minimize(f, np.zeros(d + 1), jac=True, method="L-BFGS-B", bounds=bounds)
    return res.x[0], res.x[1:]


class Modelo:
    def __init__(self, filas: list[dict], rasgos: list[str], clase: str, lam: float, q: float, sondas: float,
                 kg: float = 0.0, qg: float = 0.0):
        self.clase, self.lam, self.q, self.sondas, self.kg, self.qg = clase, lam, q, sondas, kg, qg
        self.prep = Prep(filas, rasgos, q, qg)
        use = [f for f in filas if f["tipo"] == "obra" or (sondas > 0 and f["tipo"] in SONDAS)]
        X = self.prep.matriz(use, clase)
        y = np.array([1.0 if (f["tipo"] == "obra" and f["grupo"] == "maestro") else 0.0 for f in use])
        # pesos: los maestros pesan lo mismo que los negativos; las sondas, en total, `sondas` veces los menores
        es_m = np.array([f["tipo"] == "obra" and f["grupo"] == "maestro" for f in use])
        es_n = np.array([f["tipo"] == "obra" and f["grupo"] == "menor" for f in use])
        es_s = ~es_m & ~es_n
        w = np.zeros(len(use))
        w[es_n] = 1.0
        if es_s.any():
            w[es_s] = sondas * es_n.sum() / es_s.sum()
        w[es_m] = w[~es_m].sum() / es_m.sum()
        d = len(rasgos)
        self.b, self.beta = ajustar(X, y, w, lam, clase in ("B", "C"), libres=d if clase == "C" else 0)
        ms = [self.logit(f["rasgos"]) for f in filas if f["tipo"] == "obra" and f["grupo"] == "maestro"]
        self.centro, self.escala = float(np.median(ms)), float(np.std(ms) or 1.0)

    def x(self, r: dict) -> np.ndarray:
        return {"L": self.prep.lineal, "C": self.prep.recorte}.get(self.clase, self.prep.bisagras)(r)

    def logit(self, r: dict) -> float:
        x = self.x(r)
        return float(self.b + x @ self.beta) - self.kg * sum(e for *_, e in self.prep.exceso(r))

    def z(self, r: dict) -> float:
        return (self.logit(r) - self.centro) / self.escala

    def contribuciones(self, r: dict) -> list[tuple[str, str, float, float]]:
        """(rasgo, sentido, contribución al logit, valor) de cada término distinto de cero."""
        out = []
        if self.clase == "L":
            x = self.prep.lineal(r)
            for k, xi, bi in zip(self.prep.rasgos, x, self.beta):
                if abs(xi * bi) > 1e-9:
                    out.append((k, "alto" if xi > 0 else "bajo", float(xi * bi), self.prep.valor(r, k)))
        else:
            x = self.x(r)
            nombres = ([(k, "banda") for k in self.prep.rasgos] if self.clase == "C" else []) + self.prep.nombres_bisagras()
            for (k, s), xi, bi in zip(nombres, x, self.beta):
                if abs(xi * bi) > 1e-9:
                    out.append((k, s, float(xi * bi), self.prep.valor(r, k)))
        for k, s, e in self.prep.exceso(r):
            if self.kg:
                out.append((k, s, -self.kg * e, self.prep.valor(r, k)))
        return out

    def lado(self, r: dict) -> tuple[str, float]:
        """Hacia dónde se sale: la suma de las penalizaciones con su sentido (LADO)."""
        s = 0.0
        for k, sentido, c, _ in self.contribuciones(r):
            if c >= 0 or sentido == "banda":
                continue
            d = LADO.get(k, 0) * (1 if sentido == "alto" else -1)
            s += -c * d
        return ("repetitivo" if s > 0 else "sin identidad" if s < 0 else "en banda"), s

    def a_json(self) -> dict:
        p = self.prep
        return {"clase": self.clase, "lam": self.lam, "q": self.q, "sondas": self.sondas, "kg": self.kg, "qg": self.qg,
                "glo": p.glo, "ghi": p.ghi, "rasgos": p.rasgos,
                "med": p.med, "esc": p.esc, "lo": p.lo, "hi": p.hi, "b": self.b, "beta": list(map(float, self.beta)),
                "centro": self.centro, "escala": self.escala}


# --------------------------------------------------------------------------- validación cruzada

def auc(pos, neg):
    if not pos or not neg:
        return float("nan")
    return sum((a > b) + 0.5 * (a == b) for a in pos for b in neg) / len(pos) / len(neg)


def cargar(sin_lento: bool) -> list[dict]:
    filas = json.loads((DATOS / "rasgos.json").read_text(encoding="utf-8"))["filas"]
    return [f for f in filas if not (sin_lento and f["caracter"] == "lento")]


def cv(filas: list[dict], rasgos, clase, lam, q, sondas, kg=0.0, qg=0.0) -> dict:
    comps = sorted({f["compositor"] for f in filas})
    oof = {}
    for c in comps:
        tr = [f for f in filas if f["compositor"] != c]
        te = [f for f in filas if f["compositor"] == c]
        m = Modelo(tr, rasgos, clase, lam, q, sondas, kg, qg)
        for f in te:
            oof[(f["id"], f["tipo"])] = (m.z(f["rasgos"]), m.lado(f["rasgos"])[0])
    obras = [f for f in filas if f["tipo"] == "obra"]
    nl = [f for f in obras if f["caracter"] != "lento"]
    zM = [oof[(f["id"], "obra")][0] for f in nl if f["grupo"] == "maestro"]
    zm = [oof[(f["id"], "obra")][0] for f in nl if f["grupo"] == "menor"]
    zr = [oof[(f["id"], "obra")][0] for f in nl if f["grupo"] == "maestro" and f["caracter"] == "rapido"]
    zmr = [oof[(f["id"], "obra")][0] for f in nl if f["grupo"] == "menor" and f["caracter"] == "rapido"]
    zmo = [oof[(f["id"], "obra")][0] for f in nl if f["grupo"] == "maestro" and f["caracter"] == "moderado"]
    zmmo = [oof[(f["id"], "obra")][0] for f in nl if f["grupo"] == "menor" and f["caracter"] == "moderado"]
    p10 = float(np.quantile(zM, 0.10))
    son = {}
    for s in SONDAS + ("bmel",):
        ds, lados, fuera = [], [], []
        for f in obras:
            if f["caracter"] == "lento" or (f["id"], s) not in oof:
                continue
            z0 = oof[(f["id"], "obra")][0]
            z1, l1 = oof[(f["id"], s)]
            ds.append(z1 - z0)
            lados.append(l1 == LADO_SONDA.get(s, "repetitivo"))
            fuera.append(z1 < p10)
        son[s] = {"n": len(ds), "bajan": int(sum(d < 0 for d in ds)), "media_dz": float(np.mean(ds)),
                  "lado_ok": int(sum(lados)), "bajo_p10": int(sum(fuera))}
    return {"auc": auc(zM, zm), "auc_rapido": auc(zr, zmr), "auc_moderado": auc(zmo, zmmo),
            "auc_mismo_caracter": (auc(zr, zmr) * len(zr) * len(zmr) + auc(zmo, zmmo) * len(zmo) * len(zmmo))
            / (len(zr) * len(zmr) + len(zmo) * len(zmmo)),
            "sondas": son, "oof": {f"{i}|{t}": v for (i, t), v in oof.items()}}


def nota(r: dict) -> float:
    """Criterio de elección, fijado antes de mirar: AUC dentro del carácter y las sondas (bajan, con su lado)."""
    s = r["sondas"]
    baja = np.mean([s[k]["bajan"] / s[k]["n"] for k in SONDAS])
    lado = np.mean([s[k]["lado_ok"] / s[k]["n"] for k in SONDAS])
    return float(0.5 * r["auc_mismo_caracter"] + 0.3 * baja + 0.2 * lado)


VARIANTES = []
for conj in ("nucleo", "nucleo+", "forma", "regresos", "regresos+", "identidad", "todos"):
    for clase in ("L", "H", "B", "C"):
        for lam in (1.0, 5.0, 25.0):
            for q in {"L": (0.25,), "C": (0.05, 0.10)}.get(clase, (0.10, 0.25)):
                for son in (0.0, 0.25, 1.0):
                    VARIANTES.append((conj, clase, lam, q, son))


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if argv[:1] == ["cv"]:
        res = {}
        for sin_lento in (True, False):
            filas = cargar(sin_lento)
            for conj, clase, lam, q, son in VARIANTES:
                if sin_lento is False and conj not in ("nucleo",):
                    continue
                clave = f"{'nl' if sin_lento else 'todo'}/{conj}/{clase}/lam{lam:g}/q{q:g}/s{son:g}"
                r = cv(filas, CONJUNTOS[conj], clase, lam, q, son)
                r["nota"] = nota(r)
                res[clave] = r
                s = r["sondas"]
                print(f"{clave:34} nota {r['nota']:.3f}  AUC {r['auc']:.3f} (mismo car. {r['auc_mismo_caracter']:.3f}; "
                      f"ráp {r['auc_rapido']:.2f} mod {r['auc_moderado']:.2f})  "
                      + "  ".join(f"{k} {s[k]['bajan']}/{s[k]['n']} lado {s[k]['lado_ok']} <p10 {s[k]['bajo_p10']}"
                                  for k in SONDAS), flush=True)
        (DATOS / "cv.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
        mejor = max(res, key=lambda k: res[k]["nota"])
        print("elegida:", mejor, round(res[mejor]["nota"], 3))
    elif argv[:1] == ["guardia"]:
        # la guardia fija sobre las mejores variantes (sondas de entrenamiento; `bmel` no entrena a nada)
        res = json.loads((DATOS / "cv.json").read_text(encoding="utf-8"))
        base = sorted((k for k in res if k.startswith("nl/")), key=lambda k: -res[k]["nota"])[:6]
        base += [k for k in ("nl/regresos/H/lam25/q0.25/s0", "nl/identidad/C/lam25/q0.05/s0") if k not in base]
        out = {}
        filas = cargar(True)
        for clave in base:
            _, conj, clase, lam, q, son = clave.split("/")
            for kg in (0.0, 0.5, 1.0, 2.0):
                for qg in (0.0, 0.02, 0.05):
                    if kg == 0 and qg:
                        continue
                    r = cv(filas, CONJUNTOS[conj], clase, float(lam[3:]), float(q[1:]), float(son[1:]), kg, qg)
                    r["nota"] = nota(r)
                    k2 = f"{clave}/kg{kg:g}/qg{qg:g}"
                    out[k2] = r
                    s = r["sondas"]
                    print(f"{k2:44} nota {r['nota']:.3f}  AUC {r['auc']:.3f} (mismo car. {r['auc_mismo_caracter']:.3f}; "
                          f"ráp {r['auc_rapido']:.2f} mod {r['auc_moderado']:.2f})  "
                          + "  ".join(f"{k} {s[k]['bajan']}/{s[k]['n']} lado {s[k]['lado_ok']} <p10 {s[k]['bajo_p10']}"
                                      for k in SONDAS + ("bmel",)), flush=True)
        (DATOS / "cv-guardia.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
        mejor = max(out, key=lambda k: out[k]["nota"])
        print("elegida:", mejor, round(out[mejor]["nota"], 3))
    elif argv[:1] == ["congelar"]:
        clave = argv[1]
        ambito, conj, clase, lam, q, son, *g = clave.split("/")
        kg = float(g[0][2:]) if g else 0.0
        qg = float(g[1][2:]) if len(g) > 1 else 0.0
        filas = cargar(ambito == "nl")
        m = Modelo(filas, CONJUNTOS[conj], clase, float(lam[3:]), float(q[1:]), float(son[1:]), kg, qg)
        j = m.a_json() | {"variante": clave, "lado": {k: v for k, v in LADO.items() if k in m.prep.rasgos}}
        (DATOS / "modelo.json").write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps({k: v for k, v in j.items() if k in ("variante", "b", "centro", "escala")}))
        nombres = {"L": [(k, "lin") for k in m.prep.rasgos],
                   "C": [(k, "banda") for k in m.prep.rasgos] + m.prep.nombres_bisagras()}.get(clase, m.prep.nombres_bisagras())
        for (k, s), bi in zip(nombres, m.beta):
            if abs(bi) > 1e-6:
                print(f"  {k:16} {s:5} {bi:+.3f}   banda {m.prep.lo[k]:.2f}–{m.prep.hi[k]:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
