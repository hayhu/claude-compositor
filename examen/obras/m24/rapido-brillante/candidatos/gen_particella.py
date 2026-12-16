"""Particellas (F6, proc.particellas): el dúo de toda la obra, con el mismo material y dos mapas.
a: el mapa más simple que cumple el encargo (el estribillo vuelve igual en todas sus capas; la RT solo en mayor).
b: el mapa del plan (portador en A2, la cabeza en menor en la RT, otro bajo en A3, la ruptura y el clímax en la coda)."""
from pathlib import Path

CAB = r'''\version "2.24.4"
\include "compositor.ly"
\header {{ title = "{titulo}" tagline = ##f }}
\paper {{ #(set-paper-size "a4") }}
global = {{ \key a \major \time 2/4 }}
marcas = {{
  \tempo "Allegro" 4 = 132
{marcas}
  \bar "|."
}}
'''
PIE = r'''
pianoDin = { s2\p s2*47 }
partitura = <<
  \new Staff = "violin" \with { instrumentName = "Vl." midiInstrument = "violin" } << \marcas \violin >>
  \new PianoStaff <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics \pianoDin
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
'''

# ---------------------------------------------------------------- material (violín \fixed c', m.i. \fixed c)
A1_V = [r"a16-.\p a-. a8-. a'8-> gis'16( fis')", r"e'8-. cis'-. d'16( cis' b a)",
        r"gis16-. gis-. gis8-. gis'8-> fis'16( e')", r"d'8-. b-. cis'16( b a gis)",
        r"fis16-. fis-. fis8-. fis'8-> e'16( d')", r"cis'8-. a-. b16( a g fis)",
        r"e16( fis gis a) b( cis' d' e')", r"fis'16( e' d' cis') b4"]
CONS_V = [r"fis16-. fis-. fis8-. fis'8-> a'16( fis')", r"e'8-. cis'-. b'16( a' gis' fis')",
          r"e'16( d' cis' b) a8-. gis-.", r"a4 r4"]
A1_B = [r"a,4 cis4", r"cis4 b,4", r"e4 e4", r"gis,4 a,4", r"d2", r"a,4 cis4", r"d4 gis,4", r"e,8 r8 gis,8 r8"]
CONS_B = [r"d4 dis4", r"e4 e4", r"e4 e,4", r"a,4 r4"]
SIL = "R2"

def octava(c):
    """Sube una octava una línea escrita en \\fixed c' (para la m.d., que la escribe en \\fixed c'')."""
    return c

B_V = [r"\key e \major b2~\p", r"b8( cis' dis' e')", r"fis'2~", r"fis'8( e' dis' cis')", r"b4( gis8) r8",
       r"b2~", r"b8( cis' dis' e')", r"g'2~", r"g'8( fis' e' dis')", r"e'4 r4"]
B_B = [r"\key e \major e2", r"gis,2", r"a,2", r"b,2", r"e,4 r4", r"e2", r"gis,2", r"g,2", r"b,2", r"e,4 r4"]

RT_V_b = [r"\key a \major b16-.\mp b-. b8-. b'8-> a'16( g')", r"fis'8-. e'-. fis'16( e' d' b)",
          r"b16-. b-. b8-. b'8-> a'16( gis')", r"fis'8-. e'-. d'16( cis' b a)",
          r"b16-.\< b-. b8-. d'16-. d'-. d'8-.", r"e'16( d' cis' b) gis8-. e-.\!"]
RT_V_a = [r"\key a \major b16-.\mp b-. b8-. b'8-> a'16( gis')", r"fis'8-. e'-. d'16( cis' b a)",
          r"b16-. b-. b8-. b'8-> a'16( gis')", r"fis'8-. e'-. d'16( cis' b a)",
          r"b16-.\< b-. b8-. d'16-. d'-. d'8-.", r"e'16( d' cis' b) gis8-. e-.\!"]
RT_B = [r"\key a \major e,2", r"e,2", r"e,2", r"e,2", r"gis,2", r"e,4 e4"]

A3_B = [r"a,8-. a-. cis-. cis'-.", r"cis8-. cis'-. b,-. b-.", r"e,8-. e-. e,-. e-.", r"gis,8-. gis-. a,-. a-.",
        r"d,8-. d-. d,-. d-.", r"cis8-. cis'-. cis-. cis'-.", r"d8-. fis-. gis,-. gis-.", r"e,8-. e-. e,4"]

CODA_V = [A1_V[0].replace(r"\p", r"\mf"), A1_V[1], A1_V[5], r"g'8->\f r8 r4\fermata",
          r"fis'16-.\ff fis'-. fis'8-. fis''8-> e''16( d'')", r"cis''8-. a'-. b'16( a' gis' fis')",
          r"e''16( cis'' a' cis'') d''( b' gis' b')", r"a'4-> r4"]
