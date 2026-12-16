# -*- coding: utf-8 -*-
"""Tablero de la calidad, obra por obra, en markdown: lo que dicen todos los evaluadores en un solo sitio.

Por obra (carpeta de `obras/`):
- **analizador**: compases, errores y avisos del último `informe-analisis.md` (y qué avisos);
- **licencias**: avisos que el plan deja a sabiendas (`[[licencias]]` de `plan.toml`), por cada 100 compases;
  si crecen, las reglas se están saltando en lugar de cumplirse;
- **crítico**: la media de cada ronda de crítica (`critica*.md`), en orden;
- **escala**: la fuerza Bradley–Terry de cada versión juzgada entera (logits; 0 = la media de las obras reales de su
  componente), con su intervalo, y si se distingue de las reales.

Y dos bloques del sistema:
- **canarios**: piezas cuya posición en la escala se conoce de antemano (el H0 negativo debajo de los reales,
  los reales cerca de 0). Si un canario se sale, hay que sospechar del juez, no de las obras;
- **ruido de los jueces**: resumen de `ruido_jueces.py`.

Uso:
    python -m herramientas.tablero [--salida evaluacion/tablero.md] [--estricto]
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas import escala_bt as BT  # noqa: E402
from herramientas import juicios as J  # noqa: E402
from herramientas import ruido_jueces as R  # noqa: E402

RAIZ = J.RAIZ
OBRAS = RAIZ / "obras"

# Carpeta de obra → prefijo de sus ids en el registro de juicios (cuando no es la primera palabra del slug)
PREFIJO = {
    "vals-del-ultimo-baile": "vals", "nocturno-dos-orillas": "nocturno", "scherzo-del-reloj": "scherzo",
    "rondo-brillante": "rondo", "romanza-en-vela": "en-vela", "tarantela-en-mi": "tarantela",
    "arioso-en-re": "arioso", "humoresque-en-fa": "humoresque",
}

# Canarios: (id, nivel, qué se espera)  — «abajo»: su fuerza debe ser < 0 (peor que la media de los reales)
CANARIOS = [
    ("lb02@h0:tema", "tema", "abajo"),
]

_RE_MEDIA_LINEA = re.compile(r"\*\*Media\*\*[^\n0-9]*?\*\*(\d[,.]\d+)"    # | **Media** | **3,6** |
                             r"|\*\*Media:?\s*(\d[,.]\d+)"                # **Media: 3,6.** / **Media 3,0**
                             r"|^Media\s*\*\*(\d[,.]\d+)", re.M)          # Media **3,5**
_RE_NUM = re.compile(r"(\d[,.]\d+)")


def nota_critica(ruta: Path) -> float | None:
    t = ruta.read_text(encoding="utf-8", errors="replace")
    m = _RE_MEDIA_LINEA.search(t)
    if m:
        return float(next(g for g in m.groups() if g).replace(",", "."))
    lineas = t.splitlines()
    for i, l in enumerate(lineas):   # tabla con «**Media**» como última columna de la cabecera
        if l.startswith("|") and "**Media**" in l and l.rstrip(" |").endswith("**Media**"):
            for fila in lineas[i + 2:i + 6]:
                if not fila.startswith("|"):
                    break
                ult = fila.rstrip(" |").split("|")[-1]
                n = _RE_NUM.search(ult)
                if n:
                    return float(n.group(1).replace(",", "."))
    return None


def informe_analizador(carpeta: Path) -> dict | None:
    ruta = carpeta / "informe-analisis.md"
    if not ruta.exists():
        return None
    t = ruta.read_text(encoding="utf-8", errors="replace")
    out = {"compases": None, "errores": None, "avisos": None, "tipos": []}
    m = re.search(r"Compases:\s*(\d+)", t)
    if m:
        out["compases"] = int(m.group(1))
    m = re.search(r"\*\*(\d+) errores?\*\*,\s*(\d+) avisos?", t)
    if m:
        out["errores"], out["avisos"] = int(m.group(1)), int(m.group(2))
    sec = t.split("## Avisos", 1)[1].split("\n## ", 1)[0] if "## Avisos" in t else ""
    out["tipos"] = re.findall(r"^- \*\*\[([^\]]+)\]\*\*", sec, re.M)
    return out


def licencias(carpeta: Path) -> int | None:
    ruta = carpeta / "plan.toml"
    if not ruta.exists():
        return None
    return len(re.findall(r"^\s*\[\[licencias\]\]", ruta.read_text(encoding="utf-8", errors="replace"), re.M))


def notas_critico(carpeta: Path) -> list[tuple[str, float | None]]:
    rutas = sorted(carpeta.glob("critica*.md"), key=lambda p: (J.fecha_de(p) or "", p.name))
    return [(p.stem, nota_critica(p)) for p in rutas]


def prefijo(carpeta: Path) -> str:
    slug = carpeta.name[11:] if re.match(r"\d{4}-\d\d-\d\d-", carpeta.name) else carpeta.name
    return PREFIJO.get(slug, slug.split("-")[0])


def _escala(js: list[dict], nivel: str):
    sel = BT.filtrar(js, nivel=nivel, estricto=True)
    return BT.ajustar(sel) if sel else None


def tablero(estricto: bool = True) -> str:
    js = J.leer(J.FICHERO)
    aj = _escala(js, "obra")
    L = ["# Tablero de la calidad", "",
         "Generado por `python -m herramientas.tablero`. Escala: Bradley–Terry sobre `evaluacion/juicios.jsonl` "
         "(juicios de obra entera; 0 = media de las obras reales de su componente; «sin decidir» si el intervalo "
         "al 95 % incluye el 0).", "",
         "| Obra | Compases | Errores | Avisos | Licencias / 100 c. | Crítico (rondas) | Escala (versiones) |",
         "|---|---:|---:|---:|---:|---|---|"]
    detalle_avisos = []
    for carpeta in sorted(p for p in OBRAS.iterdir() if p.is_dir()):
        ia = informe_analizador(carpeta)
        lic = licencias(carpeta)
        notas = notas_critico(carpeta)
        pre = prefijo(carpeta)
        esc = []
        if aj:
            for p in aj.piezas:
                if p.split("@")[0] == pre and ":" not in p:
                    s, lo, hi = aj.intervalo(p)
                    esc.append(f"{p.split('@')[1]}: {s:+.1f} ({lo:+.1f} a {hi:+.1f}) {BT.veredicto(lo, hi)}")
        comp = ia["compases"] if ia else None
        lic100 = f"{100 * lic / comp:.1f}" if lic is not None and comp else "—"
        crit = " → ".join((f"{n:.2f}".rstrip("0") + "0" * f"{n:.2f}".rstrip("0").endswith(".")).replace(".", ",") if n else "?" for _, n in notas) or "—"
        L.append(f"| {carpeta.name} | {comp or '—'} | {ia['errores'] if ia and ia['errores'] is not None else '—'} | "
                 f"{ia['avisos'] if ia and ia['avisos'] is not None else '—'} | {lic100} | {crit} | "
                 f"{'<br>'.join(esc) or '—'} |")
        if ia and ia["tipos"]:
            cuenta = Counter(ia["tipos"])
            detalle_avisos.append(f"- {carpeta.name}: " + ", ".join(
                f"{k} ×{v}" if v > 1 else k for k, v in cuenta.most_common()))
    if detalle_avisos:
        L += ["", "Avisos que quedan en la versión actual:", ""] + detalle_avisos
    L += ["", "## Canarios", "", "| Pieza | Nivel | Se espera | Fuerza | IC 95 % | Estado |", "|---|---|---|---:|---|---|"]
    for pid, nivel, esperado in CANARIOS:
        a = _escala(js, nivel)
        if not a or pid not in a.piezas:
            L.append(f"| {pid} | {nivel} | {esperado} | — | — | sin juicios |")
            continue
        s, lo, hi = a.intervalo(pid)
        ok = (s < 0) if esperado == "abajo" else (lo <= 0 <= hi)
        L.append(f"| {pid} | {nivel} | {esperado} | {s:+.2f} | {lo:+.2f} a {hi:+.2f} | "
                 f"{'en su sitio' if ok else '**fuera: revisar el juez**'} |")
    L += ["", "## Ruido de los jueces (resumen)", ""]
    for juez in sorted({j["juez"] for j in js}):
        mj = R._mejor([j for j in js if j["juez"] == juez], estricto)
        partes = []
        if mj:
            s = R.sesgo_posicion(mj)
            c = R.coherencia(mj)
            partes.append(f"gana A {R.pct(s['gana_a'], s['n'])}")
            if c["pares"]:
                partes.append(f"pares coherentes {R.pct(c['unanimes'], c['pares'])}")
        b = R.banco([j for j in js if j["juez"] == juez])
        if b["F"][3]:
            partes.append(f"banco F {R.pct(b['F'][0], b['F'][3])}")
        if b["S"][2]:
            partes.append(f"banco S {R.pct(b['S'][0], b['S'][2])}")
        L.append(f"- **{juez}**: " + "; ".join(partes))
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--salida", default=None)
    ap.add_argument("--no-estricto", action="store_true")
    a = ap.parse_args(argv)
    texto = tablero(not a.no_estricto)
    if a.salida:
        Path(a.salida).write_text(texto, encoding="utf-8")
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
