# -*- coding: utf-8 -*-
"""Variantes de forma del Scherzo del reloj (método 2.1) y la v3.

    python gen_v3.py --variante a|b|c [--particella] --salida <ly>      # a = la v2; b = mapa «Beethoven»; c = todo cambia
    python gen_v3.py --v3 --salida ../scherzo-del-reloj-v3.ly            # la v3: la variante c, la que gana en J2 y en el evaluador
    python gen_v3.py --variante b --plan <plan.toml>                      # además, el plan de la variante (secciones y cifrado)

Reutiliza el material de gen_obra.py (no lo cambia). Cada sección lleva sus dinámicas y marcas en compases
relativos, así que las secciones pueden alargarse o acortarse.
"""
import argparse
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import gen_obra as G  # noqa: E402

V2_INICIO = {"A1": 1, "A2": 17, "B1": 33, "B2": 41, "RT": 49, "A3": 57, "T1": 73, "T2": 89, "RT2": 105, "Aprima": 113, "Coda": 129}


def rel(dic, ini, n):
    return {k - ini: v for k, v in dic.items() if ini <= k < ini + n}


def idx(xs, ii):
    return [xs[i] for i in ii]


class S:
    """Una sección: listas de compases (vc, m.d., m.i.) y sus marcas relativas (0 = primer compás)."""

    def __init__(self, sid, vc, md, mi, armonia, ton="sol mayor", cad="SC", tension=3, funcion="", clave_vc=None,
                 clave_md=None, key=None, din=None, vc_din=None, vc_txt=None, canta_piano=(), fermata=None,
                 pedal=(), pizz=None, arco=None, clave_fin=None, melodia="cello", textura="", dinamica="",
                 bajo=None, rit=None, a_tempo=None):
        assert len(vc) == len(md) == len(mi) == len(armonia), (sid, len(vc), len(md), len(mi), len(armonia))
        self.__dict__.update(locals())
        del self.__dict__["self"]
        self.din = din or {}
        self.vc_din = vc_din or {}
        self.vc_txt = vc_txt or {}
        self.clave_fin = clave_fin or {}

    def __len__(self):
        return len(self.vc)


def desde_v2(sid, n_v2, ii=None, **kw):
    """Sección de la v2 (o un subconjunto de sus compases ii) con sus dinámicas."""
    ini = V2_INICIO[sid]
    secs = {s[0]: s for s in G.construir("c", "a")}
    _, _, vc, md, mi, cvc, cmd, ton = secs[sid]
    ii = list(ii if ii is not None else range(n_v2))
    din = rel(G.DIN, ini, n_v2)
    vdin = rel(G.VC_DIN, ini, n_v2)
    vtxt = rel(G.VC_TXT, ini, n_v2)
    cfin = rel(G.CLAVE_FIN, ini, n_v2)
    remap = {old: new for new, old in enumerate(ii)}
    f = lambda d: {remap[k]: v for k, v in d.items() if k in remap}  # noqa: E731
    base = dict(vc=idx(vc, ii), md=idx(md, ii), mi=idx(mi, ii), clave_vc=cvc, clave_md=cmd,
                key=(None if ton is None else ton), din=f(din), vc_din=f(vdin), vc_txt=f(vtxt), clave_fin=f(cfin))
    base.update(kw)
    return S(sid, **base)


# ------------------------------------------------------------------------- material nuevo (método 2.1)
# A1c: el consecuente lo canta el piano una 8.ª arriba; el vc hace una línea de tenor; el bajo gana el t. 3
CONTRA_VC = ["d'2.", "e'2.", "e'2.", "fis'2.", "d'2.", "e'2.", "d'2 c'4", "b2 r4"]
MI_T3 = ["g,4-. r4 b,-.", "a,4-. r4 c-.", "c4-. r4 e-.", "d4-. r4 d,-.", "fis,4-. r4 a,-.", "g,4-. r4 b,-.",
         "a,4-. r4 a-.", "d2."]
MI_T3_CONS = ["g,4-. r4 g-.", "a,4-. r4 a-.", "c4-. r4 e-.", "d4-. r4 d,-.", "fis,4-. r4 a,-.", "e,4-. r4 c-.",
              "d4-. r4 d,-.", "g,2."]
