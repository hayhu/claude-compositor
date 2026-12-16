"""El par compás a compás: la melodía (igual en los dos), y para el maestro (M) y el pastiche (P) los
acordes estimados, el bajo y el acompañamiento («pulso:nota»; `*` = nota de la melodía que no es del acorde).

    python -I docs/investigacion/discriminador-armonia-capas/ejemplos.py AC27 1 8 [--notas]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capas as K  # noqa: E402
import comprobar as CO  # noqa: E402
import comun as C  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

EPS = C.EPS


def main() -> int:
    cod, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    notas = "--notas" in sys.argv
    clave = json.loads((K.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))
    info = clave[cod]
    m = PR.cargar_cfg(PR.corpus_cfgs()[info["original"]]).fragmento(*info["compases"])
    p, _ = CO.cargar_pastiche(cod)
    orto = C.ortografia(m.tonica, m.mayor)
    print(f"{cod} = {info['original']} (c. {info['compases'][0]}–{info['compases'][1]} del original)")
    for nombre, f in (("M", m), ("P", p)):
        f.meta["acs"] = C.acordes(f)
    cs_m = [c for c in m.compases]
    cs_p = [c for c in p.compases]
    off = len(cs_p) - len(cs_m)
    for i in range(len(cs_m)):
        if not (a <= i + 1 <= b):
            continue
        for nombre, f, c in (("M", m, cs_m[i]), ("P", p, cs_p[i + off] if 0 <= i + off < len(cs_p) else None)):
            if c is None:
                continue
            acs = f.meta["acs"]
            ini, fin = f.inicio[c], f.inicio[c] + f.largo[c]
            mel = []
            for n in f.mel:
                if ini - EPS <= n.t < fin - EPS:
                    x = C.acorde_en(acs, n.t + EPS)
                    mel.append(C.nombre_nota(n.midi, orto) + ("" if x and n.midi % 12 in x.pcs else "*"))
            ac = " ".join(C.nombre_acorde(x, orto) for x in R.acordes_en_compas(f, acs, c))
            bj = " ".join(C.nombre_nota(n.midi, orto) for n in f.bajo if ini - EPS <= n.t < fin - EPS)
            print(f"c. {i + 1:2d} {nombre} | {' '.join(mel):34s} | {ac:22s} | bajo {bj}")
            if notas:
                ns = sorted((x for x in f.armonia if ini - EPS <= x.t < fin - EPS), key=lambda x: (x.t, x.midi))
                print("        " + " ".join(f"{(x.t - ini) / f.u + 1:g}:{C.nombre_nota(x.midi, orto)}" for x in ns))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
