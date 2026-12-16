"""Común a la sencillez justa: cargar un `.ly` de contrafáctico como pieza (`superficie_nucleo`), su texto a
ciegas (el formato de `bfs.texto`) y sus medidas (superficie A y rasgos de capas)."""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BFS = AQUI.parent / "bueno-frente-a-simple"
sys.path.insert(0, str(BFS))
import bfs  # noqa: E402

S = bfs.S
RAIZ = bfs.RAIZ


def cargar(ly: Path, tonalidad: str, pulso: str, melodia: list[str], bajo: list[str] | None = None):
    ly = Path(ly).resolve()
    return S.cargar(ly, tonalidad, pulso, melodia, bajo or ["piano-izq"], ly.stem, carpeta=RAIZ / "salida" / ly.stem)


def texto(p, letra: str, tonica_destino: int | None, tipo: str = "completa") -> str:
    desp = 0 if tonica_destino is None else bfs.desplazamiento(p, tonica_destino)
    return bfs.texto(p, letra, desp, tipo)
