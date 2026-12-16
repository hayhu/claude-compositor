"""Obras enteras de la familia «obra» y su prueba apartada (por compositor), fijada una vez antes de medir.

    python -I docs/investigacion/evaluador-obra/grupos_obra.py      # → datos/obras.json y datos/particion.json

- **Obras:** los maestros de `repertorio/corpus.toml` y los maestros y menores de `corpus-pedagogico.toml`, enteros
  (las repeticiones desplegadas en los envoltorios del corpus). Fuera:
  - la cuerda sola (melodía y bajo en el mismo pentagrama: no hay capas debajo);
  - **todas las obras de la prueba apartada de `evaluador-banda/`** (`evaluador-banda/datos/particion.json`), ni en
    el entrenamiento ni en esta prueba: así aquella prueba sigue limpia para cuando se junten las familias. Se van con
    ella Beethoven, Brahms, Grieg, Rieding, Kuhlau, Laub, Dussek, Behr y Pleyel enteros.
- **Prueba apartada:** compositores enteros elegidos al azar (semilla fija) hasta ≈ 25 % de los maestros y de los
  menores. Los modelos no la leen; se mira una vez, al final (`evaluar_obra.py prueba`).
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
DATOS = AQUI / "datos"
SEMILLA = 20261216
PRUEBA_V2 = RAIZ / "docs" / "investigacion" / "evaluador-banda" / "datos" / "particion.json"


def compositor(c: str) -> str:
    return c.split(",")[0].replace("(atr.)", "").strip()


def obras() -> list[dict]:
    v2 = set(json.loads(PRUEBA_V2.read_text(encoding="utf-8"))["prueba"])
    res, vistos = [], set()
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for p in tomllib.loads((RAIZ / "repertorio" / man).read_text(encoding="utf-8"))["pieza"]:
            if p["id"] in vistos:
                continue
            vistos.add(p["id"])
            if set(p["melodia"]) & set(p["bajo"]) or p["id"] in v2:
                continue
            res.append({"id": p["id"], "grupo": p.get("nivel", "maestro"), "compositor": compositor(p["compositor"]),
                        "caracter": p.get("caracter"), "manifiesto": man, "ly": p["ly"],
                        "pulso": str(p.get("pulso", "4")), "melodia": list(p["melodia"]), "bajo": list(p["bajo"]),
                        "tempo_negra": p.get("tempo_negra"), "fragmento": p.get("fragmento"),
                        "grupos": p.get("grupos", [])})
    return res


def particion(its: list[dict]) -> dict:
    rnd = random.Random(SEMILLA)
    n = Counter(x["grupo"] for x in its)
    obj = {g: round(0.25 * k) for g, k in n.items()}
    elegidos = {}
    for g in ("maestro", "menor"):
        por = Counter(x["compositor"] for x in its if x["grupo"] == g)
        comps = sorted(por)
        cand = []
        for r in range(1, 5):
            for sub in itertools.combinations(comps, r):
                k = sum(por[c] for c in sub)
                # ningún compositor con más de la mitad del grupo, y cerca del 25 %
                if abs(k - obj[g]) <= 2 and max(por[c] for c in sub) <= 0.5 * n[g]:
                    cand.append(sub)
        elegidos[g] = rnd.choice(cand)
    comps = set(elegidos["maestro"]) | set(elegidos["menor"])
    prueba = sorted(x["id"] for x in its if x["compositor"] in comps)
    return {"semilla": SEMILLA, "objetivo": obj, "compositores": {g: list(v) for g, v in elegidos.items()},
            "prueba": prueba, "cuenta_prueba": dict(Counter(x["grupo"] for x in its if x["id"] in prueba)),
            "cuenta_total": dict(n)}


def cargar() -> tuple[list[dict], set[str]]:
    its = json.loads((DATOS / "obras.json").read_text(encoding="utf-8"))
    prueba = set(json.loads((DATOS / "particion.json").read_text(encoding="utf-8"))["prueba"])
    for x in its:
        x["prueba"] = x["id"] in prueba
    return its, prueba


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    DATOS.mkdir(exist_ok=True)
    its = obras()
    ruta = DATOS / "particion.json"
    if ruta.exists():
        print("la partición ya existe: no se rehace")
        part = json.loads(ruta.read_text(encoding="utf-8"))
    else:
        part = particion(its)
        ruta.write_text(json.dumps(part, ensure_ascii=False, indent=1), encoding="utf-8")
    (DATOS / "obras.json").write_text(json.dumps(its, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in part.items() if k != "prueba"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
