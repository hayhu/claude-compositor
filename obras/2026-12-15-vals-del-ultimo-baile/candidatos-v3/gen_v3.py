# -*- coding: utf-8 -*-
"""Vals del último baile, v3 (método 2.2). Mapa c de la v2 (ganó J2 4–0 y el evaluador en F6), con:
- el tema nuevo, candidato D («suspiros sobre el lamento»), que ganó el ancla 4 de 4 (`../tematico-v3.md`);
- una figura de piano por sección (≥ 2,5 c.) y el cromatismo repartido: lamento cromático en el bajo (A),
  6.ª alemana (A, c. 10), napolitana (TR), lamento en mayor (A2), préstamo modal (B3 y la coda: iv y iv6),
  6.ª francesa (A′), y las llegadas graduadas (el Cad64 solo en la CAP del tema);
- el clímax (c. 79–86) en tres candidatos que conservan el vals: `--climax a|b|c`.

    python gen_v3.py                  → ../vals-del-ultimo-baile-v3.ly (con el clímax elegido, ELEGIDO)
    python gen_v3.py --candidatos     → vals3-climax-{a,b,c}.ly (c. 73–92, para J2) y vals3-obra-{a,b,c}.ly

Cada compás: v (violín, \\fixed c'), d (m.d., \\fixed c'), i (m.i., \\fixed c), h (cifrado del plan),
p (dinámica del piano), ped (pedal), t (tempo oculto).
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OBRA = AQUI.parent
sys.path.insert(0, str(AQUI.parent / "candidatos"))
from lyb import escribir  # noqa: E402

ELEGIDO = "d"


def B(v, i, h, d="R2.", **kw):
    b = {"v": v, "i": i, "h": h, "d": d}
    b.update(kw)
    return b


# ------------------------------------------------------------------ Intro (1–4): el suspiro en la m.d. sobre la dominante
INTRO = [
    B("R2.", "g,4 <d g b>-. q-.", "V7", d="<as as'>2( <g g'>4)", p="\\mf"),
    B("R2.", "g,4 <d g b>-. q-.", "V7", d="<f f'>2( <es es'>4)"),
    B("R2.", "g,4 <d g b>-. q-.", "V7", d="<f f'>2( <d d'>4)"),
    B("R2.", "g,4 <d g b>-. r4", "V7", d="<g g'>4( <f f'> <d d'>)", p="\\>"),
]

# ------------------------------------------------------------------ A1 (5–20): el tema D, período 8 + 8
# Antecedente: el suspiro insiste en el Fa5; el bajo baja en lamento (tenido en la m.i.), los acordes en la m.d.
# Consecuente: el suspiro igual; el bajo sube cromático (vals en la m.i.) y una voz interior lo acompaña; cima Do6 ×3.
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

# ------------------------------------------------------------------ A2 (21–28): Mi♭ mayor; el piano canta el suspiro sobre el lamento en mayor
A2 = [
    B("r4 <es g>4-.\\mf q-.", "es4 <g bes>-. q-.", "I", d="as'2( g'4)", p="\\mf"),
    B("r4 <d f>4-. q-.", "d4 <f bes>-. q-.", "V65", d="as'2( f'4)"),
    B("r4 <des bes>4-. q-.", "des4 <es bes>-. q-.", "V42/IV", d="as'2( g'4)"),
    B("r4 <c es>4-. q-.", "c4 <es as>-. q-.", "IV6", d="as'2( es'4)"),
    B("c'4( es' f')", "as,4 <c f>-. q-.", "ii6", d="r4 <as c'>-. q-."),
    B("g'2(\\< as'4)", "g,4 <bes, es>-. q-.", "I6", d="r4 <bes es'>-. q-."),
    B("g'4( f' d')", "bes,4 <f as>-. q-.", "V7", d="r4 <f bes>-. q-."),
    B("es'2\\f r4", "es4 <g bes>-. r4", "CAP:I", d="r4 <g bes>-. r4"),
]

# ------------------------------------------------------------------ TR (29–34): iv → napolitana → V; el Si tenido (nota común)
TR = [
    B("as'2.~\\mf", "f,4 <as c'>-. q-.", "iv", d="r4 <c' f'>2"),
    B("as'4( des'' c'')", "f,4 <f as>-. q-.", "N6", d="r4 <f des'>2"),
    B("b'2(\\> g'4)", "g,4 <d g>-. q-.", "V", d="r4 <d' f'>2"),
    B("f'4( d' c')", "g,4 <b, d>-. r4", "V7", d="r4 <d g>2"),
    B("b2.~\\p", "g,2.", "V", d="r4 <d g>2", t=138),
    B("b2.", "g,2.", "V", d="<d g>2.", t=132),
]

# ------------------------------------------------------------------ B1 (35–42): Mi mayor; el canto, con apoyaturas en el tiempo 1
B1 = [
    B("b2.~\\p", "e,8( b, e gis b gis)", "I", t=144, p="\\p", ped="on"),
    B("b4 cis'( b)", "gis,8( b, e gis e b,)", "I6", ped="onoff"),
    B("ais4( b) cis'8( dis')", "fis,8( cis e ais e cis)", "V7/V", ped="onoff"),
    B("e'4.( dis'8 cis' dis')", "b,8( fis a b a fis)", "V7", ped="onoff"),
    B("fis'2( e'4)", "cis8( a cis' a cis' a)", "IV6", ped="onoff"),
    B("a'4( gis' fis')", "fis,8( cis fis a fis cis)", "ii", ped="onoff"),
    B("fis'4.( gis'8 fis' e')", "b,8( fis a dis' a fis)", "V7", ped="onoff"),
    B("dis'2 r4", "b,8( fis a b a fis)", "SC:V", ped="onoff"),
]

# ------------------------------------------------------------------ B2 (43–50): el violín en la cuerda Sol, mf; la m.d. contracanto p, en negras
B2 = [
    B("b,2.~\\mf^\\markup { \\italic \"sul G, espressivo\" }", "gis,4 <b, e>2", "I6",
      d="gis'4( fis' e')", p="\\p", ped="off"),
    B("b,4 cis( b,)", "gis,4 <b, e>2", "I6", d="e'4( fis' gis')"),
    B("ais,4( b,) cis8( dis)", "fis,4 <cis fis>2", "V/V", d="cis''4( b' fis')"),
    B("e4.( dis8 cis dis)", "b,4 <fis a>2", "V7", d="a'4( fis' b')"),
    B("fis2( e4)", "gis,4 b,2", "I6", d="b'2( gis'4)"),
    B("a4( gis fis)", "a,4 <cis fis>2", "ii6", d="cis''4( b' gis')"),
    B("fis4.( gis8 fis dis)", "b,4 <fis a>2", "V7", d="fis'4( b' fis')"),
    B("e2 r4", "e,4 <b, e gis>-. r4", "CAP:I", d="gis'2 r4"),
]

# ------------------------------------------------------------------ B3 (51–57): la cabeza de B en secuencia; el iv prestado (La menor)
B3 = [
    B("cis'2.~\\mp", "e2.", "vi6", d="r4 <e gis>2", p="\\mp"),
    B("cis'4 dis'( cis')", "cis2.", "vi", d="r4 <e gis>2"),
    B("bis4(\\< cis' dis')", "gis,2.", "V7/vi", d="r4 <dis fis>2"),
    B("e'2( dis'4)", "gis,2.", "V7/vi", d="r4 <bis, fis>2"),
    B("fis'2(\\> e'4)", "a,2.", "IV", d="r4 <a, cis>2"),
    B("e'4 d'( c')", "a,2.", "iv", d="r4 <a, e>2"),
    B("b4(\\! a) e'4", "e,2.", "I", d="r4 <gis, b,>2"),
]

# ------------------------------------------------------------------ RT (58–64): el Mi, 3.ª de Do7 → fa → pedal de V; los suspiros suben
RT = [
    B("e'2.~\\mp", "c4 <g bes>2", "V7/iv", p="\\mp"),
    B("e'4 f'2", "f,4 <c f as>2", "iv", d="r4 c'8( bes as g)"),
    B("as2(\\< g4)", "g,4 r4 g,4", "V7", d="<b, f>8-. q-. q-. q-. q-. q-."),
    B("as4( b c')", "g,4 r4 g,4", "V7", d="<d f>8-. q-. q-. q-. q-. q-."),
    B("es'2( d'4)", "g,4 r4 g,4", "V7", d="<f b>8-. q-. q-. q-. q-. q-."),
    B("f'8(\\f es' d' c' b as)", "g,4 r4 g,4", "V7", d="<d g>8-. q-. q-. q-. q-. q-.", p="\\f"),
    B("g4(\\> c' d')", "g,4 <d f b>-. r4", "SC:V7", d="R2.", p="\\>"),
]

# ------------------------------------------------------------------ A′ (65–78): el tema sobre un pedal de Do; el lamento pasa a la m.d.
AP = [
    B("f'2\\p( es'4)", "c,4 <g c'>-. q-.", "i", d="c'2.", p="\\pp"),
    B("f'2( d'4)", "c,4 <d g>-. q-.", "V65", d="b2."),
    B("f'2( es'4)", "c,4 <g c'>-. q-.", "i42", d="bes2."),
    B("fis'2( es'4)", "c,4 c'-. q-.", "viio7/V", d="a2."),
    B("es'4( f' g')", "as,4 <c es>-. q-.", "VI", d="c'2."),
    B("as'2( es'4)", "as,4 <c fis>-. q-.", "Al6", d="c'2."),
    B("es'2( d'4~)", "g,4 <c g>-. <g, d f>-.", "Cad64 V7", d="c'2( b4)"),
    B("d'2 r4", "g,4 <d f>-. r4", "SC:V7", d="b2."),
    B("f'2(\\< es'4)", "c4 <g c'>-. q-.", "i", d="c'2.", p="\\<"),
    B("g'4( a' bes')", "e4 <g c'>-. q-.", "V6/iv", d="c'2."),
    B("c''2( a'4)", "fis4 <a es'>-. q-.", "viio7/V", d="c'2."),
    B("c''2( b'4)", "g4 <d' f'>-. r8 g,8", "V7", d="d'2."),
    B("c''2.\\f", "as,4 <c es as>-. q-.", "CR:VI", d="c'2.", p="\\f"),
    B("c'8(\\< d' es' d' es' fis')", "as,4 <c d fis>-. g,4", "Fr6", d="r2."),
]

# ------------------------------------------------------------------ Coda (79–100)
# El clímax (79–86): el canto de B en do mayor; la cima Mi6 en el c. 84, sobre IV7. Tres candidatos de textura;
# todos con el bajo en el 1 y el acorde en el 2–3.
CLIMAX_V = ["g'2.~\\f", "g'4 a'( g')", "fis'4( g') a'8( b')", "c''4.( b'8 a' b')", "d''2(\\< c''4)", "e''2\\ff( d''4~",
            "d''4 b'2)", "c''2\\> r4"]
CLIMAX_H = ["I", "I6", "V7/V", "V7", "vi", "IV7 ii7", "V7", "CAP:I"]
BAJO = ["c,", "e,", "d,", "g,", "a,", "f,", "g,", "c,"]


def climax(var):
    if var == "a":   # vals a dos manos: el bajo en octavas en el 1, acordes llenos en el 2–3 en las dos manos
        i = ["<c, c>4 <g c' e'>-. q-.", "<e, e>4 <g c' e'>-. q-.", "<d, d>4 <fis a c'>-. q-.",
             "<g, g>4 <f g b>-. q-.", "<a, a>4 <e a c'>-. q-.", "<f, f>4 <a c' e'>-. q-.",
             "<g, g>4 <f g b>-. q-.", "<c, c>4 <e g c'>-. r4"]
        d = ["r4 <c' e' g'>-. q-.", "r4 <c' e' g'>-. q-.", "r4 <c' d' fis'>-. q-.", "r4 <d' f' g'>-. q-.",
             "r4 <c' e' a'>-. q-.", "r4 <c' f' a'>-. q-.", "r4 <d' f' g'>-. q-.", "r4 <c' e' g'>-. r4"]
    elif var == "b":  # los dos temas: el vals en la m.i.; la m.d. canta el suspiro del tema A, en mayor
        i = ["c,4 <g c'>-. q-.", "e,4 <g c'>-. r8 d,8", "d,4 <a c'>-. r8 fis,8", "g,4 <d g>-. q-.",
             "a,4 a-. r8 g,8", "f,4 <a c' e'>-. q-.", "g,4 <d g>-. q-.", "c,4 <e g c'>-. r4"]
        d = ["f'2( e'4)", "f'2( e'4)", "e'2( c'4)", "g'2( f'4)", "f'2( e'4)", "g'2( f'4)", "f'2( d'4)",
             "e'2 r4"]
    elif var == "c":  # registro abierto: el bajo en octavas en el 1; el acorde del 2–3, quebrado en corcheas
        i = ["<c, c>4 r4 r4", "<e, e>4 r4 r4", "<d, d>4 r4 r4", "<g, g>4 r4 r4", "<a, a>4 r4 r4",
             "<f, f>4 r4 r4", "<g, g>4 r4 r4", "<c, c>4 r4 r4"]
        d = ["r4 c'8( e' g' e')", "r4 c'8( e' g' e')", "r4 c'8( d' fis' d')", "r4 b8( d' f' d')",
             "r4 c'8( e' a' e')", "r4 c'8( e' f' a')", "r4 b8( d' f' d')", "r4 <c' e' g'>4-. r4"]
    elif var == "d":  # ronda 2 (tras el empate a, b, c): el vals en la m.i., con el bajo en octavas desde el c. 83;
        # el suspiro una 8.ª abajo (voz interior, lejos del violín: sin 2.as); en la cima, un solo cambio de figura
        # (arpegio que sube hacia el Mi6). El suspiro en el registro del canto queda para la descarga (c. 87).
        i = ["c,4 <g c'>-. q-.", "e,4 <g c'>-. r8 d,8", "d,4 <a c'>-. r8 fis,8", "g,4 <d g>-. q-.",
             "<a, a>4 <a c'>-. r8 <g, g>8", "<f, f>2 <d, d>4~", "<d, d>4 <g, g>2", "<c, c>4 <g c'>-. r4"]
        d = ["f2( e4)", "f2( e4)", "e2( c4)", "f2( d4)", "f2( e4)", "r4 c'8( e' f' a')", "r4 <d f>2", "e2 r4"]
    else:
        raise ValueError(var)
    bars = []
    for k in range(8):
        kw = {}
        if k == 0:
            kw["p"] = "\\f"
        if k == 5:
            kw["p"] = "\\ff"
        bars.append(B(CLIMAX_V[k], i[k], CLIMAX_H[k], d=d[k], **kw))
    return bars


# Liquidación (87–92): el suspiro, en la m.d., sobre el lamento en mayor (Do–Si–Si♭–La–La♭–Sol); el violín en acordes
LIQ = [
    B("r4 <g c'>4-.\\f q-.", "c4 <g c'>-. r8 b,8", "I", d="f'2( e'4)", p="\\f"),
    B("r4 <b d'>4-. q-.", "b,4 <d g>-. q-.", "V65", d="f'2( d'4)"),
    B("r4 <g bes>4-.\\> q-.", "bes,4 <c g>-. r8 a,8", "V42/IV", d="f'2( e'4)"),
    B("r4 <f a>4-.\\mp q-.", "a,4 <c f>-. q-.", "IV6", d="f'2( c'4)", p="\\mp"),
    B("c''2.~", "as,4 <c f>-. q-.", "iv6", d="as'2( f'4)"),
    B("c''4( b' d'')", "g,4 <d g>-. q-.", "V7", d="g'2( f'4)"),
]

# Final (93–100): una cascada de suspiros (el tema A en mayor), el iv6 prestado y el violín en el Mi, que se apaga
FIN = [
    B("c''4(\\> g' e')", "c4 <g c' e'>-. q-.", "I", d="e'2 r4"),
    B("f'2( e'4)", "a,4 <a c'>-. q-.", "vi"),
    B("g'2( f'4)", "a,4 <c f>-. q-.", "IV6"),
    B("as'2(\\p g'4)", "as,4 <c f>2", "iv6", p="\\p"),
    B("f'4( e' d')", "g,4 <b, d>2", "V7"),
    B("e'2.~\\pp", "c4 <e g>2", "CAI:I", d="r4 <g c'>2", p="\\pp"),
    B("e'2.~", "c4 <e g c'>2", "I", d="<g c'>2.", t=132),
    B("e'2.\\fermata", "<c, c>2.\\fermata", "I", d="<e g c'>2.\\fermata", t=110),
]


def secciones(var):
    return [
        dict(id="Intro", bars=INTRO, key="c \\minor"),
        dict(id="A1", bars=A1, key="c \\minor"),
        dict(id="A2", bars=A2, key="c \\minor"),
        dict(id="TR", bars=TR, key="c \\minor", rotulo=False, barra=""),
        dict(id="B1", bars=B1, key="e \\major", rotulo="B"),
        dict(id="B2", bars=B2, key="e \\major", rotulo=False, barra=""),
        dict(id="B3", bars=B3, key="e \\major", rotulo=False, barra=""),
        dict(id="RT", bars=RT, key="c \\minor", rotulo=False),
        dict(id="Aprima", bars=AP, key="c \\minor", rotulo="A′"),
        dict(id="Coda", bars=climax(var) + LIQ + FIN, key="c \\major"),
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
        for var in "abcd":
            secs = secciones(var)
            escribir(AQUI / f"vals3-obra-{var}.ly", secs, "Vals del último baile", comentario=f"v3, clímax {var}")
            # fragmento c. 73–92 (la subida desde el consecuente de A′, el clímax y la descarga), para J2
            ap = [dict(b) for b in AP[8:]]
            co = [dict(b) for b in (climax(var) + LIQ)]
            frag = [dict(id="x", bars=ap, key="c \\minor", rotulo=False),
                    dict(id="y", bars=co, key="c \\major", rotulo=False, barra="")]
            escribir(AQUI / f"vals3-climax-{var}.ly", frag, "Fragmento", subtitulo="", comentario=f"clímax {var}")
        print("candidatos escritos")
        return
    secs = secciones(ELEGIDO)
    n = escribir(OBRA / "vals-del-ultimo-baile-v3.ly", secs, "Vals del último baile",
                 subtitulo="para violín y piano",
                 comentario=f"v3 (método 2.2). Generado por candidatos-v3/gen_v3.py; tema D, clímax {ELEGIDO}.")
    (AQUI / "armonias-v3.tsv").write_text(armonias(secs), encoding="utf-8")
    print(n, "compases")


if __name__ == "__main__":
    main()
