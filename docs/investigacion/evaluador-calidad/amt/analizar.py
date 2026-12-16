# -*- coding: utf-8 -*-
"""Prueba 20: IC_amt y ganancia de contexto (corto − largo) frente a oficio, popularidad y revisiones.

    python -I -X utf8 amt/analizar.py > amt/prueba20.md
"""
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
sys.path.insert(0, str(RAIZ)); sys.path.insert(0, str(AQUI.parent / "oyente"))
from herramientas import expectativa as e, perfil_estilo as pe  # noqa: E402
from oyente import _mann_whitney  # noqa: E402


def medidas(b, tope=1000):
    b = {k: v[:tope] for k, v in b.items()}
    n = len(b["largo"])
    if n < 20:
        return None
    ic = sum(b["largo"]) / n
    return {"ic": ic, "ganancia": sum(b["corto"]) / n - ic}


def oficio(bits, out):
    filas = []
    for q in pe.leer_manifiesto(RAIZ / "repertorio" / "corpus-pedagogico.toml"):
        m = medidas(bits[q["id"]]) if q["id"] in bits else None
        if m:
            filas.append({**m, "nivel": q.get("nivel"), "id": q["id"]})
    out += ["## (a) Oficio: maestro frente a menor (corpus pedagógico)", ""]
    for k in ("ganancia", "ic"):
        a = [f[k] for f in filas if f["nivel"] == "maestro"]; b = [f[k] for f in filas if f["nivel"] == "menor"]
        auc, p = _mann_whitney(a, b)
        out.append(f"- {k}: maestros {sum(a)/len(a):.3f} (n {len(a)}), menores {sum(b)/len(b):.3f} (n {len(b)}); "
                   f"AUC (maestro > menor) {auc:.2f}, p {p:.3f}")
    out.append("")


def popularidad(bits, out):
    datos = []
    for f in ("reproducciones.json", "reproducciones-reserva.json"):
        datos += json.loads((AQUI.parent / "popularidad" / f).read_text(encoding="utf-8"))
    por_album = defaultdict(list)
    for d in datos:
        if d.get("reproducciones") and d["reproducciones"] > 0 and not d.get("cifra_compartida"):
            por_album[(d["coleccion"], d.get("album_url"))].append(d)
    pop = defaultdict(lambda: defaultdict(list))
    for (col, _), ds in por_album.items():
        logs = [math.log(d["reproducciones"]) for d in ds]; m = sum(logs) / len(logs)
        for d, l in zip(ds, logs):
            if d.get("id") in bits and medidas(bits[d["id"]]):
                pop[col][d["id"]].append(l - m)
    claves = ("ganancia", "ic")
    filas = []
    for col, d in pop.items():
        if len(d) < 3:
            continue
        ids = list(d); ys = [sum(d[i]) / len(d[i]) for i in ids]
        filas.append((col, len(ids), {k: e.spearman([medidas(bits[i])[k] for i in ids], ys) for k in claves}))
    n = sum(f[1] for f in filas)
    out += ["## (b) Popularidad dentro de cada colección (Spearman con log reproducciones centrado por álbum)", "",
            f"{len(filas)} colecciones, {n} piezas.", "", "| Colección | piezas | ganancia | ic |", "|---|---|---|---|"]
    for col, k_, r in sorted(filas):
        out.append(f"| {col} | {k_} | {r['ganancia']:+.2f} | {r['ic']:+.2f} |")
    out.append("| **media ponderada** | " + str(n) + " | " + " | ".join(f"**{sum(f[1]*f[2][k] for f in filas)/n:+.2f}**" for k in claves) + " |")
    out.append("| colecciones con signo + | | " + " | ".join(f"{sum(f[2][k] > 0 for f in filas)} de {len(filas)}" for k in claves) + " |")
    out.append("")


def pares(bits, titulo, a, b, out, grupos=None):
    """a = versión que debería ganar (original o definitiva), b = la otra."""
    ids = sorted({k.split("|")[0] for k in bits})
    out += [f"## {titulo}", ""]
    for nombre, filtro in (grupos or {"todos": lambda i: True}).items():
        gan = ic = n = 0
        for i in ids:
            if not filtro(i) or f"{i}|{a}" not in bits or f"{i}|{b}" not in bits:
                continue
            ma, mb = medidas(bits[f"{i}|{a}"]), medidas(bits[f"{i}|{b}"])
            if not ma or not mb:
                continue
            n += 1; gan += ma["ganancia"] > mb["ganancia"]; ic += ma["ic"] < mb["ic"]
        if n:
            out.append(f"- {nombre} ({n} pares): «{a}» con más ganancia de contexto en {gan} ({100*gan/n:.0f} %); "
                       f"con menos IC_amt en {ic} ({100*ic/n:.0f} %)")
    out.append("")


def main():
    out = ["# Prueba 20: el Anticipatory Music Transformer como oyente", ""]
    c = AQUI / "bits-corpus.json"
    if c.exists():
        bits = json.loads(c.read_text(encoding="utf-8"))
        oficio(bits, out); popularidad(bits, out)
    r = AQUI / "bits-revisiones.json"
    if r.exists():
        pares(json.loads(r.read_text(encoding="utf-8")), "(c) Original frente a la revisión de Claude", "original", "revisada", out)
    au = AQUI / "bits-autor.json"
    if au.exists():
        corales = lambda i: any(x in i for x in ("620a", "630a", "658a", "659a", "660a", "665a", "666a", "667b"))
        pares(json.loads(au.read_text(encoding="utf-8")), "Prueba 17: definitiva frente a primera versión (Bach)", "definitiva", "primera", out,
              {"corales de igual longitud": corales, "los demás (salvo 872a preludio)": lambda i: not corales(i) and "872-preludio" not in i})
    print("\n".join(out))


if __name__ == "__main__":
    main()