# el piano, en el consecuente que canta: la melodía en la m.d. con una 3.ª o 6.ª debajo en los tiempos fuertes
MD_CANTA = ["<g b>4-. b-. b-.", "<e c'>4-. r4 g'-.", "<c' e'>4-. e'-. e'-.", "<d' fis'>4-. r4 g'-.",
            "<fis' a'>4-. a'-. a'-.", "<e' c''>4-. r4 b'-.", "<c' a'>4( g') fis'-.", "<d' b>2 r4"]

# A2b: continuación que modula a Re (10 c.): la cabeza en secuencia y una cadencia con hemiolia
A2B_VC = ["e'4-. e'-. e'-.", "fis'4-. r4 b'-.", "fis'4-. fis'-. fis'-.", "g'4-. r4 e'-.", "g'4-. g'-. g'-.",
          "a'4-. r4 d'-.", "e'4( fis') g'-.", "fis'2( e'4)", "e'2 cis'4", "d'2 r4"]
A2B_MD = ["<g, c>4-. r2", "r2 <fis, b,>4-.", "<a, d>4-. r2", "r2 <g, cis>4-.", "<d, g,>4-. r2", "r2 <fis, a,>4-.",
          "<g, b,>4-. r2", "<g, cis>4-. r2", "<e, g,>4-. r4 <e, g,>-.", "r4 <fis, a,>2"]
A2B_MI = ["c4-. r2", "b,4-. r2", "a,4-. r2", "a,4-. r4 a-.", "b,4-. r2", "fis,4-. r4 fis-.", "g,4-. r4 g-.",
          "a,2.", "a,2 a4", "d2."]
A2B_ARM = ["bVII", "vi", "I64", "V7", "IV6", "I6", "IV", "V", "V7", "CAP:I"]

# B2 con el atasco (11 c.): el Mi del vc se queda tres compases sobre el pedal de Si (4–3 retenido)
ATASCO_VC = ["e'4 e'-. e'-.", "e'4-. r4 e'-.", "e'4-. r2"]
ATASCO_MD = ["<fis, a,>4-. r2", "r2 <fis, a,>4-.", "<fis, a, b,>4-. r2"]
ATASCO_MI = ["b,2.~", "b,2.~", "b,2.~"]


def md_tema_hueco(md):
    """El tic que falta, audible: en los compases pares de la célula el piano no toca en el t. 2."""
    out = []
    for c in md:
        if c.startswith("r4 <") and c.endswith("-. r4"):
            acorde = c[3:-6]
            out.append(f"r2 {acorde}4-.")
        else:
            out.append(c)
    return out


def armonia_v2(sid):
    import tomllib
    plan = tomllib.loads((AQUI.parent / "plan.toml").read_text(encoding="utf-8"))
    for s in plan["secciones"]:
        if s["id"] == sid:
            return [x.strip() for x in s["armonia"].split("|")]
    raise KeyError(sid)


def plan_v2(sid):
    import tomllib
    plan = tomllib.loads((AQUI.parent / "plan.toml").read_text(encoding="utf-8"))
    return next(s for s in plan["secciones"] if s["id"] == sid)


def sec_v2(sid, n, ii=None, **kw):
    p = plan_v2(sid)
    arm = armonia_v2(sid)
    ii2 = list(ii if ii is not None else range(n))
    base = dict(armonia=idx(arm, ii2), ton=p["tonalidad"], cad=p["cadencia_final"], tension=p["tension"],
                funcion=p["funcion"], melodia=p.get("melodia", "cello"), textura=p.get("textura", ""),
                dinamica=p.get("dinamica", ""), bajo=dict(p.get("bajo", {})))
    base.update(kw)
    return desde_v2(sid, n, ii, **base)


