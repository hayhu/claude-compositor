r"""F7: escribe ../rapido-brillante.ly, sección a sección, desde la particella elegida (particella-cz).

python gen_obra.py [n]   -> escribe las n primeras secciones (A1, B1, B2, RT, A2); por defecto, todas.
El dúo (violín o canto del piano y bajo) es el de la particella elegida con J2; aquí se añaden la m.d., el
ritmo del bajo, la capa de semicorcheas, las dinámicas y el pedal. Las cadenas son LilyPond crudo (r"...").
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from lyb import escribir  # noqa: E402

RAIZ = Path(__file__).parent.parent

# ---------------------------------------------------------------- A1 (c. 1–16)
VL_A1 = [
    r"cis'8-.\p cis'16( d') cis'8-. e'8-.", r"e'16( d' cis' b) cis'4",
    r"b8-. b16( cis') b8-. d'8-.", r"d'16( cis' b a) b4",
    r"cis'16(\< d' e' fis') a'4~", r"a'16( fis') e'8-. fis'16( e') d'8-.\!",
    r"d'16( cis' b cis') a16( b c' a)", r"b4 r4",
    r"cis'8-. cis'16( d') cis'8-. e'8-.", r"e'16( d' cis' b) cis'4",
    r"b8-. b16( cis') b8-. d'8-.", r"d'16( cis' b a) b4",
    r"cis'16(\< d' e' fis') a'4~", r"a'16( fis') e'8-. a'8-. fis'8-.\f",
    r"fis'16( e' d' b) d'16( cis' b gis)", r"a4 r4",
]
DER_A1 = [
    r"<e a>4( <e gis>8 <e a>8)", r"<d e>4( <cis e>4)",
    r"<d fis>4( <fis b>4)", r"<e gis>4( <d gis>4)",
    r"<cis a>4( <cis e>4)", r"<d a>4( <d fis>4)",
    r"<d fis>4( <c fis>4)", r"<b, gis>4 e'16( d' cis' b)",
    # consecuente: la m.d. imita la célula una 8.ª abajo, a medio compás (socio), y vuelve a la línea
    r"<cis a>4 cis8-. cis16( d)", r"<d e>4( <cis e>4)",
    r"<d fis>4( <fis b>4)", r"<e gis>4 d16( cis b, a,)",
    r"<cis a>4( <cis e>4)", r"<d a>4( <d fis>4)",
    r"<d fis>4( <d e>4)", r"<cis e>4 r4",
]
IZQ_A1 = [
    r"a,8-. r8 a,8-. r8", r"gis,8-. r8 a,8-. r8", r"d8-. r8 d8-. r8", r"e4 e,4",
    r"a,4 g,4", r"fis,4 fis,8( e,8)", r"d,4 dis,4", r"e,4 r4",
    r"a,8-. r8 a,8-. r8", r"gis,8-. r8 a,8-. r8", r"d8-. r8 d8-. r8", r"e4 e,4",
    r"a,4 g,4", r"fis,4 fis,8( e,8)", r"d,4 e,4", r"a,4 r4",
]
DIN_A1 = [r"s2\p"] + ["s2"] * 3 + [r"s2\<", r"s2\!"] + ["s2"] * 6 + [r"s2\<", r"s2\f", "s2", "s2"]
PED_A1 = ["s2"] * 16

# ---------------------------------------------------------------- B1 (c. 17–22), fa♯ menor
VL_B1 = [r"cis'2~\p", r"cis'4 d'8( cis')", r"b2~", r"b4 cis'8( b)", r"b4( gis4)", r"fis4( eis4)"]
DER_B1 = [
    r"<fis a>4 a16(\< gis fis gis)", r"<cis fis a>4 b16( a b d'\!)",
    r"<d fis>4 fis16( e d e)", r"<d gis b>4 gis16( b d' b)",
    r"<fis, b,>4( <gis, cis eis>4)", r"<gis, cis>2",
]
IZQ_B1 = [r"fis,8 fis,8 fis,8 fis,8", r"fis,8 fis,8 fis,8 fis,8", r"b,,8 b,,8 b,,8 b,,8", r"b,,8 b,,8 b,,8 b,,8",
          r"d,8 d,8 cis,8 cis,8", r"cis,8 cis,8 cis,8 cis,8"]
DIN_B1 = [r"s2\p", "s2", "s2", "s2", "s2", "s2"]
PED_B1 = [r"s2\sustainOn", r"s2\sustainOff\sustainOn", r"s2\sustainOff\sustainOn", r"s2\sustainOff\sustainOn",
          r"s4\sustainOff\sustainOn s4\sustainOff\sustainOn", r"s2\sustainOff"]

# ---------------------------------------------------------------- B2 (c. 23–28): el piano canta, el violín cruza cuerdas
VL_B2 = [
    r"fis16(\p a cis' fis') a16( fis' cis' fis')", r"a16( fis' cis' fis') b16( fis' d' fis')",
    r"d'16( fis' b fis') b16( fis' d' fis')", r"b16( gis' d' gis') b16( gis' d' gis')",
    r"b16(\< g' d' g') b16( cis' b eis'\!)", r"fis'16( cis' a cis') fis4",
]
DER_B2 = [
    r"<cis cis'>2~", r"<cis cis'>4 <d d'>8( <cis cis'>8)",
    r"<b, b>2~", r"<b, b>4 <cis cis'>8( <b, b>8)",
    r"<b, d g b>4( <a, a>8 <gis, gis>8)", r"<fis, a, cis fis>2",
]
IZQ_B2 = [r"fis,8 fis,8 fis,8 fis,8", r"fis,8 fis,8 fis,8 fis,8", r"b,,8 b,,8 b,,8 b,,8", r"b,,8 b,,8 b,,8 b,,8",
          r"b,,8 b,,8 cis,8 cis,8", r"fis,4 r4"]
DIN_B2 = [r"s2\mf", "s2", "s2", "s2", r"s2\<", r"s2\!"]
PED_B2 = [r"s2\sustainOn", r"s2\sustainOff\sustainOn", r"s2\sustainOff\sustainOn", r"s2\sustainOff\sustainOn",
          r"s4\sustainOff\sustainOn s4\sustainOff\sustainOn", r"s2\sustainOff"]

# ---------------------------------------------------------------- RT (c. 29–32): sin bajo
VL_RT = [
    r"cis'8-.\p cis'16( d') cis'8-. fis'8-.", r"dis'8-.\< dis'16( e') dis'8-. fis'8-.",
    r"e'16( fis' e' d') b16( cis' d' b\!)", r"d'8-.\> d'16( e') d'8-. e'8-.\!",
]
DER_RT = [
    r"<fis a>4 cis8-. cis16( d)", r"<fis a>4 a8-. a16( b)",
    r"<e gis d'>4 gis16( a gis e)", r"<e gis>4 r4",
]
IZQ_RT = [r"fis,4 r4", "r2", "r2", "r2"]
DIN_RT = [r"s2\p", r"s2\<", r"s2\!", r"s4\> s4\!"]
PED_RT = ["s2"] * 4

# ---------------------------------------------------------------- A2 (c. 33–48)
VL_A2 = [
    r"cis'8-.\p cis'16( d') cis'8-. e'8-.", r"e'16( d' cis' b) cis'4",
    r"b8-. b16( cis') b8-. d'8-.", r"d'16( cis' b a) b4",
    r"cis'16(\< d' e' fis') g'4~", r"g'16( fis') e'8-. fis'16( e') d'8-.\!",
    r"d'16( cis' b cis') a16( b c' a)", r"b4 r4",
    r"cis'8-.\mf\< cis'16( d') cis'8-. e'8-.", r"e'16( d' cis' b) cis'4",
    r"cis'16( d' e' fis') g'16( a' b' cis'')", r"d''16( e'' fis'' e'') dis''4\fermata\f",
    r"r2\fermata",
    r"e''8-.\ff e''16( fis'') e''8-. gis''8-.", r"a''4( gis''16) fis''( e'' d'')", r"cis''8-. e'8-. a'4-.",
]
DER_A2 = [
    r"<e a>2", r"<d e>4( <cis e>4)", r"<d fis>4( <fis b>4)", r"<d e>2",
    r"<cis e>4( <e a>4)", r"<d a>4( <d fis>4)", r"<d fis>4( <c fis>4)", r"<b, gis>4 e'16( d' cis' b)",
    # consecuente: la m.d. dobla la célula en 3.as debajo del violín; luego acordes que crecen (cuña)
    r"a8-. a16( b) a8-. cis'8-.", r"cis'16( b a b) a4",
    r"<cis e a>4 <e a>4", r"<d a d'>4 <a dis'>4\fermata",
    r"r2\fermata",
    r"a16( cis' e' cis') a16( cis' e' cis')", r"<b d' e'>4 <gis b d' e'>4", r"<cis' e' a'>4 <a cis' e'>4-.",
]
IZQ_A2 = [
    r"a,16 e a cis' a,16 e a cis'", r"gis,16 e b d' a,16 e a cis'",
    r"d16 fis b d' d16 fis b d'", r"e16 gis b e' e16 gis b e'",
    r"cis16 e a cis' cis16 e a cis'", r"d16 fis a d' d16 fis a d'",
    r"d,16 b, d fis dis,16 a, c fis", r"e,16 b, e b, e,4",
    r"a,16 e a cis' a,16 e a cis'", r"a,16 e a cis' a,16 e a cis'",
    r"<a,, a,>4 <g,, g,>4", r"<fis,, fis,>4 <f,, f,>4\fermata",
    r"r2\fermata",
    r"e,16 a, cis e e,16 a, cis e", r"e,16 b, d e e,16 b, d gis", r"<a,, a,>4 <a,, a,>4-.",
]
DIN_A2 = ([r"s2\p"] + ["s2"] * 7 + [r"s2\mf\<", "s2", "s2", r"s4 s4\f", "s2", r"s2\ff", "s2", "s2"])
PED_A2 = ["s2"] * 10 + [r"s4\sustainOn s4\sustainOff\sustainOn", r"s4\sustainOff\sustainOn s4\sustainOff",
                        "s2", r"s2\sustainOn", r"s2\sustainOff\sustainOn", r"s4\sustainOff\sustainOn s4\sustainOff"]

SECCIONES = [
    ("A", VL_A1, DER_A1, IZQ_A1, DIN_A1, PED_A1),
    ("Buno", VL_B1, DER_B1, IZQ_B1, DIN_B1, PED_B1),
    ("Bdos", VL_B2, DER_B2, IZQ_B2, DIN_B2, PED_B2),
    ("RT", VL_RT, DER_RT, IZQ_RT, DIN_RT, PED_RT),
    ("Ados", VL_A2, DER_A2, IZQ_A2, DIN_A2, PED_A2),
]
MARCA = {"A": r"\mark \default", "Buno": r"\mark \default", "Bdos": "", "RT": r"\mark \default",
         "Ados": r"\mark \default"}

n = int(sys.argv[1]) if len(sys.argv) > 1 else len(SECCIONES)
secs = SECCIONES[:n]
for nombre, vl, der, izq, din, ped in secs:
    assert len(vl) == len(der) == len(izq) == len(din) == len(ped), nombre
marcas, violin, pder, pizq, din, ped = [], [], [], [], [], []
for nombre, vl, d, i, dn, pd in secs:
    m = [f"{MARCA[nombre]} s2".strip()] + ["s2"] * (len(vl) - 1)
    marcas += m
    violin.append((nombre, vl, ""))
    pder.append((nombre, d, ""))
    pizq.append((nombre, i, ""))
    din += dn
    ped += pd
marcas[-1] = marcas[-1] + r' \bar "|."'
escribir(RAIZ / "rapido-brillante.ly", "Allegro brillante", r"a \major", "2/4",
         r'\tempo "Allegro brillante" 4 = 132', marcas, violin, pder, pizq, din, ped)
print(f"ok: {len(marcas)} compases")
