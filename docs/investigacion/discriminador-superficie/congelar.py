"""Congela el modelo de superficie sin etiquetas ni bajo (42 rasgos), tal como salió del estudio.

    python -I docs/investigacion/discriminador-superficie/congelar.py

Escribe:
- repertorio/perfiles/superficie-modelo.json: el modelo que usa herramientas/superficie.py (170 maestros
  + 29 pastiches de datos/rasgos.json; λ = 10, clases equilibradas). Lleva medias, desviaciones, pesos,
  intercepto, las puntuaciones de validación cruzada de maestros y pastiches (las referencias de la
  escala) y los percentiles de cada rasgo en los dos grupos.
- datos/modelo-validacion.json: el mismo ajuste sin los 12 originales del lote de validación, para
  puntuarlos sin que el modelo los haya visto (validacion.py).
"""
import json
import random
import statistics as st
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelo as M  # noqa: E402
import preparar as PR  # noqa: E402
from robustez import FAMILIAS  # noqa: E402

LAMBDA = 10.0
RAIZ = M.AQUI.parents[2]
SALIDA = RAIZ / "repertorio" / "perfiles" / "superficie-modelo.json"


def rasgos_congelados(claves):
    excl = set(FAMILIAS["armonia_melodia"]) | set(FAMILIAS["bajo"])
    return [k for k in claves if k not in excl]


def ajustar(datos, ks, cv=True):
    vec = lambda f: np.array([f["rasgos"][k] for k in ks], dtype=float)  # noqa: E731
    X = np.array([vec(f) for f in datos])
    y = np.array([1.0 if f["grupo"] == "maestro" else 0.0 for f in datos])
    pw = np.where(y == 1, 0.5 / y.mean(), 0.5 / (1 - y.mean()))
    mu, sd = X.mean(0), X.std(0) + 1e-9
    w = M.logistica((X - mu) / sd, y, LAMBDA, True, pw)
    res = {"rasgos": ks, "lambda": LAMBDA, "media": mu.tolist(), "de": sd.tolist(), "pesos": w[:-1].tolist(),
           "intercepto": float(w[-1]), "n_maestros": int(y.sum()), "n_pastiches": int((1 - y).sum())}
    if cv:
        grupos = [f["obra"] for f in datos]
        obras = sorted(set(grupos))
        sc_tot = np.zeros(len(datos))
        aucs = []
        for rep in range(20):
            ob = obras[:]
            random.Random(rep).shuffle(ob)
            pl = {o: i % 5 for i, o in enumerate(ob)}
            sc = np.zeros(len(datos))
            for k in range(5):
                te = np.array([pl[g] == k for g in grupos])
                m_, s_ = X[~te].mean(0), X[~te].std(0) + 1e-9
                ww = M.logistica((X[~te] - m_) / s_, y[~te], LAMBDA, True, pw[~te])
                sc[te] = np.hstack([(X[te] - m_) / s_, np.ones((te.sum(), 1))]) @ ww
            aucs.append(M.auc(list(sc[y == 1]), list(sc[y == 0])))
            sc_tot += sc / 20
        m_sc = sorted(float(s) for s, f in zip(sc_tot, datos) if f["grupo"] == "maestro")
        p_sc = sorted(float(s) for s, f in zip(sc_tot, datos) if f["grupo"] == "pastiche")
        res.update({"auc_cv": float(np.mean(aucs)), "ref_maestros": m_sc, "ref_pastiches": p_sc,
                    "mediana_maestros": st.median(m_sc), "mediana_pastiches": st.median(p_sc)})
        pct = {}
        for j, k in enumerate(ks):
            xm = np.sort(X[y == 1, j])
            xp = np.sort(X[y == 0, j])
            pct[k] = {"maestro": [float(np.percentile(xm, q)) for q in (10, 25, 50, 75, 90)],
                      "pastiche": [float(np.percentile(xp, q)) for q in (10, 25, 50, 75, 90)]}
        res["percentiles"] = pct
    return res


def main():
    filas, claves = M.cargar()
    ks = rasgos_congelados(claves)
    datos = [f for f in filas if f["grupo"] in ("maestro", "pastiche")]
    mod = ajustar(datos, ks)
    mod["descripcion"] = ("Modelo de superficie melódica (docs/investigacion/discriminador-superficie.md): logística "
                          "maestros frente a pastiches «correctos», 42 rasgos sin etiquetas de acorde ni bajo. "
                          "Congelado el 14-12-2026; no se reentrena.")
    SALIDA.write_text(json.dumps(mod, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{SALIDA}: {len(ks)} rasgos, AUC CV {mod['auc_cv']:.3f}, medianas {mod['mediana_maestros']:+.2f} / "
          f"{mod['mediana_pastiches']:+.2f}")
    fuera = set(PR.VALIDACION)
    datos_v = [f for f in datos if f["obra"] not in fuera]
    mv = ajustar(datos_v, ks)
    (M.DATOS / "modelo-validacion.json").write_text(json.dumps(mv, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"sin los 12 originales de validación: {mv['n_maestros']} maestros, AUC CV {mv['auc_cv']:.3f}")
    cos = np.dot(mod["pesos"], mv["pesos"]) / np.linalg.norm(mod["pesos"]) / np.linalg.norm(mv["pesos"])
    print(f"coseno entre los pesos de los dos ajustes: {cos:.3f}")


if __name__ == "__main__":
    main()
