"""F6–F7: la obra con su textura, a partir de la particella b y la costura b.
Escribe ../vals.ly (clímax X) y climax-x.ly / climax-y.ly (candidatos del clímax, pasada v3).
Cada compás: (violín, m.d., m.i.), con \\fixed c' / c' / c.
Textura del vals: la m.i. lleva el bajo y el acorde (1–2–3); la m.d., una voz interior que se mueve por grados
donde el violín se queda (c. 2, 4, 6, 8…) y se queda donde el violín se mueve."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gen import escribir  # noqa: E402

AQUI = Path(__file__).parent
LAM, DOM = "\\key a \\minor", "\\key c \\major"

# --- A1 (1–8)
A1 = [
    ("r4\\p e'4( f'4~", "r4 a2~", "a,4 <c e>4 q4"),
    ("f'4 e'2)", "a4( b4 a4)", "c4 <e a>4 q4"),
    ("r4 d'4( e'4~", "f2.", "d4 <f a>4 q4"),
    ("e'4 d'2)", "f4( g4 a4)", "d4 <f b>4 q4"),
    ("r4 e'4(\\< a'4~", "a2.", "c4 <e a>4 q4"),
    ("a'4 g'4 f'4)\\!", "b4( c'4 d'4", "b,4 <d f>4 q4"),
    ("e'4(\\> f'4 dis'4", "b2.)~", "e,4 <gis b>4 e4"),
    ("e'2.)\\!", "b4( a4 gis4)", "e,4 <b, e>4 q4"),
]
# --- A2 (9–16): repite el bloque (c. 9–12) y cambia la llegada
A2 = A1[:4] + [
    ("r4\\mf e'4( a'4~", "a2.", "c4 <e a c'>4 q4"),
    ("a'4 c''4 b'4)", "a4( g4 a4)", "d4 <f a d'>4 q4"),
    ("e'4( d'4 b4", "gis2.", "e4 <b e'>4 e,4"),
    ("c'2.)", "a2.", "a,4 <c e a>4 q4"),
]
# --- B1 (17–22): do mayor; corcheas del violín; el 3.er tiempo de la m.i. calla; la m.d., contracanto por grados
B1 = [
    # v2 (crítica 1): la célula del c. 17 insiste: el c. 19 la secuencia una 3.ª arriba; la m.d., en blancas con puntillo
    ("e'8(\\mp g' f' e' d' c')", "g2.", "c4 <e g>4 r4"),
    ("d'2( f'4)", "g2.", "b,4 <d g>4 r4"),
    ("g'8( b' a' g' f' e')", "c'2.", "a,4 <c e>4 r4"),
    ("f'2(\\< a'4)", "c'2.", "f,4 <a c'>4 r4"),
    ("f'8( e' d' e' f' a')\\!", "a2.", "f,4 <a d'>4 r4"),
    ("g'2.", "d'2.", "g,4 <b, d>4 a,8 b,8"),
]
# --- B2 (23–25): el piano canta las corcheas de B; el violín sube en notas largas (Sol5–La5) y crece
B2 = [
    ("g'2.~\\mp\\<", "e8( g f e d c)", "c4 <e g>4 r4"),
    ("g'2( a'4~", "d2( f4)", "b,4 <d g>4 r4"),
    ("a'2.)", "g8( b a g f e)", "a,4 <c e>4 r4"),
]
# --- B3 (26–29): subida con la célula de B y clímax
SUBIDA = ("a'8( c'' b' a' b' d'')", "f4( g4 a4)", "f,4 <a c'>4 q4")
CAIDA = ("d''4(\\ff c''4 b'4)", "r4 <e' gis'>4 q4", "e,4 <b, e>4 q4")
CLIMAX = {
    # X: la hemiolia en las dos manos: el violín tiene el Mi6; bajo y acordes en blancas (3 blancas en 2 compases)
    "x": [("e''2->\\f e''4->~", "<a c'>2 q4~", "<f, c>2 <fis, c>4~"),
          ("e''4\\< e''2->", "q4 <b e'>2", "<fis, c>4 <gis, e>2")],
    # Y: el bajo marca la hemiolia en blancas; la m.d. sigue en 3 con una capa de corcheas bajo el Mi6
    "y": [("e''2.~\\ff", "c'8( a f a fis a)", "f,2 fis,4~"),
          ("e''2.", "c'8( a b gis e gis)", "fis,4 gis,2")],
}
# --- RT (30–32): costura b: el violín baja Si5–La5–Sol♯5 y la m.d. dice la cabeza sobre el pedal
RT = [
    ("b'2.~\\f\\>", "r4 b4( c'4~", "e,4 <gis b>2"),
    ("b'2 a'4~", "c'4 b4) r4", "e,4 <gis b>2"),
    ("a'4 gis'4\\p r4", "r4 e4( dis4)", "e,4 r4 r4"),
]
# --- A3 (33–43): la melodía literal de A2; otro bajo (baja La–Sol–Fa–Mi, sube Re–Re♯–Mi) y otra voz interior
A3 = [
    ("r4\\p e'4( f'4~", "e4 c'2", "a,4 <e a c'>4 q4"),
    ("f'4 e'2)", "b4( c'4 d'4)", "g,4 <d g b>4 q4"),
    ("r4 d'4( e'4~", "a2.", "f,4 <d f a>4 q4"),
    ("e'4 d'2)", "gis4( a4 gis4)", "e,4 <b, e>4 q4"),
    ("r4\\< e'4( a'4~", "a2.", "d4 <f a d'>4 q4"),
    ("a'4 c''4 b'4)", "fis4( e4 fis4)", "dis4 <fis a>4 q4"),
    ("e'4( d'4 b4", "gis2.", "e4 <b e'>4 q4"),
    ("c'2.)\\mf", "a4( gis4 a4)", "c4 <e a c'>4 q4"),
    ("a'4(\\f c''4 b'4", "dis'2.", "<f, f>4 <a c'>4 q4"),
    ("a'2 gis'4", "e'2( d'4)", "<e, e>4 <a c'>4 <e b>4"),
    ("a'2.)", "c'2.", "<a,, a,>4 <e a c'>4 q4"),
]
# --- Coda (44–48): la cabeza sobre el pedal de La; la m.d. recuerda las corcheas de B en la menor
CODA = [
    # v2: el violín, una 8.ª abajo en la cuerda Sol; el piano canta por encima el recuerdo de B
    ("r4\\p e4(^\\markup \\italic \"sul G\" f4~", "e'8( g' f' e' d' c')", "a,2.~"),
    ("f4 e4 c4)", "c'8( e' d' c' b a)", "a,2."),
    ("d2( f4)", "a2.", "d4 <f a>4 q4"),
    ("e4( b,4 gis,4", "r2.", "e,4 <b, d>4 q4"),
    ("a,2.)\\pp", "<c e>2.", "<a, c>2."),
]


def secciones(clim):
    b3 = [SUBIDA] + CLIMAX[clim] + [CAIDA]
    return [
        dict(id="A1", inicio=1, compases=A1),
        dict(id="A2", inicio=9, compases=A2),
        dict(id="B1", inicio=17, key=DOM, compases=B1),
        dict(id="B2", inicio=23, compases=B2),
        dict(id="B3", inicio=26, compases=b3),
        dict(id="RT", inicio=30, key=LAM, compases=RT),
        dict(id="A3", inicio=33, compases=A3),
        dict(id="Coda", inicio=44, compases=CODA),
    ]


MARCAS = r"""  \tempo "Tempo di valse" 4 = 144
  \mark \default s2.*16 \bar "||"
  \mark \default s2.*15
  \tempoOculto 126 s2.^\markup \italic "poco rit." \bar "||"
  \mark \default \tempoOculto 144 s2.^\markup \italic "a tempo" s2.*10
  \mark \default s2.*3
  \tempoOculto 120 s2.^\markup \italic "rit." \tempoOculto 100 s2.
  \bar "|." """

DIN = r"""  s2.\p s2.*11 s2.\mf s2.*3
  s2.\mp s2.*5
  s2.\mf\< s2.*2
  s2. s2.\f s2.\< s2.\ff
  s2.\f\> s2. s2.\p
  s2.\p s2.*3 s2.\< s2. s2. s2.\mf s2.\f s2. s2.
  s2.\p s2.*3 s2.\pp"""

UNO = r"s4\sustainOn s4 s4\sustainOff"
PED = ([UNO] * 26 + [r"s4\sustainOn s4 s4\sustainOff\sustainOn", r"s4 s4\sustainOff\sustainOn s4\sustainOff", UNO]
       + [r"s2.\sustainOn", "s2.", r"s4 s4 s4\sustainOff"] + [UNO] * 11
       + [r"s2.\sustainOn", r"s4 s4 s4\sustainOff"] + [UNO] * 3)
assert len(PED) == 48
PEDAL = "\n".join("  " + x for x in PED)

if __name__ == "__main__":
    for c in ("x", "y"):
        escribir(AQUI / f"climax-{c}.ly", "Vals", secciones(c), MARCAS, DIN, PEDAL)
    escribir(AQUI.parent / "vals.ly", "Vals en la menor «La carta»", secciones("x"), MARCAS, DIN, PEDAL)
    print("ok")
