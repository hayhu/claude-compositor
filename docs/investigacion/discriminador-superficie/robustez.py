"""Robustez: familias de rasgos por separado, los tres pares del experimento 1, copia del original y
diferencias por carácter.

    python -I docs/investigacion/discriminador-superficie/robustez.py   # → datos/robustez.json
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelo as M  # noqa: E402

FAMILIAS = {
    "armonia_melodia": ["ct_dur", "ct_notas", "ct_en_tiempo", "ct_fuera_tiempo", "ct_en_parte_fuerte", "arpegio_frac",
                        "nct_paso", "nct_bordadura", "nct_apoyatura", "nct_retardo", "nct_paso_acentuada", "nct_escapada",
                        "nct_anticipacion", "nct_otra", "disonancia_acentuada_por_compas", "nct_acentuadas_frac",
                        "largas_acorde", "cromatismo"],
    "repeticion_expectativa": ["lz_complejidad", "lz_contorno", "zlib_razon", "motivo_literal", "motivo_variado",
                               "compas_transportado", "ritmo_compas_repetido", "ritmo_compases_distintos", "ic_medio",
                               "ic_stm", "ic_de", "entropia_prediccion"],
    "bajo": ["mov_contrario", "mov_directo", "mov_oblicuo", "paralelas_perfectas_por_compas", "perfecta_en_fuerte",
             "imperfecta_en_tiempo", "disonante_en_tiempo", "relleno_mel_por_bajo", "bajo_notas_por_pulso",
             "sincronia_ataques", "distancia_mel_bajo"],
}


def main():
    filas, claves = M.cargar()
    pasts = [f for f in filas if f["grupo"] == "pastiche"]
    maest = [f for f in filas if f["grupo"] == "maestro"]
    pares = [(next(m for m in maest if m["par"] == p["id"]), p) for p in pasts]
    vec = lambda f, ks: np.array([f["rasgos"][k] for k in ks], dtype=float)  # noqa: E731
    todas = set(claves)
    resto = sorted(todas - set().union(*map(set, FAMILIAS.values())))
    fams = dict(FAMILIAS, contorno_ritmo=resto)
    res = {"familias": {}, "sin": {}}
    print("Precisión en pares (logística condicional, λ = 3, dejando un par fuera)")
    for nombre, ks in fams.items():
        ks = [k for k in ks if k in todas]
        D = np.array([vec(m, ks) - vec(p, ks) for m, p in pares])
        acc = M.loo_pares(D, 3.0)
        res["familias"][nombre] = {"rasgos": ks, "precision": acc}
        print(f"  solo {nombre:24} ({len(ks):2d} rasgos): {acc:.3f}")
    for nombre in fams:
        ks = sorted(todas - set(fams[nombre]))
        D = np.array([vec(m, ks) - vec(p, ks) for m, p in pares])
        acc = M.loo_pares(D, 3.0)
        res["sin"][nombre] = acc
        print(f"  todo menos {nombre:20}: {acc:.3f}")
    # sin repetición NI expectativa NI bajo: solo la «superficie local» de la melodía
    ks = sorted(set(fams["armonia_melodia"]) | set(fams["contorno_ritmo"]))
    D = np.array([vec(m, ks) - vec(p, ks) for m, p in pares])
    res["solo_melodia_local"] = M.loo_pares(D, 3.0)
    print(f"  melodía local (armonía + contorno + ritmo, sin repetición ni bajo): {res['solo_melodia_local']:.3f}")

    # los pares del experimento 1 (plan hecho a mano, con la forma y las repeticiones)
    print("\nPares SA1–SA3 (experimento 1): maestro / pastiche")
    clave_r = ["ct_dur", "arpegio_frac", "motivo_literal", "compas_transportado", "lz_complejidad", "ic_medio",
               "ic_de", "disonancia_acentuada_por_compas", "sincopas_por_compas", "entropia_duraciones", "saltos",
               "distancia_mel_bajo"]
    res["SA"] = {}
    for m, p in pares:
        if not p["id"].startswith("SA"):
            continue
        fila = {k: [m["rasgos"][k], p["rasgos"][k]] for k in clave_r}
        res["SA"][p["id"]] = fila
        print("  " + p["id"] + ": " + "; ".join(f"{k} {a:.2f}/{b:.2f}" for k, (a, b) in fila.items()))

    # ¿copia el pastiche a su original? n-gramas de 5 intervalos compartidos, frente a otros maestros
    print("\nCopia: n-gramas de 5 intervalos del pastiche que están en su original (y en otros 10 maestros, media)")
    sys.path.insert(0, str(M.AQUI))
    import comun as C  # noqa
    import preparar as PR  # noqa
    import rasgos as R  # noqa
    # recarga ligera de melodías: desde los fragmentos ya medidos no se guardaron; se recalcula
    cfgs = PR.corpus_cfgs()
    clave = json.loads((M.DATOS / "clave.json").read_text(encoding="utf-8"))
    def ngr(mel, n=5):
        iv = [mel[i + 1].midi - mel[i].midi for i in range(len(mel) - 1)]
        return Counter(tuple(iv[i:i + n]) for i in range(len(iv) - n + 1))
    copia = {}
    otros_ids = [k for k in cfgs if k not in {v["original"] for v in clave.values()}][:40]
    otros = []
    for oid in otros_ids:
        try:
            po = PR.cargar_cfg(cfgs[oid])
            if po.armonia:
                otros.append(ngr(po.fragmento(*PR.elegir_fragmento(po)).mel))
        except SystemExit:
            pass
        if len(otros) >= 10:
            break
    for cod, v in sorted(clave.items()):
        pp = C.cargar(M.AQUI / "pastiches" / cod / f"{cod}.ly", v["tonalidad"], v["pulso"], ["melodia"], ["bajo"], cod,
                      carpeta=M.AQUI / "salida" / cod)
        po = PR.cargar_cfg(cfgs[v["original"]])
        a = ngr(pp.mel)
        b = ngr(po.fragmento(*v["compases"]).mel)
        tot = sum(a.values())
        com = sum(c for g, c in a.items() if g in b) / max(1, tot)
        base = np.mean([sum(c for g, c in a.items() if g in o) / max(1, tot) for o in otros])
        copia[cod] = {"original": com, "otros": float(base)}
    vals = [x["original"] for x in copia.values()]
    bases = [x["otros"] for x in copia.values()]
    print(f"  con su original: mediana {np.median(vals):.3f}, máx {max(vals):.3f} ({max(copia, key=lambda k: copia[k]['original'])});"
          f" con otros maestros: mediana {np.median(bases):.3f}")
    res["copia"] = copia

    # por carácter
    print("\nPor carácter: pares con ct_dur M<P / motivo_literal M>P / ic_medio M<P")
    res["caracter"] = {}
    for car in ("lento", "moderado", "rapido"):
        sub = [(m, p) for m, p in pares if m.get("caracter") == car]
        if not sub:
            continue
        a = sum(m["rasgos"]["ct_dur"] < p["rasgos"]["ct_dur"] for m, p in sub)
        b = sum(m["rasgos"]["motivo_literal"] > p["rasgos"]["motivo_literal"] for m, p in sub)
        c = sum(m["rasgos"]["ic_medio"] < p["rasgos"]["ic_medio"] for m, p in sub)
        res["caracter"][car] = [len(sub), a, b, c]
        print(f"  {car:9} n={len(sub):2d}: {a}/{len(sub)}  {b}/{len(sub)}  {c}/{len(sub)}")
    # modelo sin rasgos que dependan de las etiquetas de acorde ni del bajo (los dos artefactos del
    # método): maestros frente a pastiches, CV por obra, y nuestras obras
    print("\nModelo sin etiquetas ni bajo (maestros frente a pastiches; nuestras obras)")
    import random
    import statistics as st
    excl = set(FAMILIAS["armonia_melodia"]) | set(FAMILIAS["bajo"])
    ks = [k for k in claves if k not in excl]
    D = np.array([vec(m, ks) - vec(p, ks) for m, p in pares])
    res["sin_etiquetas"] = {"rasgos": ks, "pares_loo": M.loo_pares(D, 3.0)}
    datos = maest + pasts
    X = np.array([vec(f, ks) for f in datos])
    y = np.array([1.0 if f["grupo"] == "maestro" else 0.0 for f in datos])
    grupos = [f["obra"] for f in datos]
    obras = sorted(set(grupos))
    pw = np.where(y == 1, 0.5 / y.mean(), 0.5 / (1 - y.mean()))
    aucs, sc_tot = [], np.zeros(len(datos))
    for rep in range(20):
        ob = obras[:]
        random.Random(rep).shuffle(ob)
        pl = {o: i % 5 for i, o in enumerate(ob)}
        sc = np.zeros(len(datos))
        for k in range(5):
            te = np.array([pl[g] == k for g in grupos])
            mu, sd = X[~te].mean(0), X[~te].std(0) + 1e-9
            w = M.logistica((X[~te] - mu) / sd, y[~te], 10.0, True, pw[~te])
            sc[te] = np.hstack([(X[te] - mu) / sd, np.ones((te.sum(), 1))]) @ w
        aucs.append(M.auc(list(sc[y == 1]), list(sc[y == 0])))
        sc_tot += sc / 20
    mu, sd = X.mean(0), X.std(0) + 1e-9
    w = M.logistica((X - mu) / sd, y, 10.0, True, pw)
    m_sc = [s for s, f in zip(sc_tot, datos) if f["grupo"] == "maestro"]
    p_sc = [s for s, f in zip(sc_tot, datos) if f["grupo"] == "pastiche"]
    nos = [f for f in filas if f["grupo"] == "nuestra"]
    por_obra = {}
    for f in nos:
        s = float(np.hstack([(vec(f, ks) - mu) / sd, [1.0]]) @ w)
        por_obra.setdefault(f["obra"], []).append(s)
    pct = lambda x, ref: 100 * sum(r < x for r in ref) / len(ref)  # noqa: E731
    res["sin_etiquetas"].update({"auc": float(np.mean(aucs)), "maestros_mediana": st.median(m_sc),
                                 "pastiches_mediana": st.median(p_sc),
                                 "pesos": dict(sorted(((k, float(x)) for k, x in zip(ks, w[:-1])), key=lambda t: -abs(t[1]))),
                                 "nuestras": {o: {"puntuacion": st.mean(v), "pct_maestros": pct(st.mean(v), m_sc),
                                                  "pct_pastiches": pct(st.mean(v), p_sc)} for o, v in por_obra.items()}})
    print(f"  {len(ks)} rasgos; pares (LOO) {res['sin_etiquetas']['pares_loo']:.3f}; AUC CV {np.mean(aucs):.3f};"
          f" medianas maestros {st.median(m_sc):+.2f}, pastiches {st.median(p_sc):+.2f}")
    for o, v in por_obra.items():
        print(f"  {o:24} {st.mean(v):+6.2f}  pct. maestros {pct(st.mean(v), m_sc):3.0f}%  pct. pastiches {pct(st.mean(v), p_sc):3.0f}%")
    print("  pesos mayores:", [(k, round(x, 2)) for k, x in list(res["sin_etiquetas"]["pesos"].items())[:10]])
    (M.DATOS / "robustez.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
