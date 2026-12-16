"""Textos a ciegas para los jueces: la reducción de J (melodía y bajo, `bfs.texto`) y la partitura completa con
las voces separadas (el formato arreglado de `herramientas/partitura_texto.py`: cada voz suma el compás).

El texto completo de `bueno-frente-a-simple` juntaba las voces de un pentagrama y perdía silencios (el 8 % de
sus compases no sumaba). Aquí cada pentagrama se escribe con `partitura_texto.texto_pentagrama`, que infiere las
voces, rellena los huecos con silencios y parte en la barra las notas que la cruzan (con `~`).
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
for p in (str(RAIZ), str(RAIZ / "docs" / "investigacion" / "bueno-frente-a-simple")):
    if p not in sys.path:
        sys.path.insert(0, p)

import bfs  # noqa: E402
from herramientas import partitura_texto as PT  # noqa: E402

S = bfs.S
EPS = S.EPS
ETIQUETA = dict(bfs.ETIQUETA, melodia="Melodía", bajo="Bajo", violin1="Violín I", violin2="Violín II")


def cabecera_completa(letra: str, f, desplaz: int) -> list[str]:
    ton = bfs.tonalidad_txt(f.tonica + desplaz, f.mayor)
    return [f"# Partitura en texto: {letra}", "",
            f"> Tonalidad: {ton}. Compás: {bfs.compas_txt(f.L, f.u)}. Todas las notas de cada pentagrama.",
            "> Alturas absolutas (C4 = do central). Tras cada nota, su duración en negras; `[...]` es un acorde;",
            "> `—` es un silencio; `~` una nota que sigue sonando (ligada) en el compás siguiente.",
            "> ` ‖ ` separa las voces de un mismo pentagrama (de la más aguda a la más grave): cada voz suma el compás.",
            ""]


def completa(f, letra: str, desplaz: int) -> str:
    orto = S.ortografia((f.tonica + desplaz) % 12, f.mayor)
    todas = f.mel + f.armonia
    pents = sorted({n.pent for n in todas}, key=lambda x: (x.startswith("piano"), x != "piano-der", x))
    cs = list(f.compases)
    bloques = []
    if f.t0 < f.inicio[cs[0]] - EPS:
        bloques.append(("c. 0 (anacrusa)", f.t0, f.inicio[cs[0]], None))
    for i, c in enumerate(cs, 1):
        bloques.append((f"c. {i}", f.inicio[c], f.inicio[c] + f.largo[c], f.largo[c]))
    lineas = cabecera_completa(letra, f, desplaz)
    for nombre, t0, t1, largo in bloques:
        lineas.append(f"**{nombre}**")
        for pe in pents:
            evs = []
            for n in todas:
                if n.pent != pe or n.fin <= t0 + EPS or n.t >= t1 - EPS:
                    continue
                ini = max(n.t, t0)
                fin = min(n.fin, t1)
                if fin - ini <= EPS:
                    continue
                evs.append({"tipo": "nota", "pos": ini - t0, "dur": fin - ini, "midi": n.midi,
                            "nombre": S.nombre_nota(n.midi + desplaz, orto), "liga": n.fin > t1 + EPS, "voz": ""})
            if not evs:
                cuerpo = f"— {PT.negras(t1 - t0)}"
            else:
                cuerpo = PT.texto_pentagrama(evs, 0, t1 - t0)
            lineas.append(f"- {ETIQUETA.get(pe, pe)}: {cuerpo}")
        lineas.append("")
    return "\n".join(lineas)


def reducida(f, letra: str, desplaz: int) -> str:
    return bfs.texto(f, letra, desplaz, "reducida")


def comprobar_suma(texto: str, f) -> float:
    """Fracción de compases (sin anacrusa) cuyas voces suman su longitud."""
    from fractions import Fraction
    largo = Fraction(f.L * 4).limit_denominator(96)
    ok = tot = 0
    actual = None
    for linea in texto.splitlines():
        if linea.startswith("**c. ") and "anacrusa" not in linea:
            actual = True
        elif linea.startswith("**"):
            actual = None
        elif actual and linea.startswith("- ") and ": " in linea:
            cuerpo = linea.split(": ", 1)[1]
            tot += 1
            ok += all(abs(x - largo) < Fraction(1, 48) for x in PT.duracion_texto(cuerpo))
    return ok / tot if tot else 1.0
