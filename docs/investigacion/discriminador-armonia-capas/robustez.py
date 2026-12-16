"""Robustez del modelo de pares: ¿qué queda al quitar familias de rasgos dudosas?

    python -I docs/investigacion/discriminador-armonia-capas/robustez.py     # → datos/robustez.json

- «sin estimador de acordes»: solo rasgos que no usan los acordes estimados (el control de
  `control_acordes.py` muestra que la disonancia de la melodía contra el acorde depende del estimador);
- «sin registro»: sin el espacio, el ámbito ni la distancia bajo–melodía (lo más «de plantilla»);
- «sin los dos»;
- «sin el rasgo de más peso» (la repetición del acompañamiento con la melodía).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelo as M  # noqa: E402

USA_ACORDES = {"hr_cambios_compas", "hr_cv_duracion", "hr_compas_sostenido", "hr_corr_melodia", "hr_lz",
               "hr_distintos_compas", "rearmonizacion", "inversiones", "pedal", "voc_primarios", "voc_diatonicos_sec",
               "voc_dom_secundarias", "voc_cromaticos", "voc_V", "voc_tonica", "voc_septimas", "voc_entropia",
               "mel_notas_acorde", "mel_disonancia_en_pulso", "acomp_notas_acorde", "cad_autentica",
               "cad_semicadencia", "cad_rota", "cad_plagal", "cad_otra", "cad_preparada"}


def main() -> int:
    filas, claves = M.cargar()
    maest = [f for f in filas if f["grupo"] == "maestro"]
    pasts = [f for f in filas if f["grupo"] == "pastiche"]
    pares = [(next(m for m in maest if m["par"] == p["id"]), p) for p in pasts]
    RM = np.array([[m["rasgos"][k] for k in claves] for m, _ in pares], dtype=float)
    RP = np.array([[p["rasgos"][k] for k in claves] for _, p in pares], dtype=float)
    D = np.where(np.isnan(RM) | np.isnan(RP), 0.0, RM - RP)
    reg = set(M.FAMILIAS["registro"])
    conjuntos = {
        "todos": set(claves),
        "sin estimador de acordes": set(claves) - USA_ACORDES,
        "sin registro": set(claves) - reg,
        "sin estimador ni registro": set(claves) - USA_ACORDES - reg,
        "sin acomp_repite_con_melodia": set(claves) - {"acomp_repite_con_melodia"},
        "sin estimador, registro ni repetición": set(claves) - USA_ACORDES - reg - {"acomp_repite_con_melodia"},
        "solo con estimador (armonía)": USA_ACORDES & set(claves),
    }
    rng = np.random.default_rng(7)
    res = {}
    for nombre, ks in conjuntos.items():
        cc = [claves.index(k) for k in sorted(ks)]
        acc = M.loo_pares(D[:, cc], 3.0)
        null = [M.loo_pares(D[:, cc] * rng.choice([-1.0, 1.0], size=(len(D), 1)), 3.0) for _ in range(100)]
        p = (sum(x >= acc - 1e-9 for x in null) + 1) / 101
        res[nombre] = {"n_rasgos": len(cc), "precision": acc, "p": p, "nula_p95": float(np.percentile(null, 95))}
        print(f"{nombre:40} ({len(cc):2d})  {acc:.3f} ({round(acc * len(D))}/{len(D)})  p = {p:.3f}")
    (M.DATOS / "robustez.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
