"""Nuestras obras con la herramienta (herramientas/evaluador.py: pliega las segundas vueltas antes de cortar en
tramos, como en el entrenamiento) → datos/nuestras-herramienta.json. Versión de git (HEAD), como el estudio.

    python -I docs/investigacion/evaluador-banda/nuestras_herramienta.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import medir as M  # noqa: E402

sys.path.insert(0, str(M.RAIZ))
from herramientas import evaluador as EV  # noqa: E402


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ev = json.loads((AQUI / "datos" / "evaluacion.json").read_text(encoding="utf-8"))
    out = {}
    for carpeta, slug, ton, pulso in M.NUESTRAS:
        ly = M.git_ly(carpeta, slug)
        r = EV.evaluar(ly, ton, pulso, M.SOLISTAS, ["piano-izq"])
        s = r["resumen"]
        antes = ev["nuestras"].get(slug, {}).get("z_todas")
        out[slug] = {"resumen": s, "plegados": len(r["plegados"]), "tramos": len(r["tramos"]), "z_estudio": antes}
        print(f"{slug:24} todas {s['ajustes']['todas']:+.2f} (estudio {"—" if antes is None else f"{antes:+.2f}"})  plegados {len(r['plegados']):2}  "
              + "  ".join(f"{f} {s['familias'][f]:+.1f}({s['lado'][f]})" for f in EV.FAMILIAS)
              + f"  clases {s['clases']}")
    (AQUI / "datos" / "nuestras-herramienta.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                                             encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
