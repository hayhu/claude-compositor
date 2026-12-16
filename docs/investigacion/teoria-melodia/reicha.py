"""Las reglas medibles de Reicha (*Traité de mélodie*, 1814) en los pares maestro–pastiche.

    python -I docs/investigacion/teoria-melodia/reicha.py     # → datos/reicha.json

- miembro: tramo entre respiraciones (silencio ≥ ½ pulso, o nota ≥ 2 pulsos);
- *rhythme* simétrico: dos miembros seguidos de la misma longitud en compases (Reicha: un miembro
  impar «exige un compagnon»);
- cadencia en tiempo fuerte (o en el débil, si llega por apoyatura: grado descendente);
- semicadencia en un grado que la admite: no en el 4.º ni en el 6.º;
- *dessin* cerrado por un *quart de cadence*: nota más larga que la media o silencio, cada 1–2 compases.
"""
from __future__ import annotations

import json
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modelos as MO  # noqa: E402

EPS = MO.EPS


def miembros(f: MO.Frag) -> list[tuple[int, int]]:
    """(primera, última) nota de cada miembro."""
    res, ini = [], 0
    for i in range(f.n):
        fin = i == f.n - 1 or f.corte[i + 1] or f.dur[i] >= 2 * f.u - EPS
        if fin:
            res.append((ini, i))
            ini = i + 1
    return [m for m in res if m[1] >= m[0]]


def grado(f: MO.Frag, i: int) -> int:
    r, may = f.claves[f.bar[i]]
    return (f.p[i] - r) % 12


def medidas(f: MO.Frag) -> dict:
    ms = miembros(f)
    r = {}
    largos = []
    for a, b in ms:
        t0 = f.t[a]
        t1 = f.t[b] + f.dur[b]
        L = f.comp[f.bar[a]][2]
        largos.append(round((t1 - t0) / L * 2) / 2)      # en medios compases
    r["miembros_por_compas"] = len(ms) / max(1, len(f.comp))
    pares = list(zip(largos, largos[1:]))
    r["miembros_simetricos"] = sum(1 for x, y in pares if abs(x - y) < 0.26) / len(pares) if pares else float("nan")
    r["miembro_medio_compases"] = statistics.mean(largos) if largos else float("nan")
    fuertes = apoy = 0
    malas = 0
    for a, b in ms[:-1]:
        _, ini, lar = f.comp[f.bar[b]]
        pos = f.t[b] - ini
        nb = round(lar / f.u)
        fuerte = abs(pos) < EPS or (nb >= 4 and nb % 2 == 0 and abs(pos - lar / 2) < EPS)
        fuertes += fuerte
        apoy += (not fuerte) and b > a and -2 <= f.p[b] - f.p[b - 1] <= -1
        g = grado(f, b)
        malas += g in (5, 8, 9)            # 4.º y 6.º grado (mayor o menor)
    n = max(1, len(ms) - 1)
    r["cadencia_en_fuerte"] = fuertes / n
    r["cadencia_fuerte_o_apoyatura"] = (fuertes + apoy) / n
    r["semicadencia_en_4_o_6"] = malas / n
    # quart de cadence: notas ≥ 1,5 × la duración mediana o seguidas de silencio, por compás
    med = statistics.median(f.dur) if f.dur else 1
    quarts = sum(1 for i in range(f.n) if f.dur[i] >= 1.5 * med - EPS or (i + 1 < f.n and f.corte[i + 1]))
    r["reposos_por_compas"] = quarts / max(1, len(f.comp))
    return r


def main() -> int:
    filas = json.loads((MO.DATOS / "melodias.json").read_text(encoding="utf-8"))
    frags = {d["id"]: MO.Frag(d) for d in filas if len(d["notas"]) >= 8}
    md = {}
    for d in filas:
        if d["grupo"] == "maestro":
            for c in d.get("pares", []):
                md[c] = d["id"]
    med = {k: medidas(f) for k, f in frags.items()}
    out = {}
    res = json.loads((MO.DATOS / "resultados.json").read_text(encoding="utf-8"))
    for nombre, cs in (("entrenamiento", res["pares_entrenamiento"]), ("validacion", res["pares_validacion"]),
                       ("todos", res["pares_entrenamiento"] + res["pares_validacion"])):
        out[nombre] = {}
        for key in next(iter(med.values())):
            difs = [med[md[c]][key] - med[c][key] for c in cs
                    if not (math.isnan(med[md[c]][key]) or math.isnan(med[c][key]))]
            mm = [med[md[c]][key] for c in cs if not math.isnan(med[md[c]][key])]
            pp = [med[c][key] for c in cs if not math.isnan(med[c][key])]
            out[nombre][key] = {"med_M": statistics.median(mm), "med_P": statistics.median(pp),
                                "M>P": sum(x > 1e-9 for x in difs), "M<P": sum(x < -1e-9 for x in difs),
                                "p": MO.perm_signos(difs)}
    nuestras = [k for k in frags if k.split("@")[0] in {d["obra"] for d in filas if d["grupo"] == "nuestra"} and "@" in k]
    out["nuestras_mediana"] = {key: statistics.median([med[k][key] for k in nuestras if not math.isnan(med[k][key])])
                               for key in next(iter(med.values()))}
    (MO.DATOS / "reicha.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for nombre in ("entrenamiento", "validacion", "todos"):
        print(nombre)
        for key, v in out[nombre].items():
            print(f"  {key:30} M={v['med_M']:.3f} P={v['med_P']:.3f} M>P={v['M>P']:2} M<P={v['M<P']:2} p={v['p']:.4f}")
    print("nuestras:", {k: round(v, 3) for k, v in out["nuestras_mediana"].items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
