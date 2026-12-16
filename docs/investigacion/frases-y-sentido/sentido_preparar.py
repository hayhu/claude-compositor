"""Partes 2 y 3b: monta los fragmentos anónimos para el análisis del sentido frase a frase.

    python docs/investigacion/frases-y-sentido/sentido_preparar.py

Seis piezas reales y tres nuestras, en el formato normalizado del banco de discriminación
(docs/calibracion-discriminacion/kit/: pentagramas con nombre genérico, compases renumerados y las
nuestras transportadas una 2.ª mayor arriba) o, para Schubert, de partitura_texto.py. Escribe
datos/sentido/S1..S9.md (orden al azar, semilla fija) y la clave en base64 (datos/sentido/clave.b64).
"""
import base64
import json
import random
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
KIT = RAIZ / "docs" / "calibracion-discriminacion" / "kit"

PIEZAS = [
    ("R-sicilienne", "real", KIT / "P49" / "B.md", 1, 25, "Fauré, Sicilienne op. 78, c. 1–25"),
    ("R-dvorak", "real", KIT / "P35" / "A.md", 1, 32, "Dvořák, op. 75 n.º 1, c. 1–32"),
    ("R-arioso", "real", KIT / "P31" / "B.md", 1, 20, "Bach, Arioso BWV 156 (arr. Franko)"),
    ("R-schubert", "real", RAIZ / "salida" / "frases-y-sentido" / "schubert-ungarische" / "schubert-ungarische.texto.md",
     1, 32, "Schubert, Ungarische Melodie D 817, c. 1–32"),
    ("R-kreutzer", "real", KIT / "P19" / "B.md", 1, 40, "Beethoven, «Kreutzer», Presto, c. 1–40"),
    ("R-op69", "real", KIT / "P12" / "B.md", 1, 40, "Beethoven, op. 69, Scherzo, c. 1–40"),
    ("O-tarantela", "nuestra", KIT / "P19" / "A.md", 1, 40, "Tarantela en mi menor, c. 1–40 (transportada)"),
    ("O-humoresque", "nuestra", KIT / "P12" / "A.md", 1, 40, "Humoresque en fa, c. 1–40 (transportada)"),
    ("O-rondo", "nuestra", KIT / "P50" / "B.md", 1, 40, "Rondó brillante, c. 1–40 (transportado)"),
]


def cortar(ruta: Path, desde: int, hasta: int) -> str:
    texto = ruta.read_text(encoding="utf-8")
    bloques = re.split(r"\n(?=\*\*c\. \d+\*\*)", texto)
    cab = [l for l in bloques[0].splitlines() if not l.startswith("# ") and not l.startswith("> Generado")]
    cab = ["> Alturas absolutas (C4 = do central)." if l.startswith("> Generado") else l for l in cab]
    out = ["# Fragmento", "", "> Alturas absolutas (C4 = do central).", *[l for l in cab if l.startswith("> Tras") or l.startswith("> `~`")], ""]
    for b in bloques[1:]:
        n = int(re.match(r"\*\*c\. (\d+)\*\*", b).group(1))
        if desde <= n <= hasta:
            b = re.sub(r"^\*\*c\. \d+\*\*", f"**c. {n - desde + 1}**", b)
            b = b.replace("Piano (m.d.)", "Piano (m.d.)").replace("Piano (m.i.)", "Piano (m.i.)")
            out.append(b.rstrip() + "\n")
    return "\n".join(out)


def main():
    dest = AQUI / "datos" / "sentido"
    dest.mkdir(parents=True, exist_ok=True)
    orden = PIEZAS[:]
    random.Random(20261214).shuffle(orden)
    clave = {}
    for i, (ident, tipo, ruta, a, b, nombre) in enumerate(orden, 1):
        cod = f"S{i}"
        (dest / f"{cod}.md").write_text(cortar(ruta, a, b), encoding="utf-8")
        clave[cod] = dict(id=ident, tipo=tipo, obra=nombre, compases=f"{a}-{b}")
    (dest / "clave.b64").write_text(base64.b64encode(json.dumps(clave, ensure_ascii=False).encode()).decode())
    print("hecho:", len(clave))


if __name__ == "__main__":
    main()
