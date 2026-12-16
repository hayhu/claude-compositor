# -*- coding: utf-8 -*-
"""F5: tres candidatos de tema (período de 16 c., 8 + 8), cada uno como dúo con la barcarola mínima del piano.

    python gen_temas.py   → tema-a.ly, tema-b.ly, tema-c.ly (c. 1–2: la barcarola sola; c. 3–18: el tema)

a  «la llamada y el eco»: Do♯5 largo, la 8.ª abajo a contratiempo (Do♯4) y la vuelta por grados; la llamada,
   un grado más abajo (Si4) y otro más arriba (Re5).
b  «la canción»: nota repetida y salto de 4.ª al 2.º pulso, y la nota que se queda mientras el bajo cambia debajo
   (La4 sobre Fa♯ → Mi); el mismo pie en los cuatro primeros compases.
c  «la subida»: una línea larga que sube por grados desde Do♯4 hasta la cima Re5 (c. 8), con notas tenidas.
Los tres, sobre el mismo bajo (mixto): Fa♯ que se queda (c. 3–4), baja Mi–Re, sube La–Si–Do♯ a la SC (c. 10); el
consecuente repite los 5 primeros compases con su bajo y su armonía y cambia la cadencia, con la promesa (Sol♮,
la napolitana de paso sobre Re) → CAI en 3̂ (c. 18).

La m.i. es una barcarola por medio compás: el bajo (corchea, con pedal) y dos notas del acorde.
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb6 import bar, escribir  # noqa: E402


def h(b, x, y):
    return f"{b}8 {x} {y}"


def L(*mitades):
    return " ".join(mitades)


# m.i. del tema (c. 3–18), por compás
I_FIS = L(h("fis,", "cis", "a"), h("fis,", "cis", "a"))
BAJO = {
    3: I_FIS,
    4: L(h("fis,", "cis", "a"), h("e,", "cis", "a")),          # i → i42
    5: L(h("d,", "a,", "fis"), h("d,", "b,", "fis")),           # VI → iv65 (el Si de la llamada)
    6: L(h("a,", "cis", "a"), h("a,", "e", "cis'")),            # III (sin el Mi bajo la apoyatura Re4)
    7: L(h("b,", "fis", "d'"), h("b,", "fis", "d'")),           # iv
    8: L(h("b,", "d", "gis"), h("b,", "fis", "gis")),           # ii°65
    9: L(h("cis,", "fis", "a"), h("cis,", "eis", "gis")),         # Cad64 → V
    10: L(h("cis,", "gis,", "cis"), h("cis,", "gis,", "eis")),   # V (SC)
    16: L(h("d", "fis", "b"), h("d", "g", "b")),                # iv6 → la napolitana de paso
    17: L(h("cis", "gis", "b"), h("cis", "eis", "gis")),        # V7
    18: I_FIS,                                                   # i (CAI)
}


def iz(c):
    if c in (11, 12, 13, 14, 15):
        return BAJO[c - 8]
    return BAJO[c]


INTRO = [
    bar("R2.", I_FIS, p="\\mp", ped="on"),
    bar("R2.", L(h("fis,", "cis", "a"), h("fis,", "d", "b")), ped="onoff"),
]

CAD_A = ["a'4.( gis'4.)", "eis'4.~ eis'4 r8"]                   # c. 9–10
CAD_FIN = ["a'4.( g'4 fis'8)", "eis'4( fis'8 gis'4.)", "a'4.~ a'4 r8"]   # c. 16–18

MEL = {
    "a": ["cis''4.~ cis''8 cis'8( d'8)", "e'4( fis'8 a'4.)", "b'4.~ b'8 b8( cis'8)", "d'4( e'8 a'4.)",
          "d''4.~ d''8 cis''8( b'8)", "a'4( gis'8 fis'4 gis'8)"],
    "b": ["cis'4 cis'8 fis'4( gis'8)", "a'4.~ a'4 gis'8", "fis'4 fis'8 b'4( a'8)", "a'4.~ a'4 gis'8",
          "fis'4( gis'8 a'4 b'8)", "d''4( cis''8 b'4 gis'8)"],
    "c": ["cis'4.~ cis'8 d'8( e'8)", "fis'4.~ fis'8 e'8( fis'8)", "fis'4( gis'8 a'4.)", "gis'4( fis'8 e'4.)",
          "d'4( e'8 fis'4 a'8)", "d''4.~ d''4 cis''8"],
}


def candidato(letra):
    m = MEL[letra]
    ant = m + CAD_A
    con = m[:5] + CAD_FIN
    cel = ant + con
    bars = []
    for k, v in enumerate(cel):
        c = k + 3
        if k == 0:
            t0, resto = v.split(" ", 1)
            v = "\\clef tenor " + t0 + "\\p " + resto
        bars.append(bar(v, iz(c), ped="onoff"))
    return [
        {"id": "Intro", "bars": [dict(b) for b in INTRO], "rotulo": False},
        {"id": "A", "bars": bars, "rotulo": False, "barra": ""},
    ]


# Tanda 2 del ancla (tematico.md): b2 = la melodía de b, con el bajo como línea (el lamento Fa♯–Mi–Re–Do♯ con
# III6, y Si–Re–Do♯ a la SC por ii°6: no la fundamental de cada compás) y el consecuente que repite el bloque de
# 4 compases y cambia una cosa hacia la meta: sube a la cima nueva (Mi5, c. 15) y la napolitana se arpegia en la
# melodía (Re–Si–Sol♮, c. 16); Sol♮–Fa♯–Mi♯ sobre V7 (la promesa) y CAI en 3̂.
B2_BAJO = {
    3: I_FIS,
    4: L(h("fis,", "cis", "a"), h("e,", "cis", "a")),          # i → i42
    5: L(h("d,", "a,", "fis"), h("d,", "b,", "a")),            # VI → iv65
    6: L(h("cis,", "e", "a"), h("cis,", "e", "a")),            # III6 (el lamento Fa♯–Mi–Re–Do♯)
    7: L(h("d,", "b,", "fis"), h("a,,", "d", "fis")),           # iv6 → iv42 (el lamento sigue: Re–La–Sol♯)
    8: L(h("gis,,", "d", "b"), h("gis,,", "d", "b")),          # ii°
    9: L(h("cis,", "fis", "a"), h("cis,", "eis", "gis")),      # Cad64 → V
    10: L(h("cis,", "gis,", "cis"), h("cis,", "gis,", "eis")),  # V (SC)
    15: L(h("d,", "b,", "fis"), h("b,,", "fis,", "d")),         # iv6 → iv
    16: L(h("d,", "g", "b"), h("d,", "g", "b")),               # N6
    17: L(h("cis,", "gis", "b"), h("cis,", "eis", "gis")),     # V7
    18: I_FIS,                                                  # i (CAI)
}
B2_MEL = ["cis'4 cis'8 fis'4( gis'8)", "a'4.~ a'4 gis'8", "fis'4 fis'8 b'4( a'8)", "a'4.~ a'4 gis'8",
          "fis'4( gis'8 a'4 b'8)", "d''4( cis''8 b'4 gis'8)", "a'4.( gis'4.)", "eis'4.~ eis'4 r8",
          "cis'4 cis'8 fis'4( gis'8)", "a'4.~ a'4 gis'8", "fis'4 fis'8 b'4( a'8)", "a'4.~ a'4 gis'8",
          "b'4( cis''8 d''4 e''8)", "d''4.( b'4 g'8)", "fis'4( eis'8 gis'4 b'8)", "a'4.~ a'4 r8"]


def candidato_b2():
    bars = []
    for k, v in enumerate(B2_MEL):
        c = k + 3
        if k == 0:
            t0, resto = v.split(" ", 1)
            v = "\\clef tenor " + t0 + "\\p " + resto
        bars.append(bar(v, B2_BAJO[c - 8] if 11 <= c <= 14 else B2_BAJO[c], ped="onoff"))
    return [
        {"id": "Intro", "bars": [dict(b) for b in INTRO], "rotulo": False},
        {"id": "A", "bars": bars, "rotulo": False, "barra": ""},
    ]


def main():
    n = escribir(AQUI / "tema-b2.ly", candidato_b2(), "Tema", subtitulo="", comentario="candidato b2")
    print("b2", n, "compases")
    for letra in "abc":
        secs = candidato(letra)
        assert len(secs[1]["bars"]) == 16
        n = escribir(AQUI / f"tema-{letra}.ly", secs, "Tema", subtitulo="", comentario=f"candidato {letra}")
        print(letra, n, "compases")


if __name__ == "__main__":
    main()
