# -*- coding: utf-8 -*-
"""Vals del último baile: el material y tres mapas de forma (F6, método 2.1).

    python gen_obra.py --mapa a|b|c [--particella] --salida <ly> [--plan <toml>]

Mismo material (el tema A elegido en F5, el canto de B, la célula), tres mapas distintos:
  a  el más simple que cumple el plan: todo en bloques de 8/16, b′ = b, A′ = A1 da capo (regresos quietos);
  b  el del andamio (Chopin op. 64/1): trío con tres vueltas de la melodía de B, cada una con otro bajo;
     costura de 4 c. con una nota tenida; A′ = A1 con el bajo cambiado al principio; final breve;
  c  b con más capas cambiadas y asimetrías: b′ con el canto en el piano y el bajo en la 3.ª; b2 en
     secuencia (7 c.); retransición que sube (7 c.); A′ comprimida (8 + 6) sobre un bajo que baja por
     grados; coda con B en do mayor (el clímax, Mi6, la promesa) y liquidación de la célula.
Cada compás: v (violín), d (m.d.), i (m.i.), ib (solo el bajo, para la particella), h (cifrado),
dm (la m.d. lleva la melodía o un contracanto: se queda en la particella).
"""
import argparse
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import escribir  # noqa: E402

KEY_C = "c \\minor"
KEY_E = "e \\major"
KEY_CM = "c \\major"


def solo_bajo(i):
    """La m.i. sin acordes: cada acorde (y su «q») pasa a silencio; quita articulaciones de los silencios."""
    def acorde(m):  # una octava en el bajo es el bajo: se queda su nota grave
        notas = m.group(1).split()
        if len({re.sub(r"[,']", "", x) for x in notas}) == 1:
            return notas[0] + m.group(2)
        return "r" + m.group(2)
    s = re.sub(r"<([^>]*)>(\d*\.?)", acorde, i)
    s = re.sub(r"(?<![a-z])q(\d*\.?)", r"r\1", s)
    s = re.sub(r"(r\d*\.?)\s*(?:-[.>^_!-]|[()~])+", r"\1", s)
    s = re.sub(r"(r\d*\.?)\(", r"\1", s)
    return s


def B(v, i, h, d="R2.", dm=False, **kw):
    b = {"v": v, "i": i, "h": h, "d": d, "dm": dm}
    b.update(kw)
    return b


# ------------------------------------------------------------------ arranque (4 c.): la célula sobre la dominante
def intro():
    return [
        B("R2.", "g,,4 <g, b, d f>-. q-.", "V7", d="<g' g''>4.(\\f <as' as''>8 <g' g''> <fis' fis''>)", dm=True, p="\\f"),
        B("R2.", "g,,4 <g, b, d f>-. r4", "V7", d="<g' g''>4 r4 <b' d'' f''>4-.", dm=True),
        B("R2.", "<g,, g,>4.( <as,, as,>8 <g,, g,> <fis,, fis,>)", "V7", d="r4 <b d' f'>4-. q-."),
        B("R2.", "<g,, g,>4 r4 r4", "V7", d="r4 <b d' f' g'>4-. r4", p="\\>", m=""),
    ]


