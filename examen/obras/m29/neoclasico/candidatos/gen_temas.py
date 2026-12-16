# -*- coding: utf-8 -*-
"""Candidatos de tema (F5): cada uno es el dúo de la gavota (a + a′, c. 0–16) con una voz interior mínima.

    python examen/obras/m29/neoclasico/candidatos/gen_temas.py
"""
from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir  # noqa: E402
from notas import leer  # noqa: E402
from voces import diadas  # noqa: E402

DUR = {Fraction(1): "4", Fraction(2): "2", Fraction(3): "2.", Fraction(4): "1"}


def interior(violin: list[str], acordes: list[str], izq: list[str]) -> list[str]:
    """acordes: por compás, «I:2 V7:2» (cifrado:duración en negras); «-» = silencio."""
    ev = leer(violin)
    bajo = leer(izq, ref=48)
    tramos = []  # (inicio, dur, cifrado)
    for i, texto in enumerate(acordes):
        t = Fraction(0) if i == 0 else Fraction(2) + 4 * (i - 1)
        for tok in texto.split():
            c, d = tok.split(":")
            d = Fraction(d)
            tramos.append((t, d, c, i))
            t += d
    techos, bajos, bm, mm = [], [], [], []
    for (t, d, c, i) in tramos:
        alt = [m for (s, dd, m) in ev if m is not None and s < t + d and s + dd > t]
        techos.append(min(alt) if alt else 79)
        bb = [m for (s, dd, m) in bajo if m is not None and s <= t < s + dd]
        bajos.append(bb[0] % 12 if bb else -1)
        bm.append(bb[0] if bb else -1)
        me = [m for (s, dd, m) in ev if m is not None and s <= t < s + dd]
        mm.append(me[0] if me else -1)
    ds = diadas([c for (_, _, c, _) in tramos], techos, bajo_pc=bajos, suelo=55, bajos=bm, melodias=mm)
    compases = [[] for _ in acordes]
    for (t, d, c, i), x in zip(tramos, ds):
        compases[i].append(f"{x}{DUR[d]}" if x else f"r{DUR[d]}")
    return [" ".join(c) for c in compases]


def repetir(a: list[str], cola: dict[int, str]) -> list[str]:
    """a = c. 0–8; la repetición escrita copia c. 1–6 (c. 9–14) y cambia los compases de `cola`."""
    out = list(a) + list(a[1:7])
    for k in sorted(cola):
        out.append(cola[k])
    return out


TEMAS = {
    "a": {
        "titulo": "Tema A (campana)",
        "violin": ["a4-. a-.", "a'2-- g'4-. fis'-.", "e'2-- g4-. g-.", "g'2-- fis'4-. e'-.",
                   "d'2-- b8-. b-. b'4-.", "a8-. a-. a'4-. g'8( fis' e' d')", "d'4-. f'-. e'-. cis'-.",
                   "b4-. e'-. cis'-. d'-.", "e'2-- a4-. a-."],
        "cola_v": {15: "b4-. e'-. g'2--", 16: "fis'2-- r2"},
        "izq": ["r2", "d4-. cis-. b,-. g,-.", "a,2-- cis4-. a,-.", "cis2-- a,2--", "d2-- g,2--", "fis,2-- e,2--",
                "bes,4-. d-. a,2--", "g,2-- a,2--", "a,2-- r2"],
        "cola_i": {15: "g,2-- ees,2--", 16: "d,2-- r2"},
        "acordes": ["-:2", "I:1 V6:1 IV6:1 IV7:1", "V:2 V65:1 V7:1", "V65:2 V7:2", "I:2 IV:2", "I6:2 ii7:2",
                    "bVI:2 V:2", "ii6:2 V7:2", "V:2 -:2"],
        "cola_a": {15: "ii6:2 bII7:2", 16: "I:2 -:2"},
    },
    "b": {
        "titulo": "Tema B (subida con la 7.ª en blanca)",
        "violin": ["fis4-. g-.", "a4-. d'-. cis'2--", "b4-. e'-. d'2--", "cis'4-. fis'-. g'2--",
                   "fis'2-- d'8( e' fis' g')", "a'4-. a'-. b'2--", "bes'4-. f'-. e'-. cis'-.",
                   "d'4-. b-. cis'-. b-.", "a2-- fis4-. g-."],
        "cola_v": {15: "d'4-. e'-. g'2--", 16: "fis'2-- r2"},
        "izq": ["r2", "d4-. e-. fis-. d-.", "g,4-. a,-. b,-. g,-.", "a,4-. b,-. cis-. a,-.", "d2-- b,2--",
                "fis,2-- g,2--", "bes,4-. d-. a,2--", "g,2-- a,2--", "a,2-- r2"],
        "cola_i": {15: "g,2-- ees,2--", 16: "d,2-- r2"},
        "acordes": ["-:2", "I:1 ii7:1 iii:1 I7:1", "IV:1 V:1 vi:1 IV:1", "V:1 vi:1 V65:1 V7:1", "I:2 vi:2",
                    "I6:2 IV:2", "bVI:2 V:2", "ii65:2 V:2", "V:2 -:2"],
        "cola_a": {15: "ii65:2 bII7:2", 16: "I:2 -:2"},
    },
    "c": {
        "titulo": "Tema C (giro y séptimas)",
        "violin": ["a4-. d'-.", "fis'4-. e'8( d') e'4-. cis'-.", "d'2-- e'4-. fis'-.", "g'4-. fis'8( e') fis'4-. d'-.",
                   "e'2-- a4-. g'-.", "fis'4-. b-. a'-. g'-.", "f'4-. d'-. e'-. cis'-.", "d'4-. b-. cis'-. d'-.",
                   "e'2-- a4-. d'-."],
        "cola_v": {15: "d'4-. e'-. g'2--", 16: "fis'2-- r2"},
        "izq": ["r2", "d2-- a,2--", "b,2-- a,4-. g,-.", "e,2-- d2--", "a,2-- a,2--", "d4-. d-. cis-. cis-.",
                "bes,2-- a,2--", "g,2-- a,2--", "a,2-- r2"],
        "cola_i": {15: "g,2-- ees,2--", 16: "d,2-- r2"},
        "acordes": ["-:2", "I:2 V:2", "vi:2 V:1 IV7:1", "ii:2 I:2", "V:2 V7:2", "I:2 V6:1 V65:1",
                    "bVI:2 V:2", "ii65:2 V7:2", "V:2 -:2"],
        "cola_a": {15: "ii65:2 bII7:2", 16: "I:2 -:2"},
    },
}


def main() -> None:
    for letra, t in TEMAS.items():
        violin = repetir(t["violin"], t["cola_v"])
        izq = repetir(t["izq"], t["cola_i"])
        acordes = repetir(t["acordes"], t["cola_a"])
        der = interior(violin, acordes, izq)
        din = ["s2\\mf"] + ["s1"] * 7 + ["s1\\p"] + ["s1"] * 8
        escribir(AQUI / f"tema-{letra}.ly", t["titulo"], violin, der, izq, din=din)
        print("escrito", f"tema-{letra}.ly")


if __name__ == "__main__":
    main()
