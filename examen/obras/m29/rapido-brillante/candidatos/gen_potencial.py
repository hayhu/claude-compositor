"""Prueba de potencial (F5, tema.potencial): 4 c. de fragmentación, secuencia de 2 eslabones y cambio de modo."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import escribir  # noqa: E402

AQUI = Path(__file__).parent
# bajo común: fragmentación sobre I–V, secuencia sobre IV–V (eslabones), modo: la menor (i–V)
BAJO = ["a,4 a,4", "e,4 e,4", "a,4 e,4", "a,4 r4", "d4 d4", "e4 e4", "a,4 a,4", "e,4 a,4"]
VOZ = ["e4 e4", "d4 d4", "cis4 d4", "cis2", "fis4 fis4", "gis4 gis4", "e4 e4", "d4 c4"]

POT = {
    "a": ["cis'8-.\\p cis'16( d') cis'8-. e'8-.", "d'8-. d'16( e') d'8-. b8-.",
          "cis'16( d' cis' e') b16( cis' b d')", "cis'16( b a gis) a4",
          "fis'8-. fis'16( g') fis'8-. a'8-.", "gis'8-. gis'16( a') gis'8-. b'8-.",
          "c'8-. c'16( d') c'8-. e'8-.", "e'16( d' c' b) a4"],
    "b": ["a8-.\\p b16( cis') d'8-. e'8-.", "b8-. cis'16( d') e'8-. fis'8-.",
          "cis'16( d' e' cis') d'16( e' fis' d')", "e'8.( d'16) cis'4",
          "d'8-. e'16( fis') g'8-. a'8-.", "e'8-. fis'16( gis') a'8-. b'8-.",
          "a8-. b16( c') d'8-. e'8-.", "f'8.( e'16) e'4"],
    "c": ["a8-.\\p a16( b) cis'8-. a'8-.", "gis8-. gis16( a) b8-. gis'8-.",
          "a16( b cis' a') gis16( a b gis')", "fis'16( e' d' b) cis'4",
          "d'8-. d'16( e') fis'8-. d''8-.", "e'8-. e'16( fis') gis'8-. e''8-.",
          "a8-. a16( b) c'8-. a'8-.", "f'16( e' d' b) c'4"],
}

for letra, mel in POT.items():
    escribir(AQUI / f"rb29-potencial-{letra}.ly", f"Potencial {letra.upper()}", "a \\major", "2/4",
             '\\tempo "Allegro brillante" 4 = 132', ["\\mark \\default s2"] + ["s2"] * 6 + ["s2 \\bar \"|.\""],
             [("A", mel, "")], [("A", VOZ, "")], [("A", BAJO, "")],
             ["s2\\p"] + ["s2"] * 7, ["s2"] * 8, subtitulo="prueba de potencial (F5)")
print("ok")
