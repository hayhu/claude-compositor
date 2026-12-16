"""Medidas objetivas de una interpretación (Claude no oye): ¿sigue la forma?

    python herramientas/medir_interpretacion.py obras/<obra>/<obra>.ly [--midi a.mid b.mid] [--mp3 a.mp3 b.mp3]

Compara cada MIDI interpretado (por defecto, salida/<obra>/<obra>.interpretado.mid) con el MIDI de
LilyPond de la partitura, pulso a pulso. Las fronteras y su nivel (1 frase, 2 período, 3 sección,
4 final) salen del plan con `interpretar.py` y son **las mismas para todas las versiones**, así que
una interpretación anterior se mide con la misma vara.

- **Tempo local**: L = duración tocada / duración escrita de cada pulso (solo el mapa de tempo: sin
  el microtiempo de cada nota). L > 1, más lento que lo escrito.
- **Correlación con la forma**: r de Pearson entre log L y el nivel de la frontera en el último pulso
  de cada frase (0 en los demás pulsos). Las subfrases y las fronteras elididas cuentan como 0.
- **Alargamiento final por nivel**: L del último pulso antes de la frontera (con el respiro) frente a
  la mediana de L en su frase, menos 1, en %. Referencias (sección 10 del informe): +14 % en Mozart y
  Haydn (Todd 1985); 14–57 % según el grupo en *Träumerei* (Penel y Drake 1998).
- **Rit. final**: tempo del último intervalo antes del último ataque frente a la mediana de los 8
  compases anteriores (Friberg y Sundberg 1999: 0,43 de media, 0,32–0,51, en 12 rit. de Bach).
- **Variabilidad del tempo** por perfil de sección: desviación típica de L / media, sin el rit. final
  (Penel y Drake: 15,3 % musical frente a 4,8 % «mecánico» en *Träumerei*).
- **Dinámica por frase**: rango de velocidad de la melodía (P90 − P10) y, con `--mp3`, el rango de
  sonoridad momentánea (400 ms, ponderación K) por frase (P90 − P10, en LU).
- **Duración**: total y del cuerpo (sin el rit. final) frente a la partitura.
"""

from __future__ import annotations

import argparse
import bisect
import math
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))


def _pearson(x: list[float], y: list[float]) -> float:
    if len(x) < 3:
        return float("nan")
    mx, my = statistics.fmean(x), statistics.fmean(y)
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if not sx or not sy:
        return float("nan")
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def _rangos(x: list[float]) -> list[float]:
    orden = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(orden):
        j = i
        while j + 1 < len(orden) and x[orden[j + 1]] == x[orden[i]]:
            j += 1
        for k in range(i, j + 1):
            r[orden[k]] = (i + j) / 2
        i = j + 1
    return r


def _spearman(x: list[float], y: list[float]) -> float:
    return _pearson(_rangos(x), _rangos(y))


def estructura(mid: Path, eventos: Path | None, plan: dict | None):
    """El intérprete sobre el MIDI de la partitura, hasta las frases (sin tocar nada)."""
    from herramientas import interpretar as I
    midi = I.leer_midi(mid)
    evs = I.leer_eventos(eventos) if eventos and Path(eventos).exists() else None
    it = I.Interprete(midi, evs, plan, I.Opciones(), ruta_eventos=eventos)
    it.analizar_articulacion()
    it.asignar_roles()
    it.construir_frases()
    return it


def pulsos(it) -> list[tuple[int, int]]:
    """(tick de inicio, tick de fin) de cada pulso de la partitura."""
    from herramientas.interpretar import _pulso_ticks
    res = []
    for c in it.compases:
        p = _pulso_ticks(c, it.q)
        t = c.ini
        while t < c.fin - 1:
            res.append((t, min(c.fin, t + p)))
            t += p
    return res


