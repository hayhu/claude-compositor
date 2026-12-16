"""Control del sesgo de las etiquetas: el pastiche se escribió sobre los acordes del plan; el maestro se
mide con acordes estimados de su acompañamiento, con error. Dos controles:
1. el maestro medido con acordes estimados con TODA su textura, melodía incluida (cota alta de su
   proporción de notas del acorde);
2. un arpegio sin etiquetas: dos saltos seguidos de 3–9 semitonos en el mismo sentido.

    python -I docs/investigacion/discriminador-superficie/control_etiquetas.py   # → datos/control_etiquetas.json
"""
import bisect
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

EPS = C.EPS


def ct_dur(mel, acs):
    ts = [a.t for a in acs]
    tot = dentro = 0.0
    for n in mel:
        k = max(0, bisect.bisect_right(ts, n.t + EPS) - 1)
        tot += n.dur
        dentro += n.dur * (n.midi % 12 in acs[k].pcs)
    return dentro / tot


def arpegio_sin_etiquetas(f):
    mel = f.mel
    k = 0
    for i in range(len(mel) - 2):
        if mel[i + 1].t - mel[i].fin > f.u / 2 or mel[i + 2].t - mel[i + 1].fin > f.u / 2:
            continue
        a, b = mel[i + 1].midi - mel[i].midi, mel[i + 2].midi - mel[i + 1].midi
        if 3 <= abs(a) <= 9 and 3 <= abs(b) <= 9 and (a > 0) == (b > 0):
            k += 1
    return k / len(mel)


def main():
    cfgs = PR.corpus_cfgs()
    clave = json.loads((C.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))
    pares = [(k, v["original"], tuple(v["compases"]), C.AQUI / "pastiches" / k / f"{k}.ly", ["melodia"], ["bajo"],
              v["tonalidad"], v["pulso"]) for k, v in sorted(clave.items())]
    for cod, ly, m, b, orig, comp in R.SA:
        pares.append((cod, orig, comp, C.RAIZ / ly, m, b, cfgs[orig]["tonalidad"], str(cfgs[orig].get("pulso", "4"))))
    res = {}
    for cod, orig, comp, ly, m, b, ton, pulso in pares:
        po = PR.cargar_cfg(cfgs[orig])
        fo = po.fragmento(*comp)
        carpeta = C.AQUI / "salida" / cod if cod.startswith("PS") else None
        pp = C.cargar(ly, ton, pulso, m, b, cod, carpeta=carpeta)
        fp = pp.fragmento(pp.compases[0], pp.compases[-1], cod) if cod.startswith("PS") else pp.fragmento(*comp)
        acs_acomp = C.acordes(fo)
        acs_todo = C.acordes(fo, notas=fo.armonia + fo.mel)
        acs_p, _ = R.alinear(fp, fo)
        res[cod] = {"maestro_acomp": ct_dur(fo.mel, acs_acomp), "maestro_todo": ct_dur(fo.mel, acs_todo),
                    "pastiche": ct_dur(fp.mel, acs_p), "arp_maestro": arpegio_sin_etiquetas(fo),
                    "arp_pastiche": arpegio_sin_etiquetas(fp)}
    n = len(res)
    a = sum(r["maestro_todo"] < r["pastiche"] for r in res.values())
    b = sum(r["arp_maestro"] < r["arp_pastiche"] for r in res.values())
    e = sum(r["arp_maestro"] == r["arp_pastiche"] for r in res.values())
    import statistics as st
    print(f"notas del acorde (por duración), medianas: maestro con acordes del acompañamiento "
          f"{st.median(r['maestro_acomp'] for r in res.values()):.3f}; maestro con acordes de toda la textura "
          f"{st.median(r['maestro_todo'] for r in res.values()):.3f}; pastiche {st.median(r['pastiche'] for r in res.values()):.3f}")
    print(f"  pastiche por encima del maestro (cota alta) en {a}/{n} pares")
    print(f"arpegio sin etiquetas, medianas: maestro {st.median(r['arp_maestro'] for r in res.values()):.3f}, "
          f"pastiche {st.median(r['arp_pastiche'] for r in res.values()):.3f}; pastiche más arpegiado en {b}/{n} (empates {e})")
    (C.AQUI / "datos" / "control_etiquetas.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
