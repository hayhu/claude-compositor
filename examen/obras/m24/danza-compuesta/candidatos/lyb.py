# -*- coding: utf-8 -*-
"""Constructor mínimo de .ly (violín y piano) para las obras del examen m24.

Una obra es una lista de secciones; cada sección, una lista de compases. Cada compás es un dict:
  v   violín (\\fixed c')            d   m.d. (\\fixed c')            i   m.i. (\\fixed c)
  b   bajo de la particella (m.i.; si falta, i)      pd  m.d. de la particella (si falta, silencio)
  p   dinámica del piano («\\p», o una línea completa de silencios con dinámicas: «s4\\p s2.»)
  ped pedal («», «on», «onoff», «off» o una línea completa)
  m   texto que va en `marcas` antes del silencio del compás          t   tempo oculto (negras)
El compás 0 es la anacrusa (si `anacrusa` no es None). Las secciones pueden llevar `key` (p. ej. «bes \\major»),
`rotulo` (marca de ensayo; False para no poner) y `barra` (antes de la sección).
"""
from pathlib import Path

CAB = r'''\version "2.24.4"
\include "compositor.ly"

%% {comentario}

\header {{
  title = "{titulo}"
  subtitle = "{subtitulo}"
  composer = "{compositor}"
  tagline = ##f
}}

\paper {{ #(set-paper-size "a4") }}

global = {{
  \key {key0}
  \time {compas}
{partial}}}
'''

ENSAMBLAJE = r'''partitura = <<
  \new Staff = "violin" \with {
    instrumentName = "Violín"
    shortInstrumentName = "Vl."
    midiInstrument = "violin"
  } << \marcas \violin >>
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

% En el audio, las dinámicas y el pedal del piano se aplican a las dos manos.
audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
'''


def _var(nombre, ref, cuerpo):
    return f"{nombre} = \\fixed {ref} {{\n{cuerpo}}}\n\n"


def construir(secciones, titulo, *, compas="6/8", sil="s2.", rest="R2.", anacrusa="8", tempo_txt="Allegro",
              tempo_unidad="4.", tempo=112, key0="g \\minor", subtitulo="para violín y piano",
              compositor="", comentario="", particella=False):
    n = 0 if anacrusa else 1
    partial = f"  \\partial {anacrusa}\n" if anacrusa else ""
    marcas = [f'  \\tempo "{tempo_txt}" {tempo_unidad} = {tempo}\n']
    vv, vd, vi = [], [], []
    din, ped = [], []
    letras = "abcdefghijklmnopqrstuvwxyz"
    nombres = []
    for si, s in enumerate(secciones):
        sid = s["id"]
        base = "".join(ch for ch in sid if ch.isalnum())
        suf = "".join(letras[int(ch)] if ch.isdigit() else ch for ch in base)
        nombres.append(suf)
        key = s.get("key")
        kv = f"  \\key {key}\n" if key else ""
        if si > 0 and s.get("barra", "||"):
            marcas.append(f'  \\bar "{s.get("barra", "||")}"\n')
        rot = s.get("rotulo", sid)
        if rot:
            marcas.append(f'  \\mark \\markup \\box "{rot}"\n')
        cv, cd, ci = [kv], [kv], [kv]
        if s.get("clave_d"):
            cd.append(f"  \\clef {s['clave_d']}\n")
        for b in s["bars"]:
            es_ana = (n == 0 and anacrusa)
            # El analizador cuenta la anacrusa dentro del c. 1 (LilyPond no numera el compás incompleto).
            com = "% c. 1 (anacrusa)" if es_ana else f"% c. {n}"
            r_bar = f"r{anacrusa}" if es_ana else rest
            s_bar = f"s{anacrusa}" if es_ana else sil
            cv.append(f"  {b.get('v', r_bar)} |  {com}\n")
            if particella:
                d = b.get("pd", r_bar)
                i = b.get("b", b.get("i", r_bar))
            else:
                d = b.get("d", r_bar)
                i = b.get("i", r_bar)
            cd.append(f"  {d} |  {com}\n")
            ci.append(f"  {i} |  {com}\n")
            mk = b.get("m", "")
            t = b.get("t")
            if t is None:
                marcas.append(f"  {mk}{s_bar} |  {com}\n")
            elif isinstance(t, int):
                marcas.append(f"  {mk}\\tempoOculto {t} {s_bar} |  {com}\n")
            else:
                partes = " ".join(f"\\tempoOculto {tt} s{dd}" for dd, tt in t)
                marcas.append(f"  {mk}{partes} |  {com}\n")
            pd_ = b.get("p", "")
            din.append(f"  {pd_} |  {com}\n" if pd_.startswith("s") else f"  {s_bar}{pd_} |  {com}\n")
            pe = b.get("ped", "")
            pm = {"": s_bar, "on": f"{s_bar}\\sustainOn", "onoff": f"{s_bar}\\sustainOff\\sustainOn",
                  "off": f"{s_bar}\\sustainOff"}.get(pe, pe)
            ped.append(f"  {pm} |  {com}\n")
            n += 1
        vv.append(_var(f"violin{suf}", "c'", "".join(cv)))
        vd.append(_var(f"pianoDer{suf}", "c'", "".join(cd)))
        vi.append(_var(f"pianoIzq{suf}", "c", "".join(ci)))
    marcas.append('  \\bar "|."\n')
    out = [CAB.format(titulo=titulo, subtitulo=subtitulo, compositor=compositor, comentario=comentario,
                      key0=key0, compas=compas, partial=partial)]
    out.append("marcas = {\n" + "".join(marcas) + "}\n\n")
    out += vv
    out.append("violin = { \\global " + " ".join(f"\\violin{x}" for x in nombres) + " }\n\n")
    out += vd
    out.append("pianoDer = { \\clef treble \\global " + " ".join(f"\\pianoDer{x}" for x in nombres) + " }\n\n")
    out += vi
    out.append("pianoIzq = { \\clef bass \\global " + " ".join(f"\\pianoIzq{x}" for x in nombres) + " }\n\n")
    ana_s = f"  s{anacrusa}\n" if False else ""
    out.append("pianoDin = {\n" + ana_s + "".join(din) + "}\n\n")
    out.append("pianoPedal = {\n" + "".join(ped) + "}\n\n")
    out.append(ENSAMBLAJE)
    return "".join(out), n - 1


def escribir(path, secciones, titulo, **kw):
    txt, ultimo = construir(secciones, titulo, **kw)
    Path(path).write_text(txt, encoding="utf-8")
    return ultimo


import re as _re

_NOTA = _re.compile(r"^([a-g](?:isis|eses|is|es|as|s)?)([',]*)(.*)$")


def octava(txt, n):
    """Transporta n octavas las notas de un fragmento LilyPond (en \fixed). No toca silencios ni comandos."""
    out = []
    for tok in txt.split(" "):
        pre = ""
        while tok[:1] in ("<", "(", "["):
            pre, tok = pre + tok[0], tok[1:]
        m = _NOTA.match(tok)
        if not tok or tok.startswith("\\") or not m:
            out.append(pre + tok)
            continue
        nota, marcas, resto = m.groups()
        alt = marcas.count("'") - marcas.count(",") + n
        out.append(pre + nota + ("'" * alt if alt > 0 else "," * (-alt)) + resto)
    return " ".join(out)
