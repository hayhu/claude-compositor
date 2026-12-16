"""Constructor de .ly para los candidatos y las particellas de «La carta sin enviar» (m29, danza-compuesta).

Parte de la plantilla violin-piano (convenciones: \\fixed, un compás por línea con % c. N, pentagramas canónicos).
Uso: from lyb import obra; obra(ruta, titulo, secciones) con secciones = [(id, tonalidad, vl, md, mi, din)],
donde vl, md y mi son listas de compases (cadenas LilyPond sin la barra) y din la lista de dinámicas del piano por
compás («» = nada). La anacrusa es el compás 0 de la primera sección (\\partial 4).
"""
from __future__ import annotations

from pathlib import Path

CLAVES = {"sol menor": "g \\minor", "si bemol mayor": "bes \\major"}
DUR = {0: "s4"}   # anacrusa de dos corcheas


def _bloque(nombre: str, ref: str, compases: list[str], inicio: int, clave: str, extra: str = "") -> str:
    lineas = [f"{nombre} = \\fixed {ref} {{"]
    if clave:
        lineas.append(f"  \\key {clave}")
    if extra:
        lineas.append(f"  {extra}")
    for i, c in enumerate(compases):
        n = inicio + i
        if n == 0:
            continue          # la anacrusa va en la línea del c. 1 (el analizador la cuenta en el c. 1)
        if n == 1 and inicio == 0:
            c = f"{compases[0]} | {c}"
        lineas.append(f"  {c} |".ljust(60) + f"% c. {n}")
    lineas.append("}")
    return "\n".join(lineas)


def obra(ruta: str | Path, titulo: str, secciones: list[tuple], tempo_marcas: list[str] | None = None,
         pedal: list[str] | None = None, subtitulo: str = "para violín y piano") -> None:
    ruta = Path(ruta)
    partes = ['\\version "2.24.4"', '\\include "compositor.ly"', "",
              f'\\header {{\n  title = "{titulo}"\n  subtitle = "{subtitulo}"\n  composer = " "\n  tagline = ##f\n}}',
              "", '\\paper { #(set-paper-size "a4") }', "",
              "global = {\n  \\key g \\minor\n  \\time 6/8\n  \\partial 4\n}", ""]
    # marcas
    total = sum(len(s[2]) for s in secciones)
    if tempo_marcas is None:
        tempo_marcas = []
    m = ["marcas = {", '  \\tempo "Allegro vivace" 4. = 112']
    n = 1
    cuerpo = list(tempo_marcas)
    # tempo_marcas: lista de compases (sin el 0) con su contenido; si falta, s2.
    for c in range(1, total):
        cont = cuerpo[c - 1] if c - 1 < len(cuerpo) and cuerpo[c - 1] else "s2."
        if c == 1:
            cont = "s4 | " + cont
        m.append(f"  {cont} |".ljust(60) + f"% c. {c}")
    m.append('  \\bar "|."')
    m.append("}")
    partes.append("\n".join(m))
    partes.append("")
    nombres = {"vl": [], "md": [], "mi": []}
    inicio = 0
    previa = "sol menor"
    for (sid, ton, vl, md, mi, _din) in secciones:
        clave = CLAVES[ton] if ton != previa else ""
        previa = ton
        partes.append(_bloque(f"violin{sid}", "c'", vl, inicio, clave))
        partes.append(_bloque(f"pianoDer{sid}", "c'", md, inicio, clave))
        partes.append(_bloque(f"pianoIzq{sid}", "c", mi, inicio, clave))
        partes.append("")
        nombres["vl"].append(f"\\violin{sid}")
        nombres["md"].append(f"\\pianoDer{sid}")
        nombres["mi"].append(f"\\pianoIzq{sid}")
        inicio += len(vl)
    partes.append("violin = { \\global " + " ".join(nombres["vl"]) + " }")
    partes.append("pianoDer = { \\clef treble \\global " + " ".join(nombres["md"]) + " }")
    partes.append("pianoIzq = { \\clef bass \\global " + " ".join(nombres["mi"]) + " }")
    partes.append("")
    # dinámicas del piano
    d = ["pianoDin = {"]
    c = 1
    for (sid, ton, vl, md, mi, din) in secciones:
        for i in range(len(vl)):
            n = sum(len(s[2]) for s in secciones[: secciones.index((sid, ton, vl, md, mi, din))]) + i
            if n == 0:
                continue
            txt = din[i] if din and i < len(din) and din[i] else "s2."
            if n == 1:
                txt = "s4 | " + txt
            d.append(f"  {txt} |".ljust(60) + f"% c. {n}")
    d.append("}")
    partes.append("\n".join(d))
    p = ["pianoPedal = {"]
    for c in range(1, total):
        cont = pedal[c - 1] if pedal and c - 1 < len(pedal) and pedal[c - 1] else "s2."
        if c == 1:
            cont = "s4 | " + cont
        p.append(f"  {cont} |".ljust(60) + f"% c. {c}")
    p.append("}")
    partes.append("\n".join(p))
    partes.append(ENSAMBLAJE)
    ruta.write_text("\n".join(partes) + "\n", encoding="utf-8")


ENSAMBLAJE = r'''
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
