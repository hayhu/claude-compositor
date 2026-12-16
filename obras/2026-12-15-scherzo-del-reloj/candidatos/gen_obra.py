import re
# -*- coding: utf-8 -*-
"""Genera scherzo-del-reloj.ly (partitura) y particella.ly (el dúo) desde los datos por compás.
Uso: python gen_obra.py [--variante-costura a|b|c] [--variante-climax a|b|c] [--salida <ly>] [--particella <ly>]
"""
import argparse
from pathlib import Path

OBRA = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------- tema (A1)
TEMA_VC = ["b4-. b-. b-.", "c'4-. r4 g'-.", "e'4-. e'-. e'-.", "fis'4-. r4 g'-.",
           "a'4-. a'-. a'-.", "b'4-. r4 b-.", "e'4-. d'-. cis'-.", "d'2 r4",
           "b4-. b-. b-.", "c'4-. r4 g'-.", "e'4-. e'-. e'-.", "fis'4-. r4 g'-.",
           "a'4-. a'-. a'-.", "c''4-. r4 b'-.", "a'4( g') fis'-.", "b2 r4"]
# bajo del tema (m.i., \fixed c) con ritmo propio: una nota en el t. 1; salto de 8.ª o nota de paso en el t. 3
TEMA_MI = ["g,4-. r2", "a,4-. r2", "c4-. r2", "d4-. r4 d,-.",
           "fis,4-. r2", "g,4-. r4 b,-.", "a,4-. r4 a-.", "d2.",
           "g,4-. r2", "a,4-. r2", "c4-. r2", "d4-. r4 d,-.",
           "fis,4-. r2", "e,4-. r4 c-.", "d4-. r4 d,-.", "g,2."]
# m.d. (\fixed c'): compases impares, acorde en el t. 1 con el bajo; pares (el tic que falta), en el t. 2
TEMA_MD_ACORDES = ["<d, g,>", "<e, a, c>", "<g, c>", "<a, d>", "<a, d>", "<b, d>", "<e, a,>", "<fis, a,>",
                   "<d, g,>", "<e, a, c>", "<g, c>", "<a, d>", "<a, d>", "<e g>", "<a, c>", "<d, g,>"]
def md_tema(i, acorde):
    # i: índice 0..15 dentro del período
    if i in (7, 15):            # cadencias: acorde en el t. 2, tenido
        return f"r4 {acorde}2"
    if i % 2 == 0:
        return f"{acorde}4-. r2"
    return f"r4 {acorde}4-. r4"
TEMA_MD = [md_tema(i, a) for i, a in enumerate(TEMA_MD_ACORDES)]

def tema_vc(final=None, cadencia_re=False):
    v = list(TEMA_VC)
    if cadencia_re:
        v[13] = "b'4-. r4 g'-."
        v[14] = "g'4( fis') e'-."
        v[15] = "d'2 r4"
    if final:
        v[15] = final
    return v

def tema_mi(cadencia_re=False):
    v = list(TEMA_MI)
    if cadencia_re:
        v[13] = "g,4-. r4 g-."
        v[14] = "a,4-. r4 a-."
        v[15] = "d2."
    return v

def tema_md(cadencia_re=False, final_sol=False):
    v = list(TEMA_MD)
    if cadencia_re:
        v[13] = "r4 <b, d>4-. r4"
        v[14] = "<e, g, cis>4-. r2"
        v[15] = "r4 <fis, a,>2"
    if final_sol:
        v[15] = "r4 <d, b,>2"
    return v

# ---------------------------------------------------------------- B1 (Re mayor): la célula invertida en el piano
B1_MD = ["a'4-. a'-. a'-.", "g'4-. r4 fis'-.", "e'4-. e'-. e'-.", "d'4-. r4 cis'-.",
         "b4-. b-. b-.", "a4-. r4 g-.", "fis4( e) d-.", "e2."]
B1_VC = ["a2.~", "a2.", "g2.~", "g2 a4", "fis2.", "e2.", "fis2.", "cis2."]
B1_MI = ["d4-. r2", "cis4-. r2", "g,4-. r2", "a,4-. r4 a-.", "b,4-. r2", "cis4-. r2", "d4-. r4 d,-.", "a,2."]

