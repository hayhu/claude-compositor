"""Calibra los avisos de economía y repetición (`herramientas/analisis_economia.py`).

    python -m herramientas.calibrar_economia [--md tabla.md] [--corpus <toml> ...] [--git <carpeta>=<rev> ...] [obras ...]

Mide, sin plan, cada pieza de `repertorio/corpus.toml` (con su `melodia`, su `tempo_negra`, su
`pulso` y su `caracter`) y, con su plan, nuestras obras: las del catálogo (`obras/catalogo.md`) o
las que se den. Resume por carácter (lento y rápido) los percentiles que fijan los umbrales y
cuenta cuántas piezas harían saltar cada aviso con los umbrales actuales (`UMBRALES`).

Cuando el corpus se amplíe, basta con añadir las piezas a `corpus.toml` (con `caracter`,
`tempo_negra` y `pulso`), o dar sus ficheros con `--corpus` (uno por fichero, `corpus.toml`
incluido), y repetir este comando. Las piezas barrocas (grupos `barroco-cantabile` y
`vivaldi-lento`) y las de menos de `MIN_COMPASES` compases se miden, pero no cuentan para los
avisos de repetición: son de un solo tramo.

`--git <carpeta>=<rev>` mide una obra en la versión de git `rev` (p. ej.
`--git 2026-12-14-csardas=e7684ac`, cuando la carpeta tiene cambios a medias), en una carpeta
temporal: no toca `obras/` ni `salida/`.
"""
from __future__ import annotations

import argparse
import re
import statistics
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import analisis_economia as ae  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes, leer_eventos  # noqa: E402
from herramientas.compilar import carpeta_salida, compilar  # noqa: E402

BARROCOS = {"barroco-cantabile", "vivaldi-lento"}
# Fragmentos que cortan la forma: su 60–80 % no es el de la obra y el tema no tiene dónde volver.
# Se miden, pero no cuentan para los avisos de repetición. Añadir aquí los que entren en el corpus.
CORTAN_LA_FORMA = {
    "beethoven-kreutzer-presto": "solo la exposición",
    "beethoven-op30-2-finale": "hasta la reexposición (c. 1–165 de 328)",
}
# Piezas medidas en la anatomía que no están en corpus.toml: (ly, melodía, carácter, pulso).
EXTRA = {
    "faure-berceuse": ("repertorio/berceuse-faure.ly", ["violin"], "lento", "4."),
    "faure-sicilienne": ("repertorio/sicilienne-faure.ly", ["cello"], "lento", "4."),
}
COLUMNAS = ["car", "min", "comp", "lit", "var", "nuevo", "tirada", "ret4", "tema", "t_reg", "t_lit", "t_lit_c",
            "ideas_plan", "ideas_tir", "n6080", "fig", "base", "acel", "max_p", "marcas", "avisos"]
RESUMEN = ["lit", "var", "nuevo", "tirada", "ret4", "tema", "t_lit", "t_lit_c", "ideas_tir", "ideas_plan",
           "n6080", "fig", "base", "acel", "max_p", "marcas"]


def eventos_de(ly: Path, carpeta: Path | None = None):
    ly = ly.resolve()
    tsv = (carpeta or carpeta_salida(ly)) / f"{ly.stem}.eventos.tsv"
    if not tsv.exists() or tsv.stat().st_mtime < ly.stat().st_mtime:
        res = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
        if not res.ok or res.eventos is None:
            raise SystemExit(f"No compila: {ly}")
        tsv = res.eventos
    return leer_eventos(tsv)


def medir(ly: Path, plan: dict | None, mel=None, tempo_negra=None, pulso=None, carpeta: Path | None = None) -> dict:
    eventos = eventos_de(ly, carpeta)
    partes = construir_partes(eventos)
    a = Analisis(partes, eventos, plan, Hallazgo)
    largo = sum(a.largo[c] for c in a.compases)
    minutos = 4 * largo / tempo_negra if tempo_negra else None
    e = ae.Economia(a, mel=mel, minutos=minutos, tempo_negra=tempo_negra, pulso=pulso, ly=ly)
    m = e.medir()
    r = {"min": m["minutos"], "comp": m["compases"], "lit": m["reparto"]["literal"], "var": m["reparto"]["variado"],
         "nuevo": m["reparto"]["nuevo"], "tirada": m["tirada"], "ret4": m["retorno_literal_4c"],
         "tema": m["tema"]["pct"], "t_reg": len(m["tema"]["regresos"]), "t_lit": m["tema"]["literal_pct"],
         "t_lit_c": m["tema"]["compases_literales_pct"], "n6080": m["nuevo_60_80"],
         "fig": m["figura_piano"] if m["figura_piano"] is not None else float("nan"),
         "base": m["tempo"]["base_pct"], "acel": m["tempo"]["aceleracion"], "max_p": m["tempo"]["max"],
         "marcas": m["tempo"]["marcas"], "_m": m, "_a": a}
    r["ideas_tir"] = e.ideas(m["cat"])["por_min"] if not e.con_plan else _ideas_sin_plan(e, m)
    r["ideas_plan"] = m["ideas"]["por_min"] if e.con_plan else float("nan")
    if not m["tema"]["regresos"]:
        r["t_lit"] = r["t_lit_c"] = float("nan")
    return r


