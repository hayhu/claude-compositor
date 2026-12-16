# -*- coding: utf-8 -*-
"""Eventos (tiempo, duración, nota × instrumento) de una partitura, en el formato del Anticipatory Music Transformer.

Las notas de todos los pentagramas salen del medidor de estilo (`perfil_estilo.Medidor`). Los tiempos se pasan a
segundos con el tempo de negra y luego a ticks de 10 ms. Instrumento General MIDI por nombre de pentagrama: violín 40,
viola 41, violonchelo 42; el resto, piano 0. Lo lee `puntuar.py`, que corre en `tools/amt/venv`.
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(RAIZ))
from herramientas import perfil_estilo as pe  # noqa: E402

TIME_RES = 100
MAX_DUR = 1000


def instrumento(pent: str) -> int:
    p = pent.lower()
    if "cello" in p or "chelo" in p:
        return 42
    if p.startswith("viola"):
        return 41
    if "viol" in p:
        return 40
    return 0


def eventos(ly: Path, tonalidad: str, pulso: str, tempo_negra: float) -> list[list[int]]:
    m = pe.Medidor(ly, tonalidad, pulso, [], [])
    seg = 4 * 60 / tempo_negra          # segundos por redonda
    ev = []
    for pent, ns in m.notas.items():
        ins = instrumento(pent)
        for n in ns:
            t = round(TIME_RES * n.t * seg)
            d = max(1, min(MAX_DUR - 1, round(TIME_RES * n.dur * seg)))
            ev.append([t, d, ins * 128 + int(n.midi)])
    ev.sort(key=lambda x: (x[0], x[2]))
    t0 = ev[0][0] if ev else 0
    return [[t - t0, d, k] for t, d, k in ev]


def de_pieza(q: dict) -> list[list[int]]:
    return eventos(RAIZ / q["ly"], q["tonalidad"], str(q.get("pulso", "4")), float(q.get("tempo_negra") or 80))


# --------------------------------------------------------------------------- partitura en texto (partitura_texto.py)

import re  # noqa: E402
import unicodedata  # noqa: E402

_NOTA = re.compile(r"^([A-G])(#{1,2}|b{1,2}|x)?(-?\d)$")
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def _midi(tok: str) -> int:
    m = _NOTA.match(tok)
    if not m:
        raise ValueError(tok)
    alt = m.group(2) or ""
    return 12 * (int(m.group(3)) + 1) + _PC[m.group(1)] + alt.count("#") + 2 * alt.count("x") - alt.count("b")


def _dur(tok: str) -> float:
    digitos = "".join(ch for ch in tok if ch.isascii() and ch.isdigit())
    return (int(digitos) if digitos else 0) + sum(unicodedata.numeric(ch) for ch in tok if not ch.isascii())


def de_texto(ruta: Path, tempo_defecto: float = 80) -> list[list[int]]:
    """Eventos de todas las voces de una partitura en texto (negras → segundos con el primer ♩ = N)."""
    compases, tempo = {}, None
    actual = None
    for fila in ruta.read_text(encoding="utf-8").splitlines():
        f = fila.strip()
        m = re.match(r"\*\*c\. (\d+)\*\*", f)
        if m:
            actual = int(m.group(1)); compases[actual] = {}
            continue
        m = re.match(r"- ([^:]+): (.*)", f)
        if m and actual is not None:
            if m.group(1) == "Indicaciones":
                mt = re.search(r"♩ = (\d+)", m.group(2))
                if mt and tempo is None:
                    tempo = float(mt.group(1))
            else:
                compases[actual][m.group(1)] = m.group(2)
    seg = 60 / (tempo or tempo_defecto)          # segundos por negra
    abiertas: dict = {}                          # (pentagrama, voz, altura) → índice del evento ligado
    ev, t_compas = [], 0.0
    for c in sorted(compases):
        largo = 0.0
        for pent, txt in compases[c].items():
            ins = instrumento(pent)
            for v, voz in enumerate(txt.split("‖")):
                t = t_compas
                for el in [x.strip() for x in voz.split("·") if x.strip()]:
                    rep = 1
                    mm = re.search(r"×(\d+)$", el)
                    if mm:
                        rep = int(mm.group(1)); el = el[:mm.start()].strip()
                    mm = re.match(r"^(\[[^\]]*\]|—|\S+)\s+(\S+)$", el)
                    if not mm:
                        continue
                    alt, du = mm.group(1), _dur(mm.group(2))
                    toks = [] if alt.startswith("—") else (alt[1:-1].split() if alt.startswith("[") else [alt])
                    for _ in range(rep):
                        for tk in toks:
                            ligada = tk.endswith("~"); h = _midi(tk.rstrip("~"))
                            clave = (pent, v, h)
                            if clave in abiertas:          # continuación de una nota ligada
                                idx = abiertas.pop(clave)
                                ev[idx][1] += du
                                if ligada:
                                    abiertas[clave] = idx
                            else:
                                ev.append([t, du, ins * 128 + h])
                                if ligada:
                                    abiertas[clave] = len(ev) - 1
                        t += du
                largo = max(largo, t - t_compas)
        t_compas += largo
    out = [[round(TIME_RES * t * seg), max(1, min(MAX_DUR - 1, round(TIME_RES * d * seg))), k] for t, d, k in ev]
    out.sort(key=lambda x: (x[0], x[2]))
    return out


# --------------------------------------------------------------------------- MusicXML (revisiones de autor)

def de_musicxml(ruta_zip: Path, desde: int | None = None, hasta: int | None = None,
                tempo_defecto: float = 80) -> list[list[float]]:
    """Notas (inicio en negras, duración en negras, midi) de todas las partes de un MusicXML comprimido, entre los
    compases desde–hasta (números del fichero). Lectura mínima: divisions, chord, backup/forward, tie, grace."""
    import zipfile
    import xml.etree.ElementTree as ET
    with zipfile.ZipFile(ruta_zip) as z:
        nombre = next(n for n in z.namelist() if n.lower().endswith((".xml", ".musicxml")) and not n.startswith("META"))
        raiz = ET.fromstring(z.read(nombre))
    pasos = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    notas = []
    for parte in raiz.iter("part"):
        div, t_compas, abiertas = 1, 0.0, {}
        for comp in parte.iter("measure"):
            num = int(re.sub(r"\D", "", comp.get("number", "0")) or 0)
            dentro = (desde is None or num >= desde) and (hasta is None or num <= hasta)
            t, previo, largo = 0.0, 0.0, 0.0
            for el in comp:
                if el.tag == "attributes" and el.find("divisions") is not None:
                    div = float(el.find("divisions").text)
                elif el.tag == "backup":
                    t -= float(el.find("duration").text) / div
                elif el.tag == "forward":
                    t += float(el.find("duration").text) / div
                elif el.tag == "note":
                    if el.find("grace") is not None:
                        continue
                    d = float(el.find("duration").text) / div if el.find("duration") is not None else 0.0
                    inicio = previo if el.find("chord") is not None else t
                    if el.find("chord") is None:
                        previo = t; t += d
                    largo = max(largo, t)
                    p = el.find("pitch")
                    if p is None or not dentro:
                        continue
                    midi = 12 * (int(p.find("octave").text) + 1) + pasos[p.find("step").text] + \
                        int(float(p.find("alter").text)) if p.find("alter") is not None else \
                        12 * (int(p.find("octave").text) + 1) + pasos[p.find("step").text]
                    ties = {x.get("type") for x in el.findall("tie")}
                    clave = (id(parte), midi)
                    if "stop" in ties and clave in abiertas:
                        notas[abiertas[clave]][1] += d
                        if "start" not in ties:
                            abiertas.pop(clave)
                    else:
                        notas.append([t_compas + inicio, d, midi])
                        if "start" in ties:
                            abiertas[clave] = len(notas) - 1
            if dentro:
                t_compas += largo
    notas.sort(key=lambda x: (x[0], x[2]))
    return notas


def a_eventos(notas: list[list[float]], tempo: float = 80, ins: int = 0) -> list[list[int]]:
    seg = 60 / tempo
    t0 = notas[0][0] if notas else 0
    return [[round(TIME_RES * (t - t0) * seg), max(1, min(MAX_DUR - 1, round(TIME_RES * d * seg))), ins * 128 + int(h)]
            for t, d, h in notas]
