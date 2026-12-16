"""Pruebas de herramientas/evaluador.py (evaluador de banda congelado).

    python -m herramientas.pruebas.test_evaluador

1. El modelo y el LTM se cargan: cuatro familias, tres clases, la guardia de sobrerrepetición y la banda.
2. Las dos melodías sintéticas de test_superficie sobre la misma armonía: la que repite su célula, va por
   grados y respira (BUENA) debe quedar más dentro de la banda que la que arpegia cada acorde y cambia de figura
   en cada compás (SIMPLE), en el ajuste de melodía; y el modo «A frente a B» debe elegir BUENA.
3. Goodhart: la misma BUENA con su primer compás en bucle 16 veces debe BAJAR, no subir (sin la guardia,
   el modelo de la primera pasada le daba z = +8,5).
4. Coherencia con el estudio: el modelo congelado puntúa las filas de prueba de datos/rasgos.json como
   en datos/evaluacion.json (si están).
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

from herramientas import evaluador as EV
from herramientas.pruebas import test_superficie as TS

RAIZ = Path(__file__).resolve().parents[2]


def _ly(dir_: Path, nombre: str, mel: list[str]) -> Path:
    ly = dir_ / f"{nombre}.ly"
    ly.write_text(TS.CABEZA % (" |\n".join(mel) + " |", " |\n".join(TS.BAJO) + " |"), encoding="utf-8")
    return ly


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    fallos = []
    B, M, mod, ltm = EV._modulos()
    if set(mod["familias"]) != set(EV.FAMILIAS) or mod["clases"] != ["maestro", "menor", "llm"]:
        fallos.append("familias o clases del modelo inesperadas")
    if "guardia" not in mod or "banda" not in mod:
        fallos.append("al modelo le falta la guardia o la banda")
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        rb = EV.evaluar(_ly(d, "buena", TS.BUENA), "re mayor", "4", ["violin"], ["piano-izq"])
        rs = EV.evaluar(_ly(d, "simple", TS.SIMPLE), "re mayor", "4", ["violin"], ["piano-izq"])
        rx = EV.evaluar(_ly(d, "buena-x16", [TS.BUENA[0]] * 16), "re mayor", "4", ["violin"], ["piano-izq"])
    zb, zs, zx = (r["resumen"]["ajustes"]["melodia"] for r in (rb, rs, rx))
    print(f"melodía: BUENA {zb:+.2f}  SIMPLE {zs:+.2f}  BUENA con un compás ×16 {zx:+.2f}")
    if not zb > zs:
        fallos.append(f"BUENA ({zb:+.2f}) no supera a SIMPLE ({zs:+.2f})")
    if EV.comparar(rb, rs)["mejor"] != "A":
        fallos.append("«A frente a B» no elige BUENA")
    if not zx < zb:
        fallos.append(f"Goodhart: el compás en bucle ({zx:+.2f}) no baja respecto a BUENA ({zb:+.2f})")
    # coherencia con el estudio
    est = RAIZ / "docs" / "investigacion" / "evaluador-banda" / "datos"
    if (est / "rasgos.json").exists() and (est / "evaluacion.json").exists():
        filas = [f for f in json.loads((est / "rasgos.json").read_text(encoding="utf-8"))["filas"] if f["prueba"] is True]
        ev = json.loads((est / "evaluacion.json").read_text(encoding="utf-8"))
        ref = {x["cod"]: x["dz"] for x in ev["prueba"]["pares_menor"]["detalle"]}
        g = {f["id"]: f for f in filas}
        malos = 0
        for x in ev["prueba"]["pares_menor"]["detalle"]:
            a, b = g.get(x["maestro"]), g.get(x["menor"])
            if a and b:
                dz = B.puntuar(a["rasgos"], mod)["ajustes"]["todas"]["z"] - B.puntuar(b["rasgos"], mod)["ajustes"]["todas"]["z"]
                malos += abs(dz - ref[x["cod"]]) > 1e-6
        print(f"coherencia con evaluacion.json: {len(ref) - malos}/{len(ref)} pares iguales")
        if malos:
            fallos.append(f"{malos} pares de prueba puntúan distinto que en evaluacion.json")
    for f in fallos:
        print("FALLO:", f)
    print("OK" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
