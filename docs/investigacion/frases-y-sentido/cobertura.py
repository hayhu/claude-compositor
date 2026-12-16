"""Cobertura de las marcas de fraseo por bloques de 8 compases (para elegir fragmentos).

    python -I docs/investigacion/frases-y-sentido/cobertura.py <id>:<pentagrama>[:largas] ...
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verdad import leer, spans  # noqa: E402


def main():
    for arg in sys.argv[1:]:
        ident, st, *op = arg.split(":")
        marcas, notas, compases = leer(ident)
        long_t = max(l for _, l in compases.values())
        sp = spans(marcas, "fraseo", st)
        if op:
            sp += [s for s in spans(marcas, "ligadura", st) if s[1] - s[0] >= long_t - 1e-9]
        fila = []
        ult = max(compases)
        for b0 in range(1, ult + 1, 8):
            ini = compases.get(b0, (None,))[0]
            fin = compases.get(min(b0 + 8, ult + 1), (None,))[0] if b0 + 8 <= ult else max(n["t"] + n["dur"] for n in notas)
            if ini is None or fin is None or fin <= ini:
                continue
            ataques = [n["t"] for n in notas if n["st"] == st and ini <= n["t"] < fin]
            if not ataques:
                fila.append(f"{b0}:-")
                continue
            dentro = sum(1 for a in ataques if any(s[0] - 1e-9 <= a <= s[1] + 1e-9 for s in sp))
            fila.append(f"{b0}:{dentro / len(ataques):.0%}")
        print(arg, " ".join(fila))


if __name__ == "__main__":
    main()