def _ideas_sin_plan(e, m) -> float:
    plan = e.con_plan
    e.con_plan = False
    try:
        return e.ideas(m["cat"])["por_min"]
    finally:
        e.con_plan = plan


def avisos(r: dict, cuenta_repeticion: bool) -> list[str]:
    m, u = r["_m"], ae.UMBRALES
    res = []
    if cuenta_repeticion:
        falla = ae.regreso_literal_falla(m)
        if falla:
            res.append("regreso")
            if m["ideas"]["por_min"] > u["ideas_min"]:
                res.append("ideas")
        if m["nuevo_60_80"] > u["reexpo_nueva"]:
            res.append("reexpo")
    ft = ae.tempo_falla(m["tempo"])
    if ft:
        res.append("tempo(" + ",".join(k for k, x in (("marcas", "marcas"), ("base", "base"), ("acel", "por encima del base"),
                                                       ("techo", "techo")) if any(x in f for f in ft)) + ")")
    return res


def fmt(k: str, v) -> str:
    if isinstance(v, str):
        return "rápido" if v == "rapido" else v
    if isinstance(v, list):
        return ", ".join(v) or "—"
    if v is None or v != v:
        return "—"
    if k in ("comp", "tirada", "t_reg", "marcas"):
        return f"{v:.0f}"
    if k in ("min", "ideas_plan", "ideas_tir", "fig"):
        return f"{v:.2f}".replace(".", ",")
    return f"{v:.0f}"


def fila(nombre: str, r: dict) -> str:
    return f"| {nombre} | " + " | ".join(fmt(k, r.get(k)) for k in COLUMNAS) + " |"


def percentil(xs: list[float], p: float) -> float:
    xs = sorted(xs)
    k = (len(xs) - 1) * p
    i = int(k)
    return xs[i] if i + 1 >= len(xs) else xs[i] + (xs[i + 1] - xs[i]) * (k - i)


