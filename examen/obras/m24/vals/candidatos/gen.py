"""Generador de .ly del vals (examen m24): ensambla compases (violín, m.d., m.i.) en la plantilla violin-piano.

Cada compás es una tupla (violin, md, mi) en \\fixed c' / \\fixed c' / \\fixed c. Las secciones llevan su
tonalidad. Uso: from gen import escribir; escribir(ruta, titulo, secciones, din, pedal, marcas).
"""
from pathlib import Path

CAB = r'''\version "2.24.4"
\include "compositor.ly"

\header {
  title = "%(titulo)s"
  subtitle = "para violín y piano"
  composer = ""
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key a \minor
  \time 3/4
}
'''

PIE = r'''
partitura = <<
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
'''


def _var(nombre, ref, compases, inicio, pre=""):
    lineas = [f"{nombre} = \\fixed {ref} {{"]
    if pre:
        lineas.append(f"  {pre}")
    for i, c in enumerate(compases):
        lineas.append(f"  {c} |".ljust(60) + f"% c. {inicio + i}")
    lineas.append("}")
    return "\n".join(lineas)


def escribir(ruta, titulo, secciones, marcas, din, pedal):
    """secciones: lista de dict(id, inicio, key (p. ej. '\\key a \\minor' o ''), compases=[(vl, md, mi)...],
    clave_md opcional)."""
    partes = [CAB % {"titulo": titulo}]
    partes.append("marcas = {\n" + marcas + "\n}\n")
    vl, md, mi = [], [], []
    for s in secciones:
        sid = s["id"].replace("′", "p")
        dig = {"1": "Uno", "2": "Dos", "3": "Tres", "4": "Cuatro"}
        sid = "".join(dig.get(ch, ch) for ch in sid if ch.isalnum())
        key = s.get("key", "")
        vs = [c[0] for c in s["compases"]]
        ds = [c[1] for c in s["compases"]]
        ms = [c[2] for c in s["compases"]]
        partes.append(_var(f"violin{sid}", "c'", vs, s["inicio"], key))
        partes.append(_var(f"pianoDer{sid}", "c'", ds, s["inicio"], key + " " + s.get("pre_md", "")))
        partes.append(_var(f"pianoIzq{sid}", "c", ms, s["inicio"], key + " " + s.get("pre_mi", "")))
        vl.append(f"\\violin{sid}")
        md.append(f"\\pianoDer{sid}")
        mi.append(f"\\pianoIzq{sid}")
    partes.append("violin = { \\global " + " ".join(vl) + " }")
    partes.append("pianoDer = { \\clef treble \\global " + " ".join(md) + " }")
    partes.append("pianoIzq = { \\clef bass \\global " + " ".join(mi) + " }")
    partes.append("pianoDin = {\n" + din + "\n}")
    partes.append("pianoPedal = {\n" + pedal + "\n}")
    partes.append(PIE)
    Path(ruta).write_text("\n\n".join(partes), encoding="utf-8")


def vals(bajo, acorde, voz=None):
    """m.i.: bajo en el 1; m.d.: acorde en el 2–3 (con la voz superior que puede moverse)."""
    mi = f"{bajo}4 r4 r4"
    if voz:
        md = voz
    else:
        md = f"r4 {acorde}4 q4"
    return md, mi