# ---------------------------------------------------------------- B2 (mi menor): cabeza del tema, hemiolia, 4–3
B2_VC = ["g'4-. g'-. g'-.", "a'4-. r4 b'-.", "c''4-. c''-. c''-.", "b'4-. r4 a'-.",
         "g'2( fis'4~", "fis'4) e'2~", "e'4( dis'2)", "fis'4-. r2"]
B2_MD = ["e2( dis4)", "c2( b,4)", "e2( d4)", "e2( fis4)", "e4( c) a,", "b,2( a,4)", "fis,2( b,4)", "dis4-. r2"]
B2_MI = ["e,4-. r4 e-.", "a,4-. r4 a-.", "c4-. r2", "g,4-. r4 g-.",
         "a,2 a,4~", "a,4 b,2~", "b,2.~", "b,4-. r2"]

# ---------------------------------------------------------------- RT: pedal de Re, el tic se fragmenta y se para
RT_VC = ["fis'4-. fis'-. fis'-.", "a'4-. r4 fis'-.", "d'4-. d'-. d'-.", "c'4-. r2",
         "c'4-. r2", "R2.", "R2.", "R2.\\fermata"]
RT_MD = ["<a, c>2.", "fis'4-. fis'-. fis'-.", "a'4-. r4 fis'-.", "d'4-. d'-. d'-.",
         "c'4-. r2", "<fis, a, c>4-. r2", "r4 <fis, a, c>-. r4", "R2.\\fermata"]
RT_MI = ["d,4-. d,-. d,-.", "d,4-. r4 d,-.", "d,4-. d,-. d,-.", "d,4-. r4 d,-.",
         "d,4-. d,-. d,-.", "d,4-. r4 d,-.", "d,4-. r2", "R2.\\fermata"]

# ---------------------------------------------------------------- Trío (Do mayor)
T_MEL = ["g'2.~", "g'2 a'4", "f'2 e'4", "d'2.", "e'2.~", "e'2 f'4", "d'2 c'4", "b2.",
         "g'2.~", "g'2 a'4", "b'2 c''4", "d''2.", "c''2 b'4", "a'2 f'4", "e'2 d'4", "c'2."]
T_BAJO = ["c", "c", "c", "c", "a,", "a,", "b,", "g,", "c", "c", "e,", "f,", "g,", "f,", "g,", "c,"]
T_ACORDES = ["<e, g,>", "<f, a,>", "<f, a,>", "<f, b,>", "<e, a,>", "<f, a,>", "<f, g,>", "<f, g,>",
             "<e, g,>", "<f, a,>", "<e, g,>", "<f, a,>", "<d, f,>", "<f, a,>", "<c, e,>", "<c, e, g,>"]
PASO = {3: "b,", 7: "b,", 13: "a,"}   # nota de paso en el t. 3 (c. 76, 80, 86 de T1)
def t1_mi():
    out = []
    for i, b in enumerate(T_BAJO):
        if i in PASO:
            out.append(f"{b}2 {PASO[i]}4")
            continue
        ligada = "~" if i + 1 < 16 and T_BAJO[i + 1] == b and i not in (3, 9) else ""
        out.append(f"{b}2.{ligada}")
    return out
# contracanto del piano en el trío: se mueve cuando el vc tiene (respuesta, no acorde)
T1_MD = ["r4 e'4( f'4)", "f'2 e'4", "r4 c'4( d'4)", "d'2 b4", "r4 c'4( b4)", "a2 c'4", "r4 b4( d'4)", "d'2.",
         "r4 e'4( f'4)", "f'2 e'4", "r4 g'4( e'4)", "a'2 f'4", "r4 d'4( f'4)", "c'2 a4", "r4 c'4( b4)", "c'2."]
def _octava_abajo(c):
    def f(m):
        n, oct_ = m.group(1), m.group(2)
        if oct_.startswith("'"):
            oct_ = oct_[1:]
        else:
            oct_ = oct_ + ","
        return n + oct_
    return re.sub(r"([a-g](?:is|es)*)([',]*)(?=[0-9~ ]|$)", f, c)
