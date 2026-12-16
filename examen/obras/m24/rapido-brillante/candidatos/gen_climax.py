"""Candidatos de clímax (F6, pasada v3; eleg.candidatos, clim.caracter): c. 41-48 con la textura de verdad.
x: la capa de semicorcheas en la m.d. bajo la cabeza en la cima. y: la cabeza en canon en el piano, a un tiempo."""
from pathlib import Path
CAB = r'''\version "2.24.4"
\include "compositor.ly"
\header {{ title = "{t}" tagline = ##f }}
\paper {{ #(set-paper-size "a4") }}
global = {{ \key a \major \time 2/4 }}
marcas = {{ \tempo "Allegro" 4 = 132 s2*3 \tempoOculto 132 s2 s2*4 \bar "|." }}
violin = \fixed c' {{ \global
{v}
}}
pianoDer = \fixed c' {{ \clef treble \global
{d}
}}
pianoIzq = \fixed c {{ \clef bass \global
{i}
}}
pianoDin = {{ s2\mf s2 s2\< s2\f s2\ff s2*3 }}
partitura = <<
  \new Staff = "violin" \with {{ midiInstrument = "violin" }} << \marcas \violin >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with {{ midiInstrument = "acoustic grand" }} \pianoDer
    \new Dynamics \pianoDin
    \new Staff = "piano-izq" \with {{ midiInstrument = "acoustic grand" }} \pianoIzq
  >>
>>
audio = <<
  \new Staff = "violin" \with {{ midiInstrument = "violin" }} << \marcas \violin >>
  \new Staff = "piano-der" \with {{ midiInstrument = "acoustic grand" }} << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with {{ midiInstrument = "acoustic grand" }} << \pianoIzq \pianoDin >>
>>
\score {{ \partitura \layout {{ \numerosDeCompas }} }}
\score {{ \articulate \audio \midi {{ }} }}
'''
def L(c): return "\n".join(f"  {x} |   % c. {i}" for i, x in enumerate(c, 1))
V = [r"a16-.\mf a-. a8-. a'8-> gis'16( fis')", r"e'8-. cis'-. d'16(\< cis' b a)", r"cis'8-. a-. b16( a g fis)",
     r"g'8->\f r8 r4\fermata", r"fis'16-.\ff fis'-. fis'8-. fis''4->", r"e''16( d'' cis'' b') a'8-. fis'-.",
     r"e''16( cis'' a' cis'') d''( b' gis' b')", r"a'4-> r4"]
I = [r"a,8-. a-. cis-. cis'-.", r"cis8-. cis'-. b,-. b-.", r"a,8-. a-. cis-. cis'-.", r"a,8-> r8 r4\fermata",
     r"d,8-. d-. d,-. d-.", r"a,8-. a-. d-. d'-.", r"e8-. e'-. e,-. e-.", r"a,4-> r4"]
D0 = [r"e4( cis4)", r"e4( d4)", r"e4 g4", r"<e a cis'>8-> r8 r4\fermata"]
DX = D0 + [r"d16( e fis g a b cis' d')", r"a16( cis' e' cis') d( fis a fis)", r"a16( cis' e' cis') gis( b d' b)",
           r"<e a cis'>4-> r4"]
DY = D0 + [r"r4 fis16-. fis-. fis8-.", r"fis'8-> e'16( d') cis'8-. b-.", r"<a e'>8-. q-. <gis d'>-. q-.",
           r"<e a cis'>4-> r4"]
for k, d in (("x", DX), ("y", DY)):
    Path(f"rb-climax-{k}.ly").write_text(CAB.format(t=f"climax {k}", v=L(V), d=L(d), i=L(I)), encoding="utf-8")
