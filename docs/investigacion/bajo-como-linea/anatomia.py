"""Anatomía del bajo en los cuatro grupos (§2 del informe).

    python -I -B docs/investigacion/bajo-como-linea/anatomia.py medir     # → datos/anatomia.json (~5 min)
    python -I -B docs/investigacion/bajo-como-linea/anatomia.py tabla     # tablas de pares y de banda

Pares: maestro–menor (32, bueno-frente-a-simple) y maestro–pastiche (30, misma melodía). Banda: cuantiles de
los maestros del corpus por carácter, y dónde caen los menores, los pastiches y nuestras obras.
"""
from __future__ import annotations

import json
import math
import statistics
import sys
from collections import Counter

import sys as _sys
from pathlib import Path as _P
_sys.path.insert(0, str(_P(__file__).resolve().parent))
import comun_bajo as CB  # noqa: E402
import medidas_bajo as MB

DATOS = CB.DATOS


def medir_todo():
    out = {"pares_menor": [], "pares_pastiche": [], "maestros": [], "menores": [], "nuestras": []}
    for pid, fm, fn in CB.pares_menor():
        out["pares_menor"].append({"par": pid, "maestro": {"id": fm.id, **MB.medir(fm, CB.S.acordes)},
                                   "otro": {"id": fn.id, **MB.medir(fn, CB.S.acordes)}})
        print("par menor", pid, flush=True)
    for cod, fm, fp in CB.pares_pastiche():
        out["pares_pastiche"].append({"par": cod, "maestro": {"id": fm.id, **MB.medir(fm, CB.C.acordes)},
                                      "otro": {"id": cod, **MB.medir(fp, CB.C.acordes)}})
        print("par pastiche", cod, flush=True)
    for pid, c, f in CB.maestros_corpus():
        out["maestros"].append({"id": pid, "caracter": c.get("caracter"), "textura": CB.PR.tipo_textura(c),
                                **MB.medir(f, CB.C.acordes)})
    print("maestros", len(out["maestros"]), flush=True)
    for pid, c, f in CB.menores():
        out["menores"].append({"id": pid, "caracter": c.get("caracter"), **MB.medir(f, CB.S.acordes)})
    print("menores", len(out["menores"]), flush=True)
    for slug, f in CB.nuestras():
        out["nuestras"].append({"id": f.id, "obra": slug, **MB.medir(f, CB.C.acordes)})
    print("nuestras", len(out["nuestras"]), flush=True)
    DATOS.mkdir(exist_ok=True)
    (DATOS / "anatomia.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")


def signos(g, n):
    if n == 0:
        return 1.0
    k = min(g, n - g)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def ok(x):
    return isinstance(x, (int, float)) and x == x


def tabla_pares(filas, nombre):
    print(f"\n## Maestro frente a {nombre} ({len(filas)} pares)\n")
    print("| Medida | Maestro > otro | p | Mediana maestro | Mediana otro |")
    print("|---|---:|---:|---:|---:|")
    res = {}
    for k in MB.ESCALARES:
        d = [(x["maestro"].get(k), x["otro"].get(k)) for x in filas]
        d = [(a, b) for a, b in d if ok(a) and ok(b)]
        g = sum(a > b for a, b in d)
        e = sum(a == b for a, b in d)
        n = len(d) - e
        p = signos(g, n)
        res[k] = {"g": g, "n": n, "p": p, "med_m": statistics.median(a for a, _ in d) if d else None,
                  "med_o": statistics.median(b for _, b in d) if d else None}
        marca = "**" if p < 0.05 else ""
        print(f"| `{k}` | {marca}{g}/{n}{marca} | {p:.3f} | {res[k]['med_m']:.2f} | {res[k]['med_o']:.2f} |")
    return res


