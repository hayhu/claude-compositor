# -*- coding: utf-8 -*-
"""Particellas de la v2 (método 2.3): c. 1–37 con dos texturas del piano (P y Q), autocontenidas.

    python gen_v2.py   → particella-v2-p.ly y particella-v2-q.ly (material en v2-material.ly)

P: A1 con el halo y la nota que canta; B con el tema en el piano y el violonchelo en contrapunto.
Q: A1 con el contracanto en los huecos; B con el violonchelo que canta y la m.d. en contracanto.
"""
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MATERIAL = (AQUI / "v2-material.ly").read_text(encoding="utf-8")

CABECERA = r'''\version "2.24.4"
\include "compositor.ly"

%% generado por candidatos/gen_v2.py ({v})

\header {{ tagline = ##f }}
\paper {{ #(set-paper-size "a4") }}
global = {{ \key fis \minor \time 6/8 }}
'''

ARMADO = {
    "p": r'''
cello = { \clef bass \global \celloIntro \celloAb \celloTR
  \key a \major \clef bass \bK }
pianoDer = { \clef treble \global \pianoDerIntroP \pianoDerAbP \pianoDerTR
  \key a \major \bM }
''',
    "q": r'''
cello = { \clef bass \global \celloIntro \celloAb \celloTR
  \key a \major \clef tenor \bM }
pianoDer = { \clef treble \global \pianoDerIntroQ \pianoDerAbQ \pianoDerTR
  \key a \major \clef bass \bK }
''',
}

PIE = r'''
pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqTR \pianoIzqB }

partitura = <<
  \new Staff = "cello" \with { instrumentName = "Violonchelo" midiInstrument = "cello" } << \marcasHasta \cello >>
  \new PianoStaff = "piano" \with { instrumentName = "Piano" } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
  >>
>>
\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate << \marcasHasta \partitura >> \midi { } }
'''

for v, armado in ARMADO.items():
    texto = CABECERA.format(v=v) + "\n" + MATERIAL + "\n" + armado + PIE
    (AQUI / f"particella-v2-{v}.ly").write_text(texto, encoding="utf-8")
    print(f"particella-v2-{v}.ly")
