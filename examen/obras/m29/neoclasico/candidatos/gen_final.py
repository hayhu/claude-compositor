# -*- coding: utf-8 -*-
"""F7: de la particella elegida (a) a neoclasico.ly, sección a sección (una variable por sección e instrumento).

    python examen/obras/m29/neoclasico/candidatos/gen_final.py [hasta]
`hasta` (opcional): id de la última sección que se escribe (A, B1, B2, RT, A2), para analizar sección a sección.
Las correcciones de F7–F8 sobre la particella van aquí, cada una con su motivo.
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OBRA = AQUI.parent
sys.path.insert(0, str(AQUI))
import gen_obra as g  # noqa: E402

BS = chr(92)

SECCIONES = [("A", 0, 16), ("B1", 17, 20), ("B2", 21, 24), ("RT", 25, 26), ("A2", 27, 34)]
# LilyPond no admite cifras en los nombres de variable: sección del plan -> sufijo
SUFIJO = {"A": "Gavota", "B1": "Musette", "B2": "Dialogo", "RT": "Retrans", "A2": "Regreso"}


def material() -> tuple[list[str], list[str], list[str], list[str]]:
    v, d, i = (list(x) for x in g.partes("a"))
    # --- F7/F8: correcciones sobre la particella (cada una por un aviso o por la escritura)
    for c in (2, 10):        # V completo en la 2.ª parte (sensible presente): la voz se queda en Do♯
        d[c] = "cis2-- a,4-. cis-."
    for c in (5, 13):        # I con su 3.ª: Re–Fa♯–Si (antes Do♯ de paso dejaba el I sin 3.ª)
        d[c] = "d4-. fis-. b,2--"
    d[7] = "b,2-- e2--"      # sin la sensible doblada con el violín (Do♯5): V sin 7.ª
    v[8] = r"fis'4( e') a4-.\p a-."   # apoyatura 6–5 sobre V en la semicadencia (mel.apoyaturas)
    for c in (15, 32):       # ii6 (sin la 7.ª que no suena)
        pass
    d[19] = "<c e>2 <b, d>2"           # la 7.ª menor (Fa) solo en el violín, que baja por grado
    v[19] = r"c'8(\< e' a' g') f'8( e' d' c'\!)"
    v[20] = r"b2(\mp g4) r4"
    v[22] = "<g, e>4-- <g, e>4-. <g, d>4-- r8 d'8(" + BS + "<"   # la gaita cambia con la armonía: Sol–Mi bajo IV64
    d[24] = "<g d'>2-- r2"               # sin el Si4 bajo la apoyatura Do6–Si5 del violín
    v[24] = r"c''4( b') d4-.\p d-."      # apoyatura 4–3 en la llegada de la musette
    d[29] = "e2-- fis2--"
    d[30] = "a2-- d2--"
    i[30] = "fis2-- g2--"                # I6–IV: el Re5 del violín, consonante con el bajo (antes ii7 sin resolver)
    return v, d, i, g.marcas()


def din() -> list[str]:
    n = 35
    x = ["s2"] + ["s1"] * (n - 1)
    x[0] = r"s2\mf"
    x[8] = r"s2 s2\p"
    x[16] = r"s2 s2\p"
    x[19] = r"s1\<"
    x[20] = r"s2\mp s2"
    x[21] = r"s1\mp"
    x[22] = r"s2 s2\<"
    x[23] = r"s1\f"
    x[24] = r"s2 s2\p"
    x[26] = r"s2 s2\mf"
    x[33] = r"s1\p"
    x[34] = r"s2 s2\pp"
    return x


CABECERA = r'''\version "2.24.4"
\include "compositor.ly"

% «Campanas en la nieve»: gavota con musette para violín y piano (examen, neoclasico, m29).
% La anacrusa es un compás de 2/4 que se imprime como 4/4 (sin \partial: el analizador lee así el c. 0 con su
% inicio real); en el c. 1, el 4/4 sin imprimir. El c. 0 y el c. 1 se numeran a mano.

\header {
  title = "Campanas en la nieve"
  subtitle = "Gavota y musette, para violín y piano"
  composer = "m29"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \set Score.currentBarNumber = #0
  \once \override Staff.TimeSignature.stencil =
    #(lambda (grob) (grob-interpret-markup grob (markup #:compound-meter '(4 . 4))))
  \time 2/4
}
'''

NOMBRES = {"violin": ("violin", "c'"), "der": ("pianoDer", "c'"), "izq": ("pianoIzq", "c"),
           "din": ("pianoDin", "c'"), "marcas": ("marcas", "c'")}
CAMBIO = r"\once \omit Staff.TimeSignature \time 4/4 "


def bloque(var: str, ref: str, compases: list[tuple[int, str]], ultimo: int) -> str:
    out = [f"{var} = \\fixed {ref} {{"]
    for c, texto in compases:
        fin = "" if c == ultimo else " |"
        out.append(f"  {texto}{fin}".ljust(60) + f"% c. {c}")
    out.append("}")
    return "\n".join(out) + "\n"


def escribir(hasta: str | None = None) -> Path:
    v, d, i, m = material()
    dn = din()
    m = list(m)
    m[0] = r'\set Score.currentBarNumber = #0 \tempo "Allegretto" 4 = 104 ' + m[0]
    partes = {"violin": v, "der": d, "izq": i, "din": dn, "marcas": m}
    for k in partes:
        partes[k] = list(partes[k])
        partes[k][1] = CAMBIO + partes[k][1]
    secciones = SECCIONES
    if hasta:
        secciones = secciones[: [s[0] for s in SECCIONES].index(hasta) + 1]
    ultimo = secciones[-1][2]
    texto = [CABECERA]
    for k, (base, ref) in NOMBRES.items():
        if k == "marcas":
            texto.append(bloque("marcas", ref, [(c, partes[k][c]) for c in range(ultimo + 1)], ultimo))
            continue
        for sid, a, b in secciones:
            texto.append(bloque(f"{base}{SUFIJO[sid]}", ref, [(c, partes[k][c]) for c in range(a, b + 1)], ultimo))
    seq = lambda base: " ".join(f"\\{base}{SUFIJO[sid]}" for sid, _, _ in secciones)  # noqa: E731
    texto.append(f"violin = {{ \\global {seq('violin')} \\bar \"|.\" }}\n")
    texto.append(f"pianoDer = {{ \\clef treble \\global {seq('pianoDer')} }}\n")
    texto.append(f"pianoIzq = {{ \\clef bass \\global {seq('pianoIzq')} }}\n")
    texto.append(f"pianoDin = {{ {seq('pianoDin')} }}\n")
    texto.append(r'''
partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
''')
    ruta = OBRA / "neoclasico.ly"
    ruta.write_text("\n".join(texto), encoding="utf-8")
    return ruta


if __name__ == "__main__":
    print("escrito", escribir(sys.argv[1] if len(sys.argv) > 1 else None))
