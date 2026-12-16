"""¿Suman los compases del texto de `partitura_texto`? Antes y después del arreglo (paso 0).

Para cada pieza de los dos manifiestos, con sus eventos ya compilados (salida/<id>/<id>.eventos.tsv),
escribe cada compás interior con la función de antes (`_partitura_texto_antes.py`, copia de la versión
de git) y con la de ahora, y cuenta los compases en que alguna voz no suma su `measureLength`.

    python -I docs/investigacion/evaluador-banda/comprobar_texto.py   → datos/texto-suma.json
"""
from __future__ import annotations

import json
import sys
import tomllib
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(AQUI))

from herramientas import partitura_texto as PT  # noqa: E402
from herramientas.analizar import construir_partes, leer_eventos  # noqa: E402
import _partitura_texto_antes as ANTES  # noqa: E402


def compases(tsv: Path):
    eventos = leer_eventos(tsv)
    partes = construir_partes(eventos)
    etiqueta = {p.pentagrama: p.etiqueta for p in partes}
    notas = {(p.pentagrama, round(n.t, 6), n.midi): n for p in partes for n in p.notas}
    por: dict = defaultdict(lambda: defaultdict(list))
    largo: dict[int, float] = {}
    for e in eventos:
        if e.gracia or e.pentagrama not in etiqueta:
            continue
        if e.tipo == "nota":
            n = notas[(e.pentagrama, round(e.t, 6), int(e.valores[0]))]
            por[e.compas][e.pentagrama].append({"tipo": "nota", "pos": e.pos, "dur": n.dur, "midi": n.midi,
                                                 "nombre": n.nombre, "liga": False, "voz": e.voz})
            largo.setdefault(e.compas, e.long_compas)
        elif e.tipo == "silencio":
            por[e.compas][e.pentagrama].append({"tipo": "silencio", "pos": e.pos, "dur": float(e.valores[0]),
                                                 "voz": e.voz})
            largo.setdefault(e.compas, e.long_compas)
        elif e.tipo == "multi":
            k = max(1, round(float(e.valores[0]) / e.long_compas)) if e.long_compas else 1
            for i in range(k):
                por[e.compas + i][e.pentagrama].append({"tipo": "silencio", "pos": 0.0, "dur": e.long_compas,
                                                         "voz": e.voz})
                largo.setdefault(e.compas + i, e.long_compas)
    return por, largo


def suma_antes(linea: str) -> list[Fraction]:
    total = Fraction(0)
    for trozo in linea.split(" · "):
        trozo = trozo.strip()
        if not trozo or trozo == "(nada)":
            continue
        veces = 1
        if " ×" in trozo:
            trozo, n = trozo.rsplit(" ×", 1)
            veces = int(n)
        total += PT._leer_negras(trozo.rsplit(" ", 1)[1]) * veces
    return [total]


def main() -> int:
    piezas = []
    for man in ("repertorio/corpus.toml", "repertorio/corpus-pedagogico.toml"):
        piezas += tomllib.loads((RAIZ / man).read_text(encoding="utf-8"))["pieza"]
    tot = {"antes": [0, 0], "ahora": [0, 0]}
    por_pieza = {}
    for p in piezas:
        ly = Path(p["ly"])
        tsv = RAIZ / "salida" / ly.stem / f"{ly.stem}.eventos.tsv"
        por, largo = compases(tsv)
        import copy
        por_ahora = copy.deepcopy(por)
        PT.partir_en_barras(por_ahora, dict(largo))
        cs = sorted(por)
        res = {"antes": [0, 0], "ahora": [0, 0]}
        for c in cs[1:-1]:
            L = Fraction(largo[c] * 4).limit_denominator(96)
            if L <= 0:
                continue
            mal_a = mal_b = False
            for pent, evs in por[c].items():
                a = suma_antes(ANTES.texto_pentagrama(evs, c))
                b = PT.duracion_texto(PT.texto_pentagrama(por_ahora[c][pent], c, largo[c]))
                mal_a |= any(abs(x - L) > Fraction(1, 48) for x in a)
                mal_b |= any(abs(x - L) > Fraction(1, 48) for x in b)
            for k, mal in (("antes", mal_a), ("ahora", mal_b)):
                res[k][0] += 1
                res[k][1] += int(mal)
                tot[k][0] += 1
                tot[k][1] += int(mal)
        por_pieza[p["id"]] = res
    resumen = {k: {"compases": n, "no_suman": m, "pct": round(100 * m / n, 2)} for k, (n, m) in tot.items()}
    peores = sorted(por_pieza.items(), key=lambda kv: -kv[1]["ahora"][1])[:15]
    (AQUI / "datos").mkdir(exist_ok=True)
    (AQUI / "datos" / "texto-suma.json").write_text(json.dumps(
        {"resumen": resumen, "peores_ahora": peores, "por_pieza": por_pieza}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(json.dumps(resumen, ensure_ascii=False))
    for k, v in peores:
        print(k, v)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
