# -*- coding: utf-8 -*-
"""Del relleno del AMT a LilyPond: la melodía original, el piano generado cuantizado a semicorcheas.

    python -X utf8 docs/investigacion/amt-relleno/a_ly.py <duo.json> <gen.json> <carpeta_ly>

Escribe un .ly por muestra (`<variante>-s<semilla>.ly`) y, como control, `O-original.ly`: el piano original pasado por
el mismo camino (eventos del AMT → cuantización → notas_a_ly), para que las diferencias no sean de la conversión.
Manos: el bajo del dúo va a la m. i.; del resto, por debajo del do central, m. i.; si no, m. d. Se quitan las notas
repetidas (misma altura y mismo ataque).
"""
from __future__ import annotations

import json
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
REJILLA = F(1, 4)                       # en negras: semicorchea
CORTE = 60


def q(x: float) -> F:
    return (F(x).limit_denominator(10000) / REJILLA).__round__() * REJILLA


def a_negras(ticks: int, seg_redonda: float) -> float:
    return ticks / 100 / seg_redonda * 4


def construir(d: dict, piano: list[list[int]], bajo_alturas: set[tuple[F, int]], titulo: str) -> dict:
    seg = d["seg_redonda"]
    vistos, der, izq = set(), [], []
    por_ataque: dict[F, list[tuple[int, F]]] = {}
    for t, du, k in sorted(piano):
        ini = q(a_negras(t, seg))
        dur = max(REJILLA, q(a_negras(du, seg)))
        alt = k % 128
        if (ini, alt) in vistos:
            continue
        vistos.add((ini, alt))
        por_ataque.setdefault(ini, []).append((alt, dur))
    # manos por ataque: la m. i. toma el bajo del dúo y lo que cabe en una 9.ª desde la nota más grave (bajo el mi4)
    for ini, ns in por_ataque.items():
        ns.sort()
        grave = ns[0][0]
        for alt, dur in ns:
            mi = (ini, alt) in bajo_alturas or (alt < CORTE + 4 and alt <= grave + 14 and alt < 64)
            if len(ns) == 1:
                mi = alt < CORTE or (ini, alt) in bajo_alturas
            (izq if mi else der).append([alt, float(ini), float(dur)])
    cello = [[m, float(q(t * 4)), float(max(REJILLA, q(du * 4)))] for t, du, m in d["melodia_redondas"]]
    return {"titulo": titulo, "plantilla": "violonchelo-piano", "tonalidad": d["tonalidad"], "compas": "6/8",
            "tempo": 52, "unidad": "4.", "indicacion": "Lento cantabile", "anacrusa": 0,
            "partes": {"cello": cello, "piano-der": der, "piano-izq": izq}}


def main() -> int:
    duo, gen, carpeta = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    d = json.loads(duo.read_text(encoding="utf-8"))
    g = json.loads(gen.read_text(encoding="utf-8"))
    carpeta.mkdir(parents=True, exist_ok=True)
    bajo = {(q(t * 4), m) for t, _, m in d["bajo_redondas"]}
    trabajos = {"O-original": (d["piano"], set())}
    for clave, r in g.items():
        trabajos[clave] = (r["piano"], bajo if r["variante"] != "A" else set())
    for clave, (piano, b) in trabajos.items():
        js = carpeta / f"{clave}.json"
        js.write_text(json.dumps(construir(d, piano, b, f"Nocturno, relleno AMT {clave}")), encoding="utf-8")
        ly = carpeta / f"nocturno-amt-{clave.lower()}.ly"
        r = subprocess.run([sys.executable, "-X", "utf8", str(RAIZ / "herramientas" / "notas_a_ly.py"), str(js),
                            "-o", str(ly)], capture_output=True, text=True, encoding="utf-8")
        print(clave, "ok" if r.returncode == 0 else r.stderr[-400:])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
