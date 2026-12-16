"""Ejemplos compás a compás para el informe: melodía del maestro y de su pastiche sobre el mismo cifrado,
con cada nota marcada como nota del acorde (·) o adorno (p paso, b bordadura, a apoyatura, r retardo,
x otra), y los compases que el maestro repite (=c. N) o transporta (~c. N).

    python -I docs/investigacion/discriminador-superficie/ejemplos.py PS03 [PS16 ...]
    python -I docs/investigacion/discriminador-superficie/ejemplos.py --cuerda   # signos en los pares con solista de cuerda
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

EPS = C.EPS


def marcas(f, acs):
    ts = [a.t for a in acs]
    import bisect
    mel = f.mel
    res = []
    for i, n in enumerate(mel):
        k = bisect.bisect_right(ts, n.t + EPS) - 1
        ac = acs[max(0, k)]
        if n.midi % 12 in ac.pcs:
            res.append("·")
            continue
        a = n.midi - mel[i - 1].midi if i else None
        b = mel[i + 1].midi - n.midi if i + 1 < len(mel) else None
        pos = f.pos(n.t)
        acento = abs(pos - round(pos)) < 1e-4
        if acento and a == 0 and b is not None and -2 <= b <= -1:
            res.append("r")
        elif acento and b is not None and 1 <= abs(b) <= 2:
            res.append("a")
        elif a is not None and b is not None and 1 <= abs(a) <= 2 and 1 <= abs(b) <= 2:
            res.append("p" if (a > 0) == (b > 0) else "b")
        else:
            res.append("x")
    return res


def mostrar(f, acs, orto, titulo):
    print(f"--- {titulo}")
    mk = marcas(f, acs)
    perf = {}
    for c in f.compases:
        ini = f.inicio[c]
        idx = [i for i, n in enumerate(f.mel) if ini - EPS <= n.t < ini + f.largo[c] - EPS]
        ns = [f.mel[i] for i in idx]
        firma = tuple((ns[j + 1].midi - ns[j].midi, round((ns[j].t - ini) / f.u * 12)) for j in range(len(ns) - 1))
        exacta = tuple((n.midi, round((n.t - ini) / f.u * 12)) for n in ns)
        rep = ""
        for c2, (fi, ex) in perf.items():
            if ex == exacta and ns:
                rep = f" (= c. {c2})"
                break
            if fi == firma and len(ns) > 1:
                rep = f" (~ c. {c2})"
                break
        perf.setdefault(c, (firma, exacta))
        en = [a for a in acs if ini - EPS <= a.t < ini + f.largo[c] - EPS]
        cif = " ".join(C.nombre_acorde(a, orto) for a in en) or "%"
        notas = " ".join(f"{C.nombre_nota(n.midi, orto)}{mk[i]}" for i, n in zip(idx, ns))
        print(f"  c. {f.compases.index(c) + 1:2d} [{cif}]: {notas}{rep}")


def main(argv):
    cfgs = PR.corpus_cfgs()
    clave = json.loads((C.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))
    if argv and argv[0] == "--cuerda":
        filas = json.loads((C.AQUI / "datos" / "rasgos.json").read_text(encoding="utf-8"))
        maest = {f["par"]: f for f in filas if f["grupo"] == "maestro" and f["par"]}
        pasts = [f for f in filas if f["grupo"] == "pastiche"]
        sel = [p for p in pasts if p["id"].startswith("SA") or
               set(clave[p["id"]]["melodia"]) & {"violin", "violin1", "cello", "solo"}]
        print("pares con solista de cuerda:", [p["id"] for p in sel])
        for k in ("ct_dur", "arpegio_frac", "motivo_literal", "compas_transportado", "lz_complejidad", "ic_medio", "ic_de"):
            mp = sum(maest[p["id"]]["rasgos"][k] > p["rasgos"][k] for p in sel)
            print(f"  {k:22} M>P en {mp}/{len(sel)}")
        return
    for cod in argv:
        v = clave[cod]
        po = PR.cargar_cfg(cfgs[v["original"]])
        fo = po.fragmento(*v["compases"])
        pp = C.cargar(C.AQUI / "pastiches" / cod / f"{cod}.ly", v["tonalidad"], v["pulso"], ["melodia"], ["bajo"], cod,
                      carpeta=C.AQUI / "salida" / cod)
        fp = pp.fragmento(pp.compases[0], pp.compases[-1], cod)
        acs_o = C.acordes(fo)
        acs_p, _ = R.alinear(fp, fo)
        orto = C.ortografia(po.tonica, po.mayor)
        print(f"===== {cod} = {v['original']} c. {v['compases'][0]}–{v['compases'][1]}")
        mostrar(fo, acs_o, orto, "maestro")
        mostrar(fp, acs_p, orto, "pastiche")


if __name__ == "__main__":
    main(sys.argv[1:])