# ------------------------------------------------------------------ A1: el tema (candidato A de F5)
def antecedente(bajo="orig"):
    # F6: la cabeza era 5–♭6–5–♯4–5 y salto de 6.ª a ♭3 (la huella del vals de «Mascarada»); ahora el salto
    # de 6.ª sale del ♭6 y cae en el 4 (La♭4 → Fa5), y la 6.ª a ♭3 queda para el segundo peldaño (c. 4)
    v = ["g4.\\f( as8 g fis)", "as4 f'2", "f4.( g8 f e)", "g4 es'2",
         "es'4.( f'8 es' d')", "c'4.( d'8 c' b)", "c'4( as'2)", "g'2 r4"]
    if bajo == "orig":
        i = ["c4 <g c' es'>-. q-.", "as,4 <c f>2", "g,4 <b, d>-. q-.", "es4 <g c'>2",
             "c4. d8 <g c'>4-.", "f,4 <as d'>-. q-.", "g,4 <c es g>-. <g, b, d>-.", "g,4 <b, d f>-. r4"]
        h = ["i", "iv6", "V7", "i6", "i", "ii/o65", "Cad64 V7", "SC:V7"]
        d = ["R2.", "r4 c8(\\p bes, as, g,)", "R2.", "r4 g8( f es d)", "R2.", "R2.", "R2.", "R2."]
    else:  # «grados»: el bajo baja por grados una 9.ª (A′ del mapa c, y el principio de A′ en el b)
        i = ["c4 <g c' es'>4-. r8 bes,8", "bes,4 <d f>-. r8 as,8", "as,4 <c f>4-. q-.", "g,4 <c es>-. r8 f,8",
             "f,4 <as c'>-. r8 es,8", "es,4 <g c'>-. q-.", "d4 <f as>4-. q-.", "g,4 <b, d f>-. r4"]
        h = ["i", "V7/III", "iv6", "i64", "iv7", "i6", "ii/o7", "SC:V7"]
        d = ["R2.", "r4 d'2", "r4 c'8( b c' as)", "r4 g2", "R2.", "r4 g8( f g es)", "R2.", "r4 <b d'>4-. r4"]
    r = [B(v[k], i[k], h[k], d=d[k], dm=(bajo != "orig" and d[k] != "R2.")) for k in range(8)]
    r[0]["p"] = "\\mp" if bajo == "orig" else "\\mf"
    return r


def consecuente(literal=False):
    a = antecedente()
    c = [dict(x) for x in a[:4]]
    c[0]["v"] = "g4.( as8 g fis)"
    if not literal:  # el cambio colocado: el bajo de los c. 3–4 (Si–Do en lugar de Sol–Mi♭) y VI en el c. 5
        c[2] = B("f4.( g8 f e)", "b,4 <d g>-. q-.", "V65")
        c[3] = B("g4 es'2", "c4 <g c'>2", "i", d="r4 es8( d c b,)")
    c += [
        B("es'4.( f'8 es' d')", ("as,4 <c es>-. q-." if not literal else "c4. d8 <g c'>4-."),
          ("VI" if not literal else "i")),
        B("c'4.( d'8 es' f')", "f,4 <as d'>-. q-.", "ii/o65"),
        B("as'4( g' f')", "g,4 <c es g>-. <g, b, d>-.", "Cad64 V7"),
        B("es'2 r4", "c4 <g c'>-. r4", "CAI:i", d="r4 <g c' es'>4-. r4"),
    ]
    return c


# ------------------------------------------------------------------ A2: continuación en Mi♭ y vuelta a la dominante (14)
def A2(cuadrada=False):
    s = [
        B("r4 <g bes>4-.\\mf q-.", "es4 <g bes>-. q-.", "I", d="bes4.(\\mf c'8 bes a)", dm=True, p="\\mf"),
        B("r4 <as c'>4-. q-.", "as,4 <c es>-. q-.", "IV", d="c'4 as'2", dm=True),
        B("c'4.( des'8 c' b)", "f,4 <c f as>-. q-.", "ii", d="r4 <f as>2"),
        B("c'4 as'2", "as,4 <c f>-. r8 bes,8", "ii6", d="r4 <c' f'>2"),
        B("d'8(\\< es' d' c' d' f')", "bes,4 <d f as>-. q-.", "V7"),
        B("es'8( f' es' d' es' as')", "g,4. as,8 <es g bes>4-.", "I6"),
        B("g'8( bes' as' g' f' d')", "bes,4 <es g>-. <d f as>-.", "Cad64 V7"),
        B("es'2\\f r4", "es4 <g bes>-. r4", "CAP:I", d="r4 <es' g'>4-. r4"),
        # vuelta a do menor: VI → 6.ª alemana → V, y el Si tenido (la nota común de la mediante)
        B("c'4.(\\mf d'8 c' b)", "as,4 <c es as>-. q-.", "VI", t=None),
        B("c'4( es' fis')", "as,4 <c es fis>-. q-.", "Al6"),
        B("g'2.~\\>", "g,4 <b, d g>-. q-.", "V"),
        B("g'4( f' d')", "g,4 <b, d f>-. r4", "V7"),
        B("b2.~\\p", "g,2.", "V", d="r4 <d g>2", t=132),
        B("b2.~", "g,2.", "V", d="<d g>2.", t=120),
    ]
    if cuadrada:  # el mapa a: bloques de 8 (8 + 8): dos compases más de dominante tenida
        s.insert(12, B("g'4( f' d')", "g,4 <b, d f>-. r4", "V7"))
        s.insert(12, B("g'2.", "g,4 <b, d g>-. q-.", "V"))
    return s


