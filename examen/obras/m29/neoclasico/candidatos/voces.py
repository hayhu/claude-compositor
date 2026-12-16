# -*- coding: utf-8 -*-
"""Voz interior mínima para los candidatos de tema: díadas de negras o blancas con las notas del cifrado,
por debajo de la melodía, con el enlace más corto. Solo para los candidatos (dúo + una voz interior)."""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(RAIZ))
from herramientas.cifrados import acorde, tonalidad  # noqa: E402

NOMBRES = ["c", "cis", "d", "dis", "e", "f", "fis", "g", "gis", "a", "ais", "b"]
NOMBRES_B = {1: "des", 3: "ees", 6: "ges", 8: "aes", 10: "bes"}


def ly(midi: int, bemoles: bool = False, ref: int = 60) -> str:
    """Altura MIDI → nombre en \\fixed c' (ref = 60) o \\fixed c (ref = 48)."""
    pc = midi % 12
    nombre = NOMBRES_B[pc] if bemoles and pc in NOMBRES_B else NOMBRES[pc]
    octava = (midi - pc) // 12 - (ref // 12)
    return nombre + ("'" * octava if octava > 0 else "," * (-octava))


def _paralela(a0: int, a1: int, b0: int, b1: int) -> bool:
    """5.as u 8.as paralelas (o por movimiento directo a la misma clase) entre dos voces."""
    if a0 == a1 or b0 == b1:
        return False
    i0, i1 = (a0 - b0) % 12, (a1 - b1) % 12
    return i0 == i1 and i0 in (0, 7) and (a1 - a0) * (b1 - b0) > 0


def diadas(cifrados: list[str], techos: list[int], ton: str = "re mayor", bajo_pc: list[int] | None = None,
           suelo: int = 57, bemoles: bool = False, bajos: list[int] | None = None,
           melodias: list[int] | None = None) -> list[str]:
    """Una díada por cifrado; techos[i] = nota más grave de la melodía en ese tramo (la díada queda debajo)."""
    t = tonalidad(ton)
    previa: tuple[int, int] | None = None
    salida = []
    for i, c in enumerate(cifrados):
        if c in ("", "-"):
            salida.append(None)
            previa = None
            continue
        a = acorde(c, t)
        clases = set(a.clases)
        techo = min(techos[i] - 1, 74)
        notas = [m for m in range(suelo, techo + 1) if m % 12 in clases]
        mejor, coste = None, 10 ** 9
        for x, y in itertools.combinations(notas, 2):
            if not 3 <= y - x <= 9:
                continue
            cs = {x % 12, y % 12}
            k = 0
            # Que la díada complete el acorde: no dobla el bajo si puede evitarlo; lleva la 7.ª si la hay.
            if bajo_pc and bajo_pc[i] in cs and len(clases) >= 3:
                k += 3
            if a.septima is not None and a.septima not in cs:
                k += 2
            if a.sensible is not None and a.sensible in cs and techos[i] % 12 == a.sensible:
                k += 8
            if previa:
                k += abs(x - previa[0]) + abs(y - previa[1])
                for v0, v1 in ((previa[0], x), (previa[1], y)):
                    for otras in (bajos, melodias):
                        if otras and otras[i - 1] > 0 and otras[i] > 0 and _paralela(v0, v1, otras[i - 1], otras[i]):
                            k += 40
                if _paralela(previa[1], y, previa[0], x):
                    k += 40
            else:
                k += abs((x + y) / 2 - 64)
            if k < coste:
                mejor, coste = (x, y), k
        if mejor is None:
            salida.append(None)
            previa = None
            continue
        nucleo = c.split(":")[-1]
        bem = bemoles or nucleo.startswith("b") or nucleo.rstrip("0123456789") in ("iv", "i", "v")
        salida.append(f"<{ly(mejor[0], bem)} {ly(mejor[1], bem)}>")
        previa = mejor
    return salida
