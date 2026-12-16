"""Tabla de bandas (P10–P50–P90) de las medidas de capas.py por grupo, con nuestras obras colocadas.

    python -I docs/investigacion/metodo-2-1/resumen.py            # → datos/bandas.md
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
D = json.loads((AQUI / "datos" / "capas.json").read_text(encoding="utf-8"))

MEDIDAS = [
    ("densidad", "u4_v32_capas", "misma unidad de 4 c., igual en todas las capas, en 32 c. (veces)"),
    ("densidad", "u4_v32_melodia", "misma unidad de 4 c. de melodía literal en 32 c. (veces)"),
    ("densidad", "u8_v64_capas", "misma unidad de 8 c., igual en todas las capas, en 64 c. (veces)"),
    ("repeticion", "sin_cambio", "proporción de la obra en vueltas sin cambio (con signos y da capo)"),
    ("repeticion", "sin_cambio_interno", "ídem, solo vueltas con el original a ≤ 40 c."),
    ("repeticion", "tirada_sin_cambio", "tirada más larga sin cambio (c.)"),
    ("repeticion", "tirada_sin_cambio_interna", "ídem, vueltas a ≤ 40 c."),
    ("repeticion", "max_vueltas", "vueltas de un mismo bloque de ≥ 4 c."),
    ("repeticion", "variadas", "vueltas de ≥ 4 c. con alguna capa distinta"),
    ("vocabulario", "ritmo_top2", "compases con uno de los 2 ritmos de melodía más usados"),
    ("vocabulario", "tramos_con_figura", "tramos de 16 c. donde la figura dominante ocupa ≥ 30 %"),
    ("vocabulario", "ritmos_16", "ritmos de melodía distintos por 16 c."),
    ("vocabulario", "texturas_16", "texturas distintas por 16 c."),
    ("vocabulario", "bajo_ritmos_16", "ritmos de bajo distintos por 16 c."),
    ("actividad", "B", "compases en que se mueve el bajo"),
    ("actividad", "A", "compases en que cambia la armonía"),
    ("actividad", "P", "compases con cambio de portador"),
    ("actividad", "R", "compases con salto de registro de la melodía"),
    ("actividad", "D", "compases con signo de dinámica"),
]


def pct(xs, p):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    k = (len(xs) - 1) * p / 100
    f = int(k)
    c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def fmt(x):
    if x is None:
        return "—"
    if isinstance(x, float):
        return f"{x:.2f}".replace(".", ",")
    return str(x)


def main():
    grupos = {"maestro": [], "menor": [], "nuestras": []}
    for k, v in D.items():
        grupos[v["grupo"]].append(v)
    filas = ["| Medida | Maestro P10 · P50 · P90 | Menor P10 · P50 · P90 | Scherzo | Rondó | Tarantela | Humoresque |",
             "|---|---|---|---:|---:|---:|---:|"]
    for fam, k, txt in MEDIDAS:
        celdas = []
        for g in ("maestro", "menor"):
            xs = [v[fam].get(k) for v in grupos[g]]
            celdas.append(" · ".join(fmt(pct(xs, p)) for p in (10, 50, 90)))
        nuestras = []
        for o in ("scherzo-reloj", "rondo-brillante", "tarantela-en-mi", "humoresque-en-fa"):
            nuestras.append(fmt(D[o][fam].get(k)) if o in D else "—")
        filas.append(f"| {txt} (`{k}`) | {celdas[0]} | {celdas[1]} | " + " | ".join(nuestras) + " |")
    extra = [o for o in D if D[o]["grupo"] == "nuestras" and o not in
             ("scherzo-reloj", "rondo-brillante", "tarantela-en-mi", "humoresque-en-fa")]
    out = "\n".join(filas)
    if extra:
        out += "\n\nOtras: " + "; ".join(
            f"{o}: " + ", ".join(f"{k} {fmt(D[o][fam].get(k))}" for fam, k, _ in MEDIDAS[:9]) for o in extra)
    n = {g: len(v) for g, v in grupos.items()}
    out = f"Piezas: {n['maestro']} maestros (scherzos, minuetos y rondós), {n['menor']} menores.\n\n" + out
    (AQUI / "datos" / "bandas.md").write_text(out + "\n", encoding="utf-8")
    print(out)
    # por carácter de los maestros
    print()
    for tipo, ids in {"scherzo": ["beethoven-op69-scherzo", "mendelssohn-scherzo-op16-2", "chaikovski-op37-8", "beethoven-op18-4-2"],
                      "minueto": ["beethoven-op2-1-3", "beethoven-op18-4-3", "haydn-op76-3-3", "haydn-op76-2-3", "mozart-k387-2",
                                  "mozart-k421-3", "mozart-k331-menuetto", "haydn-hobxvi27-2", "beethoven-op49-2-2"],
                      "rondo": ["beethoven-patetica-rondo", "beethoven-op79-vivace", "mozart-alla-turca", "beethoven-op30-2-finale",
                                "beethoven-op49-1-2", "beethoven-op129", "mozart-k545-3", "beethoven-op18-4-4", "mozart-k478-3"]}.items():
        vs = [D[i] for i in ids if i in D]
        print(tipo, len(vs), {k: fmt(pct([v[f].get(k) for v in vs], 90)) for f, k, _ in MEDIDAS[:9]})


if __name__ == "__main__":
    main()
