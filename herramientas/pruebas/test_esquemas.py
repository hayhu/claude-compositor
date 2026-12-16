"""Pruebas del detector de esquemas de frase con bajos y melodías sintéticos (do mayor, 4/4, un
evento por blanca = un pulso estructural).

    python -m herramientas.pruebas.test_esquemas
"""

from __future__ import annotations

import random
import sys

from herramientas.esquemas import Pieza, detectar, nombre_grado, sintetica

# Alturas MIDI: do3 = 48, do4 = 60, do5 = 72.


def _esperar(nombre: str, p: Pieza, esquema: str, inicio: float = 0.0) -> str | None:
    dets = detectar(p)
    if any(d.nombre.startswith(esquema) and abs(d.t0 - inicio) < 1e-6 for d in dets):
        return None
    vistos = ", ".join(f"{d.nombre}@{d.t0:g}" for d in dets) or "nada"
    return f"{nombre}: esperaba «{esquema}» en t = {inicio:g}; detectado: {vistos}"


def romanesca() -> Pieza:
    # I – V6 – vi – I6; melodía 1–5–1–1
    return sintetica([48, 47, 45, 40], [72, 67, 72, 72], [[64, 67], [62, 67], [60, 64], [55, 60]])


def prinner() -> Pieza:
    # IV – I6 – vii°6 – I; melodía 6–5–4–3 (la–sol–fa–mi) sobre fa–mi–re–do
    return sintetica([53, 52, 50, 48], [69, 67, 65, 64], [[60], [60], [59], [55]])


def fonte() -> Pieza:
    # I | V6/5 de ii – ii | V6/5 – I; melodía 4–3 en cada par (sol–fa, fa–mi)
    return sintetica([48, 49, 50, 47, 48], [64, 67, 65, 65, 64], [[55], [64], [57], [62], [55]])


def monte() -> Pieza:
    # I | V6/5 de IV – IV | V6/5 de V – V; melodía ♭7–6, 1–7
    return sintetica([48, 52, 53, 54, 55], [67, 70, 69, 72, 71], [[64], [55, 60], [60], [57, 62], [62]])


def composta() -> Pieza:
    # I6 – IV – V (dos pulsos, 6/4 → 5/3) – I; melodía 1–2–1–7–1
    return sintetica([52, 53, 55, 55, 48], [72, 74, 72, 71, 72], [[55], [57, 60], [59, 62], [62, 65], [64, 67]])


def regla_octava() -> Pieza:
    # do re mi fa sol la si do con las sonoridades de la regla al subir
    bajo = [48, 50, 52, 53, 55, 57, 59, 60]
    interiores = [[64], [65, 67], [67], [69, 72], [71], [72], [74, 77], [76]]
    mel = [67, 71, 72, 74, 74, 77, 79, 79]
    return sintetica(bajo, mel, interiores)


def saltos_aleatorios(semilla: int) -> Pieza:
    rng = random.Random(semilla)
    bajo, x = [], 48
    for _ in range(16):
        salto = rng.choice([3, 4, 5, 6, 7, 8, 9]) * rng.choice([1, -1])
        x = x + salto if 36 <= x + salto <= 60 else x - salto
        bajo.append(x)
    escala = [60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79]
    mel = [rng.choice(escala) for _ in bajo]
    return sintetica(bajo, mel)


def main() -> int:
    fallos: list[str] = []
    for nombre, p, esquema, t in [
        ("Romanesca", romanesca(), "Romanesca", 0.0),
        ("Prinner", prinner(), "Prinner", 0.0),
        ("Fonte", fonte(), "Fonte", 0.5),
        ("Monte", monte(), "Monte", 0.5),
        ("cadencia compuesta", composta(), "Cadenza composta", 0.5),
        ("regla de la octava", regla_octava(), "Regla de la octava (sube)", 0.0),
    ]:
        f = _esperar(nombre, p, esquema, t)
        if f:
            fallos.append(f)

    # grados reales: el Prinner se informa como 4–3–2–1 / 6–5–4–3
    d = next((d for d in detectar(prinner()) if d.nombre == "Prinner"), None)
    if d:
        bajo = "–".join(nombre_grado(x, d.clave) for x in d.bajo)
        mel = "–".join(nombre_grado(x, d.clave) for x in d.mel)
        if (bajo, mel) != ("4–3–2–1", "6–5–4–3"):
            fallos.append(f"Prinner: grados {bajo} / {mel}, esperaba 4–3–2–1 / 6–5–4–3")

    # en menor, el Prinner es ♭6–5–4–♭3 sobre 4–3–2–1 (la menor: re–do–si–la)
    p = sintetica([50, 48, 47, 45], [65, 64, 62, 60], [[57], [57], [56], [52]], tonica=9, mayor=False)
    f = _esperar("Prinner en menor", p, "Prinner", 0.0)
    if f:
        fallos.append(f)

    # el mismo bajo del Prinner con una melodía que no es la suya no es un Prinner
    p = sintetica([53, 52, 50, 48], [72, 76, 71, 79], [[60], [60], [59], [55]])
    if any(d.nombre == "Prinner" for d in detectar(p)):
        fallos.append("Prinner con otra melodía: no debería detectarse")

    # caso negativo: bajos por saltos aleatorios (16 eventos, 20 semillas) no dan esquemas
    for s in range(20):
        dets = [d for d in detectar(saltos_aleatorios(s)) if not d.breve]
        if dets:
            fallos.append(f"saltos aleatorios (semilla {s}): " + ", ".join(f"{d.nombre}@{d.t0:g}" for d in dets))

    for f in fallos:
        print("FALLO:", f)
    print("OK: todas las pruebas del detector de esquemas pasan" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
