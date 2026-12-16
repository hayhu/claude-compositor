"""Control del estimador de acordes: ¿la melodía del maestro «disuena» más contra la armonía solo porque su
acompañamiento, más contrapuntístico, confunde al estimador?

    python -I docs/investigacion/discriminador-armonia-capas/control_acordes.py   # → datos/control_acordes.json

Se repiten los rasgos de disonancia con los acordes estimados sobre toda la textura (melodía incluida),
que sesga hacia «nota del acorde» a los dos por igual, y con un acorde por compás (el ritmo armónico más
lento posible para los dos). Si la diferencia en los pares sobrevive, no es un artefacto del estimador.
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

EPS = C.EPS


def fracciones(f: C.Pieza, acs) -> tuple[float, float]:
    dm = sum(n.dur for n in f.mel)
    ct = sum(n.dur for n in f.mel if (a := C.acorde_en(acs, n.t + EPS)) and n.midi % 12 in a.pcs) / dm
    fuertes = [n for n in f.mel if abs(f.pos(n.t) - round(f.pos(n.t))) < 1e-3]
    dis = sum(1 for n in fuertes if not ((a := C.acorde_en(acs, n.t + EPS)) and n.midi % 12 in a.pcs))
    return ct, dis / max(1, len(fuertes))


def por_compas(f: C.Pieza) -> list[C.Acorde]:
    """Un acorde por compás, estimado con toda la textura del compás."""
    res = []
    todas = f.mel + f.armonia
    for c in f.compases:
        ini, fin = f.inicio[c], f.inicio[c] + f.largo[c]
        pesos = [0.0] * 12
        for n in todas:
            s = min(n.fin, fin) - max(n.t, ini)
            if s > EPS:
                pesos[n.midi % 12] += s
        bajo = [n for n in f.bajo if ini - EPS <= n.t < fin - EPS]
        r, q, _ = C.mejor_acorde(pesos, bajo[0].midi % 12 if bajo else None)
        res.append(C.Acorde(ini, fin, r, q, None))
    return res


def main() -> int:
    clave = json.loads((K.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))
    cfgs = PR.corpus_cfgs()
    filas = {}
    for cod, info in sorted(clave.items()):
        m = PR.cargar_cfg(cfgs[info["original"]]).fragmento(*info["compases"])
        p, _ = CO.cargar_pastiche(cod)
        fila = {}
        for nombre, f in (("M", m), ("P", p)):
            total = C.acordes(f, notas=f.mel + f.armonia)
            fila[nombre] = {"acomp": fracciones(f, C.acordes(f)), "textura": fracciones(f, total),
                            "compas": fracciones(f, por_compas(f))}
        filas[cod] = fila
    res = {}
    for modo in ("acomp", "textura", "compas"):
        for j, nombre in ((0, "mel_notas_acorde"), (1, "mel_disonancia_en_pulso")):
            d = [filas[c]["M"][modo][j] - filas[c]["P"][modo][j] for c in filas]
            res[f"{modo}|{nombre}"] = {"M>P": sum(x > 1e-9 for x in d), "M<P": sum(x < -1e-9 for x in d),
                                       "media_M": sum(filas[c]["M"][modo][j] for c in filas) / len(filas),
                                       "media_P": sum(filas[c]["P"][modo][j] for c in filas) / len(filas)}
            r = res[f"{modo}|{nombre}"]
            print(f"{modo:8} {nombre:24} M>P {r['M>P']:2d}  M<P {r['M<P']:2d}  media M {r['media_M']:.3f}  P {r['media_P']:.3f}")
    (K.AQUI / "datos" / "control_acordes.json").write_text(json.dumps({"resumen": res, "pares": filas},
                                                                      ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__" and "--apoyo" not in sys.argv:
    raise SystemExit(main())


def apoyo(f: C.Pieza) -> float:
    """Sin acordes: proporción de la duración de la melodía en que el acompañamiento hace sonar a la vez
    su misma clase de altura (la «apoya» o la dobla)."""
    tot = sum(n.dur for n in f.mel)
    si = 0.0
    for n in f.mel:
        for x in f.armonia:
            if x.midi % 12 == n.midi % 12:
                s = min(x.fin, n.fin) - max(x.t, n.t)
                if s > EPS:
                    si += s
    return min(1.0, si / tot)


def main_apoyo() -> None:
    clave = json.loads((K.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))
    cfgs = PR.corpus_cfgs()
    d = {}
    for cod, info in sorted(clave.items()):
        m = PR.cargar_cfg(cfgs[info["original"]]).fragmento(*info["compases"])
        p, _ = CO.cargar_pastiche(cod)
        d[cod] = (apoyo(m), apoyo(p))
    mp = sum(a > b + 1e-9 for a, b in d.values())
    pm = sum(a < b - 1e-9 for a, b in d.values())
    print(f"melodía apoyada por el acompañamiento (sin acordes): M>P {mp}  M<P {pm}  media M "
          f"{sum(a for a, _ in d.values()) / len(d):.3f}  P {sum(b for _, b in d.values()) / len(d):.3f}")
    (K.AQUI / "datos" / "control_apoyo.json").write_text(json.dumps(d, indent=1), encoding="utf-8")


if __name__ == "__main__" and "--apoyo" in sys.argv:
    main_apoyo()
