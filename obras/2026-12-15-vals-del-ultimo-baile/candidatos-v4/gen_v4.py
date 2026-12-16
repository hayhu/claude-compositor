# -*- coding: utf-8 -*-
"""Vals del último baile, v4 (método 2.2, F3.5). La forma se rehace por materiales; se conservan de la v3 el tema D
(«suspiros sobre el lamento», ancla 4 de 4), el clímax d (vals en la m.i., el suspiro del tema una 8.ª bajo el violín,
un solo cambio de figura en la cima), el cromatismo con función y una figura de piano por sección.

Tres materiales y nada más (`../plan-v4.toml`):
  P  la puerta: iv – N6 – V con la nota que se queda (La♭–Re♭–Do–Si). Abre la obra, abre B (el Si que pasa a ser
     la 5.ª de Mi mayor), devuelve A (el Mi de B que pasa a ser la 3.ª de Do7) y la cierra en do mayor.
  A  el tema D, entero tres veces: A1 (violín), A2 (el piano canta, el violín en pizzicato), A3 (pedal de Do, el
     lamento en la m.d.); y la liquidación en mayor.
  B  el recuerdo en Mi mayor, con su propio pie (candidatos a, b, c); vuelve en do mayor como clímax.

    python gen_v4.py                  → ../vals-del-ultimo-baile-v4.ly (con B = ELEGIDO) y armonias-v4.tsv
    python gen_v4.py --candidatos     → vals4-b-{a,b,c}.ly (c. 21–48: A2, la puerta y B; para J2)
                                        y vals4-obra-{a,b,c}.ly (la obra entera con cada B)

Cada compás: v (violín, \\fixed c'), d (m.d., \\fixed c'), i (m.i., \\fixed c), h (cifrado del plan),
p (dinámica del piano), ped (pedal), t (tempo oculto).
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OBRA = AQUI.parent
sys.path.insert(0, str(AQUI.parent / "candidatos"))
from lyb import escribir  # noqa: E402

ELEGIDO = "a"
MAPA = "m1"


def B(v, i, h, d="R2.", **kw):
    b = {"v": v, "i": i, "h": h, "d": d}
    b.update(kw)
    return b


# ------------------------------------------------------------------ P: la puerta (1–4), el piano solo
# iv – N6 – V – V7: La♭ tenido, La♭–Re♭–Do y el Si que se queda dos compases; el violín entra en el Fa5.
INTRO = [
    B("R2.", "f,4 <as c'>-. q-.", "iv", d="<as as'>2.", p="\\mf"),
    B("R2.", "f,4 <f as>-. q-.", "N6", d="<as as'>4( <des' des''> <c' c''>)"),
    B("R2.", "g,4 <d f>-. q-.", "V7", d="<b b'>2.~", p="\\>"),
    B("R2.", "g,4 <d f>-. r4", "V7", d="<b b'>2."),
]

# ------------------------------------------------------------------ A1 (5–20): el tema D tal cual (v3)
A1 = [
    B("f'2\\f( es'4)", "c2.", "i", d="r4 <g c'>-. q-.", p="\\mp"),
    B("f'2( d'4)", "b,2.", "V65", d="r4 <d g>-. q-."),
    B("f'2( es'4)", "bes,2.", "i42", d="r4 <g c'>-. q-."),
    B("fis'2( es'4)", "a,2.", "viio65/V", d="r4 <a c'>-. q-."),
    B("es'4( f' g')", "as,2.", "VI", d="r4 <as c'>-. q-."),
    B("as'2( es'4)", "as,2.", "Al6", d="r4 <fis c'>-. q-."),
    B("es'2( d'4~)", "g,2.", "Cad64 V", d="r4 <g c'>-. <g b>-."),
    B("d'2 r4", "g,4 <b, d>2", "SC:V", d="r4 as'4(\\p g')"),
    B("f'2( es'4)", "c4 <g c'>-. r8 d8", "i", d="g2.", p="\\mp"),
    B("f'2( d'4)", "d4 <as c'>-. q-.", "ii/o7", d="f2."),
    B("f'2( es'4)", "es4 <g c'>-. r8 e8", "i6", d="g2."),
    B("g'4( a' bes')", "e4 <g c'>-. q-.", "V6/iv", d="g2."),
    B("c''2( as'4)", "f4 <as c'>-. r8 fis8", "iv", d="as2."),
    B("c''2( a'4)", "fis4 <a es'>-. q-.", "viio7/V", d="a2."),
    B("c''4.( b'8 d'4)", "g4 <c' es'>-. <g b f'>-.", "Cad64 V7", d="g2."),
    B("c'2 r4", "c4 <g c' es'>-. r4", "CAP:i", d="g2."),
]

# ------------------------------------------------------------------ A2 (21–28): el tema otra vez, otro portador
# Repetición inmediata dentro del tema: el mismo bajo de lamento y la misma armonía; cambia una cosa, el portador.
# El piano canta en octavas (Fa4/Fa5); el violín, en pizzicato, da el acorde en el 2–3 por debajo.
A2 = [
    B("\\pizz r4 <c g>-.^\"pizz.\" q-.", "c2.", "i", d="<f f'>2( <es es'>4)", p="\\mf"),
    B("r4 <g, d>-. q-.", "b,2.", "V65", d="<f f'>2( <d d'>4)"),
    B("r4 <c g>-. q-.", "bes,2.", "i42", d="<f f'>2( <es es'>4)"),
    B("r4 <c a>-. q-.", "a,2.", "viio65/V", d="<fis fis'>2( <es es'>4)"),
    B("r4 <c es>-. q-.", "as,2.", "VI", d="<es es'>4( <f f'> <g g'>)"),
    B("r4 <c fis>-. q-.", "as,2.", "Al6", d="<as as'>2( <es es'>4)"),
    B("r4 <c g>-. <b, g>-.", "g,2.", "Cad64 V", d="<es es'>2( <d d'>4~)"),
    B("r4 <g, d>-. r4", "g,4 <b, d>2", "SC:V", d="<d d'>2 r4"),
]

# ------------------------------------------------------------------ P (29–34): la puerta, en el violín; el Si se queda
PUERTA = [
    B("\\arco \"violin\" as'2.~\\mf^\"arco\"", "f,4 <as c'>-. q-.", "iv", d="r4 <c' f'>2", p="\\mp"),
    B("as'4( des'' c'')", "f,4 <f as>-. q-.", "N6", d="r4 <f des'>2"),
    B("b'2.\\>", "g,4 <d g>-. q-.", "V7", d="r4 <d' f'>2"),
    B("b'4( g' d')", "g,4 <d f>-. r4", "V7", d="R2."),
    B("b2.~\\p", "g,2.", "V", d="<d g>2.", t=138),
    B("b2.", "g,2.", "V", d="<d g>2.", t=132),
]

# ------------------------------------------------------------------ B (35–48): Mi mayor, su propio pie
# b (8, SC) + b′ (6, CAP: unidad que no es múltiplo de 4). La m.i. en corcheas arpegiadas con pedal (la capa más
# rápida que el pulso); la m.d. calla. La armonía es la misma en los tres candidatos; cambia el pie del violín.
HB = ["I", "V43", "I6", "ii65", "vi", "V7/V", "V7", "SC:V", "I", "V43", "I6", "IV", "V7", "CAP:I"]
ARP = {
    "I": "e,8( b, e gis b gis)",
    "V43": "fis,8( b, fis a fis b,)",
    "I6": "gis,8( b, e gis e b,)",
    "ii65": "a,8( cis e fis e cis)",
    "vi": "cis8( gis cis' e' cis' gis)",
    "V7/V": "fis,8( cis e fis e cis)",
    "V7": "b,4 <fis b dis'>2",
    "SC:V": "b,8( fis b dis' b fis)",
    "IV": "a,8( e a cis' a e)",
    "CAP:I": "e,4 <b, e gis>-. r4",
}
# hemiolia de la cadencia de b (c. 41–42): el acorde en el 1 y el 3, y en el 2
ARP_K = {6: "b,2 <fis a dis'>4~", 7: "<fis a dis'>4 <b, dis fis>2", 8: "e8( b e' gis' e' b)"}
MEL_B = {
    # a: el «pie que duda»: negra en el 1 y nota larga desde el 2 que cruza la barra; en el compás siguiente, la
    # nota ligada resuelve en corcheas (un retardo escrito). Nunca blanca–negra (el pie del tema).
    "a": ["b4\\p( e'2~", "e'4 dis'8 cis' dis'4)", "e'4( gis'2~", "gis'4 fis'8 e' fis'4)",
          "gis'4( cis''2~", "cis''4 b'8 ais' fis'4)", "a'2( gis'4~", "gis'4 fis'2)",
          "b4( e'2~", "e'4 dis'8 cis' dis'4)", "e'4( b'2~", "b'4 a'8 gis' a'4)", "fis'4( a'8 gis' fis'4", "e'2.)"],
    # b: negras seguidas (el Ländler), la frase cierra en blanca con puntillo.
    "b": ["b4\\p( cis' dis')", "e'4( dis' fis')", "gis'4( fis' e')", "a'4( gis' fis')",
          "gis'4( cis'' b')", "ais'4( b' cis'')", "b'4( a' fis')", "dis'2.",
          "b4( cis' dis')", "e'4( dis' fis')", "gis'4( b' cis'')", "cis''4( b' a')", "gis'4( fis' dis')", "e'2."],
    # c: negra con puntillo–corchea–negra, y blanca con dos corcheas de anacrusa hacia el compás siguiente.
    "c": ["b4.\\p( e'8 gis'4", "fis'2) dis'8( e'", "fis'4.( gis'8 b'4", "a'2) fis'8( gis'",
          "a'4.( gis'8 cis''4", "ais'2) cis''8( b'", "a'4.( fis'8 dis'4", "fis'2.)",
          "b4.( e'8 gis'4", "fis'2) dis'8( e'", "gis'4.( b'8 cis''4", "cis''2) b'8( a'", "gis'4.( fis'8 dis'4",
          "e'2.)"],
}


def seccion_b(var, ligar_final=True):
    bars = []
    for k, (v, h) in enumerate(zip(MEL_B[var], HB)):
        kw = {"ped": "on" if k == 0 else "onoff"}
        if k == 0:
            kw.update(t=144, p="\\p")
        if k == len(HB) - 1 and ligar_final:
            v = v.replace("e'2.", "e'2.~")
        bars.append(B(v, ARP_K.get(k, ARP[h]), h, **kw))
    return bars


# ------------------------------------------------------------------ P′ (49–54): la puerta otra vez; el Mi de B es la 3.ª de Do7
# Cambia el bajo (en octavas, y el Do de Do7 en lugar de entrar por el Fa) y la textura (acordes en 2–3 en las dos
# manos, que crecen); el Si se queda arriba y la bisagra Si–La♭–Sol entrega el Fa5 al tema.
RT = [
    B("e'2.(", "c4 <g bes>2", "V7/iv", d="r4 <c' g'>2", p="\\mp", ped="off"),
    B("f'2.~)", "<as,, as,>4 <f as c'>-. q-.", "iv6", d="r4 <as c'>-. q-.", p="\\<"),
    B("f'2.~", "<des, des>4 <f as>-. q-.", "N6", d="r4 <f as>-. q-."),
    B("f'2(\\f es'4)", "<c, c>4 <g c'>-. q-.", "Cad64", d="r4 <g c'>-. q-.", p="\\f"),
    B("f'2.~\\>", "<b,, b,>4 <d g>-. q-.", "V65", d="r4 <g d'>-. q-.", p="\\>"),
    B("f'2.", "<b,, b,>4 <d g>-. r4", "V65", d="r4 <g d'>2"),
]

# ------------------------------------------------------------------ A3 (55–68): el tema sobre un pedal de Do
# Regreso: cambian el bajo (pedal de Do) y la textura (el lamento Do–Si–Si♭–La en la m.d., ahora en dos voces sobre
# un Sol que se queda: el piano con cuerpo); el consecuente se acorta a 6 c., sube a la cima Do6, cadencia rota y 6.ª
# francesa con la carrera del violín, que desemboca en el 6/4 cadencial de do MAYOR (el clímax).
A3 = [
    B("f'2\\p( es'4)", "c,4 <g c'>-. q-.", "i", d="<g c'>2.", p="\\pp", t=144),
    B("f'2( d'4)", "c,4 <d g>-. q-.", "V65", d="<g b>2."),
    B("f'2( es'4)", "c,4 <g c'>-. q-.", "i42", d="<g bes>2."),
    B("fis'2( es'4)", "c,4 c'-. q-.", "viio7/V", d="<a c'>2."),
    B("es'4( f' g')", "as,4 <c es>-. q-.", "VI", d="<as c'>2."),
    B("as'2( es'4)", "as,4 <c es>-. q-.", "Al6", d="<fis c'>2."),
    B("es'2( d'4~)", "g,4 <c g>-. <g, d f>-.", "Cad64 V7", d="<g c'>2( <g b>4)"),
    B("d'2 r4", "g,4 <d g>-. r4", "SC:V7", d="<f b>2."),
    B("f'2(\\< es'4)", "c4 <g c'>-. q-.", "i", d="g2.", p="\\<"),
    B("g'4( a' bes')", "e4 <g c'>-. r8 f8", "V6/iv", d="<g c'>2."),
    B("c''2( a'4)", "fis4 <a es'>-. q-.", "viio7/V", d="<a c'>2."),
    B("c''2( b'4)", "g4 <d' f'>-. r8 g,8", "V7", d="<g d'>2( <f d'>4)"),
    B("c''2.\\f", "as,4 <c es as>-. q-.", "CR:VI", d="<es as c'>2.", p="\\f"),
    B("c'8(\\< d' es' d' es' fis')", "as,4 <c d fis>-. q-.", "Fr6", d="r4 <c' d'>2"),
]

# ------------------------------------------------------------------ B en do mayor (69–84): el clímax
# Textura d de la v3, con más cuerpo: el bajo en octavas en el 1 y el acorde en el 2–3 (el vals no se pierde); la
# m.d. lleva el suspiro del tema A en mayor, en terceras, una 8.ª bajo el violín. Un solo cambio de figura en la
# cima (c. 79): la m.d. sube en corcheas bajo el Mi6. Después, la m.d. pasa a los acordes del vals.
CLIMAX_H = ["Cad64", "V7", "I6", "ii65", "V7", "vi", "IV", "V", "I", "V43", "IV7", "ii7", "Cad64", "V7", "V7",
            "CAP:I"]
CLIMAX_I = ["<g, g>4 <c g>-. q-.", "g,4 <d g>-. q-.", "e,4 <g c'>-. q-.", "f,4 <a d'>-. q-.",
            "g,4 <d g>-. q-.", "a,4 <a c'>-. q-.", "<f, f>2 <a c'>4~", "<a c'>4 <g, d g>2",
            "<c, c>4 <g c'>-. q-.", "e,4 <g c'>-. q-.", "<f, f>2.", "<d, d>4 <f a c'>2",
            "<g, g>4 <c e g>-. q-.", "<g, g>2.", "<g, g>4 <d g>2", "<c, c>4 <g c' e'>-. r4"]
CLIMAX_D = ["<c' e'>2.", "<d' f'>2( <d' g'>4)", "<e' g'>2( <c' e'>4)", "<f' a'>2( <d' f'>4)",
            "<d' f'>2( <d' g'>4)", "<c' f'>2( <c' e'>4)", "<c' f'>2 <c' e'>4~", "<c' e'>4 <d' g'>2",
            "<d' f'>2( <c' e'>4)", "<c' e'>2( <c' g'>4)", "r4 c'8( d' f' a')", "r4 <d' f' a'>-. q-.",
            "r4 <c' e' g'>-. q-.", "<d' f'>2.", "r4 <d' f'>-. q-.", "<g c' e'>4 r4 r4"]
CLIMAX_V = {
    "a": ["g'4\\f( c''2~", "c''4 b'8 a' b'4)", "c''4( d''2~", "d''4 c''8 b' a'4)",
          "b'4( g'2~", "g'4 a'8 b' c''4)", "a'2( c''4~", "c''4 b'2)",
          "g'4(\\< c''2~", "c''4 b'8 c'' d''4~", "d''4 e''2~\\ff", "e''4 d''2~", "d''4 c''2~", "c''4 b'2)",
          "d''4(\\> b' g')", "c''2.\\mf"],
    "b": ["g'4\\f( a' b')", "c''4( b' a')", "g'4( c'' d'')", "d''4( c'' a')",
          "b'4( d'' c'')", "c''4( b' a')", "a'4( c'' b')", "b'2.",
          "g'4(\\< a' b')", "c''4( b' d'')", "a'4( e''2~\\ff", "e''4 d''2~", "d''4 c''2~", "c''4 b'2)",
          "d''4(\\> b' g')", "c''2.\\mf"],
    "c": ["g'4.\\f( c''8 b'4", "b'2) g'8( a'", "b'4.( c''8 d''4", "c''2) a'8( b'",
          "c''4.( b'8 d''4", "c''2) a'8( g'", "a'4.( f'8 c''4", "b'2.)",
          "g'4.(\\< c''8 d''4", "d''2) a'8( c''", "a'4( e''2~\\ff", "e''4 d''2~", "d''4 c''2~", "c''4 b'2)",
          "d''4(\\> b' g')", "c''2.\\mf"],
}


def climax(var):
    bars = []
    for k in range(16):
        kw = {}
        if k == 0:
            kw["p"] = "\\mf"
        if k == 6:
            kw["p"] = "\\<"
        if k == 8:
            kw["p"] = "\\f"
        if k == 10:
            kw["p"] = "\\ff"
        if k == 14:
            kw["p"] = "\\>"
        bars.append(B(CLIMAX_V[var][k], CLIMAX_I[k], CLIMAX_H[k], d=CLIMAX_D[k], **kw))
    return bars


# ------------------------------------------------------------------ Liquidación (85–90): A en mayor, el piano canta
# El suspiro del tema, en terceras en la m.d., sobre el lamento en mayor (Do–Si–Si♭–La–La♭–Sol); el violín en los
# acordes del 2–3 y, al final, en el Do6. Es el último A: el piano con cuerpo.
LIQ = [
    B("r4 <g c'>4-.\\mf q-.", "c4 <g c'>-. r8 b,8", "I", d="<d' f'>2( <c' e'>4)", p="\\f"),
    B("r4 <g d'>4-. q-.", "b,4 <d g>-. q-.", "V65", d="<d' f'>2( <b d'>4)"),
    B("r4 <g bes>4-.\\> q-.", "bes,4 <c g>-. r8 a,8", "V42/IV", d="<d' f'>2( <c' e'>4)"),
    B("r4 <f a>4-.\\mp q-.", "a,4 <c f>-. q-.", "IV6", d="<c' f'>2( <a c'>4)", p="\\mp"),
    B("c''2.~", "as,4 <c f>-. q-.", "iv6", d="<f' as'>2( <c' f'>4)"),
    B("c''4( b' d'')", "g,4 <d g>-. q-.", "V7", d="<d' g'>2( <b f'>4)"),
]

# ------------------------------------------------------------------ Coda (91–100): el violín se despide; la puerta en mayor
# 91–92 el violín baja al Do5 sobre I y IV6 (el bajo sigue el lamento: Do–La–La♭–Fa–Sol); 93–96 la puerta del
# comienzo en el piano solo (iv6 prestado, N6, V, la bisagra Si–Sol–Fa), y el Fa resuelve por fin en Mi♮: el
# violín entra en el Mi5 (la promesa) y se queda.
CODA = [
    B("c''4(\\> g' e')", "c4 <g c' e'>-. q-.", "I", d="<c' e'>2 r4"),
    B("f'4( e' c')", "a,4 <c f>-. q-.", "IV6", d="R2.", p="\\p"),
    B("R2.", "as,4 <c f>2", "iv6", d="<as as'>2.\\p"),
    B("R2.", "f,4 <f as>2", "N6", d="<as as'>4( <des' des''> <c' c''>)"),
    B("R2.", "g,4 <d f>2", "V7", d="<b b'>2.", p="\\>"),
    B("r2 f'4~", "g,4 d2", "V7", d="<b b'>4( <g g'>) r4", t=138),
    B("f'2(\\pp e'4~)", "c4 <g c'>2", "I", d="<g c'>2 <e g c'>4", p="\\pp", t=132),
    B("e'2.~", "c4 <e g c'>-. r4", "I", d="<e g c'>2."),
    B("e'2.~", "<c, c>2.", "I", d="r4 <g c'>2", t=120),
    B("e'2.\\fermata", "<c, c>2.\\fermata", "CAI:I", d="<e g c'>2.\\fermata", t=104),
]


# ------------------------------------------------------------------ Mapa m2: el último A, en el piano (77–84)
# Tras el clímax en mayor, el tema vuelve en do menor en el piano, en octavas y con el bajo de lamento doblado en
# octavas (el piano con cuerpo); el violín, en pizzicato, da el vals en el 2–3. Cambia el portador y la textura; el
# bajo vuelve al lamento del principio (no al pedal de A′). Después, la liquidación en mayor es su consecuente.
A3PNO = [
    B("\\pizz r4 <g, es>-.^\"pizz.\" q-.", "<c, c>2.", "i", d="<f f'>2( <es es'>4)", p="\\mp"),
    B("r4 <g, d>-. q-.", "<b,, b,>2.", "V65", d="<f f'>2( <d d'>4)"),
    B("r4 <g, es>-. q-.", "<bes,, bes,>2.", "i42", d="<f f'>2( <es es'>4)"),
    B("r4 <a, c>-. q-.", "<a,, a,>2.", "viio65/V", d="<fis fis'>2( <es es'>4)"),
    B("r4 <as, c>-. q-.", "<as,, as,>2.", "VI", d="<es es'>4( <f f'> <g g'>)"),
    B("r4 <c fis>-. q-.", "<as,, as,>2.", "Al6", d="<as as'>2( <es es'>4)"),
    B("r4 <g, c>-. <g, b,>-.", "<g,, g,>2.", "Cad64 V", d="<es es'>2( <d d'>4~)"),
    B("r4 <g, d>-. r4", "<g,, g,>4 <b, d>2", "SC:V", d="<d d'>2 r4"),
]


def con_arco(bars):
    bars = [dict(b) for b in bars]
    bars[0]["v"] = bars[0]["v"].replace("r4 <g c'>4-.", "\\arco \"violin\" r4 <g c'>4-.^\"arco\"", 1)
    return bars


def sin_arco(bars):
    bars = [dict(b) for b in bars]
    bars[0]["v"] = bars[0]["v"].replace("\\arco \"violin\" ", "").replace("^\"arco\"", "")
    return bars


def secciones(var, mapa="m2"):
    if mapa == "m1":   # A1 A2 (el piano) · puerta · B · puerta · A′ · B′ · liquidación · coda
        return [
            dict(id="Intro", bars=INTRO, key="c \\minor"),
            dict(id="A1", bars=A1, key="c \\minor", rotulo="A"),
            dict(id="A2", bars=A2, key="c \\minor", rotulo=False, barra=""),
            dict(id="Puerta", bars=PUERTA, key="c \\minor", rotulo=False, barra=""),
            dict(id="B", bars=seccion_b(var), key="e \\major", rotulo="B"),
            dict(id="RT", bars=RT, key="c \\minor", rotulo=False),
            dict(id="Aprima", bars=A3, key="c \\minor", rotulo="A′", barra=""),
            dict(id="Climax", bars=climax(var), key="c \\major", rotulo="B′"),
            dict(id="Liq", bars=LIQ, key="c \\major", rotulo=False, barra=""),
            dict(id="Coda", bars=CODA, key="c \\major", rotulo="Coda", barra=""),
        ]
    # m2: A1 · puerta · B · puerta · A′ · B′ · A″ (el piano, y su consecuente en mayor) · coda (A B A B A)
    return [
        dict(id="Intro", bars=INTRO, key="c \\minor"),
        dict(id="A1", bars=A1, key="c \\minor", rotulo="A"),
        dict(id="Puerta", bars=sin_arco(PUERTA), key="c \\minor", rotulo=False, barra=""),
        dict(id="B", bars=seccion_b(var), key="e \\major", rotulo="B"),
        dict(id="RT", bars=RT, key="c \\minor", rotulo=False),
        dict(id="Aprima", bars=A3, key="c \\minor", rotulo="A′", barra=""),
        dict(id="Climax", bars=climax(var), key="c \\major", rotulo="B′"),
        dict(id="Asegunda", bars=A3PNO, key="c \\minor", rotulo="A″"),
        dict(id="Liq", bars=con_arco(LIQ), key="c \\major", rotulo=False, barra=""),
        dict(id="Coda", bars=CODA, key="c \\major", rotulo="Coda", barra=""),
    ]


def armonias(secs):
    k, out = 1, []
    for s in secs:
        nb = len(s["bars"])
        out.append(f'{s["id"]}\t{k}\t{k + nb - 1}\t' + " | ".join(b["h"] for b in s["bars"]))
        k += nb
    return "\n".join(out) + "\n"


def main():
    if "--candidatos" in sys.argv:
        for var in "abc":
            secs = secciones(var, "m2")
            escribir(AQUI / f"vals4-obra-{var}.ly", secs, "Vals del último baile", comentario=f"v4, mapa m2, B {var}")
            # para J2 del B: el comienzo de la obra hasta la CAP de B (c. 1–40 del mapa m2)
            frag = [dict(id=s["id"], bars=[dict(b) for b in s["bars"]], key=s["key"], rotulo=False, barra="")
                    for s in secs[:4]]
            frag[3]["bars"] = seccion_b(var, ligar_final=False)
            escribir(AQUI / f"vals4-b-{var}.ly", frag, "Fragmento", subtitulo="", comentario=f"B {var}")
        for mapa in ("m1", "m2"):
            escribir(AQUI / f"vals4-mapa-{mapa}.ly", secciones(ELEGIDO, mapa), "Vals", subtitulo="",
                     comentario=f"v4, mapa {mapa}, B {ELEGIDO}")
            (AQUI / f"armonias-{mapa}.tsv").write_text(armonias(secciones(ELEGIDO, mapa)), encoding="utf-8")
        print("candidatos escritos")
        return
    secs = secciones(ELEGIDO, MAPA)
    n = escribir(OBRA / "vals-del-ultimo-baile-v4.ly", secs, "Vals del último baile",
                 subtitulo="para violín y piano",
                 comentario=f"v4 (método 2.2, F3.5). Generado por candidatos-v4/gen_v4.py; tema D, mapa {MAPA}, B {ELEGIDO}.")
    (AQUI / "armonias-v4.tsv").write_text(armonias(secs), encoding="utf-8")
    print(n, "compases")


if __name__ == "__main__":
    main()