def variante(v, hueco=False):
    """a = la v2; b = el mapa de Beethoven (re-exposición con otra capa, asimetrías, sin bloque cuádruple);
    c = b + todo regreso con varias capas cambiadas (el lado del Rondó)."""
    if v == "a":
        return [sec_v2("A1", 16), sec_v2("A2", 16), sec_v2("B1", 8), sec_v2("B2", 8), sec_v2("RT", 8), sec_v2("A3", 16),
                sec_v2("T1", 16), sec_v2("T2", 16), sec_v2("RT2", 8), sec_v2("Aprima", 16), sec_v2("Coda", 24)]
    tvc, tmd, tmi = G.tema_vc(), G.tema_md(), G.tema_mi()
    if hueco:
        tmd = md_tema_hueco(tmd)
    arm_a1 = armonia_v2("A1")
    a1 = sec_v2("A1", 16, range(8), md=tmd[:8],
                funcion="inicio: el antecedente del tema en el vc (8 c., SC)", cad="SC")
    a1c = S("A1c", CONTRA_VC, MD_CANTA, MI_T3_CONS, arm_a1[8:16], ton="sol mayor", cad="CAI", tension=3,
            funcion="consecuente re-expuesto con otra capa: canta el piano una 8.ª arriba (Si4–Do6); el vc hace una "
                    "línea de tenor (Re4–Mi4–Fa♯4–Re4–Mi4–Re4–Do4–Si3) que resuelve la 7.ª; el bajo gana el t. 3",
            clave_md="treble", melodia="piano-der", canta_piano=range(8),
            textura="piano m.d.: la melodía con una 3.ª o 6.ª debajo en el t. 1; vc: notas largas de tenor; m.i.: bajo en t. 1 y t. 3",
            dinamica="p, el piano en primer plano", din={0: "\\p"}, vc_din={0: "\\p"},
            bajo=dict(salida="sol2", meta="sol2", grave="mi2", tipo="grados",
                      duo="el bajo de A1 con nota en el t. 3 (8.ª o paso); 10.as con la melodía del piano"))
    a2b = S("A2b", A2B_VC, A2B_MD, A2B_MI, A2B_ARM, ton="re mayor", cad="CAP", tension=4, clave_md="bass",
            funcion="continuación que modula a Re (10 c.): la célula en secuencia ascendente por grados (Mi–Fa♯–Sol) "
                    "con el péndulo hacia abajo, y cadencia con la hemiolia de blancas (Fa♯–Mi, Mi–Do♯) → CAP en Re",
            textura="como A1: bajo en t. 1 y acorde en el t. 3 de los compases pares (el t. 2 queda vacío)",
            dinamica="p → poco cresc. → mf en la cadencia", din={0: "\\p", 6: "\\<", 9: "\\mf"}, vc_din={0: "\\mp"},
            bajo=dict(salida="do3", meta="re3", grave="fa#2", tipo="grados",
                      duo="bajo que baja por grados Do–Si–La (pivote: IV de Sol = ♭VII de Re) mientras el canto sube "
                          "Mi–Fa♯–Sol: contrario; pedal de La en la hemiolia"))
    b1 = sec_v2("B1", 8)
    b2 = sec_v2("B2", 8)
    b2x = S("B2x", b2.vc[:6] + ATASCO_VC + b2.vc[6:], b2.md[:6] + ATASCO_MD + b2.md[6:], b2.mi[:6] + ATASCO_MI + b2.mi[6:],
            b2.armonia[:6] + ["V", "V", "V"] + b2.armonia[6:], ton="mi menor", cad="SC", tension=6,
            funcion=b2.funcion + "; extendida a 11 c.: el reloj se atasca tres compases en el Mi (4–3 retenido sobre el "
                                 "pedal de Si) antes de resolver en Re♯",
            clave_vc=b2.clave_vc, din={0: "\\f", 5: "\\>", 9: "\\p"}, vc_din={0: "\\f"},
            textura=b2.textura, dinamica="f → diminuendo en el atasco → p", bajo=dict(b2.bajo, tipo="mixto"))
    rt = sec_v2("RT", 8)
    rtc = S("RTc", idx(rt.vc, [0, 1, 2, 3, 4, 7]), idx(rt.md, [0, 1, 2, 3, 5, 7]), idx(rt.mi, [0, 1, 2, 3, 4, 7]),
            idx(rt.armonia, [0, 1, 2, 3, 4, 7]), ton="sol mayor", cad="SC", tension=5, clave_md="treble",
            funcion="retransición acortada a 6 c.: el tic se fragmenta y se para (silencio general con calderón)",
            fermata=5, din={0: "\\p", 3: "\\>", 4: "\\pp"}, vc_din={0: "\\p"}, textura=rt.textura,
            dinamica="p → pp", bajo=dict(rt.bajo))
    a3_vc = tvc[:8] + [tvc[12], tvc[13], tvc[14], tvc[14], "g'2 r4"]
    a3_md = tmd[:8] + [tmd[12], tmd[13], tmd[14], tmd[14], "r4 <d, b,>2"]
    a3_mi = MI_T3 + [tmi[12], tmi[13], tmi[14], "d,4-. r4 d-.", "g,2."]
    a3 = S("A3b", a3_vc, a3_md, a3_mi, arm_a1[:8] + ["V6", "IV6", "V7", "V7", "CAP:I"], ton="sol mayor", cad="CAP",
           tension=4, clave_md="bass",
           funcion="reexposición, 8 + 5: el antecedente con el bajo nuevo (nota en el t. 3, la línea se oye); el "
                   "consecuente se comprime (entra por la cima, c. 13–15 del tema) y se atasca: la cadencia repite su "
                   "compás antes de cerrar en 1̂",
           din={0: "\\p", 9: "\\<", 12: "\\mf"}, vc_din={0: "\\p"},
           textura="como A1, con el bajo en t. 1 y t. 3 (otra capa bajo la misma melodía)", dinamica="p → mf",
           bajo=dict(salida="sol2", meta="sol2", grave="mi2", tipo="grados",
                     duo="la línea de A1 con nota de paso u 8.ª en el t. 3: el bajo dialoga con el péndulo del canto"))
    t1 = sec_v2("T1", 16)
    t2 = sec_v2("T2", 16, list(range(8)) + [12, 13, 14, 15],
                funcion="el tema del trío en el piano (vc pizz.), con el consecuente comprimido a 4 c. (8 + 4)")
    rt2 = sec_v2("RT2", 8)
    ap = sec_v2("Aprima", 16)
    coda = sec_v2("Coda", 24, [0, 1, 2, 3, 6, 7] + list(range(8, 24)),
                  funcion="coda: el trío en Sol (6 c., antes 8) sobre el tic; ♭III; la cabeza del tema y la cadencia")
    if hueco:
        ap.md = [x if i in range(6) or i in range(8, 14) else md_tema_hueco([x])[0] for i, x in enumerate(ap.md)]
    secs = [a1, a1c, a2b, b1, b2x, rtc, a3, t1, t2, rt2, ap, coda]
    if v == "b":
        return secs
    # c: también A3 cambia de portador y A' se rearmoniza (bajo que baja por grados)
    a3.md = [x for x in a3_vc[:8]] + a3.md[8:]
    a3.vc = CONTRA_VC_A + a3.vc[8:]
    a3.canta_piano = range(8)
    a3.melodia = "piano-der"
    a3.clave_md = "treble"
    a3.funcion += "; el antecedente lo canta el piano una 8.ª arriba, con el vc en notas largas"
    ap.mi = ["g,4-. r2", "fis,4-. r2", "e,4-. r2", "d,4-. r2", "c4-. r2", "b,4-. r2", "a,4-. r4 a-.", "d2."] + ap.mi[8:]
    ap.armonia = ["I", "viio7/V", "vi", "V", "ii6", "I6", "ii", "SC:V"] + ap.armonia[8:]
    ap.funcion += "; el antecedente rearmonizado: el bajo baja por grados Sol–Re bajo la misma melodía"
    return secs