T2_MD = ["g2.~", "g2 a4", "f2 e4", "d2.", "e2.~", "e2 f4", "d2 c4", "b,2.",
         "g2.~", "g2 a4", "b2 c'4", "d'2.", "c'2 b4", "a2 f4", "e2 d4", "c2."]
T2_MI_ACORDES = ["<e g>", "<f a>", "<f a>", "<f b>", "<e a>", "<f a>", "<f g>", "<f g>",
                 "<e g>", "<f a>", "<e g>", "<f a>", "<d f>", "<f a>", "<e g>", "<e g>"]
T2_BAJO = list(T_BAJO)
T2_MI = t1_mi()
# el tic del vc en pizz.: la nota del bajo en la octava 3 (o la 5.ª)
T2_TIC = ["g", "a", "a", "g", "e", "f", "g", "d", "g", "a", "g", "a", "g", "a", "g", "e"]
def t2_vc():
    out = []
    for i, n in enumerate(T2_TIC):
        out.append(f"r4 {n}-. {n}-.")
    return out

# ---------------------------------------------------------------- RT2: costura del regreso (candidatos)
COSTURA = {
    # a: puerta fija: Do → Do♯ → pedal de Re; la célula sube Re3 → Do4 (7.ª) y resuelve en el Si3 del tema
    "a": ["c4-. c-. c-.", "cis4-. r4 cis-.", "d4-. d-. d-.", "e4-. r4 fis-.",
          "a4-. a-. a-.", "a4-. r4 c'-.", "c'4-. c'-. c'-.", "c'4-. r2"],
    # b: deslizamiento por nota común: el Do4 del final del trío se queda (7.ª de V) mientras la armonía se desliza
    "b": ["c'2.~", "c'2.~", "c'2.~", "c'2.~", "c'2.~", "c'2.~", "c'2.~", "c'2 r4"],
    # c: la nota tenida del trío se vuelve tic: Sol4 tenido → Sol4 ×3 → baja por grados a Do4
    "c": ["g'2.", "g'4-. g'-. g'-.", "fis'4-. fis'-. fis'-.", "fis'4-. r4 e'-.",
          "d'4-. d'-. d'-.", "c'4-. r4 c'-.", "c'4-. c'-. c'-.", "c'4-. r2"],
}
RT2_MD = ["<e, g,>2.", "<e, g, bes,>2.", "<fis, a,>2.", "<fis, bes,>2.", "fis'4-. r4 e'-.", "d'4-. d'-. c'-.",
          "r4 c'-. c'-.", "c'4-. c'-. r4"]
RT2_MD_B = ["<e, g,>2.", "<e, g, bes,>2.", "<fis, a,>2.", "<fis, a,>2.", "r4 <fis, a,>-. r4", "<fis, a,>4-. r4 <fis, a,>-.",
            "r4 <fis, a,>-. <fis, a,>-.", "<fis, a,>4-. r2"]
RT2_MI = ["c2.", "cis2.", "d,4-. d,-. d,-.", "d,4-. r4 d,-.", "<d b>4-. d,-. d,-.", "<d b>4-. r4 d,-.",
          "<d c'>4-. d,-. d,-.", "<d c'>4-. r2"]

# ---------------------------------------------------------------- A': el tema con el canon del piano (un tiempo detrás, 8.ª arriba)
CANON_MD = ["r4 b-. b-.", "b-. c'-. r4", "g'-. e'-. e'-.", "e'-. fis'-. r4",
            "g'-. a'-. a'-.", "a'-. b'-. r4", None, None,
            "r4 b-. b-.", "b-. c'-. r4", "g'-. e'-. e'-.", "e'-. fis'-. r4",
            "g'-. a'-. a'-.", "a'-. c''-. r4", None, None]

# ---------------------------------------------------------------- Coda: el trío en Sol + el tic; clímax (candidatos); final
CODA_MD_TRIO = ["d'2.~", "d'2 e'4", "c'2 b4", "a2.", "b2.~", "b2 c'4", "a2 g4", "fis2."]
CODA_MI_TRIO = ["g,4 <b, d>2", "g,4 <c e>2", "g,4 <c e>2", "g,4 <c fis>2",
                "e,4 <g b>2", "e,4 <g c'>2", "fis,4 <a c'>2", "d,4 <a c'>2"]
