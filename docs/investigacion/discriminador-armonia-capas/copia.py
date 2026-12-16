"""¿Copia algún pastiche el bajo de su original? 5-gramas del bajo.

    python -I docs/investigacion/discriminador-armonia-capas/copia.py      # → datos/copia.json

Dos representaciones del bajo (la línea de abajo del acompañamiento, con sostenido):
- grados: 5 clases de altura seguidas respecto a la tónica (sin repetir la misma nota);
- intervalos con ritmo: 5 pares (intervalo, cociente de IOI) seguidos.
Para cada pastiche, la proporción de sus 5-gramas que están en el bajo de su original, frente a la
proporción que están en el bajo de los otros 29 originales (la línea base: lo que comparte cualquiera).
Se marca un pastiche si comparte con su original más del doble que con el mejor de los otros y más
del 20 % (grados) o del 10 % (intervalos con ritmo).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capas as K  # noqa: E402
import comun as C  # noqa: E402
import comprobar as CO  # noqa: E402
import preparar as PR  # noqa: E402


def colapsa(bajo):
    res = []
    for n in bajo:
        if res and res[-1].midi == n.midi:
            continue
        res.append(n)
    return res


def gramas(f: C.Pieza, n: int = 5) -> tuple[set, set]:
    b = colapsa(f.bajo)
    gr = [(x.midi - f.tonica) % 12 for x in b]
    g1 = {tuple(gr[i:i + n]) for i in range(len(gr) - n + 1)}
    iv = []
    for x, y, z in zip(b, b[1:], b[2:]):
        ioi0, ioi1 = y.t - x.t, z.t - y.t
        iv.append((y.midi - x.midi, round(ioi1 / ioi0, 2) if ioi0 > 0 else 0))
    g2 = {tuple(iv[i:i + n]) for i in range(len(iv) - n + 1)}
    return g1, g2


def main() -> int:
    clave = json.loads((K.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))
    cfgs = PR.corpus_cfgs()
    orig, past = {}, {}
    for cod, info in sorted(clave.items()):
        p = PR.cargar_cfg(cfgs[info["original"]])
        orig[cod] = gramas(p.fragmento(*info["compases"]))
        q, _ = CO.cargar_pastiche(cod)
        past[cod] = gramas(q)
    res = {}
    print(f"{'':5} {'grados: suyo / mejor otro':>28} {'interv.+ritmo: suyo / mejor otro':>36}")
    for cod in sorted(clave):
        fila = {}
        for k, nombre in ((0, "grados"), (1, "intervalos_ritmo")):
            pg = past[cod][k]
            if not pg:
                fila[nombre] = {"suyo": 0.0, "otros_max": 0.0, "otros_media": 0.0}
                continue
            suyo = len(pg & orig[cod][k]) / len(pg)
            otros = [len(pg & orig[o][k]) / len(pg) for o in orig if o != cod]
            fila[nombre] = {"suyo": suyo, "otros_max": max(otros), "otros_media": sum(otros) / len(otros)}
        g, iv = fila["grados"], fila["intervalos_ritmo"]
        marca = (g["suyo"] > 0.2 and g["suyo"] > 2 * g["otros_max"]) or \
                (iv["suyo"] > 0.1 and iv["suyo"] > 2 * iv["otros_max"])
        fila["copia"] = bool(marca)
        res[cod] = fila
        print(f"{cod:5} {g['suyo']:13.3f} / {g['otros_max']:.3f} (media {g['otros_media']:.3f})"
              f" {iv['suyo']:13.3f} / {iv['otros_max']:.3f} (media {iv['otros_media']:.3f})"
              f" {clave[cod]['original']:22s}{'  ¡COPIA?' if marca else ''}")
    (K.AQUI / "datos" / "copia.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
