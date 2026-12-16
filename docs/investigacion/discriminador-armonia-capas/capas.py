"""Carga por capas para el discriminador de armonía y capas.

`comun.py` es una copia sin cambios del de `discriminador-superficie/` (acordes estimados, fragmentos,
ortografía). Aquí se añade lo propio de este estudio:
- la melodía es la «línea de arriba con sostenido»: una nota entra en la melodía si al atacarse es la
  más aguda que suena en los pentagramas de la melodía (las voces interiores que se mueven bajo una
  nota larga de la melodía quedan en el acompañamiento);
- el acompañamiento son todas las demás notas, de todos los pentagramas;
- el bajo es la línea de abajo del acompañamiento, con el mismo criterio de sostenido.

Así la melodía del maestro y la que recibió el compositor del pastiche son idénticas nota a nota, y todo
lo que difiere está en el acompañamiento.

Se ejecuta con `python -I` (lee fuentes descargadas).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402

EPS = C.EPS
N = C.N
AQUI = Path(__file__).resolve().parent
RAIZ = C.RAIZ


def linea_sostenida(notas: list[N], alta: bool = True) -> list[N]:
    """Línea monofónica: en cada ataque, la nota extrema, salvo que siga sonando una nota anterior de
    la línea más extrema que ella (entonces el ataque es una voz interior)."""
    por_t: dict[float, list[N]] = {}
    for n in notas:
        por_t.setdefault(round(n.t, 5), []).append(n)
    linea: list[N] = []
    for t in sorted(por_t):
        g = por_t[t]
        cand = (max if alta else min)(g, key=lambda x: x.midi)
        if linea and linea[-1].fin > cand.t + EPS:
            prev = linea[-1]
            if (prev.midi > cand.midi) if alta else (prev.midi < cand.midi):
                continue
            prev.dur = cand.t - prev.t
        linea.append(N(cand.t, cand.dur, cand.midi, cand.pent))
    return [n for n in linea if n.dur > EPS]


def cargar(ly: Path, ton_txt: str, pulso: str, melodia: list[str], id_: str | None = None,
           carpeta: Path | None = None, meta: dict | None = None, excluir: list[str] | None = None) -> C.Pieza:
    from herramientas.analizar import construir_partes
    from herramientas.cifrados import tonalidad
    from herramientas.perfil_estilo import _notas_con_ligaduras, unidad_pulso
    eventos = C._eventos(ly, list(melodia), carpeta)
    notas = _notas_con_ligaduras(eventos, construir_partes(eventos))
    # el inicio de cada compás, por mayoría de sus notas y silencios (la marca de tempo de una anacrusa
    # lleva pos = 0 y daría un inicio falso)
    from collections import Counter
    votos: dict[int, Counter] = {}
    largo = {}
    for e in eventos:
        largo.setdefault(e.compas, e.long_compas)
        if e.tipo in ("nota", "silencio") and not e.gracia:
            votos.setdefault(e.compas, Counter())[round(e.t - e.pos, 5)] += 1
    inicio = {}
    for e in eventos:
        if e.compas in votos:
            inicio[e.compas] = votos[e.compas].most_common(1)[0][0]
        else:
            inicio.setdefault(e.compas, e.t - e.pos)
    nombres = list(notas)
    mel_p = [x for x in melodia if x in notas] or nombres[:1]
    mel = linea_sostenida([n for k in mel_p for n in notas[k]], alta=True)
    claves_mel = {(round(n.t, 5), n.midi, n.pent) for n in mel}
    fuera = set(excluir or [])
    acomp = [n for k, ns in notas.items() if k not in fuera for n in ns
             if (round(n.t, 5), n.midi, n.pent) not in claves_mel]
    acomp.sort(key=lambda n: (n.t, n.midi))
    bajo = linea_sostenida(acomp, alta=False)
    ton = tonalidad(ton_txt)
    return C.Pieza(id_ or ly.stem, mel, bajo, acomp, inicio, largo, ton.tonica, ton.mayor, unidad_pulso(pulso),
                   dict(meta or {}, ly=str(ly), tonalidad=ton_txt, melodia=mel_p))


def con_capas(f: C.Pieza, acomp: list[N], id_: str | None = None) -> C.Pieza:
    """La misma pieza con otro acompañamiento (para las lesiones): rehace el bajo."""
    acomp = sorted((N(n.t, n.dur, n.midi, n.pent) for n in acomp if n.dur > EPS), key=lambda n: (n.t, n.midi))
    bajo = linea_sostenida(acomp, alta=False)
    p = C.Pieza(id_ or f.id, [N(n.t, n.dur, n.midi, n.pent) for n in f.mel], bajo, acomp,
                dict(f.inicio), dict(f.largo), f.tonica, f.mayor, f.u, dict(f.meta))
    return p