CODA_VC_TRIO = ["d'4-. d'-. d'-.", "d'4-. r4 d'-.", "d'4-. d'-. d'-.", "d'4-. r4 d'-.",
                "d'4-. d'-. d'-.", "d'4-. r4 d'-.", "d'4-. d'-. d'-.", "d'4-. r4 d'-."]
CLIMAX = {
    "a": dict(
        vc=["d'4-. d'-. d'-.", "d'4-. r4 d''-.", "f''2.->\\ff", "f''4( ees'') d''-.",
            "c''2.~", "c''4-.\\> r4 c''-.\\!", "R2.\\fermata"],
        md=["<g b d'>4-. r2", "<g b d'>4-. r4 <g b>-.", "<bes' d''>4-> r4 <bes' d''>-.",
            "<bes' d''>4-> r4 <bes' d''>-.", "<fis' a' d''>4-> r4 <d' fis' a'>-.",
            "<a d' fis'>4-. r2", "R2.\\fermata"],
        mi=["g,4-. r4 g-.", "g,4-. r4 g-.", "<bes,, bes,>4-> r4 <bes, f>-.", "<bes,, bes,>4-> r4 <bes, f>-.",
            "<d, d>4-> r4 <d a>-.", "d,4-. r2", "R2.\\fermata"],
        armonia="I | I | bIII (climax) | bIII | V7 | V7 | V7"),
    "b": dict(
        vc=["d'4-. d'-. d'-.", "d'4-. r4 d''-.", "ees''2.->\\ff", "ees''4( d'') c''-.",
            "c''2.~", "c''4-.\\> r4 c''-.\\!", "R2.\\fermata"],
        md=["<g b d'>4-. r2", "<g b d'>4-. r4 <g b d'>-.", "<g c' ees' g'>4-> r4 <g c' ees'>-.",
            "<g c' ees' g'>4-> r4 <g c' ees'>-.", "<fis' a' d''>4-> r4 <d' fis' a'>-.",
            "<a c' fis'>4-. r2", "R2.\\fermata"],
        mi=["g,4-. r4 g-.", "g,4-. r4 g-.", "<c, c>4-> r4 <c g>-.", "<c, c>4-> r4 <c g>-.",
            "<d, c>4-> r4 <d c'>-.", "d,4-. r2", "R2.\\fermata"],
        armonia="I | I | iv (climax) | iv | V7 | V7 | V7"),
    "c": dict(
        vc=["d'4-. d'-. d'-.", "d'4-. r4 d''-.", "e''2.->\\ff", "e''4( d'') c''-.",
            "c''2.~", "c''4-.\\> r4 c''-.\\!", "R2.\\fermata"],
        md=["<g b d'>4-. r2", "<g b d'>4-. r4 <g b d'>-.", "<g c' e' g'>4-> r4 <g c' e'>-.",
            "<g c' e' g'>4-> r4 <g c' e'>-.", "<fis' a' d''>4-> r4 <d' fis' a'>-.",
            "<a c' fis'>4-. r2", "R2.\\fermata"],
        mi=["g,4-. r4 g-.", "g,4-. r4 g-.", "<c, c>4-> r4 <c g>-.", "<c, c>4-> r4 <c g>-.",
            "<d, c>4-> r4 <d c'>-.", "d,4-. r2", "R2.\\fermata"],
        armonia="I | I | IV (climax) | IV | V7 | V7 | V7"),
}
FINAL_VC = ["b4-.\\p b-. b-.", "c'4-. r4 d'-.", "e'4-.\\< e'-. e'-.", "fis'4-. r4 g'-.", "a'4( g') fis'-.",
            "g'4-.\\f g'-. g'-.", "fis'4-. g'-. a'-.", "g'4-. d'-. g-.", "g,4->\\ff r2"]
FINAL_MD = ["<d, g,>4-. r2", "r4 <e, a, c>4-. r4", "<g, c>4-. r2", "r4 <a, d>4-. r4", "<fis, c>4-. r4 <fis, c>-.",
            "<g, b,>4-. r4 <g, b,>-.", "<a, c fis>4-. r4 <a, c fis>-.", "<b d' g'>4-> r4 <b d' g'>-.", "<g b d' g'>4-> r2"]