# ------------------------------------------------------------------ B: el canto en mi mayor (la célula aumentada)
B_MEL = ["b2.~", "b4 cis'( b)", "ais4( b) gis'4", "gis'2( fis'4)",
         "e'2.(", "fis'4 e' dis')", "e'4.( fis'8 e' dis')", "fis'2 r4"]
B_CONS = ["e'2.(", "fis'4 e' dis')", "e'4.( fis'8 e' dis')", "e'2 r4"]  # cadencia perfecta


def b_fund():
    i = ["e,4 <b, e gis>2", "gis,4 <b, e>2", "fis,4 <ais, cis e>2", "b,4 <dis a>2",
         "cis4 <e a>2", "fis,4 <a cis'>2", "b,4 <e gis>-. <dis fis a>-.", "b,4 <dis fis a>-. r4"]
    h = ["I", "I6", "V7/V", "V7", "IV6", "ii", "Cad64 V7", "SC:V7"]
    d = ["R2.", "R2.", "R2.", "R2.", "r4 a4( b)", "R2.", "R2.", "R2."]
    v = list(B_MEL)
    v[0] = "b2.~\\p"
    return [B(v[k], i[k], h[k], d=d[k]) for k in range(8)]


def b_cons_fund():
    """b′ del mapa a: la misma melodía con el mismo bajo; solo cambia la cadencia."""
    s = [dict(x) for x in b_fund()[:4]]
    s[0]["v"] = "b2.~"
    i = ["cis4 <e a>2", "fis,4 <a cis'>2", "b,4 <e gis>-. <dis fis a>-.", "e,4 <b, e gis>-. r4"]
    h = ["IV6", "ii", "Cad64 V7", "CAP:I"]
    return s + [B(B_CONS[k], i[k], h[k]) for k in range(4)]


def b_tercera(canta_piano):
    """b′: el bajo en la 3.ª (Sol♯ tenido), vi en lugar de IV y ii65; cadencia perfecta.
    Con canta_piano, la m.d. canta la melodía y el violín hace un contracanto grave."""
    mel = B_MEL[:4] + B_CONS
    i = ["gis,4 <b, e>2", "gis,4 <b, e>2", "fis,4 <ais, cis e>2", "b,4 <dis a>2",
         "gis,4 <b, e>2", "a,4 <cis e fis>2", "b,4 <e gis>-. <dis fis a>-.", "e,4 <b, e gis>-. r4"]
    h = ["I6", "I6", "V7/V", "V7", "I6", "ii65", "Cad64 V7", "CAP:I"]
    if not canta_piano:
        v = list(mel)
        return [B(v[k], i[k], h[k]) for k in range(8)]
    d = [x for x in mel]
    d[0] = "b2.~\\mp"
    cc = ["e8(\\mp fis gis fis e dis)", "e4( fis gis)", "fis4( e cis)", "dis4( fis a)",
          "gis8( a gis fis gis b)", "cis'4( a fis)", "b4( a fis)", "gis2 r4"]
    return [B(cc[k], i[k], h[k], d=d[k], dm=True, p=("\\mp" if k == 0 else "")) for k in range(8)]


def b_pedal():
    """b″ del mapa b (Chopin, c. 77–80): pedal de Mi y el bajo que baja por cromatismo a la cadencia."""
    mel = B_MEL[:4] + B_CONS
    i = ["e,4 <b, e gis>2", "e,4 <gis, b, e>2", "e,4 <fis, ais, cis>2", "dis,4 <fis, b,>2",
         "cis4 <e gis>2", "a,4 <cis e fis>2", "b,4 <e gis>-. <dis fis a>-.", "e,4 <b, e gis>-. r4"]
    h = ["I", "I", "V42/V", "V6", "vi", "ii65", "Cad64 V7", "CAP:I"]
    return [B(mel[k], i[k], h[k]) for k in range(8)]


