"""¿Pierde algo el evaluador con los tramos v3 (solapados, con el final y 1,5 notas por compás)?

    python docs/investigacion/jueces-audio/banco/regresion_cobertura.py     # → regresion-cobertura.json

1. Los 20 pares maestro–pastiche de LLM de la prueba apartada (`evaluacion.json`), puntuados desde
   `rasgos.json`: son fragmentos sueltos, que no pasan por los tramos de obra; deben seguir 20/20.
2. Las obras y versiones de `evaluador-banda/evaluar21.py` (§9.4 de `evaluador-banda.md`): particellas del
   Scherzo (J2: c > b > a) y las versiones de git (revisiones aceptadas), con los tramos v2 y v3.
"""
from __future__ import annotations

import importlib.util
import json
import statistics
import sys
import tomllib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
sys.path.insert(0, str(RAIZ))
from herramientas import evaluador as EV  # noqa: E402

EST = RAIZ / "docs" / "investigacion" / "evaluador-banda"


def pares_llm(B, mod) -> dict:
    filas = {f["id"]: f for f in json.loads((EST / "datos" / "rasgos.json").read_text(encoding="utf-8"))["filas"]
             if f["prueba"] is True}
    ev = json.loads((EST / "datos" / "evaluacion.json").read_text(encoding="utf-8"))["prueba"]["pares_llm"]
    ok = 0
    for x in ev["detalle"]:
        za = B.puntuar(filas[x["original"]]["rasgos"], mod)["ajustes"][x["ajuste"]]["z"]
        zb = B.puntuar(filas[x["pastiche"]]["rasgos"], mod)["ajustes"][x["ajuste"]]["z"]
        ok += za > zb
    return {"aciertos": ok, "n": len(ev["detalle"])}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    B, M, mod, ltm = EV._modulos()
    out = {"pares_llm": pares_llm(B, mod)}
    print("pares LLM", out["pares_llm"])
    spec = importlib.util.spec_from_file_location("e21", EST / "evaluar21.py")
    sys.path.insert(0, str(EST))
    e21 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(e21)
    obras = {}
    for x in e21.obras_a_medir():
        plan = tomllib.loads(Path(x["plan"]).read_text(encoding="utf-8"))
        ton, pulso, mel, baj = e21._plan_args(plan)
        fila = {k: str(v) for k, v in x.items() if k in ("serie", "rev")} | {"orden": x.get("orden")}
        for ver, sol in (("v2", False), ("v3", True)):
            try:
                r = EV.evaluar(Path(x["ly"]).resolve(), ton, pulso, mel, baj, solapar=sol)
            except (SystemExit, Exception) as e:  # noqa: BLE001
                fila[ver] = {"error": str(e)[:200]}
                continue
            fila[ver] = {"todas": r["resumen"]["ajustes"]["todas"], "forma": r["resumen"]["familias"]["forma"],
                         "tramos": len(r["tramos"]), "cobertura": r.get("cobertura")}
        obras[x["clave"]] = fila
        print(x["clave"], {v: fila.get(v, {}).get("todas") for v in ("v2", "v3")},
              {v: fila.get(v, {}).get("tramos") for v in ("v2", "v3")}, flush=True)
    out["obras"] = obras
    (AQUI / "regresion-cobertura.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
