"""Monta los kits J2 del ancla del tema (docs/investigacion/ancla-tema.md).

    python docs/investigacion/ancla-tema/montar_ancla.py <destino>

Cada candidato de tema (16 c.) frente a cada tema real (16 c., transportado a la tonalidad del
candidato), en los dos órdenes. Los textos salen de `herramientas/partitura_texto.py` SIN plan; aquí se
recortan, se renumeran desde 1, se transportan los reales y se quitan el título y el metrónomo (los
reales traen el tempo de referencia del corpus, que delataría cuál es cuál). Los pares se numeran al azar
(semilla fija) y la clave va a <destino>/clave.json, fuera de <destino>/kits/, que es lo único que ve el juez.
"""
from __future__ import annotations

import json
import random
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
LETRAS = "CDEFGAB"
NAT = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACC = {"bb": -2, "b": -1, "": 0, "#": 1, "x": 2, "##": 2}
ACC_TXT = {-2: "bb", -1: "b", 0: "", 1: "#", 2: "x"}
NOTA = re.compile(r"\b([A-G])(x|##|#|bb|b)?(-?\d)\b")

# (texto sin plan, compás inicial, compás final, transporte: (pasos de letra, semitonos))
TEMAS = {
    "cand-A": ("salida/vals-tema-a/vals-tema-a.texto.md", 1, 16, None),
    "cand-B": ("salida/vals-tema-b/vals-tema-b.texto.md", 1, 16, None),
    "cand-C": ("salida/vals-tema-c/vals-tema-c.texto.md", 1, 16, None),
    "final": ("{final}", 5, 20, None),                        # A1 de la obra (c. 5–20), sin la intro
}
REALES = {
    "chopin-op6-1": ("salida/chopin-op6-1/chopin-op6-1.texto.md", 1, 16, (4, 6)),     # fa# m → do m (4.ª aum. arriba)
    "chopin-op33-1": ("salida/chopin-op33-1/chopin-op33-1.texto.md", 1, 16, (3, 4)),   # sol# m → do m (4.ª dism. arriba)
}


def transportar_nota(m: re.Match, pasos: int, semis: int) -> str:
    letra, acc, octava = m.group(1), m.group(2) or "", int(m.group(3))
    midi = 12 * (octava + 1) + NAT[letra] + ACC[acc] + semis
    i = LETRAS.index(letra) + pasos
    octava2, letra2 = octava + i // 7, LETRAS[i % 7]
    alter = midi - (12 * (octava2 + 1) + NAT[letra2])
    return f"{letra2}{ACC_TXT[alter]}{octava2}"


def recortar(ruta: Path, desde: int, hasta: int, tr) -> str:
    texto = ruta.read_text(encoding="utf-8")
    partes = re.split(r"(?m)^(?=\*\*c\. \d+\*\*)", texto)
    cab = re.sub(r"(?m)^# Partitura en texto.*$", "# Partitura en texto", partes[0])
    out = []
    for b in partes[1:]:
        n = int(re.match(r"\*\*c\. (\d+)\*\*", b).group(1))
        if not desde <= n <= hasta:
            continue
        b = re.sub(r"^\*\*c\. \d+\*\*", f"**c. {n - desde + 1}**", b)
        lineas = []
        for l in b.splitlines():
            if l.startswith("- Indicaciones:"):
                l = re.sub(r"♩ = \d+ \(t\. [^)]*\);? ?", "", l).rstrip("; ")
                if l.strip() == "- Indicaciones:":
                    continue
            elif l.startswith("- ") and tr:
                l = NOTA.sub(lambda m: transportar_nota(m, *tr), l)
            lineas.append(l)
        out.append("\n".join(lineas).rstrip() + "\n\n")
    return cab + "".join(out)


def main() -> int:
    destino = Path(sys.argv[1])
    final = sys.argv[2] if len(sys.argv) > 2 else "salida/2026-12-15-vals-del-ultimo-baile/vals-del-ultimo-baile.texto.md"
    textos = {}
    for k, (r, a, b, tr) in {**TEMAS, **REALES}.items():
        ruta = Path(r.format(final=final))
        ruta = ruta if ruta.is_absolute() else RAIZ / ruta
        t = recortar(ruta, a, b, tr)
        assert "plan:" not in t and "## Secci" not in t, f"{k}: texto con plan"
        textos[k] = t
    pares = [(t, r) for t in TEMAS for r in REALES]
    random.Random(20261216).shuffle(pares)
    clave = {}
    for i, (t, r) in enumerate(pares, 1):
        for orden, (a, b) in {"o1": (t, r), "o2": (r, t)}.items():
            d = destino / "kits" / f"p{i:02d}" / orden
            d.mkdir(parents=True, exist_ok=True)
            (d / "A-completa.md").write_text(textos[a], encoding="utf-8")
            (d / "B-completa.md").write_text(textos[b], encoding="utf-8")
            clave[f"p{i:02d}/{orden}"] = {"A": a, "B": b}
    (destino / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(clave)} kits en {destino}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
