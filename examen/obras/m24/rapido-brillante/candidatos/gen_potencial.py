"""Prueba de potencial (tema.potencial): por candidato, 4 c. de fragmentación, una secuencia de 2 eslabones (4 c.)
y un cambio de modo (4 c.), como dúo con una voz interior. 12 c., 2/4."""
from pathlib import Path
from gen_tema import PLANTILLA, lineas

def ly(titulo, v, d, i):
    t = PLANTILLA.format(titulo=titulo, violin=lineas(v), der=lineas(d), izq=lineas(i))
    return t.replace("s2*16", "s2*12").replace("s2*15", "s2*11")

P = {
 "a": ([r"a16-.\p a-. a8-. a'8-> gis'16( fis')", r"b16-. b-. b8-. b'8-> a'16( gis')", r"cis'16-. cis'-. cis'8-. d'16-. d'-. d'8-.", r"e'16-. e'-. e'8-. e''8-> r8",
        r"d16-. d-. d8-. d'8-> cis'16( b)", r"a8-. fis-. g16( fis e d)", r"e16-. e-. e8-. e'8-> d'16( cis')", r"b8-. gis-. a4",
        r"a16-. a-. a8-. a'8-> g'16( f')", r"e'8-. c'-. d'16( c' b a)", r"gis16-. gis-. gis8-. gis'8-> f'16( e')", r"e'4 r4"],
       [r"cis2", r"d2", r"e4 fis4", r"gis2", r"fis2", r"d4 b,4", r"gis,2", r"e4 cis4", r"c2", r"c4 a,4", r"b,2", r"b,4 r4"],
       [r"a,4 cis4", r"gis,4 e4", r"a,4 b,4", r"cis4 e4", r"d4 fis4", r"d4 g,4", r"e4 gis,4", r"a,4 a4", r"a,4 c4", r"c4 d4", r"e4 e4", r"a,4 r4"]),
 "b": ([r"a16-.\p e'-. b-. e'-. cis'-. e'-. d'-. e'-.", r"b16-. e'-. cis'-. e'-. d'-. e'-. e'-. e'-.", r"cis'16-. e'-. d'-. e'-. cis'-. e'-. d'-. e'-.", r"e'4-> r4",
        r"d16-. a-. e-. a-. fis-. a-. g-. a-.", r"a4-> fis8-. d-.", r"e16-. b-. fis-. b-. gis-. b-. a-. b-.", r"b4-> gis8-. e-.",
        r"a16-. e'-. b-. e'-. c'-. e'-. d'-. e'-.", r"e'4-> c'8-. a-.", r"b16-. f'-. c'-. f'-. d'-. f'-. e'-. f'-.", r"e'4 r4"],
       [r"cis4 d4", r"d2", r"e4 fis4", r"e2", r"fis2", r"d2", r"gis,2", r"gis,2", r"c4 d4", r"c2", r"d2", r"b,4 r4"],
       [r"a,4 gis,4", r"gis,4 b,4", r"a,4 b,4", r"cis4 r4", r"d4 cis4", r"d2", r"e4 d4", r"e2", r"a,4 gis,4", r"a,4 c4", r"d4 gis,4", r"a,4 r4"]),
 "c": ([r"e'4.\p( cis'8)", r"e'4.( d'8)", r"e'16( d' cis' b) e'16( d' cis' b)", r"e'8-. d'-. cis'-. r8",
        r"fis'4.( d'8)", r"e'16( d' cis' b) a8-. cis'-.", r"gis'4.( e'8)", r"fis'16( e' d' cis') b8-. dis'-.",
        r"e'4.( c'8)", r"d'16( c' b a) gis8-. b-.", r"d'4.( b8)", r"c'16( b a gis) a4"],
       [r"e4 a4", r"gis2", r"a4 gis4", r"e4 r4", r"a2", r"fis4 e4", r"b,2", r"a,4 fis4", r"e2", r"f4 e4", r"gis4 e4", r"e4 r4"],
       [r"a,4 cis4", r"b,4 gis,4", r"a,4 e4", r"a,4 r4", r"d4 fis4", r"b,4 e4", r"e4 gis4", r"cis4 b,4", r"a,4 c4", r"b,4 e4", r"e4 gis,4", r"a,4 r4"]),
}
for k, (v, d, i) in P.items():
    Path(f"potencial-{k}.ly").write_text(ly(f"potencial {k}", v, d, i), encoding="utf-8")