def resumen(filas: list[tuple[str, dict]], titulo: str) -> list[str]:
    out = ["", f"### {titulo}", "", "| Grupo | Medida | n | mín | P10 | mediana | P90 | máx |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    grupos = {}
    for nombre, r in filas:
        grupos.setdefault(r["grupo"], []).append(r)
    for g, rs in grupos.items():
        for k in RESUMEN:
            xs = [r[k] for r in rs if isinstance(r.get(k), (int, float)) and r[k] == r[k]]
            if xs:
                out.append(f"| {g} | {k} | {len(xs)} | {min(xs):.1f} | {percentil(xs, .1):.1f} | {statistics.median(xs):.1f} | "
                           f"{percentil(xs, .9):.1f} | {max(xs):.1f} |")
    out += ["", "| Grupo | n | " + " | ".join(("regreso", "ideas", "reexpo", "tempo")) + " |", "|---|---:|---:|---:|---:|---:|"]
    for g, rs in grupos.items():
        cuenta = [sum(any(x.startswith(k) for x in r["avisos"]) for r in rs) for k in ("regreso", "ideas", "reexpo", "tempo")]
        out.append(f"| {g} | {len(rs)} | " + " | ".join(map(str, cuenta)) + " |")
    return out


def obras_del_catalogo() -> list[Path]:
    texto = (RAIZ / "obras/catalogo.md").read_text(encoding="utf-8")
    res = []
    for carpeta in re.findall(r"\]\(([^)/]+)/\)", texto):
        ly = RAIZ / "obras" / carpeta / f"{carpeta[11:]}.ly"
        if ly.exists():
            res.append(ly)
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("obras", nargs="*", type=Path, help="obras/<carpeta>/<slug>.ly (por defecto, las del catálogo)")
    ap.add_argument("--md", type=Path, help="escribir también las tablas en este fichero")
    ap.add_argument("--git", action="append", default=[], metavar="CARPETA=REV",
                    help="medir esa obra en la versión de git REV, en una carpeta temporal")
    ap.add_argument("--sin-corpus", action="store_true")
    ap.add_argument("--corpus", action="append", type=Path, metavar="TOML",
                    help="ficheros de corpus con [[pieza]] (por defecto, repertorio/corpus.toml; se pueden dar varios)")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    cab = ["| Pieza | " + " | ".join(COLUMNAS) + " |", "|---|" + "---:|" * len(COLUMNAS)]
    lineas = ["## Corpus (sin plan)", ""] + cab
    print("\n".join(lineas), flush=True)
    corpus: list[tuple[str, dict]] = []
    if not args.sin_corpus:
        piezas = []
        for f in args.corpus or [RAIZ / "repertorio/corpus.toml"]:
            piezas += tomllib.loads(Path(f).read_text(encoding="utf-8")).get("pieza", [])
        piezas += [{"id": k, "ly": ly, "melodia": mel, "caracter": car, "pulso": pul, "grupos": []}
                   for k, (ly, mel, car, pul) in EXTRA.items()]
        for p in piezas:
            try:
                r = medir(RAIZ / p["ly"], None, p.get("melodia"), p.get("tempo_negra"), p.get("pulso"))
            except SystemExit as e:
                print(f"| {p['id']} | no compila: {e} |", flush=True)
                continue
            r["car"] = p.get("caracter", "lento")
            barroco = bool(BARROCOS & set(p.get("grupos", [])))
            corto = r["comp"] < ae.MIN_COMPASES
            cortado = p["id"] in CORTAN_LA_FORMA
            r["grupo"] = ("barroco o corto" if barroco or corto else
                          "fragmento que corta la forma" if cortado else r["car"])
            r["avisos"] = avisos(r, not (barroco or corto or cortado))
            corpus.append((p["id"], r))
            lineas.append(fila(p["id"], r))
            print(lineas[-1], flush=True)
    lineas += ["", "## Nuestras obras (con plan)", ""] + cab
    print("\n".join(lineas[-4:]), flush=True)
    nuestras: list[tuple[str, dict]] = []
    tmp = Path(tempfile.mkdtemp(prefix="calibrar-economia-"))
    desde_git = dict(x.split("=", 1) for x in args.git)
    lys = args.obras or obras_del_catalogo()
    for carpeta in desde_git:
        if not any(ly.parent.name == carpeta for ly in lys):
            lys.append(RAIZ / "obras" / carpeta / f"{carpeta[11:]}.ly")
    for ly in lys:
        ly = ly.resolve()
        carpeta_tmp = None
        nombre = ly.stem
        if ly.parent.name in desde_git:
            rev = desde_git[ly.parent.name]
            carpeta_tmp = tmp / ly.parent.name
            carpeta_tmp.mkdir(parents=True, exist_ok=True)
            for f in (ly.name, "plan.toml"):
                rel = f"obras/{ly.parent.name}/{f}"
                contenido = subprocess.run(["git", "show", f"{rev}:{rel}"], cwd=RAIZ, capture_output=True, check=True).stdout
                (carpeta_tmp / f).write_bytes(contenido)
            ly = carpeta_tmp / ly.name
            nombre = f"{nombre} ({rev})"
        plan_p = ly.parent / "plan.toml"
        plan = tomllib.loads(plan_p.read_text(encoding="utf-8")) if plan_p.exists() else None
        try:
            r = medir(ly, plan, carpeta=carpeta_tmp)
        except SystemExit as e:
            print(f"| {nombre} | no compila: {e} |", flush=True)
            continue
        tempo = (plan or {}).get("obra", {}).get("tempo")
        r["car"] = "rapido" if r["_m"]["tempo"]["base_negras"] >= 100 else "lento"
        r["grupo"] = "nuestra"
        r["avisos"] = avisos(r, ae.aplica(r["_a"]))
        if not ae.aplica(r["_a"]):
            r["grupo"] = "nuestra, barroca o corta"
        nuestras.append((nombre, r))
        lineas.append(fila(nombre, r))
        print(lineas[-1], flush=True)
    res = resumen(corpus, "Corpus") + resumen(nuestras, "Nuestras obras")
    print("\n".join(res))
    lineas += res
    for nombre, r in nuestras:
        m = r["_m"]
        print(f"\n{nombre}: ideas (plan) {', '.join(m['ideas']['lista'])}; regresos {', '.join(m['ideas']['regresos']) or '—'}; "
              f"tema c. {m['tema']['inicio']}–{m['tema'].get('fin')}, regresos "
              + (", ".join(f"{x['inicio']}–{x['fin']}{'L' if x['literal'] else ''}" for x in m["tema"]["regresos"]) or "—")
              + f"; regreso literal más largo {m['tirada']} (c. {m['tirada_inicio']} = c. {m['tirada_origen']})")
    if args.md:
        args.md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
