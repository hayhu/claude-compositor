"""Calibra las comprobaciones de oficio (H9) con las obras reales del corpus y las nuestras.

    python -m herramientas.calibrar_oficio [obras/<a>/<a>.ly ...]

Imprime una tabla con las medidas de `analisis_oficio` para cada pieza del corpus
(`repertorio/corpus.toml`, con su melodía y su bajo) y para las obras dadas, con su plan.
"""
from __future__ import annotations

import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas import analisis_oficio as of  # noqa: E402
from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes  # noqa: E402

COLUMNAS = ["comp", "figura", "figura_pct", "bajo_racha", "bajo_comun", "regreso_bajo", "regreso_igual", "encima",
            "terceras", "celulas", "inversion", "par_int_100", "sept_int", "escalera", "bajo_min",
            "colores", "redundantes"]


def medir(ly: Path, plan: dict | None, mel=None, bajo=None) -> dict[str, float]:
    eventos = pe._eventos(ly)
    partes = construir_partes(eventos)
    a = Analisis(partes, eventos, plan, Hallazgo)
    m, acomp, b = of.pentagramas(a, mel, bajo)
    r: dict[str, float] = {"comp": len(a.compases)}
    n0 = max(1, len(a.compases))
    figs = of.figuras(a, acomp)
    r["figura"] = max((len(x) for rs in figs.values() for x in rs), default=0)
    r["figura_pct"] = max((100 * sum(len(x) for x in rs if len(x) >= 4) / n0 for rs in figs.values()), default=0)
    rs, comun = of.ritmo_bajo(a, b)
    r["bajo_racha"] = max((len(x) for x in rs), default=0)
    r["bajo_comun"] = comun
    reg = of.regresos(a, m, b)
    n = max(1, len(a.compases))
    r["regreso_bajo"] = 100 * sum(len(t) for t, _, _ in reg) / n
    r["regreso_igual"] = 100 * sum(len(t) for t, _, igual in reg if igual) / n
    r["encima"] = of.encima_del_solista(a, m)[0]
    r.update(of.melodia_huella(a, m))
    r["par_int_100"] = 100 * len(of.paralelas_interiores(a)) / n
    r["escalera"] = max((len(x) for x in of.escaleras(a, m)), default=0)
    graves = [x.midi for p in b for x in of._notas(a, p)]
    r["bajo_min"] = min(graves) if graves else 0
    r["redundantes"] = len(of.dinamicas_redundantes(a))
    if a.segmentos:
        r["sept_int"] = len(of.septimas_interiores(a))
        r["colores"] = len(of.catalogos(a))
    if a.segmentos:
        r["inversion"] = 100 * sum(s.acorde.bajo != s.acorde.fundamental for s in a.segmentos) / len(a.segmentos)
    return r


def fila(nombre: str, r: dict[str, float]) -> str:
    return f"| {nombre} | " + " | ".join(f"{r[k]:.0f}" if k in r else "—" for k in COLUMNAS) + " |"


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    corpus = tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]
    print("| Pieza | " + " | ".join(COLUMNAS) + " |")
    print("|---|" + "---:|" * len(COLUMNAS))
    for p in corpus:
        try:
            r = medir(RAIZ / p["ly"], None, p.get("melodia"), p.get("bajo"))
        except SystemExit as e:
            print(f"| {p['id']} | no compila: {e} |")
            continue
        print(fila(p["id"], r), flush=True)
    for ruta in argv:
        ly = Path(ruta)
        plan_p = ly.parent / "plan.toml"
        v = ly.stem.rsplit("-v", 1)
        if len(v) == 2 and (ly.parent / f"plan-v{v[1]}.toml").exists():
            plan_p = ly.parent / f"plan-v{v[1]}.toml"
        plan = tomllib.loads(plan_p.read_text(encoding="utf-8")) if plan_p.exists() else None
        print(fila(ly.stem, medir(ly, plan)), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
