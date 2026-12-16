"""No-copia (H8): busca en una obra células de melodía o de bajo copiadas de los modelos.

Compara secuencias de intervalos y duraciones (independientes de la tonalidad) de la melodía y del
bajo de la obra con las de una o varias obras del corpus (`repertorio/corpus.toml`) o con un .ly dado.

    python herramientas/no_copia.py obras/<c>/<obra>.ly --melodia cello --bajo piano-izq \\
        --contra arioso-bach [--contra otra-id] [--n 6]

Umbrales: una célula de **6 notas** de melodía (5 intervalos con el mismo ritmo) o de **8 notas** de
bajo idéntica a la del modelo es un aviso; dos o más, o una de 9+ notas, es copia. Las escalas y
arpegios puros (todos los intervalos de 1–2 semitonos en la misma dirección, o terceras apiladas)
no cuentan: son material común.
"""
from __future__ import annotations

import argparse
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas.analizar import construir_partes  # noqa: E402
from herramientas.perfil_estilo import _eventos, _linea, _notas_con_ligaduras  # noqa: E402


def lineas(ly: Path, mel: list[str], baj: list[str]):
    eventos = _eventos(ly)
    partes = construir_partes(eventos)
    notas = _notas_con_ligaduras(eventos, partes)
    inicio = {}
    for e in eventos:
        inicio.setdefault(e.compas, e.t - e.pos)
    m = _linea([n for p in mel if p in notas for n in notas[p]], alta=True)
    b = _linea([n for p in baj if p in notas for n in notas[p]], alta=False)
    return m, b, inicio


def _compas(inicio, t):
    return max((c for c in inicio if inicio[c] <= t + 1e-6), key=lambda c: inicio[c], default=1)


def _comun(ivs) -> bool:
    """Escala o arpegio puro: material de todos."""
    if all(1 <= abs(x) <= 2 for x in ivs) and (all(x > 0 for x in ivs) or all(x < 0 for x in ivs)):
        return True
    if all(3 <= abs(x) <= 4 for x in ivs) and (all(x > 0 for x in ivs) or all(x < 0 for x in ivs)):
        return True
    # fragmento de escala con una sola vuelta (sube y baja, o baja y sube, por grados) en células
    # cortas (≤ 6 notas): con el corpus desplegado aparece en decenas de obras; es material de todos
    if len(ivs) <= 5 and all(1 <= abs(x) <= 2 for x in ivs) and             sum(1 for i in range(len(ivs) - 1) if ivs[i] * ivs[i + 1] < 0) <= 1:
        return True
    # progresión por quintas (con o sin notas repetidas): bajo de secuencia, de todos
    sin_rep = {x for x in ivs if x != 0}
    if sin_rep and (sin_rep <= {5, -7} or sin_rep <= {-5, 7}):
        return True
    # octavas batidas (bajo en octavas que alternan arriba y abajo): textura, no tema
    if all(abs(x) >= 11 for x in ivs) and all(ivs[i] * ivs[i + 1] < 0 for i in range(len(ivs) - 1)):
        return True
    # bajo «tamburo» (notas repetidas con un solo cambio de grado): textura, no tema
    if sum(1 for x in ivs if x == 0) >= len(ivs) - 1 and all(abs(x) <= 2 for x in ivs):
        return True
    # … y en el bajo (8 notas), dos cambios de grado o de 3.ª entre grupos de notas repetidas
    # (do do do do si♭ si♭ si♭ si♭ la♭…): el motor de corcheas del largo barroco, de todos
    if len(ivs) >= 7 and sum(1 for x in ivs if x == 0) >= len(ivs) - 2 and all(abs(x) <= 3 for x in ivs):
        return True
    return len(set(ivs)) == 1


def firmas(linea, n: int, ritmo: bool = True):
    res = {}
    for i in range(len(linea) - n + 1):
        trozo = linea[i:i + n]
        ivs = tuple(b.midi - a.midi for a, b in zip(trozo, trozo[1:]))
        if _comun(ivs):
            continue
        base = trozo[0].dur or 1
        rit = tuple(round(x.dur / base, 3) for x in trozo[:-1]) if ritmo else ()
        res.setdefault((ivs, rit), []).append(i)
    return res


def coincidencias(obra, modelo, n, ritmo=True):
    fo, fm = firmas(obra, n, ritmo), firmas(modelo, n, ritmo)
    return [(k, fo[k], fm[k]) for k in fo if k in fm]


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("ly", type=Path)
    ap.add_argument("--melodia", default="cello")
    ap.add_argument("--bajo", default="piano-izq")
    ap.add_argument("--contra", action="append", required=True,
                    help="id del corpus (repertorio/corpus.toml) o ruta .ly (entonces usa --melodia-modelo)")
    ap.add_argument("--melodia-modelo", default=None)
    ap.add_argument("--bajo-modelo", default=None)
    ap.add_argument("--n", type=int, default=6)
    a = ap.parse_args(argv)
    corpus = {}
    ruta_corpus = RAIZ / "repertorio" / "corpus.toml"
    if ruta_corpus.exists():
        corpus = {p["id"]: p for p in tomllib.loads(ruta_corpus.read_text(encoding="utf-8")).get("pieza", [])}
    om, ob, inicio = lineas(a.ly, a.melodia.split(","), a.bajo.split(","))
    graves = 0
    for c in a.contra:
        if c in corpus:
            p = corpus[c]
            mm, mb, _ = lineas(RAIZ / p["ly"], list(p.get("melodia", [])), list(p.get("bajo", [])))
        else:
            mm, mb, _ = lineas(Path(c), (a.melodia_modelo or a.melodia).split(","),
                               (a.bajo_modelo or a.bajo).split(","))
        mel = coincidencias(om, mm, a.n)
        largas = coincidencias(om, mm, a.n + 3)
        baj = coincidencias(ob, mb, 8, ritmo=False)
        print(f"Frente a {c}: {len(mel)} célula(s) de {a.n} notas en la melodía, "
              f"{len(largas)} de {a.n + 3}+, {len(baj)} de 8 notas en el bajo")
        for (ivs, _), io, _im in mel[:10]:
            print(f"  melodía c. {_compas(inicio, om[io[0]].t)}: intervalos {ivs}")
        for (ivs, _), io, _im in baj[:10]:
            print(f"  bajo c. {_compas(inicio, ob[io[0]].t)}: intervalos {ivs}")
        if len(mel) >= 2 or largas or len(baj) >= 2:
            graves += 1
    print("Veredicto:", "COPIA: reescribir las células señaladas" if graves else "sin copia apreciable")
    return 1 if graves else 0


if __name__ == "__main__":
    sys.exit(main())
