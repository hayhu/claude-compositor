"""¿De qué familia y de qué rasgo sale cada inversión del evaluador en el banco FLIP/STAY?

    python docs/investigacion/jueces-audio/banco/inversiones.py      # → inversiones.json

Para cada obra y cada FLIP, con los tramos v3: el tramo que más cambia (|Δ todas| máximo entre los comunes), el Δz
de cada familia en ese tramo (original − variante: negativo = la variante sube) y, por ablación, los rasgos que
más mueven la z de la familia: se pone el valor de la variante en el original, rasgo a rasgo, y se mide cuánto
cambia la z de esa familia.
"""
from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
sys.path.insert(0, str(RAIZ))
from herramientas import evaluador as EV  # noqa: E402
from herramientas import banco_flip_stay as BF  # noqa: E402


def rasgos_por_tramo(ly: Path, ton: str, pulso: str) -> dict:
    B, M, mod, ltm = EV._modulos()
    vs, _ = EV.tramos(ly.resolve(), ton, pulso, EV.SOLISTAS, ["piano-izq"], True)
    out = {}
    for fs, fk, (a, b) in vs:
        r = M.rasgos(fs, fk, ltm)
        if r:
            out[(a, b)] = r
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    B, M, mod, ltm = EV._modulos()
    res = {}
    for obra in BF.OBRAS:
        plan = BF.plan_de(obra)
        ton, pulso = plan["obra"]["tonalidad"], str(plan["obra"].get("unidad_tempo", "4"))
        ro = rasgos_por_tramo(BF.ruta_ly(obra, "original"), ton, pulso)
        for v in BF.FLIP:
            rv = rasgos_por_tramo(BF.ruta_ly(obra, v), ton, pulso)
            comunes = [k for k in ro if k in rv]
            filas = []
            for k in comunes:
                so, sv = B.puntuar(ro[k], mod), B.puntuar(rv[k], mod)
                filas.append((k, so["ajustes"]["todas"]["z"] - sv["ajustes"]["todas"]["z"], so, sv))
            filas = [f for f in filas if abs(f[1]) >= 0.05]
            tramos = []
            for k, dz, so, sv in sorted(filas, key=lambda f: -abs(f[1]))[:3]:
                fam = {f: round(so["familias"][f]["z"] - sv["familias"][f]["z"], 2) for f in EV.FAMILIAS}
                rasgos = []
                for f in EV.FAMILIAS:
                    z0 = so["familias"][f]["z"]
                    for c in mod["claves"][f]:
                        if ro[k].get(c) is None or rv[k].get(c) is None or ro[k][c] == rv[k][c]:
                            continue
                        r2 = dict(ro[k])
                        r2[c] = rv[k][c]
                        ef = B.puntuar(r2, mod, [f])["familias"][f]["z"] - z0     # positivo: con el valor de la variante sube
                        if abs(ef) >= 0.1:
                            rasgos.append({"familia": f, "rasgo": c, "original": round(ro[k][c], 3),
                                           "variante": round(rv[k][c], 3), "efecto_en_z": round(ef, 2)})
                rasgos.sort(key=lambda x: -abs(x["efecto_en_z"]))
                tramos.append({"compases": list(k), "dz_todas": round(dz, 2), "dz_familias": fam, "rasgos": rasgos[:6]})
            res[f"{obra}:{v}"] = tramos
            if tramos:
                t0 = tramos[0]
                print(f"{obra} {v}: c. {t0['compases']} Δ {t0['dz_todas']:+.2f} familias {t0['dz_familias']}")
                for x in t0["rasgos"][:4]:
                    print(f"    {x['familia']:10} {x['rasgo']:32} {x['original']} → {x['variante']}  z {x['efecto_en_z']:+.2f}")
            else:
                print(f"{obra} {v}: ningún tramo común cambia")
    (AQUI / "inversiones.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
