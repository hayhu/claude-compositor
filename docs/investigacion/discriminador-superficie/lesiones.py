"""Lesiones a escala de melodía en maestros: ¿qué rasgos del modelo son causa y cuáles síntoma?

    python -I docs/investigacion/discriminador-superficie/lesiones.py           # → datos/lesiones.json
    python -I docs/investigacion/discriminador-superficie/lesiones.py juez      # → lesiones-juez/Lnn/{A,B}.md

Cada lesión cambia una sola cosa de la melodía del maestro; la armonía, el bajo y los tonos locales
quedan como estaban (son los del original). Se mide la caída en el modelo congelado (el ajustado sin
los 12 originales de validación: el modelo no ha visto ni el original ni la lesión) y en qué rasgos.

1. variar_celula: cada compás que repite literalmente uno anterior (mismas alturas y ritmo) se varía:
   sus notas, salvo la primera, se mueven un grado de la escala, alternando arriba y abajo.
2. sin_nota_repetida: cada nota que repite la altura de la anterior pasa al grado vecino (arriba, o
   abajo si con eso se pasa de la cima); el ritmo no cambia.
3. pasos_a_arpegio: cada nota a la que se llega por grado conjunto se cambia por la nota del acorde
   más cercana en la dirección del paso (distinta de la anterior); el ritmo no cambia.
4. sin_respirar: cada silencio de la melodía se rellena con notas por grados (en la figura más
   frecuente de la pieza) que van de la nota anterior a la siguiente.
5. ritmo_igual: en cada compás, las notas se reparten en duraciones iguales entre el primer ataque y
   el final del último sonido; las alturas no cambian.
1b. variar_celula_acorde: lo mismo, pero solo se cambian las notas del acorde, por la nota del acorde
   vecina: la variación no choca con la armonía (control de la lesión 1).
6. cima_adelantada: la nota más aguda del compás que está al 20 % del fragmento sube una 8.ª, de modo
   que la cima llega pronto (si ya era la cima, se elige el compás siguiente).
"""
from __future__ import annotations

import dataclasses
import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import base as B  # noqa: E402
import comun as C  # noqa: E402
import juez as J  # noqa: E402
import modelo as M  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

N = C.N
EPS = C.EPS
# 10 maestros: los 12 originales de validación salvo los dos de menos de 2 frases repetidas
MAESTROS = ["haydn-op76-2-2", "beethoven-op49-1-1", "schumann-op68-26", "beethoven-op59-3-2", "handel-hwv370-1",
            "beethoven-op18-4-3", "mozart-k387-3", "handel-hwv361-4", "schumann-op68-18", "mozart-k379-allegro"]


def escala(tonica, mayor):
    iv = [0, 2, 4, 5, 7, 9, 11] if mayor else [0, 2, 3, 5, 7, 8, 11]     # menor armónica
    return {(tonica + i) % 12 for i in iv}


def grado(midi, paso, esc):
    """La nota `paso` grados de la escala por encima (o por debajo) de `midi`."""
    m = midi
    for _ in range(abs(paso)):
        m += 1 if paso > 0 else -1
        while m % 12 not in esc:
            m += 1 if paso > 0 else -1
    return m


def esc_en(f, claves, t):
    c = f.compas_de(t)
    ton, may = claves.get(c, (f.tonica, f.mayor))
    return escala(ton, may)


def acorde_en(acs, t):
    for a in acs:
        if a.t - EPS <= t < a.fin - EPS:
            return a
    return None


def firma(f, c):
    t0 = f.inicio[c]
    ns = [n for n in f.mel if t0 - EPS <= n.t < t0 + f.largo[c] - EPS]
    return tuple((round(n.t - t0, 4), round(n.dur, 4), n.midi) for n in ns), ns


# --------------------------------------------------------------------------- lesiones

def variar_celula(f, acs, claves):
    vistos, mel, cambio = set(), list(f.mel), set()
    idx = {id(n): i for i, n in enumerate(mel)}
    for c in f.compases:
        fir, ns = firma(f, c)
        if len(ns) >= 2 and fir in vistos:
            for k, n in enumerate(ns[1:]):
                e = esc_en(f, claves, n.t)
                mel[idx[id(n)]] = N(n.t, n.dur, grado(n.midi, 1 if k % 2 == 0 else -1, e), n.pent)
            cambio.add(c)
        vistos.add(fir)
    return mel, len(cambio)


