"""Rasgos del evaluador de banda, todos, por tramo, para las reglas del método 2.1.

    python -I docs/investigacion/metodo-2-1/rasgos_reglas.py <ly> --tonalidad "sol mayor" --pulso 2. [--melodia cello]

Imprime, por rasgo de la lista REGLAS, el valor de cada tramo, la mediana y la banda de los maestros (P10–P90),
con la mediana del menor. Usa el código de herramientas/evaluador.py sin cambiarlo.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
sys.stdout.reconfigure(encoding="utf-8")
from herramientas import evaluador as E  # noqa: E402

REGLAS = {
    "repetición variada": ["eco_literal", "eco_variado", "eco_transportado", "motivo_literal", "motivo_variado",
                           "textura_compas_literal", "ritmo_compas_repetido"],
    "bajo con el canto": ["mov_directo", "mov_oblicuo", "mov_contrario", "estructura", "imperfectas",
                          "bl_b_cambia_pc", "bajo_por_grados"],
    "vocabulario armónico": ["h_vocabulario", "h_acordes_por_compas", "ac_hr_cambios_compas", "ac_voc_entropia",
                             "ac_voc_primarios", "ac_inversiones"],
    "sorpresa nota a nota": ["entropia_prediccion", "ic_medio", "repeticion_nota", "entropia_intervalos", "ambito"],
    "frase": ["frase_pulsos", "frases_por_compas", "ritmo_compases_distintos", "ac_fig_dominante"],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ly", type=Path)
    ap.add_argument("--tonalidad", required=True)
    ap.add_argument("--pulso", default="4")
    ap.add_argument("--melodia", nargs="*", default=None)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    B, M, mod, ltm = E._modulos()
    vs, _ = E.tramos(a.ly, a.tonalidad, a.pulso, a.melodia or E.SOLISTAS, ["piano-izq"])
    por = []
    for fs, fk, (x, y) in vs:
        r = M.rasgos(fs, fk, ltm)
        if r:
            por.append(((x, y), r))
    banda = json.loads((RAIZ / "repertorio/perfiles/evaluador-banda-modelo.json").read_text(encoding="utf-8"))
    out = {}
    for regla, ks in REGLAS.items():
        print(f"## {regla}")
        for k in ks:
            vals = [r.get(k) for _, r in por if r.get(k) is not None]
            if not vals:
                continue
            b = banda["banda"].get(k)
            md = banda["medianas"].get(k, {})
            med = statistics.median(vals)
            out[k] = dict(tramos=[round(v, 3) for v in vals], mediana=round(med, 3))
            txt = f"  {k:28} tramos {[round(v, 2) for v in vals]}  mediana {med:.2f}"
            if b:
                txt += f"  | maestro P10 {b[0]:.2f} P50 {b[2]:.2f} P90 {b[4]:.2f}; menor P50 {md.get('menor', float('nan')):.2f}"
                lado = "dentro" if b[0] <= med <= b[4] else ("por debajo" if med < b[0] else "por encima")
                txt += f"  → {lado}"
            print(txt)
    if a.json:
        a.json.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