def b2(cuadrada=False):
    """Secuencia de la cabeza de B: do♯ menor y la mayor; el Mi del final se queda (la promesa)."""
    s = [
        B("cis'2.~", "cis4 <e gis>2", "vi"),
        B("cis'4 dis'( cis')", "e4 <gis cis'>2", "vi6"),
        B("bis4( cis') a'4", "gis,4 <bis, dis fis>2", "V7/vi"),
        B("a'2( gis'4)", "gis,4 <bis, dis fis>-. r4", "V7/vi"),
        B("a2.~", "a,4 <cis e>2", "IV", d="r4 <cis' e'>2"),
        B("a4 b( a)", "fis,4 <a cis'>2", "ii"),
        B("gis4( a) e'4", "e,4 <gis b d'>2", "V7/IV"),
    ]
    if cuadrada:
        s.append(B("e'2.", "e,4 <gis b d'>-. r4", "V7/IV"))
    return s


# ------------------------------------------------------------------ retransición: Do7 (el Mi, la promesa) → fa → V; la célula sube
def RT(cuadrada=False):
    s = [
        B("e'2.~\\mp", "c4 <e g bes>2", "V7/iv", key=KEY_C),
        B("e'4 f'2", "f,4 <c f as>2", "iv"),
        B("as4.(\\< bes8 as g)", "as,4 <c f>-. q-.", "iv6"),
        B("b4.( c'8 b ais)", "g,4 <b, d f>-. q-.", "V7", d="r4 <d f>2"),
        B("d'4.( es'8 d' cis')", "g,4 <b, d f>-. q-.", "V7", d="<b d' f'>8-. q-. q-. q-. q-. q-."),
        B("f'4.( g'8 f' e')", "g,4 <b, d f>-. q-.", "V7", d="<b d' f'>8-. q-. q-. q-. q-. q-."),
        B("g'8(\\f f' es' d' c' as)", "g,4 <b, d f>-. r4", "SC:V7", d="r4 <b d' f'>4-. r4"),
    ]
    if cuadrada:
        s.insert(3, B("as4 c'2", "as,4 <c f>-. q-.", "iv6"))
    return s


# ------------------------------------------------------------------ costura del mapa b (4 c.): el Mi tenido de mi mayor a do menor
def costura():
    return [
        B("e'2.~\\p", "e,4 <gis, b, e>2", "I", key=KEY_E),
        B("e'2.~", "c4 <e g bes>2", "V7/iv", key=KEY_C),
        B("e'4( f'2)", "f,4 <c f as>2", "iv"),
        B("d'4( c' as)", "g,4 <b, d f>-. r4", "V7", t=[("2", 144), ("4", 120)]),
    ]


# ------------------------------------------------------------------ A′
def A_prima_c():
    ant = antecedente("grados")
    ant[0]["v"] = "g4.\\f( as8 g fis)"
    ant[0]["key"] = None
    ant[0]["t"] = 144
    cad = [
        B("es'4.( f'8 es' d')", "as,4. g,8 <c es as>4-.", "VI"),
        B("c'4.( d'8 es' f')", "f,4 <as c' d'>-. q-.", "ii/o65"),
        B("as'4( g' f')", "g,4 <c es g>-. <g, b, f>-.", "Cad64 V7"),
        B("es'2.", "as,4 <c es as>-. q-.", "CR:VI", d="r4 <c' es'>2"),
        B("c'8(\\< d' es' d' es' fis')", "as,4 <c es fis>-. q-.", "Al6"),
        B("g'2.~", "g,4 <b, d f>-. q-.", "V7", d="<b d' f'>8-. q-. q-. q-. q-. q-."),
    ]
    return ant + cad


