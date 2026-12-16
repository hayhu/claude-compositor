"""Casos frontera del modelo congelado: maestros que puntúa bajo y pastiches que puntúa alto.

    python -I docs/investigacion/discriminador-superficie/fronteras.py       # → datos/fronteras.json, fronteras/*.md

Puntuaciones de validación cruzada por obra (las mismas 20 repeticiones de congelar.py) en los 199
fragmentos de entrenamiento, más el lote de validación con el modelo sin sus originales. Para cada caso,
los rasgos que más lo empujan hacia el lado equivocado, y su partitura en texto (melodía y bajo).
"""
import json
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import base as B  # noqa: E402
import comun as C  # noqa: E402
import congelar as K  # noqa: E402
import juez as J  # noqa: E402
import modelo as M  # noqa: E402
import preparar as PR  # noqa: E402

DEST = C.AQUI / "fronteras"


def main():
    filas, claves = M.cargar()
    ks = K.rasgos_congelados(claves)
    datos = [f for f in filas if f["grupo"] in ("maestro", "pastiche")]
    X = np.array([[f["rasgos"][k] for k in ks] for f in datos], dtype=float)
    y = np.array([1.0 if f["grupo"] == "maestro" else 0.0 for f in datos])
    pw = np.where(y == 1, 0.5 / y.mean(), 0.5 / (1 - y.mean()))
    grupos = [f["obra"] for f in datos]
    obras = sorted(set(grupos))
    sc = np.zeros(len(datos))
    contrib = np.zeros_like(X)
    for rep in range(20):
        ob = obras[:]
        random.Random(rep).shuffle(ob)
        pl = {o: i % 5 for i, o in enumerate(ob)}
        for k in range(5):
            te = np.array([pl[g] == k for g in grupos])
            mu, sd = X[~te].mean(0), X[~te].std(0) + 1e-9
            w = M.logistica((X[~te] - mu) / sd, y[~te], K.LAMBDA, True, pw[~te])
            z = (X[te] - mu) / sd
            sc[te] += (z @ w[:-1] + w[-1]) / 20
            contrib[te] += z * w[:-1] / 20
    orden = np.argsort(sc)
    maest = [i for i in orden if y[i] == 1][:10]
    past = [i for i in orden[::-1] if y[i] == 0][:6]
    res = {"maestros_bajos": [], "pastiches_altos": [],
           "todas": {d["id"]: {"grupo": d["grupo"], "caracter": d.get("caracter"), "puntuacion": float(s)}
                     for d, s in zip(datos, sc)}}
    print("AUC por carácter (maestros frente a pastiches del mismo carácter):")
    for car in ("lento", "moderado", "rapido"):
        m_ = [float(s) for d, s in zip(datos, sc) if d.get("caracter") == car and d["grupo"] == "maestro"]
        p_ = [float(s) for d, s in zip(datos, sc) if d.get("caracter") == car and d["grupo"] == "pastiche"]
        if m_ and p_:
            res.setdefault("auc_caracter", {})[car] = {"auc": M.auc(m_, p_), "n_m": len(m_), "n_p": len(p_),
                                                       "mediana_m": float(np.median(m_)), "mediana_p": float(np.median(p_))}
            print(f"  {car:9} AUC {M.auc(m_, p_):.3f}  maestros n={len(m_)} mediana {np.median(m_):+.2f};"
                  f" pastiches n={len(p_)} mediana {np.median(p_):+.2f}")
    print("Maestros con la puntuación más baja (CV); rasgos que más los bajan")
    for i in maest:
        top = sorted(zip(ks, contrib[i]), key=lambda t: t[1])[:4]
        res["maestros_bajos"].append({"id": datos[i]["id"], "caracter": datos[i].get("caracter"), "puntuacion": float(sc[i]),
                                      "compases": datos[i]["compases"], "par": datos[i]["par"],
                                      "rasgos": {k: float(v) for k, v in top},
                                      "valores": {k: datos[i]["rasgos"][k] for k, _ in top}})
        print(f"  {datos[i]['id']:28} {sc[i]:+6.2f} {datos[i].get('caracter')}  " + ", ".join(f"{k} {v:+.2f}" for k, v in top))
    print("Pastiches con la puntuación más alta (CV); rasgos que más los suben")
    for i in past:
        top = sorted(zip(ks, contrib[i]), key=lambda t: -t[1])[:4]
        res["pastiches_altos"].append({"id": datos[i]["id"], "obra": datos[i]["obra"], "puntuacion": float(sc[i]),
                                       "rasgos": {k: float(v) for k, v in top}})
        print(f"  {datos[i]['id']:28} {sc[i]:+6.2f} ({datos[i]['obra']})  " + ", ".join(f"{k} {v:+.2f}" for k, v in top))
    # partituras en texto de los 4 maestros más bajos y los 2 pastiches más altos
    pzs, cfgs = B.piezas()
    DEST.mkdir(exist_ok=True)
    clave = json.loads((M.DATOS / "clave.json").read_text(encoding="utf-8"))
    for i in maest[:4]:
        d = datos[i]
        p = pzs.get(d["id"])
        if p is None:
            continue
        f = p.fragmento(*d["compases"])
        (DEST / f"{d['id']}.md").write_text(J.texto(f, d["id"], cfgs[d["id"]]["tonalidad"]), encoding="utf-8")
    for i in past[:2]:
        d = datos[i]
        v = clave.get(d["id"])
        if v is None:
            continue
        pp = C.cargar(C.AQUI / "pastiches" / d["id"] / f"{d['id']}.ly", v["tonalidad"], v["pulso"], ["melodia"], ["bajo"],
                      d["id"], carpeta=C.AQUI / "salida" / d["id"])
        f = pp.fragmento(pp.compases[0], pp.compases[-1], d["id"])
        (DEST / f"{d['id']}.md").write_text(J.texto(f, d["id"], v["tonalidad"]), encoding="utf-8")
        fo = pzs[v["original"]].fragmento(*v["compases"])
        (DEST / f"{d['id']}-original.md").write_text(J.texto(fo, v["original"], v["tonalidad"]), encoding="utf-8")
    (M.DATOS / "fronteras.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