CODA_B = [r"a,4 cis4", r"cis4 b,4", r"a,4 cis4", r"a,8-> r8 r4\fermata", r"d2", r"a,4 d4", r"e4 e,4", r"a,4 r4"]

def subir(nota_linea):
    return nota_linea

# A2 en el piano (mapa b): la melodía de c. 9-16, una 8.ª arriba (m.d. en \fixed c''), y el violín cruza cuerdas
A2_PIANO = [A1_V[0].replace(r"\p", r"\mp"), A1_V[1], A1_V[2], A1_V[3]] + CONS_V
A2_VIOLIN_BAR = [r"a16-.\p e'-. cis'-. e'-. a-. e'-. cis'-. e'-.", r"cis'16-. e'-. a-. e'-. b-. fis'-. d'-. fis'-.",
                 r"b16-. e'-. b-. e'-. b-. e'-. b-. e'-.", r"b16-. e'-. d'-. e'-. cis'-. e'-. a-. e'-.",
                 r"a16-. d'-. fis-. d'-. a-. c'-. fis-. c'-.", r"a16-. cis'-. e'-. cis'-. b-. d'-. e'-. d'-.",
                 r"b16-. d'-. gis-. d'-. b-. d'-. gis-. d'-.", r"cis'16-. e'-. a'-. e'-. a'8-. r8"]

def lineas(compases, inicio=1):
    return "\n".join(f"  {c} |   % c. {i}" for i, c in enumerate(compases, inicio))

def marcas_txt():
    m = [("A1", 1, 8), ("A2", 9, 8), ("B", 17, 10), ("RT", 27, 6), ("A3", 33, 8), ("Coda", 41, 8)]
    return "\n".join(f"  \\mark \\default s2*{n} |   % c. {i}  {k}" for k, i, n in m)

def escribir(nombre, titulo, violin, der, izq):
    texto = CAB.format(titulo=titulo, marcas=marcas_txt())
    texto += "violin = \\fixed c' { \\global\n" + lineas(violin) + "\n}\n"
    texto += "pianoDer = { \\clef treble \\global\n" + "\n".join(der) + "\n}\n"
    texto += "pianoIzq = \\fixed c { \\clef bass \\global\n" + lineas(izq) + "\n}\n"
    texto += PIE
    Path(nombre).write_text(texto, encoding="utf-8")

def der_bloques(partes):
    """partes: lista de (inicio, compases, fixed) con fixed None = silencio."""
    out = []
    for ini, comp, fixed in partes:
        if fixed is None:
            out.append("  " + " ".join("R2 |" for _ in comp).rstrip() + f"   % c. {ini}")
        else:
            out.append(f"  \\fixed {fixed} {{\n" + lineas(comp, ini) + "\n  }")
    return out

# ---------------------------------------------------------------- mapa a
va = A1_V + A1_V[:4] + CONS_V + B_V + RT_V_a + A1_V + A1_V[:4] + CONS_V
ba = A1_B + A1_B[:4] + CONS_B + B_B + RT_B + A1_B + A1_B[:4] + CONS_B
da = der_bloques([(1, ["x"] * 16, None), (17, [r"\key e \major R2"] + ["R2"] * 9, "c'"), (27, [r"\key a \major R2"] + ["R2"] * 21, "c'")])
# ---------------------------------------------------------------- mapa b
vb = A1_V + A2_VIOLIN_BAR + B_V + RT_V_b + A1_V + CODA_V
bb = A1_B + A1_B[:4] + CONS_B + B_B + RT_B + A3_B + CODA_B
db = der_bloques([(1, ["x"] * 8, None), (9, A2_PIANO, "c''"), (17, [r"\key e \major R2"] + ["R2"] * 9, "c'"),
                  (27, [r"\key a \major R2"] + ["R2"] * 21, "c'")])

if __name__ == "__main__":
    escribir("candidatos/rb-particella-a.ly", "particella a", va, da, ba)
    escribir("candidatos/rb-particella-b.ly", "particella b", vb, db, bb)
    print(len(va), len(ba), len(vb), len(bb))

# ---------------------------------------------------------------- pasada v2: candidatos de costura (RT → A3)
RT_V_y = RT_V_b[:4] + [r"e16-.\< e-. e8-. e16-. e-. e8-.", r"e16-. e-. e8-.\! r4"]
RT_B_y = RT_B[:4] + [r"gis,2", r"gis,4 r4"]
def costuras():
    vy = A1_V + A2_VIOLIN_BAR + B_V + RT_V_y + A1_V + CODA_V
    by = A1_B + A1_B[:4] + CONS_B + B_B + RT_B_y + A3_B + CODA_B
    escribir("candidatos/rb-costura-x.ly", "costura x", vb, db, bb)
    escribir("candidatos/rb-costura-y.ly", "costura y", vy, db, by)

if __name__ == "__main__":
    costuras()