def A_prima_b():
    """El mapa b: A1 entero, con el bajo de los 5 primeros compases cambiado (Chopin, c. 89–93)."""
    g = antecedente("grados")
    a = antecedente() + consecuente()
    for k in range(5):
        a[k] = dict(a[k])
        a[k]["i"], a[k]["h"], a[k]["d"], a[k]["dm"] = g[k]["i"], g[k]["h"], g[k]["d"], g[k]["dm"]
    a[0]["t"] = 144
    return a


# ------------------------------------------------------------------ coda (mapa c): B en do mayor (el clímax), liquidación, final
def coda_c():
    k = KEY_CM
    return [
        B("g'2.~\\ff", "c4 <g c' e'>2", "I", d="<c' e'>2.", key=k, p="\\f"),
        B("g'4 a'( g')", "c4 <g c' e'>2", "I", d="<c' e'>2."),
        B("fis'4( g') e''4", "c4 <fis a d'>2", "V42/V", d="<a c'>2.", t=136),
        B("e''2( d''4)", "g,4 f2", "V7", d="<b f'>2.", t=132),
        B("c''2.(", "e4 <g c'>2", "I6", d="<c' e'>2.", t=144),
        B("d''4 c'' b')", "f,4 <a c' d'>2", "ii65", d="<a c' d'>2."),
        B("d''4.( c''8 b' f')", "g,4 <b, d>2", "V7", d="<b d'>2."),
        B("e'2 r4", "c4 <e g c'>-. r4", "CAI:I", d="<g c'>2 r4"),
        # liquidación de la célula, una octava abajo
        B("g4.(\\mf a8 g fis)", "c4 <e g c'>-. q-.", "I", p="\\mf"),
        B("a4 f'2", "f,4 <a d'>-. q-.", "ii6"),
        B("r4 <e' g'>4-. q-.", "a,4 <c e>-. q-.", "vi", d="c'4.( d'8 c' b)", dm=True),
        B("r4 <d' f'>4-. q-.", "d4 <f a c'>-. q-.", "ii7", d="c'4 a'2", dm=True),
        B("g8(\\< a g fis g a)", "g,4 <b, d f>-. q-.", "V7"),
        B("c'8( b c' d' e' c')", "c4. d8 <e g>4-.", "I"),
        B("f'8( e' d' c' b a)", "f,4 <a c' d'>-. q-.", "ii65"),
        B("b8( c' d' e' f' d')", "g,4 <b, d f>-. q-.", "V7"),
        # final: la cabeza nueva (salto de 6.ª a una nota larga), por debajo de la cima
        B("e'4.(\\f f'8 e' dis')", "e4 <g c'>-. q-.", "I6", d="r4 <g c'>2"),
        B("f'4 d''2", "f4 <a c'>2", "ii6", d="r4 <a c'>2"),
        B("d''4( c'' b')", "g,4 <b, d f>2", "V7", d="<g b d' f'>2."),
        B("c''2\\ff r4", "c4 <e g c'>-. r4", "CAP:I", d="<g c' e'>2 r4", p="\\ff"),
        B("<g e' c''>4-> r4 <g e' c''>4->", "<c, c>4-> r4 <c, c>4->", "I", d="<c' e' g'>4-> r4 <c' e' g'>4->", t=132),
        B("<g e' c''>2.\\fermata", "<c, c>2.\\fermata", "I", d="<c' e' g' c''>2.\\fermata", t=110),
    ]


def coda_simple():
    """Coda del mapa a (20 c.): B en do mayor (8), liquidación (8), final (4); todo en bloques de 4."""
    c = coda_c()
    return c[:8] + c[8:16] + [c[16], c[17], c[18], c[21]]


def final_b():
    k = None
    return [
        B("g'4.(\\f as'8 g' fis')", "es4 <g c'>-. q-.", "i6", d="r4 <c' es'>2"),
        B("g'4 es''2", "g,4 <c es g>2", "Cad64", d="r4 <c' g'>2"),
        B("d''4( c'' b')", "g,4 <b, d f>2", "V7", d="<g b d' f'>2."),
        B("c''2\\ff r4", "c4 <es g c'>-. r4", "CAP:i", d="<g c' es'>2 r4", t=132),
        B("<g es' c''>2.\\fermata", "<c, c>2.\\fermata", "i", d="<c' es' g' c''>2.\\fermata", t=110),
    ]