def medir(it, ruta_interpretado: Path, mp3: Path | None = None) -> dict:
    from herramientas.interpretar import MapaTempo, leer_midi
    mi = leer_midi(ruta_interpretado)
    esc = mi.division / it.q
    mapa_i = MapaTempo.de_midi(mi)
    mapa_o = it.mapa
    ps = pulsos(it)
    L, S = [], []                                     # tocada / escrita; segundos tocados por negra
    for a, b in ps:
        dw = mapa_o.segundos(b) - mapa_o.segundos(a)
        dp = mapa_i.segundos(b * esc) - mapa_i.segundos(a * esc)
        L.append(dp / dw if dw > 0 else 1.0)
        S.append(dp / max(1, b - a) * it.q)
    inis = [a for a, _ in ps]

    def k_de(tick: float) -> int:
        return max(0, bisect.bisect_right(inis, tick) - 1)

    frases = it.frases
    ultimo_ataque = max(n.ini for n in it.notas)
    k_final = k_de(ultimo_ataque - 1)                 # el pulso que acaba en el último ataque (o lo contiene)
    # Fuerza de frontera por pulso: el último pulso de cada frase lleva su nivel.
    fuerza = [0.0] * len(ps)
    por_nivel: dict[int, list[float]] = {1: [], 2: [], 3: [], 4: []}
    sonado: dict[int, list[float]] = {1: [], 2: [], 3: [], 4: []}   # con los rit. escritos: lo que se oye
    for f, sig in zip(frases, frases[1:]):
        if f.elidida:
            continue
        k = k_de(sig.ini - 1)
        fuerza[k] = float(min(f.nivel, 3))
        dentro = [L[j] for j in range(k_de(f.ini), k)]
        if dentro:
            por_nivel[min(f.nivel, 3)].append(100 * (L[k] / statistics.median(dentro) - 1))
            sonado[min(f.nivel, 3)].append(100 * (S[k] / statistics.median(S[j] for j in range(k_de(f.ini), k)) - 1))
    # rit. final: el último intervalo antes del último ataque, frente a la mediana de los 8 compases previos
    c_fin = it.compas_de(ultimo_ataque)
    n_c = it.compases.index(c_fin)
    ini_ref = it.compases[max(0, n_c - 10)].ini
    fin_ref = it.compases[max(0, n_c - 2)].ini
    ref = [L[j] for j in range(k_de(ini_ref), k_de(fin_ref))] or [1.0]
    k_pen = k_de(ultimo_ataque - 1)
    tempo_terminal = statistics.median(ref) / L[k_pen] if L[k_pen] else float("nan")
    fuerza[k_final] = 4.0
    dentro = [L[j] for j in range(k_de(frases[-1].ini), k_final)] if frases else []
    if dentro:
        por_nivel[4] = [100 * (L[k_final] / statistics.median(dentro) - 1)]
        sonado[4] = [100 * (S[k_final] / statistics.median(S[j] for j in range(k_de(frases[-1].ini), k_final)) - 1)]
    ref_s = [S[j] for j in range(k_de(ini_ref), k_de(fin_ref))] or [S[k_pen]]
    terminal_sonado = statistics.median(ref_s) / S[k_pen] if S[k_pen] else float("nan")
    pares_s = [(nivel, x) for nivel, xs in sonado.items() for x in xs]
    rho_s = _spearman([a for a, _ in pares_s], [b for _, b in pares_s])
    logL = [math.log(x) for x in L]
    r = _pearson(logL, fuerza)
    # Variabilidad del tempo por perfil (sin el último compás y medio).
    corte = k_de(it.compases[max(0, n_c - 2)].ini)
    cv: dict[str, list[float]] = {}
    for a, b, _, _, perfil in it.secciones:
        xs = [L[j] for j in range(k_de(a), min(k_de(b - 1) + 1, corte))]
        if len(xs) >= 4:
            cv.setdefault(perfil, []).extend(xs)
    cv_txt = {p: round(100 * statistics.pstdev(x) / statistics.fmean(x), 1) for p, x in cv.items()}
    cuerpo = [j for j in range(len(ps)) if j < corte]
    todo_cv = [L[j] for j in cuerpo]
    # Pulso dentro de la frase: sin los 2 pulsos antes de cada frontera (rit. y respiro) ni el final.
    cerca = set()
    for f, sig in zip(frases, frases[1:]):
        if not f.elidida:
            k = k_de(sig.ini - 1)
            cerca |= {k, k - 1}
    interior = [L[j] for j in cuerpo if j not in cerca]
    # ¿Crece el alargamiento con el nivel? Spearman entre nivel y alargamiento, en las fronteras.
    pares = [(nivel, x) for nivel, xs in por_nivel.items() for x in xs]
    rho = _spearman([a for a, _ in pares], [b for _, b in pares])
    # Dinámica de la melodía por frase (velocidades del MIDI interpretado, por altura y tick).
    notas_i = []
    for p, evs in enumerate(mi.pistas):
        for e in evs:
            if e.es_nota_on:
                notas_i.append((e.tick / esc, p, e.datos[1], e.datos[2]))
    # cada nota de la melodía de la partitura, con la velocidad de la nota tocada más cercana (misma
    # pista y altura; el microtiempo la mueve unos ms)
    melodia = []
    ons = sorted((n.ini, n.pista, n.altura) for n in it.notas if n.rol == "melodia")
    tol = it.q / 8
    por_clave: dict[tuple[int, int], list[tuple[float, int]]] = {}
    for t, p, h, v in notas_i:
        por_clave.setdefault((p, h), []).append((t, v))
    for ini, p, h in ons:
        cand = por_clave.get((p, h), [])
        mejor = min(cand, key=lambda x: abs(x[0] - ini), default=None)
        if mejor and abs(mejor[0] - ini) <= max(tol, 0.06 / max(1e-9, mapa_o.us_en(ini) / 1e6) * it.q):
            melodia.append((ini, mejor[1]))
    rango_frase = []
    for f in frases:
        vs = [v for t, v in melodia if f.ini <= t < f.fin]
        if len(vs) >= 6:
            q = statistics.quantiles(vs, n=10)
            rango_frase.append(q[-1] - q[0])
    vs_all = [v for _, v in melodia]
    res = {
        "pulsos": len(ps),
        "r_tempo_frontera": round(r, 3),
        "alargamiento_por_nivel_pct": {k: (round(statistics.median(v), 1), len(v)) for k, v in por_nivel.items() if v},
        "tempo_terminal": round(tempo_terminal, 2),
        "alargamiento_sonado_pct": {k: (round(statistics.median(v), 1), len(v)) for k, v in sonado.items() if v},
        "rho_sonado": round(rho_s, 2),
        "tempo_terminal_sonado": round(terminal_sonado, 2),
        "cv_tempo_pct": round(100 * statistics.pstdev(todo_cv) / statistics.fmean(todo_cv), 1) if todo_cv else None,
        "cv_tempo_por_perfil_pct": cv_txt,
        "cv_interior_pct": round(100 * statistics.pstdev(interior) / statistics.fmean(interior), 1) if interior else None,
        "rho_nivel_alargamiento": round(rho, 2),
        "vel_melodia_rango_frase": round(statistics.median(rango_frase), 1) if rango_frase else None,
        "vel_melodia_p5_p95": (round(statistics.quantiles(vs_all, n=20)[0]), round(statistics.quantiles(vs_all, n=20)[-1]))
        if len(vs_all) >= 20 else None,
        "duracion_partitura_s": round(mapa_o.segundos(it.fin_total), 1),
        "duracion_s": round(mapa_i.segundos(it.fin_total * esc), 1),
        "cuerpo_razon": round(sum(L[j] * (mapa_o.segundos(ps[j][1]) - mapa_o.segundos(ps[j][0])) for j in cuerpo)
                              / max(1e-9, sum(mapa_o.segundos(ps[j][1]) - mapa_o.segundos(ps[j][0]) for j in cuerpo)), 3),
    }
    if mp3 is not None and Path(mp3).exists():
        res["lu_rango_frase"] = rango_sonoridad(mp3, [(mapa_i.segundos(f.ini * esc), mapa_i.segundos(f.fin * esc))
                                                      for f in frases])
    return res


