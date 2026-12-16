# -*- coding: utf-8 -*-
"""Lector mínimo de una línea LilyPond en \\fixed (notas sueltas, sin acordes): (inicio en negras, dur, midi)."""
from __future__ import annotations

import re
from fractions import Fraction

BASE = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
RE_NOTA = re.compile(r"^([a-g])((?:is|es|s)*)([',]*)(\d+\.?)?")


def leer(compases: list[str], ref: int = 60, anacrusa: Fraction = Fraction(2)) -> list[tuple[Fraction, Fraction, int | None]]:
    """Devuelve eventos con el inicio en negras desde el comienzo del c. 0 (la anacrusa)."""
    eventos = []
    t = Fraction(0)
    dur = Fraction(1)
    for i, c in enumerate(compases):
        inicio_compas = Fraction(0) if i == 0 else anacrusa + 4 * (i - 1)
        t = inicio_compas
        texto = re.sub(r"\\key\s+\w+\s+\\\w+", " ", c.rstrip("!"))
        texto = re.sub(r"\\(?:markup|tempo)\s+(?:\\\w+\s+)*\"[^\"]*\"(?:\s*\d+\.?\s*=\s*\d+)?", " ", texto)
        texto = re.sub(r"\\[a-zA-Z]+(\s*\"[^\"]*\")?", " ", texto)
        texto = re.sub(r"\^\"[^\"]*\"|_\"[^\"]*\"", " ", texto)
        for tok in texto.split():
            tok = tok.lstrip("([~")
            if not tok:
                continue
            if tok[0] in "rs":
                m = re.match(r"^[rs](\d+\.?)?", tok)
                if m and m.group(1):
                    dur = _dur(m.group(1))
                eventos.append((t, dur, None))
                t += dur
                continue
            m = RE_NOTA.match(tok)
            if not m:
                continue
            letra, alt, oct_, d = m.groups()
            pc = BASE[letra] + alt.count("is") - alt.count("es") - (1 if alt == "s" else 0)
            octava = oct_.count("'") - oct_.count(",")
            if d:
                dur = _dur(d)
            eventos.append((t, dur, ref + pc + 12 * octava))
            t += dur
    return eventos


def _dur(d: str) -> Fraction:
    punto = d.endswith(".")
    v = Fraction(4, int(d.rstrip(".")))
    return v * Fraction(3, 2) if punto else v


def minimos_por_medio(compases: list[str], ref: int = 60) -> list[int]:
    """Nota más grave que suena en cada medio compás (el c. 0 es un medio compás)."""
    ev = leer(compases, ref)
    n = 1 + 2 * (len(compases) - 1)
    salida = []
    for k in range(n):
        a, b = Fraction(2 * k), Fraction(2 * k + 2)
        alturas = [m for (s, d, m) in ev if m is not None and s < b and s + d > a]
        salida.append(min(alturas) if alturas else 79)
    return salida
