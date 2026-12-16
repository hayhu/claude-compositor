# -*- coding: utf-8 -*-
"""Constructor mínimo de .ly para el Nocturno de las dos orillas (violonchelo y piano, 6/8).

Una obra es una lista de secciones; cada sección, un dict con `id`, `bars` y opcionales:
  key (p. ej. "fis \\minor"), clave_v (clave del violonchelo al empezar la sección), clave_d, clave_i,
  rotulo (texto de la marca de ensayo; False = sin marca), barra ("||" por defecto), tempo_txt
  (indicación impresa al empezar la sección) y tempo_imp (♩. impresa, entero).
Cada compás es un dict:
  v  violonchelo (\\fixed c), d  m.d. (\\fixed c'), i  m.i. (\\fixed c), p  dinámica del piano,
  ped  pedal ("" | "on" | "onoff" | "off" | "medio" | otra cadena literal),
  m  texto en `marcas` antes del s2., t  tempo oculto (en NEGRAS) o lista [(dur, tempo), ...].
El tempo se imprime en negras con puntillo (\\tempo 4. = N) y el \\tempoOculto va en negras (×1,5).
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
  \time 6/8
}}
'''

PED = {"": "s2.", "on": "s2.\\sustainOn", "onoff": "s2.\\sustainOff\\sustainOn", "off": "s2.\\sustainOff",
       "medio": "s4.\\sustainOff\\sustainOn s4.\\sustainOff\\sustainOn",
       "medio1": "s4.\\sustainOn s4.\\sustainOff\\sustainOn"}


def _var(nombre, ref, cuerpo):
    return f"{nombre} = \\fixed {ref} {{\n{cuerpo}}}\n\n"


def construir(secciones, titulo, subtitulo="para violonchelo y piano", tempo_txt="Lento cantabile",
              tempo=52, compositor="Claude (skill compositor)", comentario="", key0="fis \\minor",
              sin_marcas=False):
    n = 1
    marcas = [f'  \\tempo "{tempo_txt}" 4. = {tempo}\n']
    vars_v, vars_d, vars_i = [], [], []
    din, ped = [], []
    letras = "abcdefghijklmnopqrstuvwxyz"
    for si, s in enumerate(secciones):
        sid = s["id"]
        vn = "".join(ch for ch in sid if ch.isalnum())
        suf = "".join(letras[int(ch)] if ch.isdigit() else ch for ch in vn)
        key = s.get("key")
        kv = f"  \\key {key}\n" if key else ""
        if si > 0 and not sin_marcas:
            b = s.get("barra", "||")
            marcas.append(f'  \\bar "{b}"\n' if b else "")
        if s.get("rotulo", True) and not sin_marcas:
            marcas.append(f'  \\mark \\markup \\box "{s.get("rotulo") if isinstance(s.get("rotulo"), str) else sid}"\n')
        if s.get("tempo_txt") and not sin_marcas:
            imp = s.get("tempo_imp")
            if imp:
                marcas.append(f'  \\tempo "{s["tempo_txt"]}" 4. = {imp}\n')
            else:
                marcas.append(f'  \\tempo "{s["tempo_txt"]}"\n')
        cv, cd, ci = [kv], [kv], [kv]
        if s.get("clave_v"):
            cv.append(f"  \\clef {s['clave_v']}\n")
        if s.get("clave_d"):
            cd.append(f"  \\clef {s['clave_d']}\n")
        if s.get("clave_i"):
            ci.append(f"  \\clef {s['clave_i']}\n")
        for b in s["bars"]:
            com = f"% c. {n}"
            cv.append(f"  {b.get('v', 'R2.')} |  {com}\n")
            cd.append(f"  {b.get('d', 'R2.')} |  {com}\n")
            ci.append(f"  {b.get('i', 'R2.')} |  {com}\n")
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
            din.append(f"  {pd} |  {com}\n" if pd.startswith("s") else f"  s2.{pd} |  {com}\n")
            pe = b.get("ped", "")
            ped.append(f"  {PED.get(pe, pe)} |  {com}\n")
            n += 1
        vars_v.append(_var(f"cello{suf}", "c", "".join(cv)))
        vars_d.append(_var(f"pianoDer{suf}", "c'", "".join(cd)))
        vars_i.append(_var(f"pianoIzq{suf}", "c", "".join(ci)))
        s["_var"] = suf
    marcas.append('  \\bar "|."\n')
    out = [CAB.format(titulo=titulo, subtitulo=subtitulo, compositor=compositor, comentario=comentario, key0=key0)]
    out.append("marcas = {\n" + "".join(marcas) + "}\n\n")
    out += vars_v
    out.append("cello = { \\clef bass \\global " + " ".join(f"\\cello{s['_var']}" for s in secciones) + " }\n\n")
    out += vars_d
    out.append("pianoDer = { \\clef treble \\global " + " ".join(f"\\pianoDer{s['_var']}" for s in secciones) + " }\n\n")
    out += vars_i
    out.append("pianoIzq = { \\clef bass \\global " + " ".join(f"\\pianoIzq{s['_var']}" for s in secciones) + " }\n\n")
    out.append("pianoDin = {\n" + "".join(din) + "}\n\n")
    out.append("pianoPedal = {\n" + "".join(ped) + "}\n\n")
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
    return "".join(out), n - 1


def escribir(path, secciones, titulo, **kw):
    txt, n = construir(secciones, titulo, **kw)
    Path(path).write_text(txt, encoding="utf-8")
    return n


def bar(v="R2.", i="R2.", d="R2.", **kw):
    b = {"v": v, "i": i, "d": d}
    b.update(kw)
    return b


def arco(b, x, y, z):
    """Barcarola de la m.i.: el bajo y un arco que sube y baja (b x y | z y x), una figura por compás."""
    return f"<< {{ r8 {x} {y} {z} {y} {x} }} \\\\ {{ {b}2. }} >>"


def medio(b1, x1, y1, b2, x2, y2):
    """Dos medias barcarolas (dos acordes en el compás): b x y | b2 x2 y2."""
    if b1 == b2:
        return f"<< {{ r8 {x1} {y1} r8 {x2} {y2} }} \\\\ {{ {b1}2. }} >>"
    return f"<< {{ r8 {x1} {y1} r8 {x2} {y2} }} \\\\ {{ {b1}4. {b2}4. }} >>"
