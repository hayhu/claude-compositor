"""Resultados del banco de discriminación: lee respuestas/<código>-<juez>.md y la clave.

    python docs/calibracion-discriminacion/evaluar.py [--tabla]

Juez «libre» o «global». Un acierto = el juez prefiere la pieza que la clave marca como mejor
(el original frente a su lesión, la obra maestra, la versión revisada aceptada o la que prefirió
el usuario). Pares anulados (ANULADOS) no cuentan.
"""
from __future__ import annotations

import argparse
import base64
import json
import re
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ANULADOS = {"P24": "las dos versiones del Rondó son el mismo texto (rondo-brillante-v1.ly es una copia de la final)"}
JUECES = ["libre", "global", "inv", "ingenuo", "ingenuo-inv", "tratado", "tratado-inv", "lector", "lector-inv"]
ORDEN = ["lesion", "sin-alma", "maestra-nuestra", "maestra-menor", "menor-nuestra", "revision", "veredicto"]


def leer() -> tuple[dict, list[dict]]:
    clave = json.loads(base64.b64decode((AQUI / "clave.b64").read_text()))
    filas = []
    for f in sorted((AQUI / "respuestas").glob("P*-*.md")):
        codigo, juez = f.stem.split("-", 1)
        t = f.read_text(encoding="utf-8")
        m = re.search(r"Mejor:\s*\**\s*([AB])", t)
        c = re.search(r"Confianza:\s*\**\s*(\d)", t)
        r = re.search(r"(?:Rasgo global decisivo|Qué la decide):\s*(.+)", t)
        rec = re.search(r"¿Reconoces alguna\?:\s*(.+)", t)
        info = clave[codigo]
        eleccion = m.group(1) if m else None
        if (juez == "inv" or juez.endswith("-inv")) and eleccion:  # kit-invertido: A y B intercambiados
            eleccion = "B" if eleccion == "A" else "A"
        reconocida = bool(rec) and not rec.group(1).strip().lower().startswith("ninguna")
        filas.append({"codigo": codigo, "juez": juez, "id": info["id"], "tipo": info["tipo"],
                      "eleccion": eleccion, "confianza": int(c.group(1)) if c else None,
                      "esperado": info["esperado"], "rasgo": r.group(1).strip() if r else "",
                      "reconocida": reconocida, "anulado": codigo in ANULADOS})
    return clave, filas


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabla", action="store_true", help="una fila por respuesta")
    args = ap.parse_args()
    clave, filas = leer()
    validas = [f for f in filas if not f["anulado"] and f["esperado"]]
    for f in validas:
        f["acierto"] = f["eleccion"] == f["esperado"]

    if args.tabla:
        print("| Código | Par | Tipo | Juez | Elige | Esperado | ¿Acierta? | Conf. | ¿Reconoce? | Rasgo decisivo |")
        print("|---|---|---|---|---|---|---|---:|---|---|")
        for f in sorted(filas, key=lambda f: (ORDEN.index(f["tipo"]), f["id"], f["juez"])):
            ok = "anulado" if f["anulado"] else ("—" if not f["esperado"] else ("sí" if f["eleccion"] == f["esperado"] else "**no**"))
            print(f"| {f['codigo']} | {f['id']} | {f['tipo']} | {f['juez']} | {f['eleccion']} | {f['esperado'] or '—'} | "
                  f"{ok} | {f['confianza']} | {'sí' if f['reconocida'] else 'no'} | {f['rasgo'][:90]} |")
        return 0

    print("Precisión por tipo y juez (aciertos / pares):")
    por = defaultdict(list)
    for f in validas:
        por[(f["tipo"], f["juez"])].append(f["acierto"])
    for tipo in ORDEN:
        for juez in JUECES:
            v = por.get((tipo, juez))
            if v:
                print(f"  {tipo:16s} {juez:7s} {sum(v):2d}/{len(v):2d} = {100 * sum(v) / len(v):5.1f} %")
    for juez in JUECES:
        v = [f["acierto"] for f in validas if f["juez"] == juez]
        if v:
            print(f"  TOTAL            {juez:7s} {sum(v):2d}/{len(v):2d} = {100 * sum(v) / len(v):5.1f} %")
    print("\nCalibración de la confianza (libre + global):")
    for c in range(1, 6):
        v = [f["acierto"] for f in validas if f["confianza"] == c]
        if v:
            print(f"  confianza {c}: {sum(v)}/{len(v)} = {100 * sum(v) / len(v):.0f} %")
    altas = [f["acierto"] for f in validas if (f["confianza"] or 0) >= 3]
    bajas = [f["acierto"] for f in validas if (f["confianza"] or 0) <= 2]
    print(f"  ≥ 3: {sum(altas)}/{len(altas)}; ≤ 2: {sum(bajas)}/{len(bajas)}")
    print("\nLesiones, por degradación:")
    for f in sorted((f for f in validas if f["tipo"] == "lesion"), key=lambda f: f["id"]):
        print(f"  {f['id']:22s} {f['juez']:7s} {'sí' if f['acierto'] else 'NO'} (conf. {f['confianza']}){' [reconocida]' if f['reconocida'] else ''}")
    print("\nFallos:")
    for f in validas:
        if not f["acierto"]:
            print(f"  {f['codigo']} {f['id']} ({f['juez']}, conf. {f['confianza']}): {f['rasgo'][:100]}")
    sin_rec = [f["acierto"] for f in validas if not f["reconocida"]]
    print(f"\nSin las reconocidas: {sum(sin_rec)}/{len(sin_rec)}")
    acuerdo = defaultdict(dict)
    for f in filas:
        acuerdo[f["codigo"]][f["juez"]] = f["eleccion"]
    dobles = [v for v in acuerdo.values() if len(v) == 2]
    if dobles:
        print(f"Acuerdo libre–global: {sum(v['libre'] == v['global'] for v in dobles)}/{len(dobles)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
