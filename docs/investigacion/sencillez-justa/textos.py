"""Partituras en texto (completa y reducida) de los fragmentos plegados de los pares de la sencillez justa,
en su tonalidad original. Reutiliza `bueno-frente-a-simple/bfs.py` sin modificarlo.

    python -I docs/investigacion/sencillez-justa/textos.py <id> [<id>...]
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "bueno-frente-a-simple"))
import bfs  # noqa: E402

if __name__ == "__main__":
    pares = {p["maestro"]: p for p in bfs.pares()} | {p["menor"]: p for p in bfs.pares()}
    for pid in sys.argv[1:]:
        try:
            f, cs = bfs.fragmento(pid, pares.get(pid))
        except Exception as e:  # noqa: BLE001
            print(pid, "FALLA", e)
            continue
        (AQUI / "textos" / f"{pid}.md").write_text(bfs.texto(f, pid, 0, "completa"), encoding="utf-8")
        (AQUI / "textos" / f"{pid}.red.md").write_text(bfs.texto(f, pid, 0, "reducida"), encoding="utf-8")
        print(pid, "compases", cs[0], "-", cs[-1], len(cs))
