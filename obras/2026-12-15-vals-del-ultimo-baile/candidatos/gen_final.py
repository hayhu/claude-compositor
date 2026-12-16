# -*- coding: utf-8 -*-
"""Vals del último baile: la obra (F7). Mapa c de F6 (ganó J2 4–0 y el evaluador), con la cabeza del tema
cambiada tras F6 (sin la huella 5–♭6–5–♯4–5 → ♭3 del vals de «Mascarada») y la textura entera del piano.

    python gen_final.py            # escribe ../vals-del-ultimo-baile.ly y las [[secciones]] de ../plan.toml

Cada compás: v (violín, \\fixed c'), d (m.d., \\fixed c'), i (m.i., \\fixed c), h (cifrado del plan),
p (dinámica del piano), ped (pedal), t (tempo oculto).
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OBRA = AQUI.parent
sys.path.insert(0, str(AQUI))
from lyb import escribir  # noqa: E402


def B(v, i, h, d="R2.", **kw):
    b = {"v": v, "i": i, "h": h, "d": d}
    b.update(kw)
    return b


# ------------------------------------------------------------------ Intro (1–4): la célula sobre la dominante
INTRO = [
    B("R2.", "g,,4 <d f b>-. q-.", "V7", d="<g g'>4.( <as as'>8 <g g'> <fis fis'>)", p="\\mf"),
    B("R2.", "g,,4 <d f b>-. r4", "V7", d="<g g'>4 r4 <b d' f'>4-."),
    B("R2.", "<g,, g,>4.( <as,, as,>8 <g,, g,> <fis,, fis,>)", "V7", d="r4 <b d' f'>4-. q-."),
    B("R2.", "<g,, g,>4 r4 r4", "V7", d="r4 <b d' f' g'>4-. r4", p="\\>"),
]

# ------------------------------------------------------------------ A1 (5–20): período 8 + 8
A1 = [
    B("g4.\\f( as8 g fis)", "c4 <g c' es'>-. q-.", "i", p="\\mp"),
    B("as4 f'2", "as,4 <c f>2", "iv6", d="r4 c8(\\p bes, as, g,)"),
    B("f4.( g8 f e)", "g,4 <b, d>-. q-.", "V7"),
    B("g4 es'2", "es4 <g c'>2", "i6", d="r4 g8( f es d)"),
    B("es'4.( f'8 es' d')", "c4. d8 <g c'>4-.", "i"),
    B("c'4.( d'8 c' b)", "f,4 <as d'>-. q-.", "ii/o65"),
    B("c'4( as'2)", "g,4 <c es g>-. <g, b, f>-.", "Cad64 V7"),
    B("g'2 r4", "g,4 <d f b>-. r4", "SC:V7", d="r4 g8(\\mp as g fis)"),
    # consecuente: la melodía igual 4 c.; debajo, otro bajo (Do–La♭–Si–Do), otro ritmo y la m.d. que contesta
    B("g4.( as8 g fis)", "c4 <g c' es'>-. r8 c8", "i"),
    B("as4 f'2", "as,4 <c f>-. q-.", "iv6", d="r4 c8(\\p b, c d)"),
    B("f4.( g8 f e)", "b,4 <d g>-. q-.", "V65"),
    B("g4 es'2", "c4 <g c'>2", "i", d="r4 es8( d c b,)"),
    B("es'4.( f'8 es' d')", "c4. d8 <g c'>4-.", "i"),
    B("c'4.( d'8 es' f')", "f,4 <as d'>-. q-.", "ii/o65"),
    B("as'4( g' f')", "g,4 <c es g>-. <g, b, d>-.", "Cad64 V7"),
    B("es'2 r4", "c4 <g c'>-. r4", "CAI:i", d="r4 <g c'>4-. r4"),
]

# ------------------------------------------------------------------ A2 (21–28): Mi♭ mayor; el piano toma la célula
A2 = [
    B("r4 <es g>4-.\\mf q-.", "es4 r4 r4", "I", d="bes4.( c'8 bes a)", p="\\mf"),
    B("r4 <es as>4-. q-.", "as,4 r4 r4", "IV", d="c'4 as'2"),
    B("c'4.( des'8 c' b)", "f,4 <c f as>-. q-.", "ii", d="r4 <f as>2"),
    B("c'4( d' es')", "as,4 <c f>-. r8 bes,8", "ii6", d="r4 <as c'>2"),
    B("d'8(\\< es' d' c' d' f')", "bes,4 <f as>-. q-.", "V7"),
    B("es'8( f' es' d' es' as')", "g,4. as,8 <es g bes>4-.", "I6"),
    B("g'8( bes' as' g' f' d')", "bes,4 <es g>-. <bes, as>-.", "Cad64 V7"),
    B("es'2\\f r4", "<es g>4 <bes es'>-. r4", "CAP:I"),
]

# ------------------------------------------------------------------ TR (29–34): VI → 6.ª alemana → V; el Si tenido
TR = [
    B("c'4.(\\mf d'8 c' b)", "as,2.", "VI", d="r4 <es as>4-. q-."),
    B("c'4( es' fis')", "as,4 <c es>-. q-.", "Al6"),
    B("g'2.~\\>", "g,4 <d g b>-. q-.", "V", d="r4 g8( as g fis)"),
    B("g'4( f' d')", "g,4 <b, d>-. r4", "V7"),
    B("b2.~\\p", "g,2.", "V", d="r4 <d g>2", t=138),
    B("b2.", "g,2.", "V", d="<d g>2.", t=132),
]

# ------------------------------------------------------------------ B1 (35–42): Mi mayor (mediante cromática); el bajo en corcheas
B1 = [
    B("b2.~\\p", "e,8( b, e gis b gis)", "I", t=144, p="\\p", ped="on"),
    B("b4 cis'( b)", "gis,8( b, e gis e b,)", "I6", ped="onoff"),
    B("ais4( b cis')", "fis,8( cis e ais e cis)", "V7/V", ped="onoff"),
    B("dis'2( fis'4)", "b,8( fis a b a fis)", "V7", ped="onoff"),
    B("e'2.(", "cis8( a e' a e cis)", "IV6", ped="onoff"),
    B("fis'4 e' dis')", "fis,8( cis fis a fis cis)", "ii", ped="onoff"),
    B("e'4.( fis'8 e' dis')", "b,8( e b, gis b, a)", "Cad64 V7", ped="onoff"),
    B("fis'2 r4", "b,8( fis a dis' a fis)", "SC:V7", ped="onoff"),
]

# ------------------------------------------------------------------ B2 (43–50): canta el piano; el bajo en la 3.ª; el violín, contracanto
B2 = [
    # el violín canta B una 8.ª abajo, en la cuerda Sol; la m.d., contracanto encima
    B("b,2.~\\mp^\\markup { \\italic \"sul G, espressivo\" }", "gis,4 <b, e>2", "I6",
      d="e'8(\\mp fis' gis' fis' e' dis')", ped="off"),
    B("b,4 cis( b,)", "gis,4 <b, e>-. q-.", "I6", d="gis'4( a' gis')"),
    B("ais,4( b, cis)", "fis,4 cis2", "V7/V", d="e'4( fis' cis')"),
    B("dis2( fis4)", "b,2.", "V7", d="fis'4( a' b')"),
    B("e2.(", "gis,4 <b, e>-. q-.", "I6", d="e'8( fis' gis' fis' e' fis')"),
    B("fis4 e dis)", "a,4 <cis fis>2", "ii65", d="a'4( fis' cis')"),
    B("e4.( fis8 e dis)", "b,4 <e gis>-. <b, fis a>-.", "Cad64 V7", d="b'4( a' fis')"),
    B("e2 r4", "e,4 <b, e gis>-. r4", "CAP:I", d="gis'2 r4"),
]

# ------------------------------------------------------------------ B3 (51–57): la cabeza de B en secuencia (do♯ menor, La); el Mi se queda
B3 = [
    B("cis'2.~\\mp", "r4 cis2", "vi", d="r4 <e gis>2"),
    B("cis'4 dis'( cis')", "e2.", "vi6", d="r4 <e gis>2"),
    B("bis4(\\< cis' dis')", "gis,2.", "V7/vi", d="r4 <fis>2"),
    B("e'2( dis'4)", "gis,4 <bis, fis>-. r4", "V7/vi"),
    B("a2.~\\>", "a,4 <cis e>-. q-.", "IV"),
    B("a4 b( a)", "fis,4 <a cis'>-. q-.", "ii"),
    B("gis4(\\! a) e'4", "e,4 <gis b d'>2", "V7/IV"),
]

# ------------------------------------------------------------------ RT (58–64): el Mi, 3.ª de Do7 (la promesa) → fa → V; la célula sube
RT = [
    B("e'2.~\\mp", "c4 <g bes>2", "V7/iv", p="\\mp"),
    B("e'4 f'2", "f,4 <c f as>2", "iv", d="r4 c'8( bes as g)"),
    B("as4.(\\< bes8 as g)", "as,4 <c f>-. q-.", "iv6"),
    B("b4.( c'8 b ais)", "g,4 r4 g,4", "V7", d="<d f>8-. q-. q-. q-. q-. q-."),
    B("d'4.( es'8 d' cis')", "g,4 r4 g,4", "V7", d="<f b>8-. q-. q-. q-. q-. q-."),
    # el 4.º escalón se rompe: la bajada llega un compás antes y se apaga
    B("f'8(\\f es' d' c' b as)", "g,4 r4 g,4", "V7", d="<d g>8-. q-. q-. q-. q-. q-.", p="\\f"),
    B("g4(\\> as fis)", "g,4 <d f b>-. r4", "SC:V7", p="\\>"),
]

# ------------------------------------------------------------------ A′ (65–78): el tema sobre un bajo que baja una 9.ª; cadencia rota
AP = [
    B("g4.\\p( as8 g fis)", "c4 <g c' es'>4-. q-.", "i", p="\\p"),
    B("as4 f'2", "bes,4 f4-. r8 as,8", "V7/III", d="r4 d2"),
    B("f4.( g8 f e)", "as,4 <c f>4-. q-.", "iv6", d="r4 d8( c d b,)"),
    B("g4 es'2", "g,4 <c es>-. r8 f,8", "i64", d="r4 g2"),
    B("es'4.( f'8 es' d')", "f,4 <as c'>-. q-.", "iv7"),
    B("c'4.( d'8 c' b)", "es,4 <g c'>-. q-.", "i6", d="r4 g8( f g es)"),
    B("c'4( as'2)", "d,4 <f as>4-. q-.", "ii/o7"),
    B("g'2 r4", "g,4 <d f b>-. r4", "SC:V7", d="r4 g8( as g fis)"),
    B("es'4.(\\< f'8 es' d')", "as,4 <c es>-. q-.", "VI", p="\\<"),
    B("c'4.( d'8 es' f')", "f,4 <as d'>-. q-.", "ii/o65"),
    B("as'4( g' f')", "g,4 <c es g>-. <g, b, d>-.", "Cad64 V7"),
    B("es'2.\\f", "as,4 <c c'>-. q-.", "CR:VI", d="r4 <as c'>2", p="\\f"),
    B("c'8(\\< d' es' d' es' fis')", "as,4 <c es>-. q-.", "Al6"),
    B("g'2.", "g,4 r4 g,4", "V7", d="<b d' f'>8-. q-. q-. q-. q-. q-."),
]

# ------------------------------------------------------------------ Coda (79–100): B en do mayor (clímax, Mi6), liquidación, final
CODA = [
    B("g'2.~\\ff", "<c, c>4 <g c' e'>2", "I", d="<c' e'>2.", p="\\f"),
    B("g'4 a'( g')", "c4 <g c' e'>2", "I", d="<c' e'>2."),
    B("fis'4( g') e''4", "c4 <a d'>2", "V42/V", d="<a d'>2."),
    B("e''2( d''4)", "b,4 g2", "V65", d="f'2.~"),
    B("c''2.(", "e4 <g c'>2", "I6", d="f'4( e' g')"),
    B("d''4 c'' b')", "f,4 <a d'>2", "ii65", d="a'4( f' d')"),
    B("d''4.( c''8 b' f')", "g,4 <d g>2", "V7", d="<d' g'>2."),
    B("e'2\\> r4", "c4 <e g c'>-. r4", "CAI:I", d="<g c'>2 r4"),
    # liquidación: la célula una 8.ª abajo; el piano la toma; corcheas que suben
    B("r4 <c' e'>4-.\\mf q-.", "c4 <e g>-. q-.", "I", d="g4.( a8 g fis)", p="\\mf"),
    B("r4 <a d'>4-. q-.", "f,4 <a d'>-. r8 a,8", "ii6", d="a4 f'2"),
    B("r4 <e' g'>4-. q-.", "a,4 <c e>-. q-.", "vi", d="c'4.( d'8 c' b)"),
    B("r4 <d' f'>4-. q-.", "d4 <f a c'>-. q-.", "ii7", d="c'4 a'2"),
    # la célula baja al bajo, bajo las notas largas del violín (Re–Mi–Fa: la línea que sube al Mi)
    B("d'2.~", "g,4.( as,8 g, fis,)", "V", d="r4 <g b>4-. q-."),
    B("d'4( e'2)", "c4.( d8 c b,)", "I", d="r4 <g c'>4-. q-."),
    B("f'2.~", "f,4.( g,8 f, e,)", "ii6", d="r4 <a d'>4-. q-."),
    B("f'4( e' d')", "g,2.", "V7", d="r4 <g b>4-. q-."),
    # final: se apaga; el La♭ (iv6), último recuerdo del menor; el violín acaba en el Mi, la promesa
    B("e'4.(\\> f'8 e' dis')", "e4 <g c'>-. q-.", "I6", d="r4 <g c'>2"),
    B("e'4( f' a')", "f4 <a d'>2", "ii6", d="r4 <a d'>2"),
    B("as'2(\\p g'4)", "as,4 <c f>2", "iv6", d="r4 <c' f'>2", p="\\p"),
    B("f'4( e' d')", "g,4 <d g>2", "V7", d="<g b>2."),
    B("e'2.~\\pp", "c4 <e g>2", "CAI:I", d="<g c'>2.", p="\\pp", t=132),
    B("e'2.\\fermata", "<c, c>2.\\fermata", "I", d="<e g c'>2.\\fermata", t=110),
]

SECCIONES = [
    dict(id="Intro", bars=INTRO, key="c \\minor"),
    dict(id="A1", bars=A1, key="c \\minor"),
    dict(id="A2", bars=A2, key="c \\minor"),
    dict(id="TR", bars=TR, key="c \\minor", rotulo=False, barra=""),
    dict(id="B1", bars=B1, key="e \\major", rotulo="B"),
    dict(id="B2", bars=B2, key="e \\major", rotulo=False, barra=""),
    dict(id="B3", bars=B3, key="e \\major", rotulo=False, barra=""),
    dict(id="RT", bars=RT, key="c \\minor", rotulo=False),
    dict(id="Aprima", bars=AP, key="c \\minor", rotulo="A′"),
    dict(id="Coda", bars=CODA, key="c \\major"),
]


def main():
    n = escribir(OBRA / "vals-del-ultimo-baile.ly", SECCIONES, "Vals del último baile",
                 subtitulo="para violín y piano",
                 comentario="Generado por candidatos/gen_final.py (mapa c de F6, ver tematico.md y plan.toml).")
    # armonía por sección, para el plan
    k = 1
    out = []
    for s in SECCIONES:
        nb = len(s["bars"])
        out.append(f'{s["id"]}\t{k}\t{k + nb - 1}\t' + " | ".join(b["h"] for b in s["bars"]))
        k += nb
    (AQUI / "armonias-final.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(n, "compases")


if __name__ == "__main__":
    main()