FINAL_MI = ["g,4-. r2", "a,4-. r2", "c4-. r2", "d4-. r4 d,-.", "d4-. r4 d,-.",
            "g,4-. r4 g-.", "d4-. r4 d,-.", "<g,, g,>4-> r4 <g,, g,>-.", "<g,, g,>4-> r2"]

CLAVE_FIN = {118: "bass", 120: "treble", 126: "bass", 128: "treble", 143: "bass", 149: "treble"}

def construir(costura="a", climax="a"):
    secs = []   # (id, inicio, cello, md, mi, clave_vc, clave_md, tonalidad)
    # A1
    secs.append(("A1", 1, tema_vc(), tema_md(), tema_mi(), "tenor", "bass", "g"))
    secs.append(("A2", 17, tema_vc(cadencia_re=True), tema_md(cadencia_re=True), tema_mi(cadencia_re=True), None, None, None))
    secs.append(("B1", 33, B1_VC, B1_MD, B1_MI, "bass", "treble", None))
    secs.append(("B2", 41, B2_VC, B2_MD, B2_MI, "tenor", None, None))
    secs.append(("RT", 49, RT_VC, RT_MD, RT_MI, None, "treble", None))
    secs.append(("A3", 57, tema_vc(final="g'2 r4"), tema_md(final_sol=True), tema_mi(), None, "bass", None))
    secs.append(("T1", 73, T_MEL, T1_MD, t1_mi(), None, "treble", "c"))
    secs.append(("T2", 89, t2_vc(), T2_MD, T2_MI, "bass", "treble", None))
    rt2_md = RT2_MD_B if costura == "b" else RT2_MD
    secs.append(("RT2", 105, COSTURA[costura], rt2_md, RT2_MI, None, "treble", "g"))
    am = list(TEMA_MD)
    canon = [c if c is not None else am[i] for i, c in enumerate(CANON_MD)]
    secs.append(("Aprima", 113, tema_vc(), canon, tema_mi(), "tenor", "treble", None))
    k = CLIMAX[climax]
    coda_vc = CODA_VC_TRIO + k["vc"] + FINAL_VC
    coda_md = CODA_MD_TRIO + k["md"] + FINAL_MD
    coda_mi = CODA_MI_TRIO + k["mi"] + FINAL_MI
    secs.append(("Coda", 129, coda_vc, coda_md, coda_mi, None, "treble", None))
    return secs

DIN = {  # compás: dinámica del piano
    1: "\\p", 29: "\\<", 32: "\\mf", 33: "\\mf", 41: "\\f", 46: "\\>", 48: "\\p", 49: "\\p", 53: "\\>", 55: "\\pp",
    57: "\\p", 69: "\\<", 72: "\\mf", 73: "\\p", 83: "\\<", 84: "\\mf", 86: "\\>", 88: "\\p", 89: "\\mp",
    105: "\\p", 108: "\\<", 112: "\\mf", 113: "\\mf", 121: "\\<", 129: "\\f", 137: "\\<", 139: "\\ff",
    141: "\\>", 142: "\\p", 144: "\\p", 146: "\\<", 149: "\\f", 151: "\\ff",
}
VC_DIN = {1: "\\p", 33: "\\p", 41: "\\f", 49: "\\p", 57: "\\p", 73: "\\p", 89: "\\p", 105: "\\p", 113: "\\mf", 129: "\\f"}
VC_TXT = {1: "^\\markup \\italic \"leggiero\"", 33: "_\\markup \\italic \"espressivo\"", 73: "^\\markup \\italic \"dolce, cantabile\"",
          89: "^\"pizz.\"", 105: "^\"arco\"", 144: "^\\markup \\italic \"a tempo\"", 151: "^\markup \italic \"poco rit.\""}

def poner_din(compas_txt, din):
    """Añade la dinámica a la primera nota o silencio del compás."""
    t = compas_txt.strip()
    # buscar el fin del primer evento (nota/acorde/silencio con duración)
    import re
    m = re.match(r"(<[^>]+>\d*\.?|[a-gr][a-z]*[',]*\d*\.?|R2\.)([-.>~(]*)", t)
    if not m:
        return t
    fin = m.end()
    return t[:fin] + din + t[fin:]

