# -*- coding: utf-8 -*-
"""Constructor mínimo de .ly (plantilla violin-piano) para candidatos y particellas de la gavota.

Cada parte es una lista de compases (cadenas LilyPond en \\fixed); el compás 0 es la anacrusa (½ compás).
Uso: from lyb import escribir; escribir(ruta, titulo, compases={...}, tempo=104)
"""
from __future__ import annotations

from pathlib import Path

BS = chr(92)

CABECERA = r'''\version "2.24.4"
\include "compositor.ly"

\header {
  title = "%(titulo)s"
  subtitle = "para violín y piano"
  composer = "m29"
  tagline = ##f
}

\paper { #(set-paper-size "a4") }

global = {
  \key d \major
  \set Score.currentBarNumber = #0
  \once \override Staff.TimeSignature.stencil =
    #(lambda (grob) (grob-interpret-markup grob (markup #:compound-meter '(4 . 4))))
  \time 2/4
}
'''


def _bloque(nombre: str, ref: str, compases: list[str], extra: str = "") -> str:
    lineas = [f"{nombre} = \\fixed {ref} {{"]
    if extra:
        lineas.append(f"  {extra}")
    n = len(compases)
    for i, c in enumerate(compases):
        fin = " |" if i < n - 1 or not c.endswith("!") else ""
        texto = c.rstrip("!")
        lineas.append(f"  {texto}{fin}".ljust(48) + f"% c. {i}")
    lineas.append("}")
    return "\n".join(lineas) + "\n"


CAMBIO = BS + "once " + BS + "omit Staff.TimeSignature " + BS + "time 4/4 "


def _c1(partes: list[str]) -> list[str]:
    """El c. 0 es un compás de 2/4 que se imprime como 4/4 (la anacrusa sin «partial», porque con ella el analizador
    da al c. 0 un inicio falso: measurePosition negativa); en el c. 1, el 4/4 sin imprimir."""
    partes = list(partes)
    partes[1] = CAMBIO + partes[1]
    return partes


def escribir(ruta: str | Path, titulo: str, violin: list[str], der: list[str], izq: list[str],
             din: list[str] | None = None, marcas: list[str] | None = None, tempo: int = 104,
             clave_der: str = "treble") -> None:
    n = len(violin)
    assert len(der) == n and len(izq) == n, (len(violin), len(der), len(izq))
    if din is None:
        din = ["s2"] + ["s1"] * (n - 1)
    if marcas is None:
        marcas = ["s2"] + ["s1"] * (n - 1)
    marcas = list(marcas)
    # el número de compás, antes del \tempo: si no, el extractor da el tempo (t = 0) al c. 1
    marcas[0] = f'\\set Score.currentBarNumber = #0 \\tempo "Allegretto" 4 = {tempo} ' + marcas[0]
    # LilyPond da al compás de la anacrusa y al primero el mismo número: c. 0 y c. 1 a mano.
    violin, der, izq, din, marcas = _c1(violin), _c1(der), _c1(izq), _c1(din), _c1(marcas)
    partes = [CABECERA % {"titulo": titulo}]
    partes.append(_bloque("marcas", "c'", marcas))
    partes.append(_bloque("violinT", "c'", violin))
    partes.append("violin = { \\global \\violinT \\bar \"|.\" }\n")
    partes.append(_bloque("pianoDerT", "c'", der))
    partes.append(f"pianoDer = {{ \\clef {clave_der} \\global \\pianoDerT }}\n")
    partes.append(_bloque("pianoIzqT", "c", izq))
    partes.append("pianoIzq = { \\clef bass \\global \\pianoIzqT }\n")
    partes.append(_bloque("pianoDin", "c'", din))
    partes.append(r'''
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
  >>
>>

audio = <<
  \new Staff = "violin" \with { midiInstrument = "violin" } << \marcas \violin >>
  \new Staff = "piano-der" \with { midiInstrument = "acoustic grand" } << \pianoDer \pianoDin >>
  \new Staff = "piano-izq" \with { midiInstrument = "acoustic grand" } << \pianoIzq \pianoDin >>
>>

\score { \partitura \layout { \numerosDeCompas } }
\score { \articulate \audio \midi { } }
''')
    Path(ruta).write_text("\n".join(partes), encoding="utf-8")