def variar_celula_acorde(f, acs, claves):
    """Como variar_celula, pero solo cambia notas del acorde por la nota del acorde vecina (arriba y abajo,
    alternando): la variación no crea choques con la armonía; las notas de adorno se quedan."""
    vistos, mel, cambio = set(), list(f.mel), set()
    idx = {id(n): i for i, n in enumerate(mel)}
    for c in f.compases:
        fir, ns = firma(f, c)
        if len(ns) >= 2 and fir in vistos:
            k = 0
            for n in ns[1:]:
                a = acorde_en(acs, n.t)
                if a is None or n.midi % 12 not in a.pcs:
                    continue
                s = 1 if k % 2 == 0 else -1
                m = next(x for x in range(n.midi + s, n.midi + 13 * s, s) if x % 12 in a.pcs)
                mel[idx[id(n)]] = N(n.t, n.dur, m, n.pent)
                k += 1
            if k:
                cambio.add(c)
        vistos.add(fir)
    return mel, len(cambio)


def sin_nota_repetida(f, acs, claves):
    mel, k = list(f.mel), 0
    cima = max(n.midi for n in mel)
    for i in range(1, len(mel)):
        if mel[i].midi == f.mel[i - 1].midi and f.mel[i].midi == f.mel[i - 1].midi:
            e = esc_en(f, claves, mel[i].t)
            nuevo = grado(mel[i].midi, 1, e)
            if nuevo > cima:
                nuevo = grado(mel[i].midi, -1, e)
            mel[i] = N(mel[i].t, mel[i].dur, nuevo, mel[i].pent)
            k += 1
    return mel, k


def pasos_a_arpegio(f, acs, claves):
    mel, k = list(f.mel), 0
    for i in range(1, len(mel)):
        d = f.mel[i].midi - f.mel[i - 1].midi
        if not (1 <= abs(d) <= 2):
            continue
        a = acorde_en(acs, mel[i].t)
        if a is None:
            continue
        prev = mel[i - 1].midi
        sentido = 1 if d > 0 else -1
        cand = [m for m in range(prev + sentido, prev + sentido * 10, sentido) if m % 12 in a.pcs]
        if cand:
            mel[i] = N(mel[i].t, mel[i].dur, cand[0], mel[i].pent)
            k += 1
    return mel, k


def sin_respirar(f, acs, claves):
    durs = Counter(round(n.dur, 4) for n in f.mel)
    fig = durs.most_common(1)[0][0]
    mel, k = [], 0
    for i, n in enumerate(f.mel):
        mel.append(n)
        if i + 1 >= len(f.mel):
            break
        sig = f.mel[i + 1]
        hueco = sig.t - n.fin
        if hueco < f.u / 4 - EPS:
            continue
        nn = max(1, round(hueco / fig))
        d = hueco / nn
        e = esc_en(f, claves, n.fin)
        sentido = 1 if sig.midi > n.midi else -1
        m = n.midi
        for j in range(nn):
            m = grado(m, sentido, e) if m != sig.midi else grado(m, -sentido, e)
            mel.append(N(n.fin + j * d, d, m, n.pent))
        k += 1
    return mel, k


def ritmo_igual(f, acs, claves):
    mel = []
    for c in f.compases:
        t0, t1 = f.inicio[c], f.inicio[c] + f.largo[c]
        ns = [n for n in f.mel if t0 - EPS <= n.t < t1 - EPS]
        if not ns:
            continue
        a, b = ns[0].t, min(max(n.fin for n in ns), t1)
        d = (b - a) / len(ns)
        mel += [N(a + i * d, d, n.midi, n.pent) for i, n in enumerate(ns)]
    pre = [n for n in f.mel if n.t < f.inicio[f.compases[0]] - EPS]
    return pre + mel, len(f.compases)


