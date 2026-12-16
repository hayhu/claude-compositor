"""Calibra las paralelas de pulso a pulso (`analisis_musical.Analisis.paralelas_por_pulso`) con el corpus.

    python -m herramientas.calibrar_paralelas [--md docs/investigacion/calibracion-paralelas-tablas.md] [--rehacer]

Cuenta, entre las voces externas del analizador (la línea superior de cada instrumento melódico, la voz
superior del piano y el bajo), las 5.as y 8.as paralelas que ya ve `paralelas` (nota a nota) y las de pulso a
pulso con notas entre medias, en tres variantes: la del analizador (una nota por voz, por grado), sin exigir
el grado (un arpegio de una nota) y con dos notas por voz. Grupos: los maestros de `repertorio/corpus.toml`,
los de `repertorio/corpus-pedagogico.toml` por `nivel`, los 30 pastiches de LLM de
`docs/investigacion/discriminador-armonia-capas/` y nuestras obras (`calibrar_bajo.OBRAS`). Las medidas se
guardan en `salida/_calibracion-paralelas.json` (con `--rehacer` se vuelven a medir).
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes, leer_eventos  # noqa: E402

CACHE = RAIZ / "salida" / "_calibracion-paralelas.json"
DAC = RAIZ / "docs" / "investigacion" / "discriminador-armonia-capas"
VARIANTES = {"pulso": {"paso": True, "max_entre": 1},          # la del analizador
             "pulso_salto": {"paso": False, "max_entre": 1},
             "pulso_2": {"paso": True, "max_entre": 2}}
GRUPOS = ["maestros", "ped_maestro", "ped_menor", "pastiches", "nuestras"]


def medir(a: Analisis) -> dict:
    externas = [v for v in a.voces if v.externa]
    pares = [(x, y) for i, x in enumerate(externas) for y in externas[i + 1:]]
    r = {"compases": len(a.compases), "nota": 0, "ejemplos": []}
    r.update({k: 0 for k in VARIANTES})
    for x, y in pares:
        tiempos = sorted(set(x.ts) | set(y.ts))
        for t1, t2 in zip(tiempos, tiempos[1:]):       # las de `paralelas`, nota a nota
            x1, y1, x2, y2 = x.en(t1), y.en(t1), x.en(t2), y.en(t2)
            if None in (x1, y1, x2, y2) or x1 is x2 or y1 is y2:
                continue
            if x.siguiente(x1) is not x2 or y.siguiente(y1) is not y2:
                continue
            dx, dy = x2.midi - x1.midi, y2.midi - y1.midi
            if dx == 0 or dy == 0 or (dx > 0) != (dy > 0) or (dx % 12 == 0 and dy % 12 == 0):
                continue
            i1, i2 = abs(x1.midi - y1.midi) % 12, abs(x2.midi - y2.midi) % 12
            r["nota"] += i1 == i2 and i1 in (0, 7)
        for k, kw in VARIANTES.items():
            casos = a.paralelas_por_pulso(x, y, **kw)
            r[k] += len(casos)
            if k == "pulso":
                r["ejemplos"] += [f"c. {c[0].nota.compas} {c[0].nota.nombre}/{c[1].nota.nombre} → "
                                  f"{c[2].nota.nombre}/{c[3].nota.nombre}" for c in casos[:3]]
    return r


def _analisis(eventos, plan):
    return Analisis(construir_partes(eventos), eventos, plan, Hallazgo)


def medir_todo() -> dict:
    out: dict = {g: [] for g in GRUPOS}
    for man, clave in (("repertorio/corpus.toml", None), ("repertorio/corpus-pedagogico.toml", "nivel")):
        for p in tomllib.loads((RAIZ / man).read_text(encoding="utf-8"))["pieza"]:
            try:
                ev = pe._eventos(RAIZ / p["ly"])
            except SystemExit as e:
                print("no compila", p["id"], e, file=sys.stderr)
                continue
            a = _analisis(ev, {"obra": {"unidad_tempo": p.get("pulso", "4")}})
            grupo = "maestros" if clave is None else ("ped_" + ("menor" if p.get("nivel") == "menor" else "maestro"))
            con_piano = any(s.startswith("piano") for s in p.get("melodia", []) + p.get("bajo", []))
            out[grupo].append({"id": p["id"], "con_piano": con_piano, **medir(a)})
            print(grupo, p["id"], flush=True)
    clave_p = json.loads((DAC / "datos" / "clave.json").read_text(encoding="utf-8"))
    for cod, info in sorted(clave_p.items()):
        tsv = DAC / "salida" / cod / f"{cod}.eventos.tsv"
        if tsv.exists():
            a = _analisis(leer_eventos(tsv), {"obra": {"unidad_tempo": info.get("pulso", "4")}})
            out["pastiches"].append({"id": cod, **medir(a)})
    from herramientas.calibrar_bajo import OBRAS
    for carpeta in OBRAS:
        slug = carpeta.split("-", 3)[3]
        ly = RAIZ / "obras" / carpeta / f"{slug}.ly"
        plan = tomllib.loads((ly.parent / "plan.toml").read_text(encoding="utf-8"))
        out["nuestras"].append({"id": slug, **medir(_analisis(pe._eventos(ly), plan))})
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    return out


def tablas(d: dict) -> list[str]:
    out = ["## Paralelas entre voces externas, por cada 100 compases (y piezas con alguna)", "",
           "| Grupo | Piezas | Compases | Nota a nota (`paralelas`) | De pulso a pulso, 1 nota de paso (analizador) "
           "| 1 nota, también por salto | 2 notas de paso |", "|---|---:|---:|---:|---:|---:|---:|"]
    filas = [(g, d[g]) for g in GRUPOS]
    filas[1:1] = [("maestros con piano (dúo o piano solo)", [f for f in d["maestros"] if f.get("con_piano")]),
                  ("maestros de conjunto (cuarteto, orquesta)", [f for f in d["maestros"] if not f.get("con_piano")])]
    for g, fs in filas:
        if not fs:
            continue
        comp = sum(f["compases"] for f in fs)
        celdas = []
        for k in ["nota", *VARIANTES]:
            n = sum(f[k] for f in fs)
            con = sum(f[k] > 0 for f in fs)
            celdas.append(f"{100 * n / comp:.2f} ({con} de {len(fs)}, {100 * con / len(fs):.0f} %)")
        out.append(f"| {g} | {len(fs)} | {comp} | " + " | ".join(celdas) + " |")
    out += ["", "## Por pieza: de pulso a pulso (analizador) por cada 100 compases, P50 / P90 / máximo", ""]
    for g in GRUPOS:
        xs = sorted(100 * f["pulso"] / max(1, f["compases"]) for f in d[g])
        if xs:
            out.append(f"- {g}: {statistics.median(xs):.2f} / {xs[int(0.9 * (len(xs) - 1))]:.2f} / {xs[-1]:.2f}")
    out += ["", "## Maestros con paralelas de pulso a pulso (analizador)", ""]
    for f in sorted(d["maestros"] + d["ped_maestro"], key=lambda f: -f["pulso"]):
        if f["pulso"]:
            out.append(f"- {f['id']} ({f['compases']} c.): {f['pulso']} (nota a nota: {f['nota']}); "
                       + "; ".join(list(dict.fromkeys(f["ejemplos"]))[:6]))
    out += ["", "## Nuestras obras", ""]
    for f in d["nuestras"]:
        out.append(f"- {f['id']} ({f['compases']} c.): nota a nota {f['nota']}, de pulso a pulso {f['pulso']}"
                   + (": " + "; ".join(f["ejemplos"]) if f["ejemplos"] else ""))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--md", type=Path, help="escribir también las tablas en este fichero")
    ap.add_argument("--rehacer", action="store_true", help="volver a medir (si no, usa la caché)")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    d = medir_todo() if args.rehacer or not CACHE.exists() else json.loads(CACHE.read_text(encoding="utf-8"))
    lineas = tablas(d)
    print("\n".join(lineas))
    if args.md:
        args.md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
