"""Prueba de potencial de desarrollo de un tema (F5, método 2.1).

    python -I docs/investigacion/metodo-2-1/potencial.py montar     # kit a ciegas → potencial/kit-orden1.md, kit-orden2.md, clave.b64
    python -I docs/investigacion/metodo-2-1/potencial.py medir      # medidas → datos/potencial-medidas.json
    python -I docs/investigacion/metodo-2-1/potencial.py revelar    # juicios (potencial/respuestas/*.md) + medidas → datos/potencial.json

Para cada tema (los 8 primeros compases con melodía) se derivan tres transformaciones de 8 compases, sin
intervención del compositor:
  F  fragmentación: cabeza (c. 1–2) · cabeza un grado abajo · c. 1 dos grados abajo · c. 1 tres abajo ·
     medio c. 1 ×2, cuatro y cinco grados abajo · tónica larga;
  S  secuencia: cabeza · cabeza un grado arriba · cabeza dos grados arriba · c. 7–8 del tema;
  M  modo y registro: el tema entero en el modo contrario, una 8.ª arriba o abajo.
Todo, transportado a do mayor o la menor (para no delatar la obra). El juez puntúa cada transformación
(reconocible, interesante) y el tema (potencial), y ordena los 12.
"""
from __future__ import annotations

import base64
import json
import random
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(AQUI))
sys.stdout.reconfigure(encoding="utf-8")
import capas_m21 as capas  # noqa: E402

OBRA = "obras/2026-12-15-scherzo-del-reloj"
DESDE = {"tarantela": 5, "humoresque": 3}   # compás donde empieza el tema (tras la introducción)
TEMAS = [
    # id, fuente (id o ly), melodía, tónica (pc), mayor, compás (negras por compás), grupo
    ("op18-4-3", "beethoven-op18-4-3", None, 0, False, 3, "maestro"),
    ("k421-3", "mozart-k421-3", None, 2, False, 3, "maestro"),
    ("op49-1-2", "beethoven-op49-1-2", None, 7, True, 3, "maestro"),
    ("op2-1-3", "beethoven-op2-1-3", None, 5, False, 3, "maestro"),
    ("op69", "beethoven-op69-scherzo", None, 9, False, 3, "maestro"),
    ("op37-8", "chaikovski-op37-8", None, 11, False, 3, "maestro"),
    ("scherzo-c", f"{OBRA}/candidatos/tema-c.ly", ["cello"], 7, True, 3, "nuestra"),
    ("scherzo-b", f"{OBRA}/candidatos/tema-b.ly", ["cello"], 7, True, 3, "nuestra"),
    ("scherzo-d", f"{OBRA}/candidatos/tema-d.ly", ["cello"], 7, True, 3, "nuestra"),
    ("rondo", "rondo-brillante", None, 9, True, 2, "nuestra"),
    ("tarantela", "tarantela-en-mi", None, 4, False, 3, "nuestra"),
    ("humoresque", "humoresque-en-fa", None, 5, True, 2, "nuestra"),
]
NOMBRES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
MAYOR = [0, 2, 4, 5, 7, 9, 11]
MENOR = [0, 2, 3, 5, 7, 8, 11]  # armónica: la sensible se queda


def nombre(m):
    return f"{NOMBRES[m % 12]}{m // 12 - 1}"


def extraer(fuente, mel, desde=None):
    if fuente.endswith(".ly"):
        p = capas.Pieza(str(RAIZ / fuente), mel=mel, bajo=["piano-izq"], pulso="2.")
    else:
        p = capas.Pieza(fuente)
    cs = [c for c in p.compases if p.mel(c) and (desde is None or c >= desde)]
    c0 = cs[0]
    i0 = p.compases.index(c0)
    anacrusa = []
    if i0 + 1 < len(p.compases) and p.largo[c0] < p.largo[p.compases[i0 + 1]] - 1e-6:
        anacrusa = [(a / 12, d / 12, m) for a, d, m in p.mel(c0) if d > 0 and a >= 0]
        i0 += 1
        c0 = p.compases[i0]
    compases = []
    for c in p.compases[i0:i0 + 8]:
        compases.append([(a / 12, d / 12, m) for a, d, m in p.mel(c) if d > 0 and a >= 0])   # en negras
    from collections import Counter as _C
    largo = _C(round(p.largo[c], 6) for c in p.compases[i0:i0 + 8]).most_common(1)[0][0] * 4
    extraer.anacrusa = anacrusa
    return compases, largo


