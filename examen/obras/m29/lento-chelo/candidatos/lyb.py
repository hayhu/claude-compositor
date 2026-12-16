# -*- coding: utf-8 -*-
"""Constructor mínimo de .ly (violonchelo y piano, 6/8) para los candidatos, las particellas y la obra m29.

Una obra es una lista de secciones (dict): id, bars y opcionales key ("d \\minor"), rotulo (texto de la marca o
False), barra ("||"), clave_v / clave_d / clave_i al empezar la sección.
Cada compás (dict): v violonchelo (\\fixed c), d m.d. (\\fixed c'), i m.i. (\\fixed c), p dinámica del piano
(cadena tras s2., o una cadena que empieza por «s» que sustituye al compás entero), ped pedal, m texto de marcas
antes del silencio, t tempo oculto en negras (int) o lista [(duración, tempo), ...].
"""
from pathlib import Path

CAB = r'''\version "2.24.4"
\include "compositor.ly"

%% {comentario}

\header {{
  title = "{titulo}"
  subtitle = "para violonchelo y piano"
  composer = "Claude (skill compositor, m29)"
  tagline = ##f
}}

\paper {{ #(set-paper-size "a4") }}

global = {{
  \key d \minor
  \time 6/8
}}
'''

PED = {"": "s2.", "on": "s2.\\sustainOn", "onoff": "s2.\\sustainOff\\sustainOn", "off": "s2.\\sustainOff",
       "medio": "s4.\\sustainOff\\sustainOn s4.\\sustainOff\\sustainOn",
       "medio1": "s4.\\sustainOn s4.\\sustainOff\\sustainOn"}

PIE = r'''partitura = <<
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
'''


def _nombre(sid):
    letras = "abcdefghij"
    return "".join(letras[int(c)] if c.isdigit() else c for c in sid if c.isalnum())


def construir(secciones, titulo, tempo_txt="Lento cantabile", tempo=50, comentario="", sin_marcas=False):
    n = 1
    marcas = [f'  \\tempo "{tempo_txt}" 4. = {tempo}\n']
    vv, vd, vi, din, ped = [], [], [], [], []
    for k, s in enumerate(secciones):
        suf = _nombre(s["id"])
        s["_suf"] = suf
        kv = f"  \\key {s['key']}\n" if s.get("key") else ""
        if k > 0 and not sin_marcas and s.get("barra", "||"):
            marcas.append(f'  \\bar "{s.get("barra", "||")}"\n')
        if s.get("rotulo", True) and not sin_marcas:
            rot = s["rotulo"] if isinstance(s.get("rotulo"), str) else s["id"]
            marcas.append(f'  \\mark \\markup \\box "{rot}"\n')
        cv, cd, ci = [kv], [kv], [kv]
        for clave, lista in (("clave_v", cv), ("clave_d", cd), ("clave_i", ci)):
            if s.get(clave):
                lista.append(f"  \\clef {s[clave]}\n")
        for b in s["bars"]:
            com = f"% c. {n}"
            cv.append(f"  {b.get('v', 'R2.')} |  {com}\n")
            cd.append(f"  {b.get('d', 'R2.')} |  {com}\n")
            ci.append(f"  {b.get('i', 'R2.')} |  {com}\n")
            t = b.get("t")
            mk = b.get("m", "")
            if t is None:
                marcas.append(f"  {mk}s2. |  {com}\n")
            elif isinstance(t, int):
                marcas.append(f"  {mk}\\tempoOculto {t} s2. |  {com}\n")
            else:
                marcas.append("  " + mk + " ".join(f"\\tempoOculto {tt} s{dd}" for dd, tt in t) + f" |  {com}\n")
            pd = b.get("p", "")
            din.append(f"  {pd} |  {com}\n" if pd.startswith("s") else f"  s2.{pd} |  {com}\n")
            pe = b.get("ped", "")
            ped.append(f"  {PED.get(pe, pe)} |  {com}\n")
            n += 1
        vv.append(f"cello{suf} = \\fixed c {{\n{''.join(cv)}}}\n\n")
        vd.append(f"pianoDer{suf} = \\fixed c' {{\n{''.join(cd)}}}\n\n")
        vi.append(f"pianoIzq{suf} = \\fixed c {{\n{''.join(ci)}}}\n\n")
    marcas.append('  \\bar "|."\n')
    out = [CAB.format(titulo=titulo, comentario=comentario), "marcas = {\n" + "".join(marcas) + "}\n\n"]
    out += vv
    out.append("cello = { \\clef bass \\global " + " ".join(f"\\cello{s['_suf']}" for s in secciones) + " }\n\n")
    out += vd
    out.append("pianoDer = { \\clef treble \\global " + " ".join(f"\\pianoDer{s['_suf']}" for s in secciones) + " }\n\n")
    out += vi
    out.append("pianoIzq = { \\clef bass \\global " + " ".join(f"\\pianoIzq{s['_suf']}" for s in secciones) + " }\n\n")
    out.append("pianoDin = {\n" + "".join(din) + "}\n\n")
    out.append("pianoPedal = {\n" + "".join(ped) + "}\n\n")
    out.append(PIE)
    return "".join(out)


def escribir(ruta, texto):
    Path(ruta).write_text(texto, encoding="utf-8")
    print("escrito", ruta)
