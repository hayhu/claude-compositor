# -*- coding: utf-8 -*-
"""Controles para el relleno con el AMT: el dúo melodía–bajo de una obra, en eventos del Anticipatory Music Transformer.

Prueba exploratoria, aparte del compositor: no toca obras/ ni herramientas/. Lee la partitura con el medidor de estilo
(`perfil_estilo.Medidor`) y escribe un JSON con:
- `melodia`: la parte solista (violonchelo o violín), tal cual;
- `bajo`: la nota más grave de la mano izquierda que ataca en cada pulso (el bajo del dúo del método 2: el arpegio
  de la m. i. se queda en su primera nota, que dura hasta el bajo siguiente);
- `piano`: el piano original (para el prompt de la introducción y para comparar);
- `seg_redonda`: segundos por redonda (tempo de negra fijo), y el resto de datos para volver a LilyPond.

    python -X utf8 docs/investigacion/amt-relleno/preparar.py <obra.ly> <salida.json> --tonalidad "fa# menor" \
        --pulso 4. --tempo-negra 78
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
from herramientas import perfil_estilo as pe  # noqa: E402

TIME_RES = 100          # ticks por segundo del AMT
MAX_DUR = 1000
EPS = 1e-6


def instrumento(pent: str) -> int:
    p = pent.lower()
    if "cello" in p or "chelo" in p:
        return 42
    if p.startswith("viola"):
        return 41
    if "viol" in p:
        return 40
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ly")
    ap.add_argument("salida")
    ap.add_argument("--tonalidad", required=True)
    ap.add_argument("--pulso", default="4")
    ap.add_argument("--tempo-negra", type=float, required=True)
    a = ap.parse_args()

    ly = Path(a.ly).resolve()
    m = pe.Medidor(ly, a.tonalidad, a.pulso, [], [])
    seg = 4 * 60 / a.tempo_negra
    u = pe.unidad_pulso(a.pulso)          # el pulso, en redondas

    def ev(t, d, k):
        return [round(TIME_RES * t * seg), max(1, min(MAX_DUR - 1, round(TIME_RES * d * seg))), k]

    solista = [p for p in m.notas if not p.startswith("piano")]
    izq = [p for p in m.notas if p.startswith("piano-izq")]
    der = [p for p in m.notas if p.startswith("piano-der")]
    if len(solista) != 1 or not izq or not der:
        raise SystemExit(f"pentagramas inesperados: {list(m.notas)}")
    sol = solista[0]

    melodia = [ev(n.t, n.dur, instrumento(sol) * 128 + n.midi) for n in m.notas[sol]]

    # bajo: la nota más grave de la m. i. que ataca en un pulso; dura hasta el bajo siguiente (o hasta que acaba)
    compas_de = sorted(m.inicio.items(), key=lambda x: x[1])

    def en_pulso(t):
        ini = max((v for _, v in compas_de if v <= t + EPS), default=0.0)
        r = (t - ini) / u
        return abs(r - round(r)) < 1e-4

    por_t: dict[float, pe.N] = {}
    for p in izq:
        for n in m.notas[p]:
            k = round(n.t, 6)
            if en_pulso(n.t) and (k not in por_t or n.midi < por_t[k].midi):
                por_t[k] = n
    ts = sorted(por_t)
    bajo_n = []
    for i, t in enumerate(ts):
        n = por_t[t]
        fin_sig = ts[i + 1] if i + 1 < len(ts) else n.fin
        fin = max(n.fin, min(fin_sig, n.t + 2 * u)) if n.fin < fin_sig else n.fin
        mismo_compas = bajo_n and max(v for _, v in compas_de if v <= t + EPS) <= bajo_n[-1][0] + EPS
        if bajo_n and mismo_compas and bajo_n[-1][2] == n.midi and abs(bajo_n[-1][0] + bajo_n[-1][1] - t) < EPS:
            bajo_n[-1] = (bajo_n[-1][0], fin - bajo_n[-1][0], n.midi)      # la misma nota en el mismo compás: una sola
            continue
        bajo_n.append((t, fin - t, n.midi))
    bajo = [ev(t, d, k) for t, d, k in bajo_n]

    piano = sorted(ev(n.t, n.dur, n.midi) for p in izq + der for n in m.notas[p])
    salida = {
        "obra": str(ly.relative_to(RAIZ)).replace("\\", "/"),
        "tonalidad": a.tonalidad, "pulso": a.pulso, "tempo_negra": a.tempo_negra, "seg_redonda": seg,
        "solista": sol, "fin": round(TIME_RES * m.t1 * seg),
        "compases": {str(c): v for c, v in m.inicio.items()},
        "melodia": sorted(melodia), "bajo": sorted(bajo), "piano": piano,
        # en redondas, para volver a LilyPond sin perder nada
        "melodia_redondas": [[n.t, n.dur, n.midi] for n in m.notas[sol]],
        "bajo_redondas": [list(x) for x in bajo_n],
    }
    Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
    Path(a.salida).write_text(json.dumps(salida), encoding="utf-8")
    print(f"melodía {len(melodia)} · bajo {len(bajo)} · piano original {len(piano)} · {m.t1 * seg:.0f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