def cuantiles(vs):
    vs = sorted(v for v in vs if ok(v))
    if not vs:
        return None
    q = lambda p: vs[min(len(vs) - 1, max(0, round(p * (len(vs) - 1))))]  # noqa: E731
    return {"p10": q(0.1), "p25": q(0.25), "p50": q(0.5), "p75": q(0.75), "p90": q(0.9), "n": len(vs)}


def tabla_banda(d):
    print("\n## Banda del maestro (corpus, todos los caracteres) y dónde caen los otros (medianas)\n")
    print("| Medida | p10 | p25 | p50 | p75 | p90 | Menores | Pastiches | Nuestras |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    banda = {}
    past = [x["otro"] for x in d["pares_pastiche"]]
    for k in MB.ESCALARES:
        q = cuantiles(x.get(k) for x in d["maestros"])
        if not q:
            continue
        banda[k] = q
        med = lambda xs: statistics.median([x[k] for x in xs if ok(x.get(k))]) if xs else float("nan")  # noqa: E731
        print(f"| `{k}` | {q['p10']:.2f} | {q['p25']:.2f} | {q['p50']:.2f} | {q['p75']:.2f} | {q['p90']:.2f} | "
              f"{med(d['menores']):.2f} | {med(past):.2f} | {med(d['nuestras']):.2f} |")
    for car in ("lento", "moderado", "rapido"):
        sub = [x for x in d["maestros"] if x.get("caracter") == car]
        banda[f"por_caracter_{car}"] = {k: cuantiles(x.get(k) for x in sub) for k in MB.ESCALARES}
    return banda


def contar(d, campo):
    res = {}
    for g, xs in (("maestros", d["maestros"]), ("menores", d["menores"]),
                  ("pastiches", [x["otro"] for x in d["pares_pastiche"]]), ("nuestras", d["nuestras"])):
        c = Counter()
        for x in xs:
            for k, v in (x.get(campo) or {}).items():
                c[k] += v
        tot = sum(c.values())
        res[g] = {k: round(v / tot, 2) for k, v in c.most_common()} if tot else {}
        res[g]["_n"] = tot
    return res


def fuera_de_banda(d, banda):
    """Por obra nuestra: medidas cuya mediana cae fuera de p10–p90 del maestro."""
    obras = sorted({x["obra"] for x in d["nuestras"]})
    res = {}
    for o in obras:
        xs = [x for x in d["nuestras"] if x["obra"] == o]
        fila = {}
        for k in MB.ESCALARES:
            if k not in banda:
                continue
            v = [x[k] for x in xs if ok(x.get(k))]
            if not v:
                continue
            m = statistics.median(v)
            if m < banda[k]["p10"]:
                fila[k] = ("bajo", round(m, 2))
            elif m > banda[k]["p90"]:
                fila[k] = ("alto", round(m, 2))
        res[o] = fila
    return res


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    if argv and argv[0] == "medir":
        medir_todo()
        return 0
    d = json.loads((DATOS / "anatomia.json").read_text(encoding="utf-8"))
    res = {"menor": tabla_pares(d["pares_menor"], "menor"), "pastiche": tabla_pares(d["pares_pastiche"], "pastiche")}
    res["banda"] = tabla_banda(d)
    res["cad_prep"] = contar(d, "cad_prep")
    res["semicad_prep"] = contar(d, "semicad_prep")
    res["pedal_grado"] = contar(d, "pedal_grado")
    res["fuera_de_banda"] = fuera_de_banda(d, res["banda"])
    print("\n## Preparación de la cadencia (proporción de llegadas 5→1, lo que precede al 5)\n")
    for g, v in res["cad_prep"].items():
        print(g, v)
    print("\n## Semicadencias (lo que precede al 5)\n")
    for g, v in res["semicad_prep"].items():
        print(g, v)
    print("\n## Grado de los pedales\n")
    for g, v in res["pedal_grado"].items():
        print(g, v)
    print("\n## Nuestras obras fuera de la banda p10–p90 del maestro\n")
    for o, v in res["fuera_de_banda"].items():
        print(o, v)
    (DATOS / "anatomia-resumen.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
