"""Fragmentos con fraseo editorial: partitura en texto anónima (sin marcas) y verdad de referencia.

    python -I docs/investigacion/frases-y-sentido/fragmentos.py

Escribe:
- datos/fragmentos/Fnn.md: partitura en texto del fragmento, compases renumerados desde 1, sin título;
- datos/verdad.json: por fragmento, la pieza, el pentagrama de la melodía, los compases originales,
  la longitud del compás y los límites de referencia (momento relativo, compás y tiempo renumerados).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from verdad import SALIDA, compas_de, limites  # noqa: E402

# (código, id del corpus, pentagrama de la melodía, ¿ligaduras largas como fraseo?, desde, hasta)
FRAGMENTOS = [
    ("F01", "chopin-op28-20", "piano-der", False, 1, 13),
    ("F02", "chopin-op28-4", "piano-der", False, 1, 25),
    ("F03", "chopin-op28-7", "piano-der", False, 1, 16),
    ("F04", "chopin-op33-1", "piano-der", False, 1, 24),
    ("F05", "chopin-op33-1", "piano-der", False, 25, 48),
    ("F06", "schumann-op15-1", "piano-der", False, 1, 22),
    ("F07", "schumann-op15-4", "piano-der", False, 1, 17),
    ("F08", "schumann-op68-18", "piano-der", False, 1, 32),
    ("F09", "brahms-op118-2", "piano-der", True, 25, 56),
    ("F10", "brahms-op118-2", "piano-der", True, 57, 80),
    ("F11", "schumann-op68-12", "piano-der", False, 41, 72),
    ("F12", "beethoven-op2-1-2", "piano-der", False, 1, 16),
    ("F13", "chopin-op6-1", "piano-der", False, 9, 40),
    ("F14", "chopin-op28-15", "piano-der", True, 1, 27),
    ("F15", "chopin-op28-15", "piano-der", True, 28, 59),
    ("F16", "schumann-op15-5", "piano-der", True, 1, 24),
    ("F17", "mozart-k545-1", "piano-der", True, 58, 73),
    ("F18", "chopin-op69-2", "piano-der", True, 1, 32),
    ("F19", "chopin-op69-2", "piano-der", True, 129, 145),
    ("F20", "schumann-op68-10", "piano-izq", False, 1, 20),
    ("F21", "chopin-op27-2", "piano-der", False, 49, 77),
    ("F22", "chopin-op72-1", "piano-der", True, 41, 56),
    ("F23", "chopin-op9-1", "piano-der", True, 17, 32),
    ("F24", "beethoven-op2-1-2", "piano-der", False, 25, 47),
]


def cortar_texto(ident: str, desde: int, hasta: int) -> str:
    texto = (SALIDA / ident / f"{ident}.texto.md").read_text(encoding="utf-8")
    bloques = re.split(r"\n(?=\*\*c\. \d+\*\*)", texto)
    cabecera = bloques[0].splitlines()
    cabecera = [l for l in cabecera if not l.startswith("# Partitura en texto")]
    salida = ["# Fragmento", *cabecera[1:]]
    for b in bloques[1:]:
        n = int(re.match(r"\*\*c\. (\d+)\*\*", b).group(1))
        if desde <= n <= hasta:
            salida.append(re.sub(r"^\*\*c\. \d+\*\*", f"**c. {n - desde + 1}**", b).rstrip() + "\n")
    return "\n".join(salida)


def main() -> int:
    (AQUI / "datos" / "fragmentos").mkdir(parents=True, exist_ok=True)
    verdad = {}
    for cod, ident, st, largas, desde, hasta in FRAGMENTOS:
        lim, compases, _, _ = limites(ident, st, largas)
        if 0 in compases:
            print(f"aviso: {ident} tiene compás 0 (anacrusa), que partitura_texto no muestra")
        t0 = compases[desde][0]
        t1 = compases[hasta + 1][0] if hasta + 1 in compases else compases[hasta][0] + compases[hasta][1]
        dentro = []
        for t, tipos in lim:
            if t0 + 0.125 < t < t1 - 0.125:
                c, pos, long = compas_de(t, compases)
                dentro.append(dict(t=round(t - t0, 6), compas=c - desde + 1, tiempo=round(pos / 0.25 + 1, 3),
                                   tipos=tipos))
        long_c = compases[desde][1]
        inicio_compas = {c - desde + 1: round(compases[c][0] - t0, 6) for c in range(desde, hasta + 1)}
        verdad[cod] = dict(pieza=ident, pentagrama=st, largas=largas, desde=desde, hasta=hasta,
                           long_compas=long_c, duracion=round(t1 - t0, 6), inicio_compas=inicio_compas,
                           limites=dentro)
        (AQUI / "datos" / "fragmentos" / f"{cod}.md").write_text(cortar_texto(ident, desde, hasta), encoding="utf-8")
        print(cod, ident, f"c. {desde}-{hasta}", "límites:", len(dentro),
              " ".join(f"{d['compas']}/{d['tiempo']:g}" for d in dentro))
    (AQUI / "datos" / "verdad.json").write_text(json.dumps(verdad, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