def rango_sonoridad(mp3: Path, tramos: list[tuple[float, float]]) -> float | None:
    """Mediana, entre frases, del rango de sonoridad momentánea (P90 − P10, LU) dentro de cada frase."""
    import numpy as np

    from herramientas.medir_sonido import SR, decodificar, momentanea
    paso = 0.1
    m = momentanea(decodificar(mp3), paso=paso)
    rangos = []
    for a, b in tramos:
        x = m[int(a / paso):int(b / paso) + 1]
        x = x[x > -50]
        if len(x) >= 10:
            p10, p90 = np.percentile(x, [10, 90])
            rangos.append(float(p90 - p10))
    _ = SR
    return round(statistics.median(rangos), 1) if rangos else None


def texto(nombre: str, m: dict) -> str:
    niv = m["alargamiento_por_nivel_pct"]
    nombres = {1: "frase", 2: "período", 3: "sección", 4: "final"}
    alarg = ", ".join(f"{nombres[k]} {v[0]:+.0f} % (n={v[1]})" for k, v in sorted(niv.items()))
    lineas = [f"== {nombre}",
              f"   r(log tempo local, nivel de frontera) = {m['r_tempo_frontera']:+.2f} en {m['pulsos']} pulsos",
              f"   alargamiento del último pulso (del intérprete, frente a la partitura): {alarg}",
              f"   ρ(nivel, alargamiento) en las fronteras = {m['rho_nivel_alargamiento']:+.2f}",
              f"   rit. final: tempo terminal {m['tempo_terminal']:.2f} del previo",
              "   lo que suena (con los rit. escritos): " + ", ".join(
                  f"{nombres[k]} {v[0]:+.0f} %" for k, v in sorted(m["alargamiento_sonado_pct"].items()))
              + f"; ρ = {m['rho_sonado']:+.2f}; tempo terminal {m['tempo_terminal_sonado']:.2f}",
              f"   variabilidad del tempo: {m['cv_tempo_pct']} %; dentro de la frase {m['cv_interior_pct']} % (por perfil: "
              + ", ".join(f"{k} {v} %" for k, v in m["cv_tempo_por_perfil_pct"].items()) + ")",
              f"   melodía: rango de velocidad por frase {m['vel_melodia_rango_frase']} (P10–P90; obra P5–P95 "
              f"{m['vel_melodia_p5_p95']})"
              + (f"; sonoridad por frase {m['lu_rango_frase']} LU" if m.get("lu_rango_frase") is not None else ""),
              f"   duración: {m['duracion_partitura_s']} s escrita → {m['duracion_s']} s; cuerpo ×{m['cuerpo_razon']}"]
    return "\n".join(lineas)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ly", type=Path)
    ap.add_argument("--midi", type=Path, nargs="*", help="MIDI interpretados (por defecto, <obra>.interpretado.mid)")
    ap.add_argument("--mp3", type=Path, nargs="*", help="sus MP3, en el mismo orden (para la sonoridad por frase)")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    import tomllib

    from herramientas.compilar import carpeta_salida, plan_de
    carpeta = carpeta_salida(args.ly)
    plan_ruta = plan_de(args.ly)
    plan = tomllib.loads(plan_ruta.read_text(encoding="utf-8")) if plan_ruta else None
    mid = carpeta / f"{args.ly.stem}.mid"
    tsv = carpeta / f"{args.ly.stem}.eventos.tsv"
    it = estructura(mid, tsv if tsv.exists() else None, plan)
    midis = args.midi or [carpeta / f"{args.ly.stem}.interpretado.mid"]
    mp3s = args.mp3 or [None] * len(midis)
    for m, a in zip(midis, mp3s):
        print(texto(m.name, medir(it, m, a)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
