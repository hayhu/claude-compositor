"""Calibra los avisos de gramática local (`herramientas/analisis_gramatica.py`) con el corpus corregido.

    python -I herramientas/calibrar_gramatica.py [--md docs/investigacion/calibracion-gramatica-tablas.md] [--rehacer]

Mide, con `analisis_gramatica.medir` (el mismo código que el analizador):
- **maestros**: las piezas de `repertorio/corpus.toml` con melodía acompañada (sin la cuerda sola), enteras;
- **pedagógico**: las de `repertorio/corpus-pedagogico.toml`, separadas por `nivel` (menor o maestro);
- **pastiches de melodía** (`docs/investigacion/discriminador-superficie/`): la melodía del LLM sobre la armonía
  del maestro; sirven para las apoyaturas, el salto y las notas cromáticas de la melodía;
- **pastiches de acompañamiento** (`docs/investigacion/discriminador-armonia-capas/`): la melodía del maestro con
  el acompañamiento del LLM; sirven para las cadencias, los acordes cromáticos y la figura del piano;
- de cada pastiche, el **original** en los mismos compases, para los pares;
- **nuestras**: las obras de `obras/` con su plan.

Estilo: barroco (Bach, Händel, Vivaldi, Petzold), clásico (Haydn, Mozart, Beethoven y los pedagogos de su
escuela: Clementi, Dussek, Kuhlau, Czerny…) o romántico (el resto); en nuestras obras, `obra.estilo` del plan.
Carácter: el del analizador (negras por minuto ≥ 100 es rápido; `tempo_negra` del manifiesto, o los tempos de
la partitura). Las medidas se guardan en `salida/_calibracion-gramatica.json` (con `--rehacer` se vuelven a
medir). Imprime los percentiles de los maestros por estilo y carácter, el umbral que resulta y la tasa de aviso
de cada grupo con los umbrales de `analisis_gramatica.UMBRALES`.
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

from herramientas import analisis_gramatica as ag  # noqa: E402
from herramientas import analisis_global as gl  # noqa: E402
from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes, leer_eventos  # noqa: E402

CACHE = RAIZ / "salida" / "_calibracion-gramatica.json"
DS = RAIZ / "docs" / "investigacion" / "discriminador-superficie"
DAC = RAIZ / "docs" / "investigacion" / "discriminador-armonia-capas"
OBRAS = [("2026-12-13-arioso-en-re", "arioso-en-re", "plan.toml"),
         ("2026-12-13-intermezzo-primera-luz", "intermezzo-primera-luz", "plan.toml"),
         ("2026-12-13-lamento-camino-alto", "lamento-camino-alto", "plan.toml"),
         ("2026-12-13-largo-en-do", "largo-en-do", "plan.toml"),
         ("2026-12-13-romanza-en-sol", "romanza-en-sol", "plan.toml"),
         ("2026-12-13-romanza-en-vela", "romanza-en-vela", "plan.toml"),
         ("2026-12-14-humoresque-en-fa", "humoresque-en-fa", "plan.toml"),
         ("2026-12-14-rondo-brillante", "rondo-brillante", "plan.toml"),
         ("2026-12-14-tarantela-en-mi", "tarantela-en-mi", "plan.toml"),
         ("2026-12-14-csardas", "csardas", "plan.toml"),
         ("2026-12-15-scherzo-del-reloj", "scherzo-del-reloj", "plan.toml"),
         ("2026-12-15-scherzo-del-reloj", "scherzo-del-reloj-v3", "plan-v3.toml"),
         ("2026-12-15-vals-del-ultimo-baile", "vals-del-ultimo-baile", "plan.toml")]
ESCALARES = ["n_compases", "textura", "n_cad", "n_cad_todas", "formula_top", "formula_top_pct", "formulas_distintas",
             "formula_entropia", "llegada_top", "llegada_top_pct", "llegadas_distintas", "cad64_pct", "autentica_pct",
             "n_fuertes", "apoyaturas", "retardos", "pasos_acentuados", "apoy", "disonancias",
             "crom_acordes_16", "crom_notas_16", "crom_16", "crom_tipos", "diatonico_max", "primarios",
             "n_fuertes_largas", "apoy_largas", "figura_piano", "figura_tolerante", "n_saltos", "saltos_manual", "manual", "manual_relleno", "manual_estricto", "ligero",
             "manual_16"]
# medida, lado del aviso, clave del umbral, mínimo de datos (clave, valor)
BANDA = [("formula_top_pct", "max", "formula_max", ("n_cad", ag.MIN_CADENCIAS)),
         ("llegada_top_pct", "max", None, ("n_cad", ag.MIN_CADENCIAS)),
         ("apoy", "min", "apoy_min", ("n_fuertes", ag.MIN_FUERTES)),
         ("disonancias", "min", None, ("n_fuertes", ag.MIN_FUERTES)),
         ("crom_16", "min", "crom_min", ("n_compases", ag.MIN_COMPASES)),
         ("crom_16", "max", "crom_max", ("n_compases", ag.MIN_COMPASES)),
         ("crom_acordes_16", "max", None, ("n_compases", ag.MIN_COMPASES)),
         ("crom_notas_16", "min", None, ("n_compases", ag.MIN_COMPASES)),
         ("primarios", "max", None, ("n_compases", ag.MIN_COMPASES)),
         ("apoy_largas", "min", None, ("n_fuertes_largas", 12)),
         ("cad64_pct", "max", None, ("n_cad", ag.MIN_CADENCIAS)),
         ("figura_piano", "min", None, ("n_compases", ag.MIN_COMPASES)),
         ("figura_tolerante", "min", "figura_min", ("n_compases", ag.MIN_COMPASES)),
         ("manual", "max", "manual_max", ("n_saltos", ag.MIN_SALTOS)),
         ("manual_relleno", "max", None, ("n_saltos", ag.MIN_SALTOS)),
         ("manual_estricto", "max", None, ("n_saltos", ag.MIN_SALTOS))]
AVISOS = ["cadencia de fórmula", "sin apoyaturas", "diatonismo plano", "cromatismo de catálogo", "piano cambiante",
          "salto de manual"]
GRUPOS = ["maestros", "ped_menor", "ped_maestro", "pastiches_mel", "originales_mel", "pastiches_acomp",
          "originales_acomp", "nuestras"]


def _plano(r: dict) -> dict:
    out = {k: r.get(k) for k in ESCALARES}
    out["formulas"] = [x["formula"] for x in r["cadencias"] if not x["repite"]]
    out["crom_clases"] = r.get("crom_clases")
    return out


def _analisis(eventos, plan):
    return Analisis(construir_partes(eventos), eventos, plan, Hallazgo)


def _car(a, tempo_negra=None) -> str:
    if tempo_negra:
        return gl.caracter(float(tempo_negra))
    return gl.caracter(gl.negras_por_minuto(a, None)[1])


def medir_todo() -> dict:
    out: dict = {g: [] for g in GRUPOS}
    corpus = {}
    for man, clave in (("repertorio/corpus.toml", None), ("repertorio/corpus-pedagogico.toml", "nivel")):
        for p in tomllib.loads((RAIZ / man).read_text(encoding="utf-8"))["pieza"]:
            corpus.setdefault(p["id"], p)
            mel, baj = p.get("melodia"), p.get("bajo")
            if mel and baj and set(mel) & set(baj):
                continue                                  # cuerda sola: no hay acompañamiento
            try:
                ev = pe._eventos(RAIZ / p["ly"])
            except SystemExit as e:
                print("no compila", p["id"], e, file=sys.stderr)
                continue
            a = _analisis(ev, {"obra": {"unidad_tempo": p.get("pulso", "4")}})
            r = ag.medir(a, mel, baj, p.get("tonalidad"))
            grupo = "maestros" if clave is None else ("ped_" + ("menor" if p.get("nivel") == "menor" else "maestro"))
            out[grupo].append({"id": p["id"], "car": _car(a, p.get("tempo_negra")), "grupos": p.get("grupos", []),
                               "estilo": ag.estilo_de(None, p.get("compositor")), **_plano(r)})
            print(grupo, p["id"], flush=True)
    # pastiches de melodía (LLM) sobre la armonía del maestro, y de acompañamiento sobre la melodía del maestro
    claves = []
    for f in ("clave.json", "clave-validacion.json"):
        if (DS / "datos" / f).exists():
            claves += [("mel", DS, cod, info) for cod, info in
                       json.loads((DS / "datos" / f).read_text(encoding="utf-8")).items()]
    claves += [("acomp", DAC, cod, info) for cod, info in
               json.loads((DAC / "datos" / "clave.json").read_text(encoding="utf-8")).items()]
    for tipo, base, cod, info in sorted(claves, key=lambda x: x[2]):
        tsv = base / "salida" / cod / f"{cod}.eventos.tsv"
        orig = corpus.get(info["original"])
        if not tsv.exists() or orig is None:
            print("sin eventos u original", cod, file=sys.stderr)
            continue
        ev = leer_eventos(tsv)
        a = _analisis(ev, {"obra": {"unidad_tempo": info.get("pulso", "4")}})
        if tipo == "mel":
            mel, baj = ["melodia"], ["bajo"]
        else:
            mel, baj = ["melodia"], [info["pentagramas"][-1]]
        r = ag.medir(a, mel, baj, info.get("tonalidad"))
        est = ag.estilo_de(None, orig.get("compositor"))
        car = _car(a, orig.get("tempo_negra"))
        out[f"pastiches_{tipo}"].append({"id": cod, "original": info["original"], "car": car, "estilo": est,
                                         **_plano(r)})
        ev = pe._eventos(RAIZ / orig["ly"])
        a = _analisis(ev, {"obra": {"unidad_tempo": orig.get("pulso", "4")}})
        r = ag.medir(a, orig.get("melodia"), orig.get("bajo"), orig.get("tonalidad"), compases=tuple(info["compases"]))
        out[f"originales_{tipo}"].append({"id": cod, "original": info["original"], "car": car, "estilo": est,
                                          **_plano(r)})
        print("pastiche", cod, flush=True)
    for carpeta, slug, plan_f in OBRAS:
        ly = RAIZ / "obras" / carpeta / f"{slug}.ly"
        if not ly.exists():
            continue
        plan = tomllib.loads((ly.parent / plan_f).read_text(encoding="utf-8"))
        ev = pe._eventos(ly)
        a = _analisis(ev, plan)
        r = ag.medir(a)
        out["nuestras"].append({"id": slug, "car": ag._caracter(a),
                                "estilo": ag.estilo_de(plan.get("obra", {}).get("estilo")), **_plano(r)})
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


def _valida(fila: dict, minimo) -> bool:
    k, v = minimo
    return (fila.get(k) or 0) >= v


def _f(x, dec: int = 2) -> str:
    return "—" if x is None or x != x else f"{x:.{dec}f}"


def _xs(filas, medida, minimo, **filtro) -> list[float]:
    res = []
    for f in filas:
        if any(f.get(k) != v for k, v in filtro.items() if v is not None):
            continue
        if not _valida(f, minimo):
            continue
        x = f.get(medida)
        if isinstance(x, (int, float)) and x == x:
            res.append(float(x))
    return res


def _evaluar(f: dict) -> dict:
    return ag.evaluar(f | {"cadencias": []}, f["estilo"], f["car"])


def umbral_propuesto(d: dict, medida: str, lado: str, minimo, estilo: str, car: str) -> tuple[float | None, int]:
    """P90 (lado «max») o P10 («min») de los maestros del estilo y carácter; con menos de 12, los del estilo."""
    xs = _xs(d["maestros"], medida, minimo, estilo=estilo, car=car)
    if len(xs) < 12:
        xs = _xs(d["maestros"], medida, minimo, estilo=estilo)
    return (percentil(xs, 0.9 if lado == "max" else 0.1) if xs else None), len(xs)


def tablas(d: dict) -> list[str]:
    out = ["## Medidas por grupo (mediana [P10–P90] (n))", "",
           "Con el mínimo de datos de cada aviso. Pastiches y originales: fragmentos de 16–24 compases, sin mínimo.", "",
           "| Medida | Maestros | Menores | Maestros pedag. | Pastiches mel. | Originales mel. | Pastiches acomp. | "
           "Originales acomp. | Nuestras |", "|---|---|---|---|---|---|---|---|---|"]
    vistas = set()
    for medida, _, _, minimo in BANDA:
        if medida in vistas:
            continue
        vistas.add(medida)
        celdas = []
        for g in GRUPOS:
            mn = minimo if not g.startswith(("pastiches", "originales")) else (minimo[0], 0)
            xs = _xs(d[g], medida, mn)
            celdas.append(f"{_f(statistics.median(xs))} [{_f(percentil(xs, .1))}–{_f(percentil(xs, .9))}] ({len(xs)})"
                          if xs else "—")
        out.append(f"| `{medida}` | " + " | ".join(celdas) + " |")
    out += ["", "## Maestros por estilo y carácter: mediana [P10–P90] (n)", "",
            "| Medida | " + " | ".join(f"{e} {c}" for e in ag.ESTILOS for c in ("lento", "rapido")) + " |",
            "|---|" + "---|" * 6]
    vistas = set()
    for medida, _, _, minimo in BANDA:
        if medida in vistas:
            continue
        vistas.add(medida)
        celdas = []
        for e in ag.ESTILOS:
            for c in ("lento", "rapido"):
                xs = _xs(d["maestros"], medida, minimo, estilo=e, car=c)
                celdas.append(f"{_f(statistics.median(xs))} [{_f(percentil(xs, .1))}–{_f(percentil(xs, .9))}] ({len(xs)})"
                              if xs else "—")
        out.append(f"| `{medida}` | " + " | ".join(celdas) + " |")
    out += ["", "## Umbral del maestro (P90 o P10 por estilo y carácter; con < 12 maestros, del estilo) frente al de "
            "`analisis_gramatica.UMBRALES`", "",
            "| Umbral | " + " | ".join(f"{e} {c}: P (n) · actual" for e in ag.ESTILOS for c in ("lento", "rapido")) + " |",
            "|---|" + "---|" * 6]
    for medida, lado, clave, minimo in BANDA:
        if clave is None or clave == "figura_min":
            continue
        celdas = []
        for e in ag.ESTILOS:
            for c in ("lento", "rapido"):
                x, n = umbral_propuesto(d, medida, lado, minimo, e, c)
                act = ag.UMBRALES[e][c].get(clave)
                celdas.append(f"{_f(x)} ({n}) · {_f(act) if act is not None else '—'}")
        out.append(f"| `{clave}` | " + " | ".join(celdas) + " |")
    out += ["", "Apoyaturas (sin P10: muchos maestros no tienen ninguna). Fracción de maestros por debajo de cada "
            "corte, con un mínimo de notas en tiempo fuerte:", "",
            "| Estilo | mínimo de notas | n | 0 | < 1 % | < 2 % | < 3 % |", "|---|---:|---:|---:|---:|---:|---:|"]
    for e in ag.ESTILOS:
        for n_min in (24, 48, 80):
            fs = [f for f in d["maestros"] if f["estilo"] == e and (f.get("n_fuertes") or 0) >= n_min
                  and isinstance(f.get("apoy"), (int, float))]
            if fs:
                out.append(f"| {e} | {n_min} | {len(fs)} | " + " | ".join(
                    f"{100 * sum(f['apoy'] < c for f in fs) / len(fs):.0f} %" for c in (0.005, 0.01, 0.02, 0.03)) + " |")
    out += ["", "Figura del acompañamiento (tolerante), maestros por textura: P10 (n) · actual", ""]
    for t in ("cuerda-piano", "piano", "conjunto"):
        xs = _xs([f for f in d["maestros"] if f.get("textura") == t], "figura_tolerante", ("n_compases", ag.MIN_COMPASES))
        out.append(f"- {t}: mediana {_f(statistics.median(xs)) if xs else '—'}, P10 {_f(percentil(xs, .1)) if xs else '—'} "
                   f"({len(xs)}) · {_f(ag.FIGURA_MIN[t])}")
    out += ["", "## Tasa de aviso por grupo (umbrales actuales)", "",
            "| Grupo | n | " + " | ".join(AVISOS) + " | alguno |", "|---|---:|" + "---:|" * (len(AVISOS) + 1)]
    for g in GRUPOS:
        filtros = [(None, None)] + ([(e, None) for e in ag.ESTILOS] if g == "maestros" else [])
        for est, _ in filtros:
            fs = [f for f in d[g] if est is None or f["estilo"] == est]
            if not fs:
                continue
            avs = [_evaluar(f) for f in fs]
            celdas = [f"{sum(a in x for x in avs)} ({100 * sum(a in x for x in avs) / len(fs):.0f} %)" for a in AVISOS]
            alg = sum(bool(x) for x in avs)
            out.append(f"| {g}{f' ({est})' if est else ''} | {len(fs)} | " + " | ".join(celdas)
                       + f" | {alg} ({100 * alg / len(fs):.0f} %) |")
    out += ["", "## Pares pastiche–original (mismos compases): ¿cuál tiene más?", "",
            "| Medida | Pares | Pastiche > original | Pastiche < original | Iguales | Mediana pastiche · original |",
            "|---|---:|---:|---:|---:|---|"]
    for tipo, medidas in (("mel", ["apoy", "apoy_largas", "disonancias", "manual", "manual_relleno",
                                   "manual_estricto", "ligero", "crom_notas_16"]),
                          ("acomp", ["formula_top_pct", "llegada_top_pct", "cad64_pct", "crom_acordes_16", "primarios",
                                     "figura_piano", "figura_tolerante"])):
        orig = {f["id"]: f for f in d[f"originales_{tipo}"]}
        for m in medidas:
            pares = [(p.get(m), orig[p["id"]].get(m)) for p in d[f"pastiches_{tipo}"] if p["id"] in orig]
            pares = [(x, y) for x, y in pares if isinstance(x, (int, float)) and isinstance(y, (int, float))
                     and x == x and y == y]
            if not pares:
                continue
            mas = sum(x > y + 1e-9 for x, y in pares)
            menos = sum(x < y - 1e-9 for x, y in pares)
            out.append(f"| `{m}` ({tipo}) | {len(pares)} | {mas} | {menos} | {len(pares) - mas - menos} | "
                       f"{_f(statistics.median(x for x, _ in pares))} · {_f(statistics.median(y for _, y in pares))} |")
    out += ["", "## Nuestras obras", "",
            "| Obra | Estilo · carácter | cadencias (distintas) | fórmula más frecuente | llegada más frecuente | "
            "apoyaturas | cromatismo /16 c. (acordes + notas) | figura del piano (tolerante) | saltos de manual (de) | Avisos |",
            "|---|---|---:|---|---|---:|---|---:|---|---|"]
    for f in d["nuestras"]:
        av = _evaluar(f)
        out.append(f"| {f['id']} | {f['estilo']} · {f['car']} | {f['n_cad']} | {f['formula_top']} ({_f(f['formula_top_pct'])}) | "
                   f"{f['llegada_top']} ({_f(f['llegada_top_pct'])}) | {_f(f['apoy'], 3)} | {_f(f['crom_16'], 1)} "
                   f"({_f(f['crom_acordes_16'], 1)} + {_f(f['crom_notas_16'], 1)}) | {_f(f['figura_tolerante'], 1)} | "
                   f"{_f(f['manual'])} ({f['n_saltos']}) | {', '.join(av) or '—'} |")
    out += ["", "## Avisos en los maestros del corpus", ""]
    for f in d["maestros"]:
        av = _evaluar(f)
        if av:
            out.append(f"- {f['id']} ({f['estilo']}, {f['car']}): " + "; ".join(f"[{k}] {' · '.join(v)}" for k, v in av.items()))
    out += ["", "## Avisos en los menores del corpus pedagógico", ""]
    for f in d["ped_menor"]:
        av = _evaluar(f)
        if av:
            out.append(f"- {f['id']} ({f['estilo']}, {f['car']}): " + ", ".join(av))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--md", type=Path, help="escribir también las tablas en este fichero")
    ap.add_argument("--rehacer", action="store_true", help="volver a medir (si no, usa salida/_calibracion-gramatica.json)")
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
