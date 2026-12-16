# -*- coding: utf-8 -*-
"""La obra v2 (método 2.3): ../nocturno-dos-orillas-v2.ly, con la textura Q (elegida con J2, 2–0 en A1 y 2–0 en B).

    python gen_v2_obra.py

Toma el material de v2-material.ly (Intro, A1, TR y B) y añade el recitativo, A′ (con la descarga del clímax
alargada a tres compases) y la coda, con las marcas, las dinámicas y el pedal de los 65 compases.
"""
from pathlib import Path

AQUI = Path(__file__).resolve().parent
import re
MATERIAL = (AQUI / "v2-material.ly").read_text(encoding="utf-8")


def _limpiar(m):
    """Las dinámicas de la m.d. van en pianoDin: se quitan del material."""
    return re.sub(r"\\(ppp|pp|p|mp|mf|ff|f|<|>|!)(?![a-zA-Z])", "", m.group(0))


for _v in ("pianoDerIntroQ", "pianoDerAbQ", "pianoDerTR", "bK"):
    MATERIAL = re.sub(_v + r" = \\fixed c \{.*?\n\}", _limpiar, MATERIAL, flags=re.S)
N = 65

# tempo oculto (en negras) por compás; None = sin cambio
TEMPO = {26: 84, 38: 60, 39: 66, 40: 56, 41: 60, 52: 72, 53: 70, 54: 68, 55: 64,
         56: 78, 61: 74, 62: 70, 63: 66, 64: 62, 65: 58}
MARCAS_TEXTO = {1: r'\tempo "Lento cantabile" 4. = 52', 3: r'\mark \markup \box "A"',
                25: r'\mark \markup \box "B" \tempo "Poco più mosso" 4. = 56',
                42: r'\mark \markup \box "A′" \tempo "Tempo I" 4. = 52',
                56: r'\mark \markup \box "Coda"'}
BARRAS = {24: '||', 37: '||', 41: '||', 55: '||', 65: '|.'}
# compases con cambio de pedal a mitad (cambia el bajo)
MEDIO = {4, 7, 12, 15, 16, 20, 22, 23, 25, 26, 27, 29, 30, 31, 34, 49, 50, 51, 53, 55, 56, 57, 58, 60, 61}
SIN_PEDAL = {38, 39, 40}
DIN = {1: r'\mp', 19: r'\mp', 24: r'\p', 25: r'\p', 33: r'\<', 35: r'\f', 36: r'\>', 37: r'\p', 42: r'\pp',
       46: r'\<', 48: r'\mf', 50: r'\f', 52: r'\ff', 53: r'\>', 55: r'\p', 56: r'\pp', 60: r'\pp', 63: r'\ppp'}


def marcas() -> str:
    out = []
    for c in range(1, N + 1):
        pre = MARCAS_TEXTO.get(c, "")
        t = f"\\tempoOculto {TEMPO[c]} " if c in TEMPO else ""
        linea = f"  {pre} {t}s2. |  % c. {c}".replace("   ", "  ")
        out.append(linea)
        if c in BARRAS:
            out.append(f'  \\bar "{BARRAS[c]}"')
    return "marcas = {\n" + "\n".join(out) + "\n}\n"


def din() -> str:
    out = []
    for c in range(1, N + 1):
        d = DIN.get(c, "")
        out.append(f"  s2.{d} |  % c. {c}" if c != 41 else "  s4. s4.\\pp |  % c. 41")
    return "pianoDin = {\n" + "\n".join(out) + "\n}\n"


def pedal() -> str:
    out = []
    for c in range(1, N + 1):
        if c in SIN_PEDAL:
            out.append(f"  s2.{'\\sustainOff' if c == 38 else ''} |  % c. {c}")
        elif c == 41:
            out.append("  s4. s4.\\sustainOn |  % c. 41")
        elif c == 1:
            out.append("  s2.\\sustainOn |  % c. 1")
        elif c in MEDIO:
            out.append(f"  s4.\\sustainOff\\sustainOn s4.\\sustainOff\\sustainOn |  % c. {c}")
        else:
            out.append(f"  s2.\\sustainOff\\sustainOn |  % c. {c}")
    return "pianoPedal = {\n" + "\n".join(out) + "\n}\n"


