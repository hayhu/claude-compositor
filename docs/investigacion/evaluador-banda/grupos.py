"""Los tres grupos del evaluador de banda (maestro, menor, LLM) y la prueba apartada.

    python -I docs/investigacion/evaluador-banda/grupos.py        # → datos/grupos.json y datos/particion.json

**Grupos.**
- *maestro*: `repertorio/corpus.toml` (sin la cuerda sola, que no tiene acompañamiento aparte) y los maestros
  de `repertorio/corpus-pedagogico.toml` (`nivel = "maestro"`).
- *menor*: los de `corpus-pedagogico.toml` con `nivel = "menor"`.
- *llm*: los pastiches de `discriminador-superficie/pastiches/` (PS, PV, PI: melodía y acompañamiento escritos por
  el LLM sobre el plan armónico del original, en dos pentagramas) y de `discriminador-armonia-capas/pastiches/`
  (AC: la melodía del original, nota a nota, y el acompañamiento del LLM). Cada pastiche lleva el compositor de su
  original: es el estilo que imita, y así nunca cae en un lado de la partición distinto del de su original.

**Prueba apartada** (se fija aquí, una vez, antes de medir nada; los modelos no la leen):
1. las obras que aparta `sencillez-justa.md` por usarse en los ejemplos del juez v2: Schubert D 899/1 y AC07,
   Schumann op. 124/16 y Kuhlau op. 20/1-II, op. 68/1 y Burgmüller op. 100/1, Mozart K. 379 (tema) y Laub op. 7;
   y los pastiches de esas obras (PS11, sobre op. 68/1);
2. un 25 % más de cada grupo **por compositor**: compositores enteros, elegidos al azar (semilla fija) entre los
   que pueden ir enteros a la prueba, hasta acercarse al 25 % de maestros, de pastiches y de menores.
   - No pueden ir enteros: los de las obras forzadas de 1 (Mozart, Schumann, Schubert, Burgmüller: el resto de
     sus obras se queda en el entrenamiento, y esa fuga de compositor se declara) y los de los ejemplos del
     juez de exp3, que deben quedarse fuera de la prueba (Schumann op. 68/6, Mozart K. 331 Menuetto,
     Mendelssohn op. 85/1, Händel HWV 370/3, Chaikovski op. 37a/1).
   - Kuhlau y Laub van enteros (todas sus obras son pocas y una está forzada).
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import tomllib
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
INV = RAIZ / "docs" / "investigacion"
DATOS = AQUI / "datos"
SEMILLA = 20261215

FORZADAS = ["schubert-d899-1", "AC07", "schumann-op124-16", "kuhlau-op20-1-2", "schumann-op68-1",
            "burgmuller-op100-1", "mozart-k379-tema", "laub-op7"]
EJEMPLOS_EXP3 = ["schumann-op68-6", "mozart-k331-menuetto", "mendelssohn-op85-1", "handel-hwv370-3",
                 "chaikovski-op37-1"]
COMPOSITORES_ENTEROS_FORZADOS = {"F. Kuhlau", "F. Laub"}


def compositor(c: str) -> str:
    return c.split(",")[0].replace("(atr.)", "").strip()


def items() -> list[dict]:
    res = []
    vistos = set()
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for p in tomllib.loads((RAIZ / "repertorio" / man).read_text(encoding="utf-8"))["pieza"]:
            if p["id"] in vistos:
                continue
            vistos.add(p["id"])
            nivel = p.get("nivel", "maestro")
            if set(p["melodia"]) & set(p["bajo"]):
                continue                                   # cuerda sola: no hay acompañamiento aparte
            res.append({"id": p["id"], "grupo": nivel, "compositor": compositor(p["compositor"]),
                        "caracter": p.get("caracter"), "manifiesto": man, "ly": p["ly"],
                        "tonalidad": p["tonalidad"], "pulso": str(p.get("pulso", "4")),
                        "melodia": list(p["melodia"]), "bajo": list(p["bajo"]),
                        "instrumentacion": p.get("instrumentacion", "")})
    por_id = {x["id"]: x for x in res}
    claves = [("superficie", INV / "discriminador-superficie" / "datos" / "clave.json"),
              ("superficie", INV / "discriminador-superficie" / "datos" / "clave-validacion.json"),
              ("capas", INV / "discriminador-armonia-capas" / "datos" / "clave.json")]
    for estudio, ruta in claves:
        for cod, info in sorted(json.loads(ruta.read_text(encoding="utf-8")).items()):
            orig = por_id[info["original"]]
            carpeta = ("discriminador-superficie" if estudio == "superficie" else "discriminador-armonia-capas")
            res.append({"id": cod, "grupo": "llm", "compositor": orig["compositor"], "caracter": orig["caracter"],
                        "tipo_llm": "melodia" if estudio == "superficie" else "acompanamiento",
                        "informado": cod.startswith("PI"),
                        "original": info["original"], "compases_original": info["compases"],
                        "ly": f"docs/investigacion/{carpeta}/pastiches/{cod}/{cod}.ly",
                        "tonalidad": info["tonalidad"], "pulso": str(info["pulso"]),
                        "melodia": ["melodia"],
                        "bajo": ["bajo"] if estudio == "superficie" else [info["pentagramas"][-1]]})
    return res


def particion(its: list[dict]) -> dict:
    rnd = random.Random(SEMILLA)
    por_id = {x["id"]: x for x in its}
    prueba = set(FORZADAS)
    # pastiches de las obras forzadas
    prueba |= {x["id"] for x in its if x["grupo"] == "llm" and x["original"] in prueba}
    no_enteros = {por_id[i]["compositor"] for i in FORZADAS} - COMPOSITORES_ENTEROS_FORZADOS
    no_enteros |= {por_id[i]["compositor"] for i in EJEMPLOS_EXP3}
    n_tot = Counter(x["grupo"] for x in its)
    objetivo = {g: round(0.25 * n) for g, n in n_tot.items()}

    def cuenta(comps: set[str]) -> Counter:
        sel = {x["id"] for x in its if x["compositor"] in comps} | prueba
        return Counter(por_id[i]["grupo"] for i in sel)

    # menores: Kuhlau y Laub enteros, y compositores al azar hasta el objetivo
    comps_menor = sorted({x["compositor"] for x in its if x["grupo"] == "menor"} - no_enteros
                         - COMPOSITORES_ENTEROS_FORZADOS)
    # maestros (y con ellos sus pastiches)
    comps_maestro = sorted({x["compositor"] for x in its if x["grupo"] == "maestro"} - no_enteros)
    candidatos = []
    for r in range(1, 6):
        for sub in itertools.combinations(comps_maestro, r):
            c = cuenta(set(sub))
            if abs(c["maestro"] - objetivo["maestro"]) <= 3 and abs(c["llm"] - objetivo["llm"]) <= 3:
                candidatos.append(sub)
    elegido_maestro = rnd.choice(candidatos)
    cand_menor = []
    for r in range(1, 6):
        for sub in itertools.combinations(comps_menor, r):
            c = cuenta(set(sub) | COMPOSITORES_ENTEROS_FORZADOS)
            if abs(c["menor"] - objetivo["menor"]) <= 1:
                cand_menor.append(sub)
    elegido_menor = rnd.choice(cand_menor)
    comps = set(elegido_maestro) | set(elegido_menor) | COMPOSITORES_ENTEROS_FORZADOS
    prueba |= {x["id"] for x in its if x["compositor"] in comps}
    # los ejemplos de exp3 y sus pastiches, nunca en la prueba
    for i in EJEMPLOS_EXP3:
        assert i not in prueba, i
    fuga = sorted(i for i in prueba if por_id[i]["compositor"] in no_enteros)
    return {"semilla": SEMILLA, "objetivo": objetivo,
            "compositores_enteros": sorted(comps), "candidatos_maestro": len(candidatos),
            "candidatos_menor": len(cand_menor),
            "prueba": sorted(prueba), "fuga_de_compositor": fuga,
            "cuenta_prueba": dict(Counter(por_id[i]["grupo"] for i in prueba)),
            "cuenta_total": dict(n_tot)}


def cargar_grupos() -> tuple[list[dict], dict]:
    its = json.loads((DATOS / "grupos.json").read_text(encoding="utf-8"))
    part = json.loads((DATOS / "particion.json").read_text(encoding="utf-8"))
    prueba = set(part["prueba"])
    for x in its:
        x["prueba"] = x["id"] in prueba
    return its, part


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    DATOS.mkdir(exist_ok=True)
    its = items()
    ruta = DATOS / "particion.json"
    if ruta.exists():
        print("la partición ya existe: no se rehace (prueba apartada desde el principio)")
        part = json.loads(ruta.read_text(encoding="utf-8"))
    else:
        part = particion(its)
        ruta.write_text(json.dumps(part, ensure_ascii=False, indent=1), encoding="utf-8")
    (DATOS / "grupos.json").write_text(json.dumps(its, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in part.items() if k != "prueba"}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
