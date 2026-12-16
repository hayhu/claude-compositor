"""F6: particellas enteras (el dúo de toda la obra con el vals mínimo), mismo material y mapas distintos.
a: el mapa del andamio (Chopin op. 69/2): B2 repite B1; A′ vuelve con el bajo de A1 (sin cambio debajo); coda de 8.
b: el mapa del plan: B2 se desvía (subida y hemiolia), A′ con otro bajo (baja por grados, sube por semitonos),
   cadencia rota y 6.ª alemana; coda de 5 con la cabeza sobre el pedal."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gen import escribir, vals

AQUI = Path(__file__).parent
LAM, DOM = "\\key a \\minor", "\\key c \\major"

A1 = [
    ("r4\\p e'4( f'4~", "a,", "<c e a>"),
    ("f'4 e'2)", "c", "<c e a>"),
    ("r4 d'4( e'4~", "d", "<d f a>"),
    ("e'4 d'2)", "d", "<f a b>"),
    ("r4 e'4(\\< a'4~", "c", "<c e a>"),
    ("a'4 g'4 f'4)\\!", "b,", "<d f a>"),
    ("e'4(\\> f'4 dis'4", "e,", "<b, e gis>"),
    ("e'2.)\\!", "e,", "<b, e gis>"),
]
A2 = A1[:4] + [
    ("r4\\mf e'4( a'4~", "c", "<c e a>"),
    ("a'4 c''4 b'4)", "d", "<d f a>"),
    ("e'4( d'4 b4", "e", "<e gis b>"),
    ("c'2.)", "a,", "<c e a>"),
]
A2[0] = ("r4\\p e'4( f'4~", "a,", "<c e a>")
B1 = [
    ("e'8(\\mp g' f' e' d' c')", "c", "<c e g>"),
    ("d'2( f'4)", "b,", "<d g>"),
    ("e'8( a' g' e' c'' b')", "a,", "<c e a>"),
    ("a'2(\\< f'4)", "f,", "<c f a>"),
    ("f'8( e' d' e' f' a')\\!", "f,", "<d f a>"),
    ("g'2.", "g,", "<b, d g>"),
]
B2b = B1[:3] + [
    ("f'8(\\< g' a' b' c'' d'')", "f,", "<c f a>"),
]
B2b[0] = ("e'8(\\mf g' f' e' d' c')", "c", "<c e g>")
# hemiolia (c. 27–28): tres blancas; el Mi6 tenido; el bajo Fa–Fa♯–Sol♯
HEM = [
    ("e''2.~\\ff", "f,2 fis,4~", "<a c'>2 q4~"),
    ("e''2.", "fis,4 gis,2", "<a c'>4 <b e'>2"),
    ("d''4( c''4 b'4)", "e,", "<gis b d'>"),
]
RTb = [
    ("r4\\f b'4(\\> c''4~", "e,", "<e gis d'>"),
    ("c''4 b'4) r4", "e,", "<d e gis>"),
    ("r4 e'4(\\p dis'4)", "e,", "<e gis b>"),
]
A3b = [
    ("r4\\p e'4( f'4~", "a,", "<c e a>"),
    ("f'4 e'2)", "g,", "<g b d'>"),
    ("r4 d'4( e'4~", "f,", "<d f a>"),
    ("e'4 d'2)", "e,", "<e gis b>"),
    ("r4\\< e'4( a'4~", "d", "<d f a>"),
    ("a'4 c''4 b'4)", "dis", "<fis a>"),
    ("e'4( d'4 b4", "e", "<e gis b>"),
    ("c'2.)\\mf", "c", "<e a>"),
    ("a'4(\\f c''4 b'4", "f", "<a c' dis'>"),
    ("a'2 gis'4", "e", "r4 <a c' e'>4 <e b d'>4"),
    ("a'2.)", "a,", "<e a c'>"),
]
CODAb = [
    ("r4\\p e'4( f'4~", "a,", "<c e a>"),
    ("f'4 e'4 c'4)", "a,", "<c e a>"),
    ("d'2( f'4)", "d", "<d f a>"),
    ("e'4( b4 gis4", "e,", "<d e>"),
    ("a2.)\\pp", "a,", "<c e>"),
]
# --- a: el mapa del andamio
B2a = [(B1[0][0].replace("\\mp", "\\mf"),) + B1[0][1:]] + B1[1:5] + [("gis'2.", "e,", "<e gis b>")]
RTa = [
    ("r4\\f b'4(\\> c''4~", "e,", "<e gis d'>"),
    ("c''4 b'2)", "e,", "<e gis b>"),
    ("r4 e'4( f'4~", "e,", "<e gis b>"),
    ("f'4 e'4\\p dis'4)", "e,", "<e gis b>"),
]
A3a = [("r4\\p e'4( f'4~", "a,", "<c e a>")] + A1[1:4] + A2[4:]
CODAa = [
    ("r4\\p e'4( f'4~", "a,", "<c e a>"),
    ("f'4 e'2)", "a,", "<c e a>"),
    ("r4 e'4(\\< a'4~", "c", "<c e a>"),
    ("a'4 c''4 b'4)", "d", "<d f a>"),
    ("a'2(\\f gis'4", "e,", "r4 <a c' e'>4 <gis b d'>4"),
    ("a'2.)", "a,", "<c' e' a'>"),
    ("e'4(\\p b4 gis4", "e,", "<d e>"),
    ("a2.)", "a,", "<c e>"),
]


def cs(datos):
    out = []
    for vl, bajo, ac in datos:
        if ac.startswith("="):                  # m.d. escrita entera
            ac = ac[1:]
            out.append((vl, ac, bajo if " " in bajo else f"{bajo}4 r4 r4"))
        elif " " in bajo:                       # m.i. y m.d. escritas enteras
            out.append((vl, ac, bajo))
        elif ac.startswith("r4 "):
            out.append((vl, ac, f"{bajo}4 r4 r4"))
        else:
            md, mi = vals(bajo, ac)
            out.append((vl, md, mi))
    return out


MARC = {
    "a": r'''  \tempo "Tempo di valse" 4 = 144
  s2.*16 \bar "||"
  s2.*16 \bar "||"
  s2.*8
  s2.*6 \tempoOculto 120 s2. \tempoOculto 100 s2.
  \bar "|."''',
    "b": r'''  \tempo "Tempo di valse" 4 = 144
  s2.*16 \bar "||"
  s2.*15 \tempoOculto 126 s2. \tempoOculto 144 \bar "||"
  s2.*9 \tempoOculto 126 s2. \tempoOculto 144 s2.
  s2.*3 \tempoOculto 120 s2. \tempoOculto 100 s2.
  \bar "|."''',
}
DIN = "  s2.\\p s2.*47"
PED = "  \\repeat unfold 48 { s4\\sustainOn s4 s4\\sustainOff }"

SEC = {
    "a": [("A1", 1, LAM, A1), ("A2", 9, "", A2), ("B1", 17, DOM, B1), ("B2", 23, "", B2a),
          ("RT", 29, LAM, RTa), ("A3", 33, "", A3a), ("Coda", 41, "", CODAa)],
    "b": [("A1", 1, LAM, A1), ("A2", 9, "", A2), ("B1", 17, DOM, B1), ("B2", 23, "", B2b + HEM),
          ("RT", 30, LAM, RTb), ("A3", 33, "", A3b), ("Coda", 44, "", CODAb)],
}

for letra, secs in SEC.items():
    total = sum(len(s[3]) for s in secs)
    assert total == 48, (letra, total)
    escribir(AQUI.parent / f"particella-{letra}.ly", f"Particella {letra}",
             [dict(id=i, inicio=n, key=k, compases=cs(d)) for i, n, k, d in secs], MARC[letra], DIN, PED)
print("ok")