# --------------------------------------------------------------------------- transformaciones
def grado(m, ton, escala):
    """(octava·7 + grado, desvío cromático) de una altura."""
    rel = (m - ton)
    octv, pc = divmod(rel, 12)
    mejor = min(range(7), key=lambda g: (abs(pc - escala[g]), escala[g] > pc))
    return octv * 7 + mejor, pc - escala[mejor]


def altura(g, desv, ton, escala):
    octv, gg = divmod(g, 7)
    return ton + octv * 12 + escala[gg] + desv


def mover(compas, pasos, ton, escala, escala_dest=None):
    out = []
    for a, d, m in compas:
        g, dv = grado(m, ton, escala)
        out.append((a, d, altura(g + pasos, dv, ton, escala_dest or escala)))
    return out


def mitad(compas, largo):
    return [(a, min(d, largo / 2 - a), m) for a, d, m in compas if a < largo / 2]


def transformaciones(compases, largo, ton, mayor):
    esc = MAYOR if mayor else MENOR
    b1, b2 = compases[0], compases[1]
    m1 = mitad(b1, largo)
    medio = [(a + largo / 2, d, m) for a, d, m in mitad(b1, largo)]
    fr = [b1, b2, mover(b1, -1, ton, esc), mover(b2, -1, ton, esc), mover(b1, -2, ton, esc), mover(b1, -3, ton, esc),
          mover(m1, -4, ton, esc) + mover(medio, -5, ton, esc)]
    final = ton + 12 * ((statistics.mean(m for c in compases for _, _, m in c) - ton) // 12)
    fr.append([(0.0, largo, int(final))])
    sq = [b1, b2, mover(b1, 1, ton, esc), mover(b2, 1, ton, esc), mover(b1, 2, ton, esc), mover(b2, 2, ton, esc)]
    sq += compases[6:8]
    otra = MENOR if mayor else MAYOR
    media = statistics.mean(m for c in compases for _, _, m in c)
    oct_ = -12 if media >= 64 else 12
    mr = [[(a, d, m + oct_) for a, d, m in mover(c, 0, ton, esc, otra)] for c in compases]
    return {"F": fr, "S": sq, "M": mr}


def texto_compases(compases, tr, largo=None):
    partes = []
    for i, c in enumerate(compases, 1):
        if not c:
            partes.append(f"c. {i}: —")
            continue
        notas = []
        t = 0.0
        for a, d, m in c:
            if a > t + 1e-6:
                notas.append(f"— {fmt(a - t)}")
            notas.append(f"{nombre(m + tr)} {fmt(d)}")
            t = a + d
        if largo and t < largo - 1e-6:
            notas.append(f"— {fmt(largo - t)}")
        partes.append(f"c. {i}: " + " · ".join(notas))
    return "\n".join(partes)


def fmt(x):
    from fractions import Fraction
    f = Fraction(x).limit_denominator(12)
    if f.denominator == 1:
        return str(f.numerator)
    ent, resto = divmod(f.numerator, f.denominator)
    fr = {(1, 2): "½", (1, 4): "¼", (3, 4): "¾", (1, 3): "⅓", (2, 3): "⅔", (1, 6): "⅙", (5, 6): "⅚",
          (1, 8): "⅛", (3, 8): "⅜"}.get((resto, f.denominator), f"{resto}/{f.denominator}")
    return (str(ent) if ent else "") + fr


def transporte(ton, mayor, compases):
    dest = 0 if mayor else 9
    media = statistics.mean(m for c in compases for _, _, m in c)
    cands = [dest - ton + 12 * k for k in range(-3, 4)]
    return min(cands, key=lambda t: abs(media + t - 67) if media > 60 else abs(media + t - 55))


def montar():
    kit = AQUI / "potencial"
    kit.mkdir(exist_ok=True)
    random.seed(20261215)
    orden = list(range(len(TEMAS)))
    random.shuffle(orden)
    letras = {}
    bloques = []
    for k, i in enumerate(orden):
        tid, fuente, mel, ton, mayor, negras, grupo = TEMAS[i]
        compases, largo = extraer(fuente, mel, DESDE.get(tid))
        trs = transformaciones(compases, largo, ton, mayor)
        tr = transporte(ton, mayor, compases)
        etiqueta = f"T{k + 1:02d}"
        letras[etiqueta] = tid
        modo = "mayor" if mayor else "menor"
        b = [f"## {etiqueta} (compás de {fmt(largo)} negras; tónica {'do' if mayor else 'la'} {modo})", "",
             "**Tema**", ""]
        if extraer.anacrusa:
            b.append("anacrusa: " + " · ".join(f"{nombre(m + tr)} {fmt(d)}" for a, d, m in extraer.anacrusa))
        b += [texto_compases(compases, tr, largo), ""]
        for clave, titulo in (("F", "F · fragmentación"), ("S", "S · secuencia"), ("M", "M · modo y registro")):
            b += [f"**{titulo}**", "", texto_compases(trs[clave], tr, largo), ""]
        bloques.append("\n".join(b))
    cab = (AQUI / "potencial" / "instrucciones.md").read_text(encoding="utf-8") if (kit / "instrucciones.md").exists() else ""
    for nombre_kit, bs in (("kit-orden1.md", bloques), ("kit-orden2.md", list(reversed(bloques)))):
        (kit / nombre_kit).write_text("# Temas y transformaciones\n\n"
                                      "Alturas absolutas (C4 = do central); tras cada nota, su duración en negras; "
                                      "«—» es un silencio.\n\n" + "\n\n".join(bs) + "\n", encoding="utf-8")
    (kit / "clave.b64").write_text(base64.b64encode(json.dumps(letras).encode()).decode(), encoding="utf-8")
    print("kit en", kit)


# --------------------------------------------------------------------------- medidas
def medidas_tema(compases, largo):
    cab = [n for c in compases[:2] for n in c]
    todas = [n for c in compases for n in c]
    alt = [m for _, _, m in cab]
    ints = [b - a for a, b in zip(alt, alt[1:])]
    durs = [round(d * 4) for _, d, _ in cab]
    silencios = 0
    t = 0.0
    for c in compases[:2]:
        t = 0.0
        for a, d, m in c:
            silencios += a > t + 1e-6
            t = a + d
    cambios = sum(1 for a, b in zip(ints, ints[1:]) if a and b and (a > 0) != (b > 0))
    alt_t = [m for _, _, m in todas]
    ints_t = [b - a for a, b in zip(alt_t, alt_t[1:])]
    return dict(
        cabeza_alturas=len(set(alt)),
        cabeza_ritmos=len(set(durs)),
        cabeza_rep_nota=round(sum(i == 0 for i in ints) / max(1, len(ints)), 3),
        cabeza_saltos=round(sum(abs(i) >= 3 for i in ints) / max(1, len(ints)), 3),
        cabeza_giros=cambios,
        cabeza_silencios=silencios,
        cabeza_ambito=max(alt) - min(alt),
        tema_rep_nota=round(sum(i == 0 for i in ints_t) / max(1, len(ints_t)), 3),
        tema_grados=round(sum(abs(i) in (1, 2) for i in ints_t) / max(1, len(ints_t)), 3),
        tema_ambito=max(alt_t) - min(alt_t),
    )


def ic_cabeza(compases, ton, mayor, largo):
    """IC medio (solo el modelo de largo plazo) de las notas de la cabeza y del tema."""
    from herramientas import expectativa as X
    ltm, _ = X.cargar_modelo()
    notas = []
    for i, c in enumerate(compases):
        for a, d, m in c:
            notas.append(X.Nota(t=(i * largo + a) / 4, dur=d / 4, midi=m))
    mel = X.Melodia(id="t", notas=notas, tonica=ton, mayor=mayor, u=largo / 4)
    preds = X.validas(X.predecir(mel, ltm, usar_stm=False))
    n_cab = sum(len(c) for c in compases[:2])
    cab = [p.ic for p in preds if p.i < n_cab]
    return round(statistics.mean(cab), 3) if cab else None, round(statistics.mean(p.ic for p in preds), 3)


def medir():
    res = {}
    for tid, fuente, mel, ton, mayor, negras, grupo in TEMAS:
        compases, largo = extraer(fuente, mel, DESDE.get(tid))
        m = medidas_tema(compases, largo)
        m["ic_cabeza"], m["ic_tema"] = ic_cabeza(compases, ton, mayor, largo)
        m["grupo"] = grupo
        res[tid] = m
        print(tid, m)
    (AQUI / "datos").mkdir(exist_ok=True)
    (AQUI / "datos" / "potencial-medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    {"montar": montar, "medir": medir}[sys.argv[1]]()