def cima_adelantada(f, acs, claves):
    mel = list(f.mel)
    cima = max(n.midi for n in mel)
    cs = f.compases
    for c in cs[max(1, len(cs) // 5):]:
        t0 = f.inicio[c]
        idx = [i for i, n in enumerate(mel) if t0 - EPS <= n.t < t0 + f.largo[c] - EPS]
        if not idx:
            continue
        i = max(idx, key=lambda j: mel[j].midi)
        if mel[i].midi == cima:
            continue
        mel[i] = N(mel[i].t, mel[i].dur, mel[i].midi + 12, mel[i].pent)
        return mel, 1
    return mel, 0


LESIONES = {"variar_celula": variar_celula, "variar_celula_acorde": variar_celula_acorde, "sin_nota_repetida": sin_nota_repetida,
            "pasos_a_arpegio": pasos_a_arpegio, "sin_respirar": sin_respirar, "ritmo_igual": ritmo_igual,
            "cima_adelantada": cima_adelantada}


def fragmentos():
    pzs, _ = B.piezas()
    modelos, pliegue = B.ltms(pzs)
    clave_v = json.loads((M.DATOS / "clave-validacion.json").read_text(encoding="utf-8"))
    comp = {v["original"]: (v["compases"], v["tonalidad"]) for v in clave_v.values()}
    res = {}
    for o in MAESTROS:
        f = pzs[o].fragmento(*comp[o][0])
        acs = C.acordes(f)
        res[o] = (f, acs, R.claves_locales(f, acs), modelos[pliegue[o]], comp[o][1])
    return res


def lesionar(f, acs, cl, nombre):
    mel, k = LESIONES[nombre](f, acs, cl)
    mel = sorted(mel, key=lambda n: n.t)
    return dataclasses.replace(f, id=f"{f.id}~{nombre}", mel=mel), k


def main():
    mod = json.loads((M.DATOS / "modelo-validacion.json").read_text(encoding="utf-8"))
    modB = json.loads((M.DATOS / "modelo-ciego-guia.json").read_text(encoding="utf-8"))   # de validacion.py
    frs = fragmentos()
    res = {"piezas": {}, "resumen": {}}
    for o, (f, acs, cl, ltm, ton) in frs.items():
        r0 = B.medir(f, acs, cl, ltm)
        s0, c0 = B.puntuar(r0, mod)
        res["piezas"][o] = {"original": s0, "original_B": B.puntuar(r0, modB)[0], "lesiones": {}}
        for nombre in LESIONES:
            fl, k = lesionar(f, acs, cl, nombre)
            r1 = B.medir(fl, acs, cl, ltm)
            s1, c1 = B.puntuar(r1, mod)
            dc = {x: c1[x] - c0[x] for x in c0}
            res["piezas"][o]["lesiones"][nombre] = {"cambios": k, "puntuacion": s1, "caida": s0 - s1,
                                                    "rasgos": {x: r1[x] - r0[x] for x in mod["rasgos"]},
                                                    "contrib": dc,
                                                    "caida_B": res["piezas"][o]["original_B"] - B.puntuar(r1, modB)[0]}
        print(o, f"{s0:+.2f}", " ".join(f"{n[:10]} {res['piezas'][o]['lesiones'][n]['caida']:+.2f}"
                                         f"({res['piezas'][o]['lesiones'][n]['cambios']})" for n in LESIONES))
    print("\nCaída media del modelo por lesión (en unidades de la escala; maestro − pastiche ≈ 5,3) y rasgos que la llevan")
    for nombre in LESIONES:
        xs = [p["lesiones"][nombre] for p in res["piezas"].values() if p["lesiones"][nombre]["cambios"] > 0]
        caida = [x["caida"] for x in xs]
        cont = {r: st.mean(x["contrib"][r] for x in xs) for r in mod["rasgos"]}
        top = sorted(cont.items(), key=lambda kv: kv[1])[:5]
        res["resumen"][nombre] = {"n": len(xs), "caida_media": st.mean(caida), "caida_mediana": st.median(caida),
                                  "bajan_B": sum(x["caida_B"] > 0 for x in xs), "caida_media_B": st.mean(x["caida_B"] for x in xs),
                                  "bajan": sum(c > 0 for c in caida), "rasgos_que_bajan": dict(top)}
        print(f"  {nombre:18} n={len(xs):2d} caída media {st.mean(caida):+.2f} (mediana {st.median(caida):+.2f}),"
              f" baja en {sum(c > 0 for c in caida)}/{len(xs)} (B: {res['resumen'][nombre]['bajan_B']}/{len(xs)}); " + ", ".join(f"{r} {v:+.2f}" for r, v in top))
    (M.DATOS / "lesiones.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def kit_juez():
    """Original frente a lesión, 3 maestros por lesión, para el juez D+E."""
    import base64
    import random
    frs = fragmentos()
    rnd = random.Random(615)
    dest = C.AQUI / "lesiones-juez"
    dest.mkdir(exist_ok=True)
    (dest / "instrucciones.md").write_text(J.INSTR, encoding="utf-8")
    clave, i = {}, 0
    orden = MAESTROS[:]
    for nombre in LESIONES:
        rnd.shuffle(orden)
        elegidos = []
        for o in orden:
            f, acs, cl, ltm, ton = frs[o]
            fl, k = lesionar(f, acs, cl, nombre)
            if k:
                elegidos.append((o, f, fl, ton))
            if len(elegidos) == 3:
                break
        for o, f, fl, ton in elegidos:
            i += 1
            j = f"L{i:02d}"
            d = dest / j
            d.mkdir(exist_ok=True)
            orig_a = rnd.random() < 0.5
            for letra, p in (("A", f if orig_a else fl), ("B", fl if orig_a else f)):
                (d / f"{letra}.md").write_text(J.texto(p, letra, ton), encoding="utf-8")
            clave[j] = {"maestro": o, "lesion": nombre, "original": "A" if orig_a else "B"}
    (M.DATOS / "clave-lesiones-juez.b64").write_text(base64.b64encode(json.dumps(clave).encode()).decode(),
                                                      encoding="ascii")
    print(len(clave), "pares en", dest)


def kit_juez_acorde():
    """Tres pares más (L19–L21): original frente a variar_celula_acorde, para separar la repetición del choque."""
    import base64
    import random
    frs = fragmentos()
    rnd = random.Random(616)
    dest = C.AQUI / "lesiones-juez"
    ruta = M.DATOS / "clave-lesiones-juez.b64"
    clave = json.loads(base64.b64decode(ruta.read_text(encoding="ascii")))
    for i, o in enumerate(["haydn-op76-2-2", "schumann-op68-26", "schumann-op68-18"], 19):
        f, acs, cl, ltm, ton = frs[o]
        fl, k = lesionar(f, acs, cl, "variar_celula_acorde")
        j = f"L{i:02d}"
        (dest / j).mkdir(exist_ok=True)
        orig_a = rnd.random() < 0.5
        for letra, p in (("A", f if orig_a else fl), ("B", fl if orig_a else f)):
            (dest / j / f"{letra}.md").write_text(J.texto(p, letra, ton), encoding="utf-8")
        clave[j] = {"maestro": o, "lesion": "variar_celula_acorde", "original": "A" if orig_a else "B"}
        print(j, o, k)
    ruta.write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="ascii")


def revelar_juez():
    import base64
    import re
    clave = json.loads(base64.b64decode((M.DATOS / "clave-lesiones-juez.b64").read_text(encoding="ascii")))
    res = {}
    for j, v in sorted(clave.items()):
        r = C.AQUI / "lesiones-juez" / j / "respuesta.md"
        if not r.exists():
            continue
        m = re.findall(r"Mejor:\s*\**\s*([AB])\b", r.read_text(encoding="utf-8"))
        if m:
            res[j] = dict(v, elegido=m[-1], original_gana=m[-1] == v["original"])
    por = {}
    for v in res.values():
        por.setdefault(v["lesion"], []).append(v["original_gana"])
    for k, xs in por.items():
        print(f"  {k:18} el original gana {sum(xs)}/{len(xs)}")
    (M.DATOS / "lesiones-juez.json").write_text(json.dumps({"pares": res, "por_lesion": {k: [sum(x), len(x)] for k, x in por.items()}},
                                                           ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    {"juez": kit_juez, "juez-acorde": kit_juez_acorde, "revelar": revelar_juez}.get(arg, main)()
