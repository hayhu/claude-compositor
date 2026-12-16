"""Evaluador compuesto: modelo congelado (A), modelo ciego a la guía (B) y juez LLM D+E (J), medidos en
comparaciones que no se usaron para construir ninguno de los tres.

    python -I docs/investigacion/discriminador-superficie/compuesto.py     # → datos/compuesto.json

Comparaciones con verdad conocida (la primera pieza es la mejor):
- MN: original frente a pastiche normal del lote de validación (11; sin mendelssohn-op85-1, que el juez
  vio en sus ejemplos);
- MI: original frente a pastiche informado (7);
- LX: original frente a una lesión (18; sin las de sin_respirar, cuya verdad no está clara: el juez
  prefirió dos de tres veces la versión rellena).
Sin verdad: NI (normal frente a informado), donde se mira el acuerdo.
"""
import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelo as M  # noqa: E402


def main():
    val = json.loads((M.DATOS / "validacion.json").read_text(encoding="utf-8"))["piezas"]
    juez = json.loads((M.DATOS / "juez.json").read_text(encoding="utf-8"))["pares"]
    les = json.loads((M.DATOS / "lesiones.json").read_text(encoding="utf-8"))["piezas"]
    lj = json.loads((M.DATOS / "lesiones-juez.json").read_text(encoding="utf-8"))["pares"]
    comps = []      # (clase, votos {A, B, J}: True si prefiere la primera)
    for j, p in juez.items():
        x = p["primero"]
        y = p["B"] if p["A"] == x else p["A"]
        v = {"A": val[x]["A"] > val[y]["A"], "B": val[x]["B"] > val[y]["B"], "J": p["elegido"] == x}
        comps.append({"clase": p["tipo"], "par": f"{x}/{y}", "votos": v})
    for j, p in lj.items():
        x = les[p["maestro"]]["lesiones"][p["lesion"]]
        v = {"A": x["caida"] > 0, "B": x["caida_B"] > 0, "J": p["original_gana"]}
        comps.append({"clase": "LX" if p["lesion"] != "sin_respirar" else "LR", "par": f"{p['maestro']}~{p['lesion']}",
                      "votos": v})
    reglas = {
        "A": lambda v: v["A"], "B": lambda v: v["B"], "J": lambda v: v["J"],
        "mayoría A+B+J": lambda v: v["A"] + v["B"] + v["J"] >= 2,
        "J salvo que A y B digan lo contrario": lambda v: v["J"] if (v["A"] or v["B"]) else False,
        "A y J a la vez": lambda v: v["A"] and v["J"],
    }
    res = {"reglas": {}, "NI": {}, "comparaciones": comps}
    con_verdad = [c for c in comps if c["clase"] in ("MN", "MI", "LX")]
    print(f"Aciertos en {len(con_verdad)} comparaciones con verdad (MN {sum(c['clase'] == 'MN' for c in comps)},"
          f" MI {sum(c['clase'] == 'MI' for c in comps)}, LX {sum(c['clase'] == 'LX' for c in comps)})")
    for nombre, f in reglas.items():
        por = {k: sum(f(c["votos"]) for c in con_verdad if c["clase"] == k) for k in ("MN", "MI", "LX")}
        tot = sum(por.values())
        res["reglas"][nombre] = {"total": tot, "n": len(con_verdad), **por}
        print(f"  {nombre:38} {tot:2d}/{len(con_verdad)}   MN {por['MN']}  MI {por['MI']}  LX {por['LX']}")
    ni = [c for c in comps if c["clase"] == "NI"]
    for k in ("A", "B", "J"):
        res["NI"][k] = sum(not c["votos"][k] for c in ni)            # el informado (segundo) gana
    res["NI"]["n"] = len(ni)
    res["NI"]["los_tres"] = sum(all(not c["votos"][k] for k in "ABJ") for c in ni)
    print(f"NI: el informado gana en A {res['NI']['A']}/{len(ni)}, B {res['NI']['B']}/{len(ni)}, J {res['NI']['J']}/{len(ni)};"
          f" en los tres a la vez {res['NI']['los_tres']}/{len(ni)}")
    lr = [c for c in comps if c["clase"] == "LR"]
    print("sin_respirar (verdad dudosa): " + "; ".join(f"{c['par']} A {c['votos']['A']} B {c['votos']['B']} J {c['votos']['J']}"
                                                     for c in lr))
    # acuerdo entre evaluadores en todas las comparaciones
    res["acuerdo"] = {f"{a}-{b}": sum(c["votos"][a] == c["votos"][b] for c in comps) / len(comps)
                      for a, b in itertools.combinations("ABJ", 2)}
    print("acuerdo:", {k: round(v, 2) for k, v in res["acuerdo"].items()})
    (M.DATOS / "compuesto.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