# ------------------------------------------------------------------ los tres mapas
def mapa(letra):
    S = []

    def sec(sid, bars, key=None, ton="do menor", funcion="", mel="violin", cad="-", tension=3, rotulo=None):
        S.append({"id": sid, "bars": bars, "key": key, "ton": ton, "funcion": funcion, "mel": mel, "cad": cad,
                  "tension": tension, "rotulo": rotulo if rotulo is not None else sid})

    sec("Intro", intro(), key=KEY_C, funcion="arranque: la célula sobre la dominante", mel="piano", cad="SC", tension=4)
    if letra == "a":
        sec("A1", antecedente() + consecuente(literal=True), funcion="tema: período 8 + 8", cad="CAI", tension=4)
        sec("A2", A2(cuadrada=True)[:8], ton="mi bemol mayor", funcion="continuación en Mi♭", cad="CAP", tension=5)
        sec("TR", A2(cuadrada=True)[8:], funcion="vuelta a la dominante (8)", cad="SC", tension=5, rotulo=False)
        sec("B1", b_fund(), key=KEY_E, ton="mi mayor", funcion="canto de B", cad="SC", tension=3)
        sec("B2", b_cons_fund(), ton="mi mayor", funcion="b′ = b, cadencia perfecta", cad="CAP", tension=3)
        sec("B3", b2(cuadrada=True), ton="mi mayor", funcion="secuencia de b", cad="SC", tension=5)
        sec("RT", RT(cuadrada=True), funcion="retransición", cad="SC", tension=6)
        a1 = antecedente() + consecuente(literal=True)
        a1[0] = dict(a1[0], t=144)
        sec("Aprima", a1, funcion="A1 da capo", cad="CAI", tension=6)
        sec("Coda", coda_simple(), key=KEY_CM, ton="do mayor", funcion="coda: B en do mayor y final", cad="CAP",
            tension=8)
    elif letra == "b":
        sec("A1", antecedente() + consecuente(), funcion="tema: período 8 + 8", cad="CAI", tension=4)
        sec("A2", A2()[:8], ton="mi bemol mayor", funcion="continuación en Mi♭: 4 + 4", cad="CAP", tension=5)
        sec("TR", A2()[8:], funcion="vuelta a la dominante (6) y el Si tenido", cad="SC", tension=5, rotulo=False)
        sec("B1", b_fund(), key=KEY_E, ton="mi mayor", funcion="trío: b", cad="SC", tension=3)
        sec("B2", b_tercera(canta_piano=False), ton="mi mayor", funcion="b′: la melodía igual, el bajo en la 3.ª",
            cad="CAP", tension=4)
        sec("B3", b_pedal(), ton="mi mayor", funcion="b″: la melodía igual, pedal de Mi y bajo cromático", cad="CAP",
            tension=4)
        sec("Costura", costura(), funcion="costura: el Mi tenido", cad="SC", tension=5)
        sec("Aprima", A_prima_b(), funcion="A1 con el bajo cambiado al principio", cad="CAI", tension=6)
        sec("Final", final_b(), funcion="final", cad="CAP", tension=7)
    else:
        sec("A1", antecedente() + consecuente(), funcion="tema: período 8 + 8", cad="CAI", tension=4)
        sec("A2", A2()[:8], ton="mi bemol mayor", funcion="continuación en Mi♭: 4 + 4", cad="CAP", tension=5)
        sec("TR", A2()[8:], funcion="vuelta a la dominante (6) y el Si tenido", cad="SC", tension=5, rotulo=False)
        sec("B1", b_fund(), key=KEY_E, ton="mi mayor", funcion="canto de B (violín)", cad="SC", tension=3)
        sec("B2", b_tercera(canta_piano=True), ton="mi mayor", funcion="b′: canta el piano; el bajo en la 3.ª",
            mel="piano", cad="CAP", tension=4)
        sec("B3", b2(), ton="mi mayor", funcion="b2: secuencia de la cabeza de B (4 + 3)", cad="SC", tension=5)
        sec("RT", RT(), funcion="retransición: el Mi como 3.ª de Do7; la célula sube", cad="SC", tension=7)
        sec("Aprima", A_prima_c(), funcion="A′: el tema sobre un bajo que baja; cadencia rota y extensión",
            cad="CR", tension=7)
        sec("Coda", coda_c(), key=KEY_CM, ton="do mayor", funcion="coda: B en do mayor (clímax), liquidación, final",
            cad="CAP", tension=9)
    # las claves que van dentro de un compás (RT, costura) pasan a la variable de su sección
    for s in S:
        if s["bars"] and s["bars"][0].get("key") and not s["key"]:
            s["key"] = s["bars"][0]["key"]
    # una sección no puede llevar dos claves: parte la costura del mapa b
    out = []
    for s in S:
        ks = [k for k, b in enumerate(s["bars"]) if b.get("key") and k > 0]
        if not ks:
            out.append(s)
            continue
        k0 = 0
        for n, k in enumerate(ks + [len(s["bars"])]):
            part = dict(s)
            part["bars"] = s["bars"][k0:k]
            part["key"] = s["bars"][k0].get("key") or s["key"]
            if n > 0:
                part["id"] = s["id"] + str(n + 1)
                part["rotulo"] = False
                part["barra"] = ""
            out.append(part)
            k0 = k
    return out


