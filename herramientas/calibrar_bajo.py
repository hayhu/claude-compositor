"""Calibra los avisos de banda del bajo (`herramientas/analisis_bajo.py`) con el corpus corregido.

    python -m herramientas.calibrar_bajo [--md docs/investigacion/calibracion-bajo-tablas.md] [--rehacer]

Mide, con `analisis_bajo.medir` (el mismo código que el analizador):
- **maestros**: las piezas de `repertorio/corpus.toml` con melodía acompañada (sin la cuerda sola), enteras;
- **pedagógico**: las de `repertorio/corpus-pedagogico.toml`, separadas por `nivel` (menor o maestro);
- **pastiches**: los 30 de `docs/investigacion/discriminador-armonia-capas/` (la melodía del maestro, el
  acompañamiento del LLM), y el fragmento del original con los mismos compases, para los pares;
- **nuestras**: las obras de `obras/` con su plan.

El carácter (lento o rápido) es el del analizador: negras por minuto ≥ 100 es rápido (`tempo_negra` del
manifiesto, o los tempos de la partitura). Las medidas se guardan en `salida/_calibracion-bajo.json`
(con `--rehacer` se vuelven a medir). Imprime los percentiles de los maestros por carácter, el umbral
que resulta y la tasa de aviso de cada grupo con los umbrales de `analisis_bajo.UMBRALES`.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import tomllib
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import analisis_bajo as ab  # noqa: E402
from herramientas import analisis_global as gl  # noqa: E402
from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes, leer_eventos  # noqa: E402

CACHE = RAIZ / "salida" / "_calibracion-bajo.json"
DAC = RAIZ / "docs" / "investigacion" / "discriminador-armonia-capas"
OBRAS = ["2026-12-13-arioso-en-re", "2026-12-13-intermezzo-primera-luz", "2026-12-13-lamento-camino-alto",
         "2026-12-13-largo-en-do", "2026-12-13-romanza-en-sol", "2026-12-13-romanza-en-vela",
         "2026-12-14-humoresque-en-fa", "2026-12-14-rondo-brillante", "2026-12-14-tarantela-en-mi",
         "2026-12-14-csardas"]
ESCALARES = ["n_pares", "b_repite", "b_cambia_pc", "iv_grado", "iv_otro", "m_contrario", "m_directo", "m_oblicuo",
             "e_repite", "e_contrario", "e_oblicuo", "n_frases", "plantilla", "n_rep", "rep_igual", "rep_armonia", "rearm", "n_pasajes",
             "rearm_pasajes"]
# medida, lado (umbral por arriba = P90 o por abajo = P10) y clave del umbral
BANDA = [("b_cambia_pc", "max", "cambia_max"), ("b_repite", "min", "repite_min"),
         ("e_contrario", "max", "contrario_max"), ("e_oblicuo", "min", "oblicuo_min"),
         ("b_repite", "max", "repite_max"), ("b_cambia_pc", "min", "cambia_min"),
         ("iv_otro", "max", "otro_max"), ("plantilla", "max", "plantilla_max"), ("rearm_pasajes", "max", "rearm_max")]
AVISOS = ["bajo inquieto", "bajo clavado", "bajo saltarín", "plantilla de bajo", "repetición rearmonizada"]


def _plano(r: dict) -> dict:
    out = {k: r.get(k) for k in ESCALARES}
    out["clavado"] = {k: r["clavado"].get(k) for k in ("n_pares", "b_repite", "b_cambia_pc")}
    out["saltarin"] = {k: r["saltarin"].get(k) for k in ("n_pares", "iv_otro")}
    out["plantilla_diseno"] = r.get("plantilla_diseno")
    out["disenos"] = dict(Counter(f["diseno"] for f in r["frases"] if not f["repite"]))
    return out


def _analisis(eventos, plan):
    return Analisis(construir_partes(eventos), eventos, plan, Hallazgo)


def _car(a, tempo_negra=None) -> str:
    if tempo_negra:
        return gl.caracter(float(tempo_negra))
    return gl.caracter(gl.negras_por_minuto(a, None)[1])


def medir_todo() -> dict:
    out: dict = {"maestros": [], "ped_maestro": [], "ped_menor": [], "pastiches": [], "originales": [], "nuestras": []}
    for man, clave in (("repertorio/corpus.toml", None), ("repertorio/corpus-pedagogico.toml", "nivel")):
        for p in tomllib.loads((RAIZ / man).read_text(encoding="utf-8"))["pieza"]:
            mel, baj = p.get("melodia"), p.get("bajo")
            if mel and baj and set(mel) & set(baj):
                continue                                  # cuerda sola: no hay bajo aparte
            try:
                ev = pe._eventos(RAIZ / p["ly"])
            except SystemExit as e:
                print("no compila", p["id"], e, file=sys.stderr)
                continue
            a = _analisis(ev, {"obra": {"unidad_tempo": p.get("pulso", "4")}})
            r = ab.medir(a, mel, baj)
            grupo = "maestros" if clave is None else ("ped_" + ("menor" if p.get("nivel") == "menor" else "maestro"))
            out[grupo].append({"id": p["id"], "car": _car(a, p.get("tempo_negra")), **_plano(r)})
            print(grupo, p["id"], flush=True)
    corpus = {p["id"]: p for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]}
    clave_p = json.loads((DAC / "datos" / "clave.json").read_text(encoding="utf-8"))
    for cod, info in sorted(clave_p.items()):
        tsv = DAC / "salida" / cod / f"{cod}.eventos.tsv"
        if not tsv.exists():
            print("sin eventos", cod, file=sys.stderr)
            continue
        ev = leer_eventos(tsv)
        a = _analisis(ev, {"obra": {"unidad_tempo": info.get("pulso", "4")}})
        bajo = [info["pentagramas"][-1]]
        r = ab.medir(a, ["melodia"], bajo)
        out["pastiches"].append({"id": cod, "car": _car(a), "original": info["original"], "textura": info["textura"],
                                 **_plano(r)})
        orig = corpus.get(info["original"])
        if orig:
            ev = pe._eventos(RAIZ / orig["ly"])
            a = _analisis(ev, {"obra": {"unidad_tempo": orig.get("pulso", "4")}})
            r = ab.medir(a, orig.get("melodia"), orig.get("bajo"), compases=tuple(info["compases"]))
            out["originales"].append({"id": cod, "original": info["original"], "car": out["pastiches"][-1]["car"],
                                      **_plano(r)})
        print("pastiche", cod, flush=True)
    for carpeta in OBRAS:
        slug = carpeta.split("-", 3)[3]
        ly = RAIZ / "obras" / carpeta / f"{slug}.ly"
        plan = tomllib.loads((ly.parent / "plan.toml").read_text(encoding="utf-8"))
        ev = pe._eventos(ly)
        a = _analisis(ev, plan)
        r = ab.medir(a)
        out["nuestras"].append({"id": slug, "car": ab._caracter(a), **_plano(r)})
        print("nuestra", slug, flush=True)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    return out


def percentil(xs: list[float], p: float) -> float:
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * p
    i = int(k)
    return xs[i] if i + 1 >= len(xs) else xs[i] + (xs[i + 1] - xs[i]) * (k - i)


def _valor(fila: dict, medida: str, clave: str):
    if clave in ("repite_max", "cambia_min"):
        return fila["clavado"].get(medida)
    if clave == "otro_max":
        return fila["saltarin"].get(medida)
    return fila.get(medida)


def _valida(fila: dict, clave: str) -> bool:
    if clave == "plantilla_max":
        return (fila.get("n_frases") or 0) >= ab.MIN_FRASES
    if clave == "rearm_max":
        return (fila.get("n_pasajes") or 0) >= ab.MIN_PASAJES
    return (fila.get("n_pares") or 0) >= ab.MIN_PARES


def _f(x) -> str:
    return "—" if x is None or x != x else f"{x:.2f}"


def tablas(d: dict) -> list[str]:
    out = ["## Medidas por grupo y carácter (mediana [P10–P90])", "",
           "| Medida | Carácter | Maestros | Menores | Maestros pedag. | Pastiches | Originales de los pastiches | Nuestras |",
           "|---|---|---|---|---|---|---|---|"]
    grupos = ["maestros", "ped_menor", "ped_maestro", "pastiches", "originales", "nuestras"]
    for medida, _, clave in BANDA:
        for car in ("lento", "rapido"):
            celdas = []
            for g in grupos:
                xs = [_valor(f, medida, clave) for f in d[g] if f["car"] == car and _valida(f, clave)]
                xs = [x for x in xs if x is not None and x == x]
                celdas.append(f"{_f(statistics.median(xs))} [{_f(percentil(xs, .1))}–{_f(percentil(xs, .9))}] (n={len(xs)})"
                              if xs else "—")
            out.append(f"| `{medida}` ({clave}) | {car} | " + " | ".join(celdas) + " |")
    out += ["", "## Umbral del maestro (P10 o P90 por carácter) frente al de `analisis_bajo.UMBRALES`", "",
            "| Umbral | Lento: P10/P90 | Lento: actual | Rápido: P10/P90 | Rápido: actual |", "|---|---:|---:|---:|---:|"]
    for medida, lado, clave in BANDA:
        fila = []
        for car in ("lento", "rapido"):
            xs = [_valor(f, medida, clave) for f in d["maestros"] if f["car"] == car and _valida(f, clave)]
            xs = [x for x in xs if x is not None and x == x]
            fila += [_f(percentil(xs, 0.9 if lado == "max" else 0.1)), _f(ab.UMBRALES[car][clave])]
        out.append(f"| `{clave}` | " + " | ".join(fila) + " |")
    out += ["", "## Tasa de aviso por grupo (umbrales actuales)", "",
            "| Grupo | n | " + " | ".join(AVISOS) + " | alguno |", "|---|---:|" + "---:|" * (len(AVISOS) + 1)]
    for g in grupos:
        for car in ("lento", "rapido", None):
            fs = [f for f in d[g] if car is None or f["car"] == car]
            if not fs:
                continue
            avs = [ab.evaluar(_reconstruir(f), f["car"]) for f in fs]
            celdas = [f"{sum(a in x for x in avs)} ({100 * sum(a in x for x in avs) / len(fs):.0f} %)" for a in AVISOS]
            alg = sum(bool(x) for x in avs)
            out.append(f"| {g} ({car or 'todos'}) | {len(fs)} | " + " | ".join(celdas)
                       + f" | {alg} ({100 * alg / len(fs):.0f} %) |")
    out += ["", "## Pares maestro–pastiche (mismos compases): ¿avisa el pastiche y no el maestro?", "",
            "| Aviso | Solo el pastiche | Solo el maestro | Los dos |", "|---|---:|---:|---:|"]
    orig = {f["id"]: f for f in d["originales"]}
    pares = [(orig[f["id"]], f) for f in d["pastiches"] if f["id"] in orig]
    for a in AVISOS:
        sp = sum(a in ab.evaluar(_reconstruir(p), p["car"]) and a not in ab.evaluar(_reconstruir(m), m["car"]) for m, p in pares)
        sm = sum(a not in ab.evaluar(_reconstruir(p), p["car"]) and a in ab.evaluar(_reconstruir(m), m["car"]) for m, p in pares)
        dos = sum(a in ab.evaluar(_reconstruir(p), p["car"]) and a in ab.evaluar(_reconstruir(m), m["car"]) for m, p in pares)
        out.append(f"| {a} | {sp} | {sm} | {dos} |")
    out += ["", "## Nuestras obras", "", "| Obra | Carácter | b_repite | b_cambia_pc | iv_otro | e_contrario | e_oblicuo | "
            "plantilla (frases) | rearm. compases (n) | rearm. pasajes (n) | Avisos |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for f in d["nuestras"]:
        av = ab.evaluar(_reconstruir(f), f["car"])
        out.append(f"| {f['id']} | {f['car']} | {_f(f['b_repite'])} | {_f(f['b_cambia_pc'])} | {_f(f['iv_otro'])} | "
                   f"{_f(f['e_contrario'])} | {_f(f['e_oblicuo'])} | {_f(f['plantilla'])} ({f['n_frases']}) | "
                   f"{_f(f['rearm'])} ({f['n_rep']}) | {_f(f['rearm_pasajes'])} ({f['n_pasajes']}) | {', '.join(av) or '—'} |")
    out += ["", "## Avisos en los maestros del corpus", ""]
    for f in d["maestros"]:
        av = ab.evaluar(_reconstruir(f), f["car"])
        if av:
            out.append(f"- {f['id']} ({f['car']}): " + "; ".join(f"[{k}] {' · '.join(v)}" for k, v in av.items()))
    return out


def _reconstruir(f: dict) -> dict:
    """La fila guardada, con la forma que espera `analisis_bajo.evaluar`."""
    return f | {"frases": []}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--md", type=Path, help="escribir también las tablas en este fichero")
    ap.add_argument("--rehacer", action="store_true", help="volver a medir (si no, usa salida/_calibracion-bajo.json)")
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