def ensamblar(secs, ruta, particella=False):
    import re
    cab = r'''\version "2.24.4"
\include "compositor.ly"

% ============================================================================
% Scherzo del reloj, para violonchelo y piano. Método 2 (dúo primero).
% Generado desde los datos por compás (plan.toml, particella).
% ============================================================================

\header {
  title = "Scherzo del reloj"
  subtitle = "para violonchelo y piano"
  composer = "Compositor"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key g \major
  \time 3/4
}
'''
    if particella:
        cab = cab.replace('subtitle = "para violonchelo y piano"', 'subtitle = "particella: el dúo de toda la obra"')
    out = [cab]
    # marcas
    m = ["marcas = {", '  \\tempo "Allegro vivace" 2. = 76']
    for (sid, ini, vc, md, mi, *_r) in secs:
        n = len(vc)
        fin = ini + n - 1
        lineas = []
        c = ini
        if sid == "RT":
            m.append(f"  \\mark \\default")
            m.append(f"  s2.*7 |                       % c. {ini}   {sid} (c. {ini}–{fin})")
            m.append(f"  \\tempoOculto 60 s2.\\fermata |  % c. 56 (silencio general con calderón)")
            m.append(f"  \\tempoOculto 228")
            continue
        if sid == "Coda":
            m.append(f"  \\mark \\default")
            m.append(f"  s2.*14 |                      % c. {ini}   {sid} (c. {ini}–{fin})")
            m.append(f"  \\tempoOculto 60 s2.\\fermata |  % c. 143 (el reloj se para)")
            m.append(f"  \\tempoOculto 228")
            m.append(f"  s2.*7 |                       % c. 144")
            m.append(f"  \\tempoOculto 190 s2 \\tempoOculto 150 s4 |  % c. 151")
            m.append(f"  \\tempoOculto 120 s2. |       % c. 152")
            continue
        if sid == "T1":
            m.append('  \\bar "||" \\mark \\markup \\box "Trio"')
        elif sid == "Aprima":
            m.append('  \\bar "||" \\mark \\markup \\box "Scherzo"')
        else:
            m.append("  \\mark \\default")
        m.append(f"  s2.*{n} |                      % c. {ini}   {sid} (c. {ini}–{fin})")
    m.append('  \\bar "|."')
    m.append("}")
    out.append("\n".join(m) + "\n")

    def var(nombre, ref, compases, ini, clave=None, ton=None, din=None, txt=None):
        L = [f"{nombre} = \\fixed {ref} {{"]
        pre = []
        if ton:
            pre.append(f"\\key {ton} \\major")
        if clave:
            pre.append(f"\\clef {clave}")
        if pre:
            L.append("  " + " ".join(pre))
        for i, c in enumerate(compases):
            n = ini + i
            t = c
            extra = ""
            if din and n in din:
                t = poner_din(t, din[n])
            if txt and n in txt:
                t = poner_din(t, txt[n])
            if n == 89 and nombre.startswith("cello"):
                t = "\\pizz " + t
            if n == 105 and nombre.startswith("cello"):
                t = "\\arco \"cello\" " + t
            if nombre.startswith("pianoDer") and n in CLAVE_FIN:
                t = t + " " + chr(92) + "clef " + CLAVE_FIN[n]
            L.append(f"  {t} |  % c. {n}")
        L.append("}")
        return "\n".join(L) + "\n"

    nombres = []
    for (sid, ini, vc, md, mi, cvc, cmd, ton) in secs:
        alias = {"A1": "Auno", "A2": "Ados", "B1": "Buno", "B2": "Bdos", "RT": "Ret", "A3": "Atres",
                 "T1": "Tuno", "T2": "Tdos", "RT2": "Retdos"}.get(sid, sid)
        vcn = "cello" + alias
        mdn = "pianoDer" + alias
        min_ = "pianoIzq" + alias
        nombres.append((vcn, mdn, min_))
        tonl = None if ton is None else ton
        if particella:
            # particella: la melodía (de quien la lleve), el contracanto del vc y el bajo (la nota más grave)
            import re as _re
            md_p = md if sid in ("B1", "T2") else (md[:8] + [("R2." + chr(92) + "fermata") if "fermata" in x else "R2." for x in md[8:]] if sid == "Coda" else [("R2." + chr(92) + "fermata") if "fermata" in x else "R2." for x in md])
            if sid == "Aprima":
                md_p = ["R2."] * len(md)
            def grave(c):
                return _re.sub(r"<([a-g][a-z]*[',]*)[^>]*>", lambda mm: mm.group(1), c)
            out.append(var(vcn, "c", vc, ini, clave=cvc, ton=tonl, din=VC_DIN, txt=VC_TXT))
            out.append(var(mdn, "c'", md_p, ini, clave="treble" if sid in ("B1", "T2", "Coda") else cmd, ton=tonl))
            out.append(var(min_, "c", [grave(x) for x in mi], ini, clave=None, ton=tonl))
        else:
            out.append(var(vcn, "c", vc, ini, clave=cvc, ton=tonl, din=VC_DIN, txt=VC_TXT))
            out.append(var(mdn, "c'", md, ini, clave=cmd, ton=tonl))
            out.append(var(min_, "c", mi, ini, clave=None, ton=tonl))
    out.append("cello = { \\clef bass \\global " + " ".join("\\" + a for a, _, _ in nombres) + " }\n")
    out.append("pianoDer = { \\clef bass \\global " + " ".join("\\" + b for _, b, _ in nombres) + " }\n")
    out.append("pianoIzq = { \\clef bass \\global " + " ".join("\\" + c for _, _, c in nombres) + " }\n")
    # pianoDin
    total = sum(len(s[2]) for s in secs)
    d = ["pianoDin = {"]
    for n in range(1, total + 1):
        s = "s2."
        if n in DIN:
            s += DIN[n]
        if n in (56, 143):
            s = "s2."
        d.append(f"  {s} |  % c. {n}")
    d.append("}")
    out.append("\n".join(d) + "\n")
    # pedal: en el trío y en el clímax
    p = ["pianoPedal = {"]
    for n in range(1, total + 1):
        s = "s2."
        if 73 <= n <= 104 or 129 <= n <= 136:
            s = "s2.\\sustainOn" if n in (73, 77, 79, 80, 81, 83, 84, 85, 86, 87, 88, 89, 93, 95, 96, 97, 99, 100, 101, 102, 103, 104, 129, 133, 135, 136) else "s2."
            if n in (77, 79, 80, 83, 84, 85, 86, 87, 88, 93, 95, 96, 99, 100, 101, 102, 103, 104, 133, 135, 136):
                s = "s2.\\sustainOff\\sustainOn"
        if n in (105, 137):
            s = "s2.\\sustainOff"
        p.append(f"  {s} |  % c. {n}")
    p.append("}")
    out.append("\n".join(p) + "\n")
    out.append(r'''partitura = <<
  \new Staff = "cello" \with {
    instrumentName = "Violonchelo"
    shortInstrumentName = "Vc."
    midiInstrument = "cello"
  } << \marcas \cello >>
  \new PianoStaff = "piano" \with {
    instrumentName = "Piano"
    shortInstrumentName = "Pno."
  } <<
    \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } \pianoDer
    \new Dynamics = "piano-din" \pianoDin
    \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } \pianoIzq
    \new Dynamics = "piano-pedal" \pianoPedal
  >>
>>

audio = <<
  \new Staff = "cello" \with { midiInstrument = "cello" } << \marcas \cello >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
''')
    Path(ruta).write_text("".join(out), encoding="utf-8")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--costura", default="c")
    ap.add_argument("--climax", default="a")
    ap.add_argument("--salida", default=str(OBRA / "scherzo-del-reloj.ly"))
    ap.add_argument("--particella", action="store_true")
    a = ap.parse_args()
    secs = construir(a.costura, a.climax)
    for s in secs:
        assert all(isinstance(x, str) for x in s[2] + s[3] + s[4]), s[0]
        assert len(s[2]) == len(s[3]) == len(s[4]), (s[0], len(s[2]), len(s[3]), len(s[4]))
    ensamblar(secs, a.salida, particella=a.particella)
    print("escrito", a.salida, "compases", sum(len(s[2]) for s in secs))
