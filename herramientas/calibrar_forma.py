"""Calibra los avisos de forma (`herramientas/analisis_forma.py`) con el corpus corregido.

    python -I herramientas/calibrar_forma.py [--rehacer] [--md docs/investigacion/calibracion-forma-tablas.md]

Mide, con `analisis_forma.medir` (el mismo código que el analizador):
- **maestros**: las piezas de `repertorio/corpus.toml`, enteras (también la cuerda sola);
- **pedagógico**: las de `repertorio/corpus-pedagogico.toml`, separadas por `nivel` (menor o maestro);
- **nuestras**: las obras de `obras/` con su plan (el plan solo dice quién lleva la melodía).

Carácter: rápido si hay 100 negras/min o más (`tempo_negra` del manifiesto, o los tempos de la partitura), como en
`analisis_gramatica`. Duración: `tempo_negra` en el corpus; los tempos de la partitura en nuestras obras. Las medidas
se guardan en `salida/_calibracion-forma.json` (con `--rehacer` se vuelven a medir). Imprime los percentiles de los
maestros por carácter y por duración, y la tasa de aviso de cada grupo con los umbrales de
`analisis_forma.UMBRALES`.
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

from herramientas import analisis_forma as af  # noqa: E402
from herramientas import analisis_global as gl  # noqa: E402
from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes  # noqa: E402

CACHE = RAIZ / "salida" / "_calibracion-forma.json"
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
         ("2026-12-15-vals-del-ultimo-baile", "vals-del-ultimo-baile", "plan.toml"),
         ("2026-12-15-vals-del-ultimo-baile", "vals-del-ultimo-baile-v3", "plan-v3.toml")]
ESCALARES = ["n_compases", "minutos", "n_secciones", "secciones_min", "materiales", "materiales_min", "largo_medio_c",
             "largo_medio_s", "tema_inicio", "tema_fin", "tema_pct", "tema_regresos", "tema_veces", "celula_dom",
             "celula_top3", "n_compases_mel", "contraste_max", "contraste_b", "n_contrastes", "unicas", "unicas_min",
             "regreso_pct", "celula_tema_fuera"]
GRUPOS = ["maestros", "ped_maestro", "ped_menor", "nuestras"]
NOMBRE_GRUPO = {"maestros": "Maestros", "ped_maestro": "Maestros pedagógicos", "ped_menor": "Menores",
                "nuestras": "Nuestras obras"}
MEDIDAS = [("secciones_min", "Secciones por minuto"), ("materiales_min", "Materiales distintos por minuto"),
           ("unicas_min", "Materiales que suenan una sola vez, por minuto"),
           ("regreso_pct", "Compases en secciones que vuelven (%)"),
           ("largo_medio_c", "Longitud media de la sección (c.)"), ("largo_medio_s", "Longitud media de la sección (s)"),
           ("tema_veces", "Veces que suena el tema entero o casi"), ("tema_pct", "El tema y sus regresos (% de la obra)"),
           ("celula_dom", "Compases con la célula rítmica dominante"), ("celula_top3", "Compases con las 3 células más frecuentes"),
           ("contraste_max", "Contraste rítmico máximo con el tema"), ("contraste_b", "Contraste rítmico de la sección B"),
           ("celula_tema_fuera", "Compases fuera del tema con la célula del tema")]


def _plano(r: dict) -> dict:
    out = {k: r.get(k) for k in ESCALARES}
    out["secciones"] = [f"{s['letra']}{s['inicio']}-{s['fin']}" for s in r["secciones"]]
    out["tema_enteros"] = r.get("tema_enteros")
    out["celula"] = af.celula_txt(r["celula"]) if r.get("celula") else None
    out["avisos"] = sorted(af.evaluar(r, r["caracter"]))
    out["caracter"] = r["caracter"]
    return out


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
            largo = sum(a.largo[c] for c in a.compases)
            tn = p.get("tempo_negra")
            minutos = 4 * largo / tn if tn else None
            try:
                r = af.medir(a, p.get("melodia"), minutos, tn, p.get("pulso"))
            except Exception as e:                         # una pieza rara no tumba la calibración
                print("falla", p["id"], repr(e), file=sys.stderr)
                continue
            grupo = "maestros" if clave is None else ("ped_" + ("menor" if p.get("nivel") == "menor" else "maestro"))
            out[grupo].append({"id": p["id"], "compositor": p.get("compositor"), "grupos": p.get("grupos", []),
                               **_plano(r)})
            print(grupo, p["id"], flush=True)
    for carpeta, slug, plan_f in OBRAS:
        ly = RAIZ / "obras" / carpeta / f"{slug}.ly"
        if not ly.exists():
            continue
        plan = tomllib.loads((ly.parent / plan_f).read_text(encoding="utf-8"))
        ev = pe._eventos(ly)
        a = _analisis(ev, plan)
        r = af.medir(a)
        out["nuestras"].append({"id": slug, **_plano(r)})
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


def _ok(x) -> bool:
    return isinstance(x, (int, float)) and x == x


def _f(x, dec: int = 2) -> str:
    return "—" if not _ok(x) else f"{x:.{dec}f}".replace(".", ",")


def _valida(f: dict) -> bool:
    return (f.get("n_compases") or 0) >= af.MIN_COMPASES


def _xs(filas, medida, **filtro) -> list[float]:
    res = []
    for f in filas:
        if not _valida(f):
            continue
        if any(f.get(k) != v for k, v in filtro.items() if v is not None):
            continue
        x = f.get(medida)
        if _ok(x):
            res.append(float(x))
    return res


def _celda(xs: list[float], dec: int = 2) -> str:
    if not xs:
        return "—"
    return f"{_f(statistics.median(xs), dec)} [{_f(percentil(xs, .1), dec)}–{_f(percentil(xs, .9), dec)}] ({len(xs)})"


def _duracion(f: dict) -> str:
    m = f.get("minutos") or 0
    return "< 1,5 min" if m < 1.5 else ("1,5–3 min" if m < 3 else ("3–6 min" if m < 6 else "≥ 6 min"))


DURACIONES = ["< 1,5 min", "1,5–3 min", "3–6 min", "≥ 6 min"]


def tablas(d: dict) -> list[str]:
    for g in GRUPOS:
        for f in d[g]:
            f["duracion"] = _duracion(f)
    out = ["## Medidas por grupo: mediana [P10–P90] (n)", "",
           f"Piezas de ≥ {af.MIN_COMPASES} compases.", "",
           "| Medida | " + " | ".join(NOMBRE_GRUPO[g] for g in GRUPOS) + " |", "|---|" + "---|" * len(GRUPOS)]
    for m, nombre in MEDIDAS:
        out.append(f"| {nombre} | " + " | ".join(_celda(_xs(d[g], m)) for g in GRUPOS) + " |")
    out += ["", "## Maestros por carácter: mediana [P10–P90] (n)", "",
            "| Medida | lento | rápido |", "|---|---|---|"]
    for m, nombre in MEDIDAS:
        out.append(f"| {nombre} | " + " | ".join(_celda(_xs(d["maestros"], m, caracter=c)) for c in ("lento", "rapido"))
                   + " |")
    out += ["", "## Maestros por duración: mediana [P10–P90] (n)", "",
            "| Medida | " + " | ".join(DURACIONES) + " |", "|---|" + "---|" * len(DURACIONES)]
    for m, nombre in MEDIDAS:
        out.append(f"| {nombre} | " + " | ".join(_celda(_xs(d["maestros"], m, duracion=x)) for x in DURACIONES) + " |")
    out += ["", "## Tasas de aviso", "",
            "| Grupo | n | " + " | ".join(f"`[{x}]`" for x in af.AVISOS) + " | alguno |", "|---|---:|" + "---:|" * (len(af.AVISOS) + 1)]
    for g in GRUPOS:
        fs = [f for f in d[g] if _valida(f)]
        if not fs:
            continue
        celdas = [f"{100 * sum(x in f['avisos'] for f in fs) / len(fs):.0f} %" for x in af.AVISOS]
        celdas.append(f"{100 * sum(bool(f['avisos']) for f in fs) / len(fs):.0f} %")
        out.append(f"| {NOMBRE_GRUPO[g]} | {len(fs)} | " + " | ".join(celdas) + " |")
        for c in ("lento", "rapido"):
            fc = [f for f in fs if f["caracter"] == c]
            if g == "maestros" and fc:
                celdas = [f"{100 * sum(x in f['avisos'] for f in fc) / len(fc):.0f} %" for x in af.AVISOS]
                celdas.append(f"{100 * sum(bool(f['avisos']) for f in fc) / len(fc):.0f} %")
                out.append(f"| — {c} | {len(fc)} | " + " | ".join(celdas) + " |")
    out += ["", "## Pieza a pieza", "",
            "| Grupo | Pieza | car. | min | c. | secc. | secc./min | mat./min | c./secc. | s/secc. | tema (veces · %) | "
            "célula dom. · top 3 | contraste máx. · B | avisos |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|"]
    for g in GRUPOS:
        for f in sorted(d[g], key=lambda f: f["id"]):
            out.append(f"| {NOMBRE_GRUPO[g]} | {f['id']} | {f['caracter']} | {_f(f['minutos'], 1)} | {f['n_compases']} | "
                       f"{f['n_secciones']} | {_f(f['secciones_min'], 1)} | {_f(f['materiales_min'], 1)} | "
                       f"{_f(f['largo_medio_c'], 1)} | {_f(f['largo_medio_s'], 0)} | {f['tema_veces']} · "
                       f"{_f(f['tema_pct'], 0)} % | {_f(f['celula_dom'])} · {_f(f['celula_top3'])} | "
                       f"{_f(f['contraste_max'])} · {_f(f['contraste_b'])} | "
                       + (", ".join(f["avisos"]) or "—") + " |")
    return out


def umbrales_propuestos(d: dict) -> list[str]:
    out = ["", "Umbrales propuestos (P90 o P10 de los maestros, por carácter):"]
    for m, lado in (("secciones_min", "max"), ("materiales_min", "max"), ("unicas_min", "max"), ("regreso_pct", "min"),
                    ("tema_veces", "min"), ("tema_pct", "min"), ("celula_tema_fuera", "max"),
                    ("celula_dom", "max"), ("celula_top3", "max"), ("contraste_max", "min"), ("contraste_b", "min")):
        for c in ("lento", "rapido"):
            xs = _xs(d["maestros"], m, caracter=c)
            p = percentil(xs, 0.9 if lado == "max" else 0.1)
            extra = f", P95 = {_f(percentil(xs, 0.95))}" if m == "celula_dom" else ""
            out.append(f"  {m} {c}: {'P90' if lado == 'max' else 'P10'} = {_f(p)}{extra} (n {len(xs)})")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rehacer", action="store_true")
    ap.add_argument("--md", type=Path)
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args.rehacer or not CACHE.exists():
        d = medir_todo()
    else:
        d = json.loads(CACHE.read_text(encoding="utf-8"))
        # los avisos se recalculan con los umbrales actuales
        for g in GRUPOS:
            for f in d[g]:
                f["avisos"] = sorted(af.evaluar(f, f["caracter"]))
    lineas = tablas(d) + umbrales_propuestos(d)
    texto = "\n".join(lineas)
    print(texto)
    if args.md:
        args.md.write_text("# Calibración de la forma: tablas\n\nGenerado por `python -I herramientas/calibrar_forma.py "
                           "--md …`.\n\n" + "\n".join(tablas(d)) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
