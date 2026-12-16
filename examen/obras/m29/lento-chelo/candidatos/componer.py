# -*- coding: utf-8 -*-
"""F7: escribe lento-chelo.ly (Nocturno en re menor, m29) compás a compás.

    python componer.py            → ../lento-chelo.ly          (clímax X: 6.ª aumentada en cuña)
    python componer.py --climax Y → clímax-Y.ly                (candidato de clímax con la napolitana)

Notación: violonchelo y m.i. en \\fixed c (a = La3, d, = Re2); m.d. en \\fixed c' (a = La4, d' = Re5).
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import construir, escribir  # noqa: E402


def dv(arriba, abajo):
    """Dos voces en un pentagrama dentro de un compás."""
    return f"<< {{ {arriba} }} \\\\ {{ {abajo} }} >>"


INTRO = [
    dict(v="R2.", d="<d f a>2.", i="d,8 a, f a f a,", p="\\pp", ped="on"),
    dict(v="R2.", d="<d g bes>4. <d gis b>4.", i="d,8 bes, g d,8 b, f", ped="medio"),
]

A1 = [  # c. 3–10 · antecedente (oración: 2 + 2 + 1 + 1 + 2)
    dict(v="a4\\p( d'8 f'4.~", d=dv("d'4. d'8( e' f')", "a2."), i="d,8 a, f a f a,", p="\\p", ped="onoff"),
    dict(v="f'8 e' d' e'4.)", d="<a d'>4. <g a>4.", i="d,8 a, f cis,8 a, e", ped="medio"),
    dict(v="a4( cis'8 g'4.~", d=dv("e'4. a'8( bes' a')", "a4. r4."), i="e,8 a, e a, e a,", ped="onoff"),
    dict(v="g'8 f' e' f'4.)", d=dv("d'4. c'8 d' e'", "a2."), i="f,8 d a d a d", ped="onoff"),
    dict(v="f'8(\\< g' a' g'4.)", d="<bes g'>2.", i="g,8 d bes d bes d", ped="onoff"),
    dict(v="g'8.( a'16 bes'8 a'4.)\\mf", d="<cis' e'>4. <e' g'>4.", i="a,8 e a, cis,8 a, e", ped="medio"),
    dict(v="bes'4(\\> a'8 g' f' d'~", d="<d' f'>4. <d' g'>4.", i="d,8 f bes bes,,8 g, d", ped="medio"),
    dict(v="d'4 cis'8 e'4.)\\p", d="a'4. <e' a'>4.", i="a,,8 e, a, a,,8 cis e", ped="onoff"),
]

A2 = [  # c. 11–18 · consecuente: la presentación con otra textura (rep.inmediata: eco de la cabeza en la m.d.
        # y tenor en la m.i.) y la continuación desviada a la cima guardada
    dict(v="a4( d'8 f'4.~", d="r4. a8( d' f')", i=dv("r8 f4 a8( f d)", "d,2."), ped="onoff"),
    dict(v="f'8 e' d' e'4.)", d="f'4. <e' a'>4.", i=dv("r8 f4 r8 g4", "d,4. cis,4."), ped="medio"),
    dict(v="a4( cis'8 g'4.~", d="e'4. g'8( f' e')", i=dv("r8 e4 e8( g a)", "e,2."), ped="onoff"),
    dict(v="g'8 f' e' f'4.)", d="d'4. a8( d' f')", i=dv("r8 a4 a8( g f)", "f,2."), ped="onoff"),
    dict(v="a'8(\\< bes' c''~ c''4.\\mf", d="<f' c''>4. <es' a'>4.", i=dv("r8 f4 r8 a4", "f,4. fis,4."), ped="medio"),
    dict(v="bes'4\\> a'8 g'4.~", d=dv("g'4. a'8 g' f'", "d'2."), i=dv("r8 d4 bes,8( c d)", "g,2."), ped="onoff"),
    dict(v="g'4\\p f' e')", d="<d' g'>4 <d' a'> <a cis'>", i="bes,8 d a,8 d a,8 e", ped="onoff", t=68),
    dict(v="d'4. r4.", d="<f a d'>4. <bes c' g'>4.", i="d,8 a, f c,8 e g", ped="medio", t=72),
]

B = [  # c. 19–27 · fa mayor: el piano canta, el violonchelo contesta y luego canta (P2)
    dict(v="R2.", d=dv("a8. bes16 c'8 f'4.", "f4. <a c'>4."), i="f,16 c f a f c f, c f a f c",
         p="\\mp", ped="onoff", t=75),
    dict(v="R2.", d=dv("e'8. f'16 g'8 c'4.", "<g bes>4. a4."), i="c,16 g, c g c g, f,16 c f a f c", ped="medio"),
    dict(v="d'4\\mp( e'8 f'4.~", d="<a d'>4. <bes d'>4.", i="d,16 a, d f d a, bes,,16 f, d f d f,", ped="medio"),
    dict(v="f'8 e' d' c'4.)", d="<bes d'>4. <g e'>4.", i="g,16 d f bes f d c,16 g, c g c g,", ped="medio"),
    dict(v="a8.\\mf( bes16 c'8 f'4.)", d=dv("<c' f'>4. a'8( g' a')", "a2."), i="f,16 c f a f c f, c f a f c",
         p="\\mf", ped="onoff"),
    dict(v="e'8.( f'16 g'8 c'4.)", d="<bes c'>4. <f a>4.", i="c,16 g, c g c g, f,16 c f a f c", ped="medio"),
    dict(v="d'4.~( d'8 c' bes)", d=dv("d'4 e'8 f'4.", "<f a>4. <f bes>4."), i="d,16 a, d f d a, bes,,16 f, d f d f,",
         ped="medio"),
    dict(v="g4( c' bes)", d="<d' f'>4 <c' e'> <c' e' g'>", i="bes,,8 f, c,8 g, c,8 g,", ped="onoff", t=70),
    dict(v="a4.( aes4.)\\p", d="<a c' f'>4. <c' f'>4.", i="f,8 c f f,8 c f", p="s4. s4.\\p", ped="medio", t=72),
]

RT = [  # c. 28–30 · el La♭ se reescribe Sol♯; la cabeza se rehace sobre la dominante
    dict(v="gis2.(", d="<b d' f'>2.", i="d,8 b, f b, f b,", ped="on", t=70),
    dict(v="a4) d'8(\\< e'4.)", d=dv("e'4. a'8( g' e')", "a2."), i="a,,8 e, a, cis e cis", ped="onoff", t=72),
    dict(v="a4( d'8 cis' d' e')\\!", d=dv("e'4. g'8( f' e')", "a2."), i="a,,8 e, a, e a, e,", ped="onoff", t=66),
]

A3_X = [  # c. 31–40 · A′: el tema sobre el pedal de dominante, el bajo en cuña y el clímax (X: 6.ª aumentada)
    dict(v="a4\\p( d'8 f'4.~", d=dv("d'4. e'8 f' e'", "a2."), i="a,,8 a, d f d a,", p="\\p", ped="on", t=75),
    dict(v="f'8 e' d' e'4.)", d=dv("a'4. g'4.", "<d' f'>4. e'4."), i="a,,8 a, f a,,8 e, cis", ped="onoff"),
    dict(v="a4(\\< cis'8 g'4.~", d=dv("g'4. e'4.", "a4. r4."), i="e,8 a, e a, e a,", ped="onoff"),
    dict(v="g'8 f' e' f'4.)", d=dv("d'4. e'8 f' g'", "a2."), i="f,8 d a d a d", ped="onoff"),
    dict(v="f'8( g' a' g'4.)\\f", d=dv("g'4. g'4.", "<bes d'>4. c'4."), i="g,8 d bes c,8 bes, e", p="\\f", ped="medio"),
    dict(v="a'8( bes' c'' bes'4.)", d="<f' a' c''>4. <f' bes' d''>4.", i="f,8 c a d,8 bes, f", ped="medio"),
    dict(v="bes'8(\\ff c'' d''~ d''4.~", d="<g bes g'>4. <bes gis'>4.", i="<bes,, bes,>8 g d' <bes,, bes,>8 gis d'",
         p="\\ff", ped="medio"),
    dict(v="d''4\\f a' cis'')", d="<a f'>4 <cis' e' a'> <a e' g'>", i="<a,, a,>8 f <a,, a,>8 e <a,, a,>8 e",
         p="\\f", ped="onoff", t=64),
    dict(v="d''2.\\>", d="<f a f'>2.", i="d,8 a, f a f a,", ped="onoff", t=70),
    dict(v="d''4\\p r8 r4.", d=dv("f'8( e' d' e'4.)", "a4. <a cis'>4."), i="d,8 a, f a,,8 e, g", p="\\p",
         ped="medio", t=72),
]

A3_Y = list(A3_X)
A3_Y[5] = dict(v="a'8( bes' c'' bes'4.)", d="<f f'>4. <f' bes'>4.", i="f,8 c a d,8 bes, f", ped="medio")
A3_Y[6] = dict(v="bes'8(\\ff c'' es''~ es''4.", d="<g bes g'>4. <bes g'>4.", i="<g,, g,>8 bes, es g es bes,",
               p="\\ff", ped="onoff")

CODA = [  # c. 41–44 · la cabeza sobre el pedal de Re; Sol♯–La en reposo; plagal
    dict(v="a4\\p( d'8 f'4.~", d=dv("d'2.", "a4 gis8( a4.)"), i="d,8 a, f a f a,", ped="onoff", t=70),
    dict(v="f'8 e' d' e'4.)", d=dv("d'4. cis'4.", "a2."), i="d,8 a, f a,,8 g, e", ped="medio"),
    dict(v="a4(\\> d'8 g'4 e'8", d=dv("d'4. bes4.", "a4. g4."), i="d,8 a, f cis,8 bes, g", ped="medio", t=64),
    dict(v="d'2.)\\pp", d="<g bes>4. <f a>4.", i="d,8 bes, g <d, a,>4.", p="\\pp", ped="medio", t=54),
]


def obra(climax="Y"):
    a3 = A3_X if climax == "X" else A3_Y
    secs = [
        dict(id="Intro", bars=INTRO, rotulo=False),
        dict(id="A1", bars=A1, rotulo="A", barra="", clave_v="tenor"),
        dict(id="A2", bars=A2, rotulo=False, barra=""),
        dict(id="B", bars=B, key="f \\major", rotulo="B", barra="||", clave_v="bass"),
        dict(id="RT", bars=RT, key="d \\minor", rotulo=False, barra="||"),
        dict(id="A3", bars=a3, rotulo="A′", barra="", clave_v="tenor"),
        dict(id="Coda", bars=CODA, rotulo="Coda", barra="||", clave_v="bass"),
    ]
    return construir(secs, "Nocturno en re menor",
                     comentario="m29 · encargo lento-chelo · generado por candidatos/componer.py")


if __name__ == "__main__":
    # F6: el panel de clímax (J2, los dos órdenes) eligió Y (napolitana, cima Mi♭5 que cae a Re5): clima/juicios.md
    if "--climax" in sys.argv and sys.argv[sys.argv.index("--climax") + 1] == "X":
        escribir(AQUI / "climax-X.ly", obra("X"))
    else:
        escribir(AQUI.parent / "lento-chelo.ly", obra("Y"))
