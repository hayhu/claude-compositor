"""¿Cuántas veces ponen los maestros una nota ajena corta que se resuelve por grado en su pulso? (16-12-2026)

    python -I herramientas/calibrar_figura.py [--rehacer] [--obras <ly> ...]

Calibra la excepción de figura de `[armonía]` («notas ajenas en el 1.er tiempo», `analisis_musical.figura`): una
nota de la melodía que no es del acorde, corta (≤ ½ pulso), que va por grado (1–2 semitonos) a la nota siguiente de
su voz, que llega dentro del mismo pulso o en el ataque del siguiente y es del acorde. Es la bordadura o la nota de
paso; **acentuada** si cae en el ataque del pulso (la del giro de la tarantela de m29 y las semicorcheas del
estribillo rápido).

Sin plan, el acorde de cada instante se estima con lo que suena en las demás partes (acompañamiento y bajo): hace
falta que suenen al menos dos clases de altura. Mide, por maestro de `repertorio/corpus.toml` con melodía acompañada
(como `calibrar_caracter.py`), por carácter (rápido con ♩ ≥ 100):
- `acent_10c`: figuras acentuadas por cada 10 compases;
- `compases_pct`: % de compases con alguna figura acentuada;
- `todas_10c`: figuras de cualquier clase (acentuadas o no) por cada 10 compases;
- `acent_pct_ajenas`: de las notas ajenas cortas en el ataque del pulso, qué parte son figura (las demás: saltos,
  notas que no resuelven, apoyaturas largas…).
Con `--obras`, las mismas medidas en nuestras partituras (melodía: el primer pentagrama que no es piano; pulso, el
del plan junto a la partitura).

Informe: `docs/investigacion/fricciones-analizador-2.md` §5.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

CACHE = RAIZ / "salida" / "_calibracion-figura.json"
EPS = 1e-6


def medir(ev, mel: list[str], pulso: float) -> dict:
    from herramientas.analizar import construir_partes
    from herramientas.perfil_estilo import _notas_con_ligaduras
    partes = construir_partes(ev)
    notas = _notas_con_ligaduras(ev, partes)
    inicio: dict[int, float] = {}
    for e in ev:
        inicio.setdefault(e.compas, e.t - e.pos)
    cs = sorted(inicio)
    ini = [inicio[c] for c in cs]
    import bisect

    def compas_de(t):
        return cs[max(0, bisect.bisect_right(ini, t + EPS) - 1)]

    mel_p = [p for p in mel if p in notas] or list(notas)[:1]
    por_t: dict[float, object] = {}
    for p in mel_p:
        for n in notas[p]:
            k = round(n.t, 6)
            if k not in por_t or n.midi > por_t[k].midi:
                por_t[k] = n
    linea = [por_t[k] for k in sorted(por_t)]
    fines = [min(x.t + x.dur, y.t) for x, y in zip(linea, linea[1:])] + ([linea[-1].t + linea[-1].dur] if linea else [])
    acomp = sorted((n for p, ns in notas.items() if p not in mel_p for n in ns), key=lambda n: n.t)
    t_acomp = [n.t for n in acomp]

    def clases(t):
        hasta = bisect.bisect_right(t_acomp, t + EPS)
        return {n.midi % 12 for n in acomp[max(0, hasta - 400):hasta] if n.t <= t + EPS < n.t + n.dur}

    acent = todas = ajenas_cortas_acent = 0
    con_figura: set[int] = set()
    for i, n in enumerate(linea[:-1]):
        dur = fines[i] - n.t
        if dur > pulso / 2 + EPS:
            continue
        c = compas_de(n.t)
        rel = (n.t - inicio[c]) / pulso
        en_pulso = abs(rel - round(rel)) < 1e-4
        ac = clases(n.t)
        if len(ac) < 2 or n.midi % 12 in ac:
            continue
        if en_pulso:
            ajenas_cortas_acent += 1
        m = linea[i + 1]
        fin_pulso = inicio[c] + (int(rel + 1e-4) + 1) * pulso
        if not (1 <= abs(m.midi - n.midi) <= 2) or m.t > fines[i] + EPS or m.t > fin_pulso + EPS:
            continue
        am = clases(m.t)
        if len(am) < 2 or m.midi % 12 not in am:
            continue
        todas += 1
        if en_pulso:
            acent += 1
            con_figura.add(c)
    n_c = max(1, len(cs))
    return {"compases": len(cs), "acent": acent, "todas": todas, "ajenas_cortas_acent": ajenas_cortas_acent,
            "acent_10c": round(10 * acent / n_c, 2), "todas_10c": round(10 * todas / n_c, 2),
            "compases_pct": round(100 * len(con_figura) / n_c, 1),
            "acent_pct_ajenas": round(100 * acent / ajenas_cortas_acent, 1) if ajenas_cortas_acent else None}


def medir_pieza(p: dict) -> dict | None:
    from herramientas.analisis_global import caracter
    from herramientas.perfil_estilo import _eventos, unidad_pulso
    try:
        ev = _eventos(RAIZ / p["ly"])
    except SystemExit:
        return None
    r = medir(ev, p["melodia"], unidad_pulso(p.get("pulso", "4")))
    return {"id": p["id"], "car": caracter(float(p.get("tempo_negra") or 60)), "tipo": p.get("tipo")} | r


def medir_obra(ly: Path) -> dict:
    from herramientas.analizar import construir_partes
    from herramientas.perfil_estilo import _eventos, unidad_pulso
    ev = _eventos(ly)
    plan = ly.parent / "plan.toml"
    pulso = "4"
    if plan.exists():
        pulso = str(tomllib.loads(plan.read_text(encoding="utf-8")).get("obra", {}).get("unidad_tempo", "4"))
    mel = [p.pentagrama for p in construir_partes(ev) if p.instrumento != "piano" and p.notas][:1]
    return {"id": str(ly.relative_to(RAIZ).as_posix()), "pulso": pulso} | medir(ev, mel, unidad_pulso(pulso))


def percentil(xs, q):
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * q
    i = int(k)
    return xs[i] if i + 1 >= len(xs) else xs[i] + (xs[i + 1] - xs[i]) * (k - i)


def tabla(d: list[dict]) -> list[str]:
    out = ["| Medida | Carácter | n | P10 | P50 | P90 | máx. | maestros con alguna |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    for m in ("acent_10c", "compases_pct", "todas_10c", "acent_pct_ajenas"):
        for car in ("rapido", "lento"):
            xs = [f[m] for f in d if f["car"] == car and f[m] is not None]
            alguna = sum(1 for f in d if f["car"] == car and f["acent"] > 0)
            n = sum(1 for f in d if f["car"] == car)
            out.append(f"| `{m}` | {car} | {len(xs)} | {percentil(xs, .1):.1f} | {statistics.median(xs):.1f} | "
                       f"{percentil(xs, .9):.1f} | {max(xs):.1f} | {alguna} de {n} |")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rehacer", action="store_true")
    ap.add_argument("--obras", nargs="*", type=Path, default=[])
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if a.rehacer or not CACHE.exists():
        piezas = [p for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]
                  if p.get("melodia") and p.get("bajo") and not set(p["melodia"]) & set(p["bajo"])]
        d = [r for p in piezas if (r := medir_pieza(p))]
        CACHE.write_text(json.dumps(d, ensure_ascii=False, indent=0), encoding="utf-8")
    else:
        d = json.loads(CACHE.read_text(encoding="utf-8"))
    print("\n".join(tabla(d)))
    print()
    rap = sorted((f for f in d if f["car"] == "rapido"), key=lambda f: -f["acent_10c"])
    print("Rápidos con más figuras acentuadas:", "; ".join(f"{f['id']} {f['acent_10c']}" for f in rap[:8]))
    for ly in a.obras:
        r = medir_obra(ly.resolve())
        print(f"- {r['id']} (pulso {r['pulso']}): acent_10c {r['acent_10c']}, compases_pct {r['compases_pct']}, "
              f"todas_10c {r['todas_10c']}, acent_pct_ajenas {r['acent_pct_ajenas']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