CONTRA_VC_A = ["d'2.", "e'2.", "e'2.", "fis'2.", "d'2.", "d'2.", "cis'2.", "d'2."]


# ------------------------------------------------------------------------- ensamblado
def ensamblar(secs, ruta, particella=False, titulo="Scherzo del reloj"):
    inicio = []
    c = 1
    for s in secs:
        inicio.append(c)
        c += len(s)
    total = c - 1
    out = [f'''\\version "2.24.4"
\\include "compositor.ly"

% ============================================================================
% {titulo}, para violonchelo y piano. Método 2.1 (generado por candidatos/gen_v3.py).
% ============================================================================

\\header {{
  title = "{titulo}"
  subtitle = "{'particella: el dúo de toda la obra' if particella else 'para violonchelo y piano'}"
  composer = "Compositor"
  tagline = ##f
}}

\\paper {{ #(set-paper-size "a4") }}

global = {{
  \\key g \\major
  \\time 3/4
}}
''']
    m = ["marcas = {", '  \\tempo "Allegro vivace" 2. = 76']
    for s, ini in zip(secs, inicio):
        n = len(s)
        if s.sid.startswith("T1"):
            m.append('  \\bar "||" \\mark \\markup \\box "Trio"')
        elif s.sid.startswith("Aprima"):
            m.append('  \\bar "||" \\mark \\markup \\box "Scherzo"')
        else:
            m.append("  \\mark \\default")
        ferm = s.fermata
        if s.sid == "RT" and ferm is None:
            ferm = 7
        if s.sid == "Coda":
            ferm = len(s) - 9 - 1
        if ferm is not None:
            if ferm:
                m.append(f"  s2.*{ferm} |                      % c. {ini}   {s.sid} (c. {ini}–{ini + n - 1})")
            m.append(f"  \\tempoOculto 60 s2.\\fermata |  % c. {ini + ferm}")
            m.append("  \\tempoOculto 228")
            resto = n - ferm - 1
            if s.sid == "Coda":
                m.append(f"  s2.*{resto - 2} |                       % c. {ini + ferm + 1}")
                m.append(f"  \\tempoOculto 190 s2 \\tempoOculto 150 s4 |  % c. {total - 1}")
                m.append(f"  \\tempoOculto 120 s2. |       % c. {total}")
            elif resto:
                m.append(f"  s2.*{resto} |")
        else:
            m.append(f"  s2.*{n} |                      % c. {ini}   {s.sid} (c. {ini}–{ini + n - 1})")
    m.append('  \\bar "|."')
    m.append("}")
    out.append("\n".join(m) + "\n")

    def var(nombre, ref, compases, ini, clave=None, ton=None, din=None, txt=None, extra=None):
        L = [f"{nombre} = \\fixed {ref} {{"]
        pre = []
        if ton:
            pre.append(f"\\key {ton} \\major")
        if clave:
            pre.append(f"\\clef {clave}")
        if pre:
            L.append("  " + " ".join(pre))
        for i, c in enumerate(compases):
            t = c
            if din and i in din:
                t = G.poner_din(t, din[i])
            if txt and i in txt:
                t = G.poner_din(t, txt[i])
            if extra:
                t = extra(i, t)
            L.append(f"  {t} |  % c. {ini + i}")
        L.append("}")
        return "\n".join(L) + "\n"

    nombres = []
    tonos = {"sol mayor": "g", "do mayor": "c"}
    tono_actual = "g"
    for k, (s, ini) in enumerate(zip(secs, inicio)):
        alias = re.sub(r"[^A-Za-z]", "", s.sid.replace("1", "uno").replace("2", "dos").replace("3", "tres")) + "X" * k
        vcn, mdn, min_ = "cello" + alias, "pianoDer" + alias, "pianoIzq" + alias
        nombres.append((vcn, mdn, min_))
        # armadura: el trío en Do; vuelve a Sol después
        ton = None
        want = "c" if s.sid.startswith("T") else "g"
        if want != tono_actual:
            ton = want
            tono_actual = want

        def ex_vc(i, t, s=s):
            if s.sid.startswith("T2") and i == 0:
                t = "\\pizz " + t
            if s.sid.startswith("RT2") and i == 0:
                t = "\\arco \"cello\" " + t
            return t

        def ex_md(i, t, s=s):
            if i in s.clave_fin:
                t = t + " \\clef " + s.clave_fin[i]
            return t
        vtxt = dict(s.vc_txt)
        if k == 0:
            vtxt[0] = "^\\markup \\italic \"leggiero\""
        if s.sid == "Coda":
            n = len(s)
            vtxt = {n - 9: "^\\markup \\italic \"a tempo\"", n - 2: "^\\markup \\italic \"poco rit.\""}
        if particella:
            md_p = []
            for i, x in enumerate(s.md):
                canta = s.sid.startswith("B1") or s.sid.startswith("T2") or i in s.canta_piano or \
                    (s.sid == "Coda" and i < len(s) - 16)
                md_p.append(x if canta else ("R2." + "\\fermata" if "fermata" in x else "R2."))

            def grave(c):
                return re.sub(r"<([a-g][a-z]*[',]*)[^>]*>", lambda mm: mm.group(1), c)
            out.append(var(vcn, "c", s.vc, ini, clave=s.clave_vc, ton=ton, din=s.vc_din, txt=vtxt, extra=ex_vc))
            out.append(var(mdn, "c'", md_p, ini, clave="treble", ton=ton))
            out.append(var(min_, "c", [grave(x) for x in s.mi], ini, ton=ton))
        else:
            out.append(var(vcn, "c", s.vc, ini, clave=s.clave_vc, ton=ton, din=s.vc_din, txt=vtxt, extra=ex_vc))
            out.append(var(mdn, "c'", s.md, ini, clave=s.clave_md, ton=ton, extra=ex_md))
            out.append(var(min_, "c", s.mi, ini, ton=ton))
    out.append("cello = { \\clef bass \\global " + " ".join("\\" + a for a, _, _ in nombres) + " }\n")
    out.append("pianoDer = { \\clef bass \\global " + " ".join("\\" + b for _, b, _ in nombres) + " }\n")
    out.append("pianoIzq = { \\clef bass \\global " + " ".join("\\" + c for _, _, c in nombres) + " }\n")
    d = ["pianoDin = {"]
    for s, ini in zip(secs, inicio):
        for i in range(len(s)):
            x = "s2." + s.din.get(i, "")
            d.append(f"  {x} |  % c. {ini + i}")
    d.append("}")
    out.append("\n".join(d) + "\n")
    p = ["pianoPedal = {"]
    on = False
    for s, ini in zip(secs, inicio):
        for i in range(len(s)):
            x = "s2."
            pedal = s.sid.startswith("T") or (s.sid == "Coda" and i < len(s) - 16)
            if pedal:
                x = "s2.\\sustainOff\\sustainOn" if on else "s2.\\sustainOn"
                on = True
            elif on:
                x = "s2.\\sustainOff"
                on = False
            p.append(f"  {x} |  % c. {ini + i}")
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
    return inicio, total