RESTO = r'''
% ---------------------------------------------------------------- recitativo (como en la v1)
celloRecit = \fixed c {
  \key fis \minor
  \clef tenor cis''4.\fermata\p^\markup \italic "Recitativo, senza misura" cis'8( b a) |  % c. 38
  \clef bass gis4(\> fis8 eis4 cis8) |  % c. 39
  cis,4.\fermata\pp g,8(\< fis, eis,) |  % c. 40
  fis,8( cis eis b4.\fermata\p) |  % c. 41
}
pianoDerRecit = \fixed c {
  \key fis \minor \clef treble
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  r4. <cis' eis' gis'>4.\fermata |  % c. 41
}
pianoIzqRecit = \fixed c {
  \key fis \minor
  R2. |  % c. 38
  R2. |  % c. 39
  R2. |  % c. 40
  r4. cis,4.\fermata |  % c. 41
}

% ---------------------------------------------------------------- A′ (8 + 6): el pedal, el clímax y la descarga en tres compases
celloAprima = \fixed c {
  \clef tenor cis'4\p cis'8 fis'4( gis'8) |  % c. 42
  a'4.~ a'4 gis'8 |  % c. 43
  fis'4 fis'8 b'4( a'8) |  % c. 44
  a'4.~ a'4 gis'8 |  % c. 45
  fis'4(\< gis'8 a'4 b'8) |  % c. 46
  d''4( cis''8 b'4 gis'8) |  % c. 47
  a'4.(\mf gis'4.) |  % c. 48
  eis'4.(\< fis'4 gis'8) |  % c. 49
  \clef treble cis''4\f cis''8 fis''4( gis''8) |  % c. 50
  a''4.~\< a''4 gis''8 |  % c. 51
  g''4.~\ff g''4 fis''8 |  % c. 52
  fis''4.(\> eis''4.) |  % c. 53
  d''4.( cis''4.) |  % c. 54
  \clef tenor b'4.(\p ais'4.) |  % c. 55
}
pianoDerAprima = \fixed c {
  R2. |  % c. 42
  r8 cis''8( cis''8 fis''4 gis''8) |  % c. 43
  d''4.~ d''4 r8 |  % c. 44
  r8 cis''8( cis''8 fis''4 gis''8) |  % c. 45
  d''4.~ d''4 r8 |  % c. 46
  R2. |  % c. 47
  r8 fis''8( e''8 eis''4.) |  % c. 48
  r8 b'8( a'8 gis'4.) |  % c. 49
  <cis' fis' a'>2. |  % c. 50
  << { a'4.( b'4 cis''8) } \\ { <d' fis'>2. } >> |  % c. 51
  << { d''4.( e''4 d''8) } \\ { <g' b'>2. } >> |  % c. 52
  <fis' a'>4.( <gis' b'>4.) |  % c. 53
  <gis' b'>4.( <eis' gis' b'>4.) |  % c. 54
  <eis' gis'>4.( fis'4.) |  % c. 55
}
pianoIzqAprima = \fixed c {
  cis,8 fis a cis' a fis |  % c. 42
  cis,8 fis a cis' b eis |  % c. 43
  cis,8 fis b d' b fis |  % c. 44
  cis,8 fis a cis' b eis |  % c. 45
  d,8 a, fis d,8 b, fis |  % c. 46
  b,,8 fis, d b,,8 d gis |  % c. 47
  cis,8 fis a cis,8 gis, cis |  % c. 48
  cis,8 gis, cis gis,,8 b, eis |  % c. 49
  fis,8 cis a e,8 cis a |  % c. 50
  d,8 a, fis d,8 a, fis |  % c. 51
  b,,8 g, d b,,8 g, d |  % c. 52
  cis,8 fis a cis,8 gis, b, |  % c. 53
  <cis, gis,>2. |  % c. 54
  cis,4. fis,8 cis ais |  % c. 55
}

% ---------------------------------------------------------------- coda: las dos orillas juntas
% El canto de B en Fa♯ mayor, por primera vez en el piano (arriba), con el violonchelo en su contracanto y la
% barcarola de A debajo; la cadencia del tema con la promesa (♭2̂), N6 → V7 sin el 6/4; la célula acaba en La♯.
celloCoda = \fixed c {
  \clef bass fis8(\mp gis8 ais8 b4.) |  % c. 56
  cis'4.( b8 cis'8 dis'8) |  % c. 57
  dis'8( cis'8 bis8 ais4.) |  % c. 58
  gis4.~ gis8( fis8 eis8) |  % c. 59
  \clef tenor cis'4.(\p^\markup \italic espress. b4 a8) |  % c. 60
  \clef bass g4.( eis4.) |  % c. 61
  fis2.~ |  % c. 62
  fis2.~ |  % c. 63
  fis2.~ |  % c. 64
  fis2.\fermata |  % c. 65
}
pianoDerCoda = \fixed c {
  cis''4.( fis''4 eis''8) |  % c. 56
  fis''4.( b''4.) |  % c. 57
  gis''4.( fis''4 eis''8) |  % c. 58
  fis''4.( eis''4 fis''8) |  % c. 59
  a'4.( gis'4 fis'8) |  % c. 60
  b'4.( gis'4.) |  % c. 61
  ais'2. |  % c. 62
  cis''4( cis''8 fis''4 gis''8) |  % c. 63
  ais''2.~ |  % c. 64
  ais''2.\fermata |  % c. 65
}
pianoIzqCoda = \fixed c {
  fis,8 cis fis gis,8 cis gis |  % c. 56
  ais,8 cis ais, b,8 fis, b, |  % c. 57
  bis,8 fis, bis, cis8 gis, cis |  % c. 58
  cis,8 gis, b, cis,8 gis, b, |  % c. 59
  fis,8 cis fis d,8 gis, b, |  % c. 60
  b,,8 g, d cis,8 gis, b, |  % c. 61
  fis,8 cis ais fis,8 cis ais |  % c. 62
  fis,8 cis ais fis,8 cis ais |  % c. 63
  fis,8 cis ais fis,4. |  % c. 64
  <fis, cis>2.\fermata |  % c. 65
}

cello = { \clef bass \global \celloIntro \celloAb \celloTR
  \key a \major \clef tenor \bM \celloRecit \celloAprima \celloCoda }
pianoDer = { \clef treble \global \pianoDerIntroQ \pianoDerAbQ \pianoDerTR
  \key a \major \clef bass \bK \pianoDerRecit \pianoDerAprima \pianoDerCoda }
pianoIzq = { \clef bass \global \pianoIzqIntro \pianoIzqAb \pianoIzqTR \pianoIzqB \pianoIzqRecit \pianoIzqAprima \pianoIzqCoda }
'''

CABECERA = r'''\version "2.24.4"
\include "compositor.ly"

%% generado por candidatos/gen_v2_obra.py (v2, método 2.3: textura Q, elegida con J2)

\header {
  title = "Nocturno de las dos orillas"
  subtitle = "para violonchelo y piano (v2)"
  composer = "Claude (skill compositor)"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key fis \minor
  \time 6/8
}
'''

PIE = r'''
partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
'''

# el material de las particellas trae su propia variable de marcas (c. 1–37): se queda, sin usar
texto = CABECERA + "\n" + MATERIAL + "\n" + RESTO + "\n" + marcas() + "\n" + din() + "\n" + pedal() + PIE
(AQUI.parent / "nocturno-dos-orillas-v2.ly").write_text(texto, encoding="utf-8")
print("nocturno-dos-orillas-v2.ly")
