"""Comprueba que un pastiche compila y tiene los compases del plan (lo usa el compositor).

    python -I docs/investigacion/discriminador-superficie/comprobar.py <PSnn.ly>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
from herramientas.analizar import leer_eventos  # noqa: E402
from herramientas.compilar import compilar  # noqa: E402

ly = Path(sys.argv[1]).resolve()
codigo = ly.stem
carpeta = C.AQUI / "salida" / codigo
res = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
if not res.ok or res.eventos is None:
    print("NO COMPILA")
    for m in getattr(res, "mensajes", [])[:15]:
        print(" ", m)
    sys.exit(1)
ev = leer_eventos(res.eventos)
avisos = [m for m in getattr(res, "mensajes", []) if "warning" in str(m).lower() or "aviso" in str(m).lower()]
plan = (ly.parent / "plan.md").read_text(encoding="utf-8")
n = int(plan.split("- Extensión: ")[1].split(" ")[0])
comp = {}
for e in ev:
    if e.tipo == "nota":
        comp.setdefault(e.pentagrama, set()).add(e.compas)
print("Compila.")
for k, v in comp.items():
    print(f"  {k}: notas en los compases {min(v)}–{max(v)} ({len(v)} compases con notas); el plan pide {n}")
for m in avisos[:10]:
    print("  aviso:", m)