def escribir_plan(secs, inicio, total, ruta, base_plan, titulo_extra=""):
    """El plan de la variante: [obra], [concepto], [motivo], [climax] y [[licencias]] de la v2, con las secciones nuevas."""
    import tomllib
    txt = Path(base_plan).read_text(encoding="utf-8")
    plan = tomllib.loads(txt)
    cab = txt.split("[[secciones]]")[0]
    cab = re.sub(r"compases_totales = \d+", f"compases_totales = {total}", cab)
    clim = next(ini + len(s) - 14 for s, ini in zip(secs, inicio) if s.sid == "Coda")
    cab = re.sub(r"(\[climax\]\ncompas = )\d+", rf"\g<1>{clim}", cab)
    cab = cab.replace('version_metodo = 2', 'version_metodo = 2  # 2.1: docs/investigacion/metodo-2-1.md')
    L = [cab.rstrip() + "\n"]

    def q(x):
        return '"' + str(x).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'
    for s, ini in zip(secs, inicio):
        L.append("[[secciones]]")
        L.append(f"id = {q(s.sid)}")
        L.append(f"funcion = {q(s.funcion)}")
        L.append(f"inicio = {ini}")
        L.append(f"fin = {ini + len(s) - 1}")
        L.append(f"tonalidad = {q(s.ton)}")
        L.append(f"cadencia_final = {q(s.cad)}")
        L.append(f"tension = {s.tension}")
        L.append(f"armonia = {q(' | '.join(s.armonia))}")
        L.append(f"melodia = {q(s.melodia)}")
        L.append(f"textura = {q(s.textura or '—')}")
        L.append(f"dinamica = {q(s.dinamica or '—')}")
        L.append("")
        if s.bajo:
            L.append("[secciones.bajo]")
            for k, v in s.bajo.items():
                if k == "repite_de":
                    continue
                L.append(f"{k} = {q(v)}")
            L.append("")
    # licencias: se renumeran por proporción a los compases nuevos (el compás de referencia de cada una)
    for lic in plan.get("licencias", []):
        L.append("[[licencias]]")
        c = lic["compas"]
        if c == 139:
            c = clim
        elif c == 113:
            c = next(ini for s, ini in zip(secs, inicio) if s.sid == "Aprima")
        elif c == 74:
            c = next(ini for s, ini in zip(secs, inicio) if s.sid == "T1") + 1
        L.append(f"compas = {c}")
        L.append(f"regla = {q(lic['regla'])}")
        L.append(f"justificacion = {q(lic['justificacion'])}")
        L.append("")
    Path(ruta).write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--variante", default="b")
    ap.add_argument("--v3", action="store_true")
    ap.add_argument("--particella", action="store_true")
    ap.add_argument("--salida", required=True)
    ap.add_argument("--plan")
    a = ap.parse_args()
    secs = variante("c" if a.v3 else a.variante)
    for s in secs:
        assert all(isinstance(x, str) for x in s.vc + s.md + s.mi), s.sid
    ini, total = ensamblar(secs, a.salida, particella=a.particella)
    if a.plan:
        escribir_plan(secs, ini, total, a.plan, AQUI.parent / "plan.toml")
    print("escrito", a.salida, "compases", total, "secciones", [(s.sid, i, len(s)) for s, i in zip(secs, ini)])
