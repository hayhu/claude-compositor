"""Candidatos de tema (F5): tres enfoques sobre el mismo dúo de F4, con el acompañamiento mínimo (bajo + una voz)."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import escribir  # noqa: E402

AQUI = Path(__file__).parent

BAJO = ["a,4 a,4", "gis,4 a,4", "d4 d4", "e4 e4", "a,4 g,4", "fis,4 fis,4", "d,4 dis,4", "e,4 r4",
        "a,4 a,4", "gis,4 a,4", "d4 d4", "e4 e4", "a,4 g,4", "fis,4 fis,4", "d,4 e,4", "a,4 r4"]
VOZ = ["e4 e4", "d4 e4", "fis4 fis4", "e4 gis4", "cis4 e4", "d4 fis4", "fis4 fis4", "e2",
       "e4 e4", "d4 e4", "fis4 fis4", "e4 gis4", "cis4 e4", "d4 fis4", "a4 e4", "e2"]

A = ["cis'8-.\\p cis'16( d') cis'8-. e'8-.", "e'16( d' cis' b) cis'4", "b8-. b16( cis') b8-. d'8-.",
     "d'16( cis' b a) b4", "cis'16(\\< d' e' fis') g'4~", "g'16( fis') e'8-. fis'16( e') d'8-.\\!",
     "d'16( cis' b cis') a16( b c' a)", "b4 r4",
     "cis'8-. cis'16( d') cis'8-. e'8-.", "e'16( d' cis' b) cis'4", "b8-. b16( cis') b8-. d'8-.",
     "d'16( cis' b a) b4", "cis'16(\\< d' e' fis') g'4~", "g'16( fis') e'8-. a'8-. fis'8-.\\f",
     "fis'16( e' d' b) d'16( cis' b gis)", "a4 r4"]

B = ["a8-.\\p b16( cis') d'8-. e'8-.", "fis'8.( e'16) e'4", "b8-. cis'16( d') e'8-. fis'8-.",
     "gis'8.( fis'16) e'4", "cis'16(\\< d' e' fis') g'8-. e'8-.", "a'8.( g'16) fis'8-. a'8-.",
     "a'16( fis' e' d') c'8-. a8-.\\!", "gis4 r4",
     "a8-. b16( cis') d'8-. e'8-.", "fis'8.( e'16) e'4", "b8-. cis'16( d') e'8-. fis'8-.",
     "gis'8.( fis'16) e'4", "cis'16(\\< d' e' fis') g'8-. e'8-.", "a'8.( g'16) fis'8-. b'8-.",
     "b'16(\\f a' fis' d') d'16( cis' b gis)", "a4 r4"]

C = ["a8-.\\p a16( b) cis'8-. a'8-.", "fis'16( e' d' b) cis'4", "b8-. b16( cis') d'8-. b'8-.",
     "a'16( gis' fis' e') d'4", "cis'16(\\< d' e' fis') g'16( a' g' e')", "fis'16( e' d' e') fis'16( g' a' fis')",
     "b8-. d'8-. c'8-. a8-.\\!", "b4 r4",
     "a8-. a16( b) cis'8-. a'8-.", "fis'16( e' d' b) cis'4", "b8-. b16( cis') d'8-. b'8-.",
     "a'16( gis' fis' e') d'4", "cis'16(\\< d' e' fis') g'16( a' g' e')", "fis'16( e' d' e') fis'16( g' a' b')",
     "b'8-.\\f fis'8-. d'16( cis' b gis)", "a4 r4"]


def marcas(n):
    m = ["\\mark \\default s2"] + ["s2"] * (n - 2) + ["s2 \\bar \"|.\""]
    return m


for letra, mel in (("a", A), ("b", B), ("c", C)):
    escribir(AQUI / f"rb29-tema-{letra}.ly", f"Tema {letra.upper()}", "a \\major", "2/4",
             '\\tempo "Allegro brillante" 4 = 132', marcas(16),
             [("A", mel, "")], [("A", VOZ, "")], [("A", BAJO, "")],
             ["s2\\p"] + ["s2"] * 15, ["s2"] * 16, subtitulo="candidato de tema (F5)")
print("ok")
