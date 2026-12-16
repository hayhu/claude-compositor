# -*- coding: utf-8 -*-
"""Constructor mínimo de .ly para el Vals del último baile (violín y piano).

Una obra es una lista de secciones; cada sección, una lista de compases. Cada compás es un dict:
  v  violín (\\fixed c'), d  m.d. (\\fixed c'), i  m.i. (\\fixed c), p  dinámica del piano (p. ej. "\\\\p"),
  ped  pedal ("" | "on" | "onoff" | "off"), m  texto en `marcas` para ese compás (antes del s2.),
  t  tempo oculto para ese compás (entero, negras) o lista [(dur, tempo), ...].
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
  \time 3/4
}}
'''


def _var(nombre, ref, cuerpo):
    return f"{nombre} = \\fixed {ref} {{\n{cuerpo}}}\n\n"


def construir(secciones, titulo, subtitulo="para violín y piano", tempo_txt="Tempo di valse, con fuoco",
              tempo=144, compositor="Compositor", comentario="", key0="c \\minor", solo_bajo=False):
    n = 1
    marcas = [f'  \\tempo "{tempo_txt}" 4 = {tempo}\n']
    vars_v, vars_d, vars_i = [], [], []
    din, ped = [], []
    letras = "abcdefghijklmnopqrstuvwxyz"
    for si, s in enumerate(secciones):
        sid = s["id"]
        vn = "".join(ch for ch in sid if ch.isalnum())
        suf = "".join(letras[int(ch)] if ch.isdigit() else ch for ch in vn)
        key = s.get("key")
        kv = f"  \\key {key}\n" if key else ""
        if si > 0:
            marcas.append(f'  \\bar "{s.get("barra", "||")}"\n' if s.get("barra", "||") else "")
        marcas.append(f'  \\mark \\markup \\box "{s.get("rotulo", sid)}"\n' if s.get("rotulo", True) else "")
        cv, cd, ci = [kv], [kv], [kv]
        if s.get("clave_d"):
            cd.append(f"  \\clef {s['clave_d']}\n")
        for b in s["bars"]:
            com = f"% c. {n}"
            cv.append(f"  {b['v']} |  {com}\n")
            d = b.get("d", "R2.")
            if solo_bajo and not b.get("d_melodia"):
                d = "R2."
            cd.append(f"  {d} |  {com}\n")
            i = b.get("ib", b["i"]) if solo_bajo else b["i"]
            ci.append(f"  {i} |  {com}\n")
            mk = b.get("m", "")
            t = b.get("t")
            if t is None:
                marcas.append(f"  {mk}s2. |  {com}\n")
            elif isinstance(t, int):
                marcas.append(f"  {mk}\\tempoOculto {t} s2. |  {com}\n")
            else:
                partes = " ".join(f"\\tempoOculto {tt} s{dd}" for dd, tt in t)
                marcas.append(f"  {mk}{partes} |  {com}\n")
            pd = b.get("p", "")
            din.append(f"  s2.{pd} |  {com}\n" if "s" not in pd[:1] else f"  {pd} |  {com}\n")
            pe = b.get("ped", "")
            pm = {"": "s2.", "on": "s2.\\sustainOn", "onoff": "s2.\\sustainOff\\sustainOn", "off": "s2.\\sustainOff",
                  "on2": "s2\\sustainOn s4\\sustainOff"}.get(pe, pe)
            ped.append(f"  {pm} |  {com}\n")
            n += 1
        vars_v.append(_var(f"violin{suf}", "c'", "".join(cv)))
        vars_d.append(_var(f"pianoDer{suf}", "c'", "".join(cd)))
        vars_i.append(_var(f"pianoIzq{suf}", "c", "".join(ci)))
        s["_var"] = suf
    marcas.append('  \\bar "|."\n')
    out = [CAB.format(titulo=titulo, subtitulo=subtitulo, compositor=compositor, comentario=comentario, key0=key0)]
    out.append("marcas = {\n" + "".join(marcas) + "}\n\n")
    out += vars_v
    out.append("violin = { \\global " + " ".join(f"\\violin{s['_var']}" for s in secciones) + " }\n\n")
    out += vars_d
    out.append("pianoDer = { \\clef treble \\global " + " ".join(f"\\pianoDer{s['_var']}" for s in secciones) + " }\n\n")
    out += vars_i
    out.append("pianoIzq = { \\clef bass \\global " + " ".join(f"\\pianoIzq{s['_var']}" for s in secciones) + " }\n\n")
    out.append("pianoDin = {\n" + "".join(din) + "}\n\n")
    out.append("pianoPedal = {\n" + "".join(ped) + "}\n\n")
    out.append(r'''partitura = <<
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

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin \pianoPedal >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin \pianoPedal >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
''')
    return "".join(out), n - 1


def escribir(path, secciones, titulo, **kw):
    txt, n = construir(secciones, titulo, **kw)
    Path(path).write_text(txt, encoding="utf-8")
    return n


def W(bajo, acorde, fig="vals"):
    """Figura de vals en la m.i.: bajo en el 1 y acorde en 2 y 3 (o variantes)."""
    if fig == "vals":
        return f"{bajo}4 {acorde}4-. q-."
    if fig == "vals3":  # el 3.er tiempo calla
        return f"{bajo}4 {acorde}4-. r4"
    if fig == "anticipa":  # 3.er tiempo: silencio de corchea y la corchea anticipa el bajo siguiente
        return f"{bajo}4 {acorde}4-. r8 {acorde}8-."
    if fig == "tenido":
        return f"{bajo}2. "
    raise ValueError(fig)
