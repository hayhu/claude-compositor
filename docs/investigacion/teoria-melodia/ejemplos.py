"""Compás a compás, un maestro y su pastiche, con lo que miran las teorías.

    python -I docs/investigacion/teoria-melodia/ejemplos.py PS21 PS13 [--compases 1-8]

Por nota: nombre/duración en pulsos. Marcas: `^` salto ≥ 7 st (5.ª o más), `^^` ≥ 10 st (7.ª, 8.ª…),
`|` respiración, `*` nota en parte fuerte. Al final de cada compás, entre corchetes, la línea de los
tiempos fuertes (Hindemith/Schenker) y la corriente (A = aguda, b = grave) de la descomposición en dos
corrientes.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelos as MO  # noqa: E402

NOMBRES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def nombre(m: int) -> str:
    return f"{NOMBRES[m % 12]}{m // 12 - 1}"


def mostrar(f: MO.Frag, rango: tuple[int, int] | None):
    _, asig = MO.dos_corrientes(f.p)
    print(f"== {f.id}")
    for k, (c, ini, lar) in enumerate(f.comp):
        if rango and not (rango[0] <= c <= rango[1]):
            continue
        idx = [i for i in range(f.n) if f.bar[i] == k]
        trozos = []
        for i in idx:
            s = ""
            if f.corte[i]:
                s += "| "
            if i > 0 and not f.corte[i]:
                d = abs(f.p[i] - f.p[i - 1])
                s += "^^" if d >= 10 else ("^" if d >= 7 else "")
            pos = (f.t[i] - ini) / f.u
            s += ("*" if abs(pos) < 1e-6 else "") + nombre(f.p[i]) + f"/{f.dur[i] / f.u:.3g}"
            s += "" if asig[i] == 0 else "'"
            trozos.append(s)
        print(f"c.{c:>2}: " + "  ".join(trozos))


def main(argv: list[str]) -> int:
    rango = None
    if "--compases" in argv:
        j = argv.index("--compases")
        a, b = argv[j + 1].split("-")
        rango = (int(a), int(b))
        argv = argv[:j] + argv[j + 2:]
    filas = json.loads((MO.DATOS / "melodias.json").read_text(encoding="utf-8"))
    por_id = {d["id"]: d for d in filas}
    for cod in argv:
        maestro = next(d for d in filas if d["grupo"] == "maestro" and cod in d.get("pares", []))
        mostrar(MO.Frag(maestro), rango)
        mostrar(MO.Frag(por_id[cod]), rango)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
