"""Experimento 2: jueces sin nuestra rúbrica (A ingenuo, C tratado, B lector) frente al libre del exp. 1.

Uso: python docs/calibracion-discriminacion/experimento2.py
Lee las respuestas con evaluar.leer() y da, sobre el subconjunto de 25 pares:
precisión por tipo (los dos órdenes juntos), estabilidad (los dos órdenes eligen la misma obra),
pares acertados en los dos órdenes y precisión sin las respuestas que reconocen alguna obra.
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evaluar import leer  # noqa: E402

SUBCONJUNTO = ("P31 P35 P49 P12 P19 P45 P97 P22 P41 P47 P56 P70 P78 P82 P86 "
               "P16 P25 P27 P40 P48 P51 P66 P89 P54 P94").split()
CONDICIONES = {"libre (exp. 1)": ("libre", "inv"), "A ingenuo": ("ingenuo", "ingenuo-inv"),
               "C tratado": ("tratado", "tratado-inv"), "B lector": ("lector", "lector-inv")}
TIPOS = ["lesion", "sin-alma", "maestra-nuestra", "revision", "veredicto"]


def main() -> int:
    clave, filas = leer()
    idx = {(f["codigo"], f["juez"]): f for f in filas}
    print("| Tipo | " + " | ".join(CONDICIONES) + " |")
    print("|---|" + "---|" * len(CONDICIONES))
    tot = defaultdict(lambda: [0, 0])
    for tipo in TIPOS + ["TOTAL"]:
        celdas = []
        for nombre, (j1, j2) in CONDICIONES.items():
            ok = n = 0
            for p in SUBCONJUNTO:
                if tipo != "TOTAL" and clave[p]["tipo"] != tipo:
                    continue
                for j in (j1, j2):
                    f = idx.get((p, j))
                    if f and f["eleccion"]:
                        n += 1
                        ok += f["acierto"] if "acierto" in f else f["eleccion"] == f["esperado"]
            celdas.append(f"{ok}/{n}" if n else "—")
        print(f"| {tipo} | " + " | ".join(celdas) + " |")

    print("\nEstabilidad y pares acertados en los dos órdenes (solo pares con los dos órdenes):")
    for nombre, (j1, j2) in CONDICIONES.items():
        est = ambos = n = 0
        por_tipo = defaultdict(lambda: [0, 0, 0])
        for p in SUBCONJUNTO:
            a, b = idx.get((p, j1)), idx.get((p, j2))
            if not (a and b and a["eleccion"] and b["eleccion"]):
                continue
            n += 1
            igual = a["eleccion"] == b["eleccion"]
            bien = igual and a["eleccion"] == a["esperado"]
            est += igual
            ambos += bien
            t = por_tipo[clave[p]["tipo"]]
            t[0] += 1; t[1] += igual; t[2] += bien
        detalle = ", ".join(f"{t}: {v[1]}/{v[0]} estables, {v[2]} bien" for t, v in por_tipo.items())
        print(f"  {nombre:15s} estables {est}/{n}, bien en los dos {ambos}/{n}  ({detalle})")

    print("\nSin las respuestas que reconocen alguna obra:")
    for nombre, (j1, j2) in CONDICIONES.items():
        sel = [idx[(p, j)] for p in SUBCONJUNTO for j in (j1, j2)
               if (p, j) in idx and idx[(p, j)]["eleccion"]]
        rec = [f for f in sel if f["reconocida"]]
        lim = [f for f in sel if not f["reconocida"]]
        ok = sum(f["eleccion"] == f["esperado"] for f in lim)
        mn = [f for f in lim if f["tipo"] == "maestra-nuestra"]
        mn_ok = sum(f["eleccion"] == f["esperado"] for f in mn)
        print(f"  {nombre:15s} {ok}/{len(lim)} (reconocen {len(rec)}: "
              f"{', '.join(f['codigo'] + '-' + f['juez'] for f in rec)}); maestra-nuestra limpias {mn_ok}/{len(mn)}")

    print("\nElección por par (A/B en letras de kit/, * = acierto):")
    print("| Par | Tipo | Esperado | " + " | ".join(CONDICIONES) + " |")
    print("|---|---|---|" + "---|" * len(CONDICIONES))
    for p in SUBCONJUNTO:
        celdas = []
        for nombre, js in CONDICIONES.items():
            s = []
            for j in js:
                f = idx.get((p, j))
                if f and f["eleccion"]:
                    s.append(f["eleccion"] + ("*" if f["eleccion"] == f["esperado"] else "")
                             + ("ʳ" if f["reconocida"] else ""))
                else:
                    s.append("·")
            celdas.append(" / ".join(s))
        print(f"| {p} {clave[p]['id']} | {clave[p]['tipo']} | {clave[p]['esperado']} | " + " | ".join(celdas) + " |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
