"""Ensamblador mínimo de .ly (plantilla violin-piano, convenciones del proyecto).

Cada pentagrama es una lista de secciones: (nombre, [compases]) donde cada compás es una cadena LilyPond sin «|».
Escribe un compás por línea con «|  % c. N», variables por sección y el ensamblaje de la plantilla.
"""
from __future__ import annotations

from pathlib import Path


def _var(nombre: str, fixed: str, comp: list[str], inicio: int, prefijo: str = "") -> tuple[str, int]:
    lin = [f"{nombre} = \\fixed {fixed} {{"]
    if prefijo:
        lin.append(f"  {prefijo}")
    n = inicio
    for c in comp:
        lin.append(f"  {c} |".ljust(60) + f"% c. {n}")
        n += 1
    lin.append("}")
    return "\n".join(lin) + "\n", n


def _sim(nombre: str, comp: list[str], inicio: int) -> tuple[str, int]:
    lin = [f"{nombre} = {{"]
    n = inicio
    for c in comp:
        lin.append(f"  {c} |".ljust(60) + f"% c. {n}")
        n += 1
    lin.append("}")
    return "\n".join(lin) + "\n", n


def escribir(ruta: Path, titulo: str, clave: str, compas: str, tempo: str, marcas: list[str],
             violin: list[tuple[str, list[str], str]], der: list[tuple[str, list[str], str]],
             izq: list[tuple[str, list[str], str]], din: list[str], pedal: list[str],
             subtitulo: str = "para violín y piano") -> None:
    """violin/der/izq: lista de (sufijo_seccion, compases, prefijo) ; marcas/din/pedal: un compás por elemento."""
    out = ['\\version "2.24.4"', '\\include "compositor.ly"', "",
           "\\header {", f'  title = "{titulo}"', f'  subtitle = "{subtitulo}"', '  composer = ""', "  tagline = ##f", "}",
           "", '\\paper { #(set-paper-size "a4") }', "", "global = {", f"  \\key {clave}", f"  \\time {compas}", "}", ""]
    txt, _ = _sim("marcas", [f"{tempo} {m}" if i == 0 else m for i, m in enumerate(marcas)], 1)
    out.append(txt)
    for inst, fixed, secs, vname in (("violin", "c'", violin, "violin"), ("pianoDer", "c'", der, "pianoDer"),
                                     ("pianoIzq", "c", izq, "pianoIzq")):
        n = 1
        nombres = []
        for suf, comp, pref in secs:
            v = f"{inst}{suf}"
            t, n = _var(v, fixed, comp, n, pref)
            out.append(t)
            nombres.append("\\" + v)
        if inst == "violin":
            out.append(f"violin = {{ \\global {' '.join(nombres)} }}\n")
        elif inst == "pianoDer":
            out.append(f"pianoDer = {{ \\clef treble \\global {' '.join(nombres)} }}\n")
        else:
            out.append(f"pianoIzq = {{ \\clef bass \\global {' '.join(nombres)} }}\n")
    t, _ = _sim("pianoDin", din, 1)
    out.append(t)
    t, _ = _sim("pianoPedal", pedal, 1)
    out.append(t)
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
    ruta.write_text("\n".join(out), encoding="utf-8")
