"""¿Se le escapa al modelo la secuencia diatónica? (pregunta abierta de los casos frontera)

    python -I docs/investigacion/discriminador-superficie/secuencia_diatonica.py   # → datos/secuencia-diatonica.json

`compas_transportado` cuenta compases cuya secuencia de intervalos (en semitonos) y ritmo se repite en
otro compás: solo ve el transporte exacto. La secuencia barroca y clásica es casi siempre diatónica (la
misma figura un grado más abajo, con 3.ª mayor donde antes había menor), y eso no lo cuenta. Aquí se mide
lo mismo en grados de la escala del tono local, y la parte que solo es diatónica (no exacta), en los 41
pares (29 de entrenamiento y 12 de validación) y en los maestros lentos con puntuación baja.
"""
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import base as B  # noqa: E402
import comun as C  # noqa: E402
import modelo as M  # noqa: E402
import rasgos as R  # noqa: E402

EPS = C.EPS


def grado(midi, ton, mayor):
    esc = [0, 2, 4, 5, 7, 9, 11] if mayor else [0, 2, 3, 5, 7, 8, 10]
    rel = (midi - ton) % 12
    octv = (midi - ton) // 12
    if rel in esc:
        return octv * 7 + esc.index(rel)
    if not mayor and rel == 11:                 # sensible de la menor armónica
        return octv * 7 + 6
    return octv * 7 + max(i for i, e in enumerate(esc) if e < rel) + 0.5


def perfiles(f, claves, diatonico):
    perf = []
    for c in f.compases:
        ini = f.inicio[c]
        ton, may = claves.get(c, (f.tonica, f.mayor))
        ns = [n for n in f.mel if ini - EPS <= n.t < ini + f.largo[c] - EPS]
        if diatonico:
            g = [grado(n.midi, ton, may) for n in ns]
            perf.append(tuple((g[j + 1] - g[j], round((ns[j].t - ini) / f.u * 12)) for j in range(len(ns) - 1)))
        else:
            perf.append(tuple((ns[j + 1].midi - ns[j].midi, round((ns[j].t - ini) / f.u * 12)) for j in range(len(ns) - 1)))
    return perf


def medidas(f, claves):
    pc, pd = perfiles(f, claves, False), perfiles(f, claves, True)
    cc, cd = Counter(p for p in pc if p), Counter(p for p in pd if p)
    n = max(1, sum(1 for p in pc if p))
    exacto = [bool(p) and cc[p] > 1 for p in pc]
    diat = [bool(p) and cd[p] > 1 for p in pd]
    # solo los compases que repiten un perfil diatónico en otra altura (no la repetición literal ni el
    # transporte exacto): la secuencia diatónica propiamente dicha
    solo_d = [d and not e for d, e in zip(diat, exacto)]
    return {"exacto": sum(exacto) / n, "diatonico": sum(diat) / n, "solo_diatonico": sum(solo_d) / n}


def main():
    pzs, cfgs = B.piezas()
    clave = json.loads((M.DATOS / "clave.json").read_text(encoding="utf-8"))
    clave_v = json.loads((M.DATOS / "clave-validacion.json").read_text(encoding="utf-8"))
    pares = []
    for cod, v in list(clave.items()) + [(k, w) for k, w in clave_v.items() if not w["informado"]]:
        fo = pzs[v["original"]].fragmento(*v["compases"])
        acs = C.acordes(fo)
        clo = R.claves_locales(fo, acs)
        carpeta = C.AQUI / "salida" / cod
        pp = C.cargar(C.AQUI / "pastiches" / cod / f"{cod}.ly", v["tonalidad"], v["pulso"], ["melodia"], ["bajo"], cod,
                      carpeta=carpeta)
        fp = pp.fragmento(pp.compases[0], pp.compases[-1], cod)
        _, clp = R.alinear(fp, fo)
        pares.append({"par": cod, "original": v["original"], "caracter": cfgs[v["original"]].get("caracter"),
                      "M": medidas(fo, clo), "P": medidas(fp, clp)})
    res = {"pares": pares, "resumen": {}}
    for k in ("exacto", "diatonico", "solo_diatonico"):
        d = [p["M"][k] - p["P"][k] for p in pares]
        mas, menos = sum(x > 1e-9 for x in d), sum(x < -1e-9 for x in d)
        nn = mas + menos
        pb = M.binom_bilateral(mas, nn)
        med_m = sorted(p["M"][k] for p in pares)[len(pares) // 2]
        med_p = sorted(p["P"][k] for p in pares)[len(pares) // 2]
        res["resumen"][k] = {"M>P": mas, "M<P": menos, "p": pb, "mediana_M": med_m, "mediana_P": med_p}
        print(f"{k:15} M>P {mas:2d}  M<P {menos:2d}  p = {pb:.3f}   medianas M {med_m:.2f}  P {med_p:.2f}")
    # maestros lentos frente a los demás (todos los del corpus con fragmento en rasgos.json)
    filas = json.loads((M.DATOS / "rasgos.json").read_text(encoding="utf-8"))
    por_car = {}
    for fl in filas:
        if fl["grupo"] != "maestro" or fl["id"] not in pzs:
            continue
        f = pzs[fl["id"]].fragmento(*fl["compases"])
        acs = C.acordes(f)
        m = medidas(f, R.claves_locales(f, acs))
        por_car.setdefault(fl.get("caracter"), []).append(m)
        fl["_sd"] = m
    res["maestros_por_caracter"] = {}
    for car, xs in por_car.items():
        res["maestros_por_caracter"][car] = {k: sum(x[k] for x in xs) / len(xs) for k in ("exacto", "solo_diatonico")}
        print(f"maestros {car}: exacto {res['maestros_por_caracter'][car]['exacto']:.2f}, "
              f"solo diatónico {res['maestros_por_caracter'][car]['solo_diatonico']:.2f} (n={len(xs)})")
    fr = json.loads((M.DATOS / "fronteras.json").read_text(encoding="utf-8"))
    bajos = {x["id"] for x in fr["maestros_bajos"]}
    sd_b = [fl["_sd"]["solo_diatonico"] for fl in filas if fl.get("_sd") and fl["id"] in bajos]
    sd_r = [fl["_sd"]["solo_diatonico"] for fl in filas if fl.get("_sd") and fl["id"] not in bajos]
    res["frontera"] = {"solo_diatonico_bajos": sum(sd_b) / len(sd_b), "solo_diatonico_resto": sum(sd_r) / len(sd_r)}
    print(f"secuencia solo diatónica: 10 maestros más bajos {res['frontera']['solo_diatonico_bajos']:.2f}, "
          f"resto {res['frontera']['solo_diatonico_resto']:.2f}")
    (M.DATOS / "secuencia-diatonica.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
