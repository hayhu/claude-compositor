# -*- coding: utf-8 -*-
"""Particellas (F6) de la Gavota con musette: el dúo de toda la obra con su voz interior.

    python examen/obras/m29/neoclasico/candidatos/gen_obra.py
Escribe particella-a-gavota.ly y particella-b-gavota.ly en la carpeta de la obra (el nombre lleva «gavota» para
que su carpeta de salida/ no choque con otras particellas).
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OBRA = AQUI.parent
sys.path.insert(0, str(AQUI))
from lyb import escribir  # noqa: E402

# ---------------------------------------------------------------- A: gavota (c. 0–16), a + a′ con la cadencia torcida
V_A1 = [r"a4-.\mf a-.", "a'2-- g'4-. fis'-.", "e'2-- g4-. g-.", "g'2-- fis'4-. e'-.", "d'2-- b8-. b-. b'4-.",
        "a8-. a-. a'4-. g'8( fis' e' d')", "d'4-. f'-. e'-. cis'-.", "b4-. e'-. cis'-. d'-.", r"e'2-- a4-.\p a-."]
V_A2 = V_A1[1:7] + ["b4-. e'-. g'2--", r"fis'2-- fis'8(\p^\markup \italic dolce e' d' fis')"]
D_A1 = ["r2", "fis4-. e-. d-. b,-.", "cis4-. b,-. a,-. cis-.", "a,4-. b,-. cis-. e-.", "fis4-. e-. d2--",
        "d4-. cis-. b,2--", "d2-- e2--", "b,2-- cis2--", "<a, cis>2-- r2"]
D_A2 = D_A1[1:7] + ["<b, e>2-- <g, des>2--", "<a, d>2-- r2"]
I_A1 = ["r2", "d4-. cis-. b,-. g,-.", "a,2-- cis4-. e-.", "cis2-- a,2--", "fis,2-- g,2--", "d2-- g,2--",
        "bes,4-. d-. a,2--", "g,2-- a,2--", "a,2-- r2"]
I_A2 = I_A1[1:7] + ["g,2-- ees,2--", "d,2-- r2"]

# ---------------------------------------------------------------- B: musette en sol (c. 17–24) y RT (c. 25–26)
KG, KD = r"\key g \major ", r"\key d \major "
V_B1 = [KG + "g'4.( fis'8) e'8( d' c' b)", "c'4.( e'8) d'8( b g b)", "c'8( e' a' g') f'8( e' d' c')", "b2( g4) r4"]
D_B1 = [KG + "<b, d>2 <c e>2", "<c e>2 <b, g>2", "<c e>2 <b, f>2", "d4-- c-- d2--"]
I_B1 = [KG + "<g, d>1~", "<g, d>1~", "<g, d>1~", "<g, d>1~"]
# a: diálogo por miembros (P2): el piano canta, el violín hace la gaita en sus cuerdas al aire y responde con la
# subida a la cima; la cuña del bajo (P4)
V_B2a = [r"<g, d>4--\mp <g, d>4-. <g, d>4-- <g, d>4-.", r"<g, d>4-- <g, d>4-. <g, d>4-- r8 d'8(\<",
         r"e'8 g' a' c'' e''4)\f d''8-. c''-.", r"b'2-- d4-.\p d-."]
D_B2a = ["<b g'>4.( fis'8) e'8( d' c' b)", "<e c'>4.( e'8) bes4( b4)", "<e a c'>2 <d fis a>2", "<g b d'>2-- r2"]
I_B2a = ["<g, d>1~", "<g, d>1", "<c, c>2 <d, d>2", "<g,, g,>2-- r2"]
# b: el violín canta las dos frases sobre el bordón, sin cuña (el bordón sigue hasta el c. 24)
V_B2b = [r"g''4.(\mf fis''8) e''8( d'' c'' b')", "c''4.( e''8) bes'4( b'4)", r"e'8(\< g' a' c'' e''4)\f d''8-. c''-.",
         r"b'2-- d4-.\p d-."]
D_B2b = ["<b, d>2 <c e>2", "<c e>2 <bes, d>4 <b, d>4", "<c e a>2 <d fis a>2", "<b, d g>2-- r2"]
I_B2b = ["<g, d>1~", "<g, d>1~", "<g, d>1~", "<g, d>2-- r2"]
V_RT = [KD + "d'4-- r4 e4-. e-.", r"e'4-- r4 a4-.\mf a-."]
D_RT = [KD + "<bes, d f>2-- <g, cis>2--", "<cis e>2-- <cis g>2--"]
I_RT = [KD + "<bes,, bes,>2-- <a,, a,>2--", "a,,2-- a,,2--"]

# ---------------------------------------------------------------- A′: gavota abreviada (c. 27–34)
V_A3 = V_A1[1:6] + ["b4-. e'-. g'2--", r"fis'2--\p d'2~", "d'1"]
# a: dúo nuevo (P5): la melodía literal sobre un bajo que sube por grados; la voz interior, rehecha
D_A3a = ["fis4-. e-. b,2--", "cis4-. e-. d2--", "e2-- fis2--", "g4-. fis-. g2--", "d4-. e-. b,2--",
         "<b, e>2-- <g, des>2--", "<a, d>2-- <bes, d>2--", "<a, d fis>1"]
I_A3a = ["fis,2-- g,2--", "a,2-- b,2--", "cis2-- d2--", "e2-- g2--", "fis2-- e2--", "g,2-- ees,2--",
         "d,2-- g,2--", "d,1"]
# b: el bajo de A (sin dúo nuevo); cambia solo la voz interior (en 3.as)
D_A3b = ["<d fis>4-. <cis e>-. <b, d>2--", "<a, cis>4-. <b, d>-. <cis e>2--", "<a, cis>4-. <b, d>-. <cis e>2--",
         "<d fis>4-. <cis e>-. <b, d>2--", "<a, d>4-. <a, cis>-. <g, b,>2--", "<b, e>2-- <g, des>2--",
         "<a, d>2-- <bes, d>2--", "<a, d fis>1"]
I_A3b = I_A1[1:6] + ["g,2-- ees,2--", "d,2-- g,2--", "d,1"]


def din(n: int) -> list[str]:
    return ["s2"] + ["s1"] * (n - 1)


def marcas() -> list[str]:
    m = ["s2"] + ["s1"] * 34
    m[16] = r's2 s2^\markup \bold "Musette"'
    m[26] = r's2 s2^\markup \bold "Gavotte"'
    m[33] = r'\tempoOculto 98 s2^\markup \italic "rit." \tempoOculto 94 s2'
    m[34] = r'\tempoOculto 88 s2 \tempoOculto 80 s2'
    return m


def partes(letra: str) -> tuple[list[str], list[str], list[str]]:
    if letra == "a":
        return (V_A1 + V_A2 + V_B1 + V_B2a + V_RT + V_A3, D_A1 + D_A2 + D_B1 + D_B2a + D_RT + D_A3a,
                I_A1 + I_A2 + I_B1 + I_B2a + I_RT + I_A3a)
    return (V_A1 + V_A2 + V_B1 + V_B2b + V_RT + V_A3, D_A1 + D_A2 + D_B1 + D_B2b + D_RT + D_A3b,
            I_A1 + I_A2 + I_B1 + I_B2b + I_RT + I_A3b)


TITULOS = {"a": "Particella a (diálogo y cuña en la musette, dúo nuevo en el regreso)",
           "b": "Particella b (el violín canta toda la musette, regreso con el bajo de A)"}


def particella(letra: str) -> None:
    v, d, i = partes(letra)
    escribir(OBRA / f"particella-{letra}-gavota.ly", TITULOS[letra], v, d, i, din=din(len(v)), marcas=marcas())
    print("escrita", f"particella-{letra}-gavota.ly", len(v), "compases")


if __name__ == "__main__":
    for x in "ab":
        particella(x)
