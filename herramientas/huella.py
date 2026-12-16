"""Huella del método (H8): lo que varias obras nuestras comparten aunque imiten estilos distintos.

    python herramientas/huella.py obras/<a>/<a>.ly:dvorak-lirico obras/<b>/<b>.ly:vivaldi-lento ...

Cada obra se mide con perfil_estilo.py (tonalidad, pulso, melodía y bajo, de su plan.toml) y
se compara con su propio grupo del corpus. Todas las medidas se tipifican con las obras reales
del corpus (z = desviaciones típicas). Para cada medida:
    desviación = z(obra) − z media de su grupo.
Una medida es **huella** si todas las obras se desvían de su estilo en la misma dirección. Es
algo que hacemos siempre, imitemos a quien imitemos. Se ordenan por la desviación más pequeña,
con su signo: la huella es tan fuerte como la obra que menos se desvía.

También da la distancia entre nuestras obras y la típica entre obras reales de autores distintos.
Si dos obras nuestras de estilos distintos están más cerca entre sí que dos obras reales de
esos mismos estilos, se oye la misma mano.

Nació de la escucha a ciegas H8, en la que el usuario dijo que dos imitaciones (Dvořák, Vivaldi)
«eran parecidas en la forma que estaban hechas»: `docs/investigacion/huella-del-metodo.md`.
"""
from __future__ import annotations

import argparse
import itertools
import json
import statistics
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import perfil_estilo as pe  # noqa: E402

UMBRAL = 0.5  # desviación mínima (en z) para que cuente como huella


def medir_obra(ly: Path) -> dict[str, float]:
    plan = tomllib.loads((ly.parent / "plan.toml").read_text(encoding="utf-8"))
    est = plan.get("estilo", {})
    return pe.Medidor(ly, plan["obra"]["tonalidad"], str(plan["obra"].get("unidad_tempo", "4")),
                      est.get("melodia", []), est.get("bajo", []), None).medir()


def huella(obras: list[tuple[str, dict[str, float], str]], corpus: dict[str, dict[str, float]],
           grupos: dict[str, list[str]], umbral: float = UMBRAL):
    """obras: (nombre, medidas, grupo). Devuelve (claves, z, filas de huella, distancias)."""
    claves = [k for k in pe.DESCRIPCION
              if all(k in v for v in corpus.values()) and all(k in m for _, m, _ in obras)]
    st = {}
    for k in claves:
        vals = [v[k] for v in corpus.values()]
        st[k] = (statistics.mean(vals), statistics.pstdev(vals) or 1.0)

    def z(m):
        return {k: (m[k] - st[k][0]) / st[k][1] for k in claves}

    zc = {i: z(v) for i, v in corpus.items()}
    zo = {n: z(m) for n, m, _ in obras}
    filas = []
    for k in claves:
        devs = [zo[n][k] - statistics.mean(zc[i][k] for i in grupos[g]) for n, _, g in obras]
        if all(d > umbral for d in devs) or all(d < -umbral for d in devs):
            fuerza = min(abs(d) for d in devs) * (1 if devs[0] > 0 else -1)
            filas.append((fuerza, k, devs))
    filas.sort(key=lambda f: -abs(f[0]))

    def dist(a, b):
        return (sum((a[k] - b[k]) ** 2 for k in claves) / len(claves)) ** 0.5

    nuestras = {(a, b): dist(zo[a], zo[b]) for (a, _, _), (b, _, _) in itertools.combinations(obras, 2)}
    reales = {}
    for (a, _, ga), (b, _, gb) in itertools.combinations(obras, 2):
        if ga != gb:
            reales[(ga, gb)] = statistics.mean(dist(zc[x], zc[y]) for x in grupos[ga] for y in grupos[gb]
                                               if x != y)
    return claves, filas, nuestras, reales


def informe(obras, corpus, grupos, filas, nuestras, reales) -> str:
    lin = ["# Huella del método", "",
           "Obras: " + ", ".join(f"`{n}` (frente a `{g}`)" for n, _, g in obras) + ".", "",
           "## Distancias (z medio; las obras reales de un mismo autor están a ~1,1–1,5)", "",
           "| Pareja | Nuestras | Reales de esos dos estilos |", "|---|---:|---:|"]
    grupo = {n: g for n, _, g in obras}
    for (a, b), d in nuestras.items():
        r = reales.get((grupo[a], grupo[b]))
        lin.append(f"| {a} – {b} | {d:.2f} | {f'{r:.2f}' if r is not None else '— (mismo estilo)'} |")
    lin += ["", "## Huella: desviaciones que todas comparten frente a su propio estilo", "",
            "| Medida | " + " | ".join(f"{n} (z)" for n, _, _ in obras) + " | "
            + " | ".join(f"{n}" for n, _, _ in obras) + " | " + " | ".join(f"media {g}" for g in dict.fromkeys(g for _, _, g in obras)) + " |",
            "|---|" + "---:|" * (2 * len(obras) + len(dict.fromkeys(g for _, _, g in obras)))]
    for _, k, devs in filas:
        vals = " | ".join(f"{m[k]:g}" for _, m, _ in obras)
        medias = " | ".join(f"{statistics.mean(corpus[i][k] for i in grupos[g]):.2f}"
                            for g in dict.fromkeys(g for _, _, g in obras))
        lin.append(f"| {pe.GRUPO[k]}: {pe.DESCRIPCION[k]} | " + " | ".join(f"{d:+.2f}" for d in devs)
                   + f" | {vals} | {medias} |")
    if not filas:
        lin.append("| (ninguna) |")
    return "\n".join(lin) + "\n"


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("obras", nargs="+", help="obra.ly:grupo (el grupo del corpus que imita)")
    ap.add_argument("--umbral", type=float, default=UMBRAL)
    ap.add_argument("--salida", type=Path, help="markdown del informe")
    a = ap.parse_args(argv)
    if len(a.obras) < 2:
        sys.exit("Hacen falta al menos dos obras.")
    corpus = json.loads((pe.PERFILES / "obras.json").read_text(encoding="utf-8"))
    grupos = {}
    for p in pe.leer_manifiesto(RAIZ / "repertorio" / "corpus.toml"):
        for g in p.get("grupos", []):
            if p["id"] in corpus:
                grupos.setdefault(g, []).append(p["id"])
    obras = []
    for arg in a.obras:
        ruta, _, g = arg.rpartition(":")
        if g not in grupos:
            sys.exit(f"Grupo desconocido: {g} (hay {', '.join(sorted(grupos))})")
        ly = Path(ruta)
        obras.append((ly.stem, medir_obra(ly), g))
    _, filas, nuestras, reales = huella(obras, corpus, grupos, a.umbral)
    texto = informe(obras, corpus, grupos, filas, nuestras, reales)
    if a.salida:
        a.salida.write_text(texto, encoding="utf-8")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