def plan_toml(S, letra, total):
    """Un plan mínimo de la variante (secciones, tonalidades y cifrado), para el analizador y el evaluador."""
    L = [f'# Plan de la variante {letra} (generado por gen_obra.py)\n', "[obra]",
         'titulo = "Vals"', f'slug = "vals-{letra}"', 'plantilla = "violin-piano"', 'estilo = "romantico"',
         'caracter = "vals"', 'tonalidad = "do menor"', 'compas = "3/4"', "tempo = 144", 'unidad_tempo = "4"',
         "anacrusa = false", f"duracion_min = {total * 3 / 144:.2f}", f"compases_totales = {total}",
         'recurso_firma = "mediante cromática Sol → Mi en la entrada de B"', 'modo = "autonomo"', "version_metodo = 2",
         "", "[concepto]", 'imagen = "El último baile en un salón que van a cerrar"', 'narrativa = """\n-\n"""', "",
         "[motivo]", 'descripcion = "célula"', 'ritmo = "negra con puntillo y tres corcheas"', "", "[climax]",
         "compas = 1", 'descripcion = "-"', ""]
    n = 1
    for s in S:
        nb = len(s["bars"])
        arm = " | ".join(b["h"] for b in s["bars"])
        L += ["[[secciones]]", f'id = "{s["id"]}"', f'funcion = "{s.get("funcion") or "-"}"', f"inicio = {n}",
              f"fin = {n + nb - 1}", f'tonalidad = "{s["ton"]}"', f'cadencia_final = "{s.get("cad", "-")}"',
              f"tension = {s.get('tension', 3)}", f'armonia = "{arm}"', f'melodia = "{s.get("mel", "violin")}"',
              'textura = "-"', 'dinamica = "-"', ""]
        n += nb
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mapa", required=True, choices="abc")
    ap.add_argument("--particella", action="store_true")
    ap.add_argument("--salida", required=True)
    ap.add_argument("--plan")
    ap.add_argument("--titulo", default="Vals")
    a = ap.parse_args()
    S = mapa(a.mapa)
    for s in S:
        for b in s["bars"]:
            b["ib"] = solo_bajo(b["i"])
            b["d_melodia"] = b.get("dm", False)
    n = escribir(a.salida, S, a.titulo, solo_bajo=a.particella,
                 subtitulo=("particella" if a.particella else "para violín y piano"),
                 comentario=f"Vals del último baile, mapa {a.mapa}{' (particella)' if a.particella else ''}. "
                            "Generado por candidatos/gen_obra.py.")
    if a.plan:
        Path(a.plan).write_text(plan_toml(S, a.mapa, n), encoding="utf-8")
    print(a.mapa, n, "compases")


if __name__ == "__main__":
    main()





