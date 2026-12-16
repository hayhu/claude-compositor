"""Pruebas del esqueleto (§3) y del método (§4), sin el oído del usuario.

    python -I -B docs/investigacion/bajo-como-linea/experimento.py preparar   # plantillas para los compositores
    #   un subagente por condición y fragmento escribe kit/compositores/<cond>/<F>.ly (con o sin método)
    python -I -B docs/investigacion/bajo-como-linea/experimento.py montar     # versiones y kits a ciegas
    #   un subagente nuevo por juicio: kit/instrucciones-juez.md → kit/respuestas/<juicio>.md
    python -I -B docs/investigacion/bajo-como-linea/experimento.py revelar    # → datos/experimento-juez.json
    python -I -B docs/investigacion/bajo-como-linea/experimento.py medir      # → datos/experimento-medidas.json

Fragmentos: los 8 primeros compases (y la anacrusa) de seis pares de `discriminador-armonia-capas`. Cada uno
tiene la melodía del maestro, el acompañamiento del maestro (O) y el de un pastiche LLM (P).

Versiones, todas con la misma melodía y el **mismo relleno neutro**: el bajo por pulso (la nota más grave
de cada pulso, con las repeticiones ligadas) y dos voces interiores en acordes tenidos, sacadas de los acordes
estimados de la versión (`comun.acordes`), cerca de la melodía y con la nota común quieta:
- EM: el bajo y la armonía del maestro (el esqueleto del maestro);
- EP: el bajo y la armonía del pastiche;
- EC: los del compositor **con** el método (`metodo-dos-voces.md`);
- ES: los del compositor **sin** el método (la manera de la skill: cifrado → bajo resultante → acordes).

Juicios (dos órdenes, transportados, un juez nuevo por juicio):
- esqueleto: EM frente a EP (¿el dúo del maestro conserva lo que el juez valora?);
- metodo: EC frente a ES.
"""
from __future__ import annotations

import base64
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun_bajo as CB  # noqa: E402
import medidas_bajo as MB  # noqa: E402

C, K, PR, CO, bfs = CB.C, CB.K, CB.PR, CB.CO, CB.bfs
N = C.N
EPS = CB.EPS
AQUI = CB.AQUI
KIT = AQUI / "kit"
FRAGMENTOS = {  # letra: (código del par, compases del fragmento en la numeración del original)
    "F1": "AC30", "F2": "AC19", "F3": "AC01", "F4": "AC11", "F5": "AC26", "F6": "AC05"}
N_COMPASES = 8


def fragmento_maestro(cod: str):
    info = CB.clave_pastiches()[cod]
    cfgs = PR.corpus_cfgs()
    c = cfgs[info["original"]]
    p = PR.cargar_cfg(c)
    a = info["compases"][0]
    cs = [x for x in p.compases if x >= a]
    if p.largo[a] < p.L - EPS:          # el primero es una anacrusa escrita como compás
        b = cs[N_COMPASES]
    else:
        b = cs[N_COMPASES - 1]
    return c, p, p.fragmento(a, b, cod)


def fragmento_pastiche(cod: str, f_m):
    pp, _ = CO.cargar_pastiche(cod)
    cs = pp.compases
    n = len(f_m.compases)
    return pp.fragmento(cs[0], cs[n - 1], cod + "-P")


# --------------------------------------------------------------------------- relleno neutro

def neutro(f, id_: str):
    """Melodía + bajo por pulso (ligado) + dos voces interiores tenidas, de los acordes estimados de f."""
    ts = CB.pulsos(f)
    B = CB.bajo_por_pulso(f, ts)
    bajo = []
    for t, b in zip(ts, B):
        if b is None:
            continue
        if bajo and bajo[-1].midi == b and abs(bajo[-1].t + bajo[-1].dur - t) < EPS \
                and f.compas_de(t) == f.compas_de(bajo[-1].t):
            bajo[-1].dur += f.u
        else:
            bajo.append(N(t, f.u, b, "piano-izq"))
    acs = C.acordes(f)
    mel = sorted(f.mel, key=lambda n: n.t)
    relleno = []
    previas = [None, None]
    cortes = sorted({round(a.t, 5) for a in acs} | {round(f.inicio[c], 5) for c in f.compases})
    for k, t in enumerate(cortes):
        fin = cortes[k + 1] if k + 1 < len(cortes) else f.inicio[f.compases[-1]] + f.largo[f.compases[-1]]
        a = next((x for x in acs if x.t - EPS <= t < x.fin - EPS), None)
        if a is None or fin - t < EPS:
            continue
        mels = [n.midi for n in mel if n.t < fin - EPS and n.t + n.dur > t + EPS]
        techo = (min(mels) if mels else 72) - 1
        bj = [n.midi for n in bajo if n.t < fin - EPS and n.t + n.dur > t + EPS]
        suelo = max((max(bj) if bj else 48) + 3, 52)
        pcs = sorted(a.pcs)
        bpc = bj[0] % 12 if bj else None
        orden = [x for x in pcs if x != bpc] + [x for x in pcs if x == bpc]
        elegidas = orden[:2] if len(orden) >= 2 else orden * 2
        voces = []
        for i, pc in enumerate(elegidas):
            cand = [m for m in range(suelo, techo + 1) if m % 12 == pc and m not in voces]
            if not cand:
                continue
            ref = previas[i] if previas[i] is not None else techo - 4 * (i + 1)
            m = min(cand, key=lambda x: (abs(x - ref), -x))
            voces.append(m)
        if len(voces) == 2 and abs(voces[0] - voces[1]) <= 2:
            alto, bajo_v = max(voces), min(voces)
            if alto + 12 <= techo:
                voces = [bajo_v, alto + 12] if voces[0] == alto else [alto + 12, bajo_v]
            elif bajo_v - 12 >= suelo:
                voces = [alto, bajo_v - 12] if voces[0] == alto else [bajo_v - 12, alto]
        for i, m in enumerate(voces):
            relleno.append(N(t, fin - t, m, "piano-der"))
            previas[i] = m
    meln = [N(n.t, n.dur, n.midi, "melodia") for n in mel]
    return C.Pieza(id_, meln, [N(n.t, n.dur, n.midi, n.pent) for n in bajo], bajo + relleno, dict(f.inicio),
                   dict(f.largo), f.tonica, f.mayor, f.u, dict(f.meta))


# --------------------------------------------------------------------------- compositores

ENCARGO = {
    "sin-metodo": """## Encargo

Escribe el bajo y la armonía de esta melodía como lo haría un buen compositor del estilo: la mejor música que
sepas. Sigue el procedimiento de nuestra skill de composición (fase F4):
1. primero el plan armónico: un cifrado por compás (o por medio compás), con las cadencias marcadas;
2. después, escribe la línea del bajo resultante y revísala: sin 2.ª aumentada, sin saltos de tritono sin
   resolver, con dirección;
3. el ritmo armónico, coherente con el tempo.

En la plantilla, escribe el bajo en el pentagrama más grave y la armonía en los demás, en acordes sencillos
(blancas o negras). **La textura y la figuración no se juzgan**: solo el bajo y la armonía. Antes de la
plantilla, escribe tu cifrado como comentario `% cifrado: ...` en cada compás.
""",
    "con-metodo": """## Encargo

Escribe el bajo y la armonía de esta melodía como lo haría un buen compositor del estilo: la mejor música que
sepas. Sigue **el método de las dos voces** de `metodo-dos-voces.md` (léelo entero antes de empezar): el
plan del bajo por frase (paso 1), el dúo melodía–bajo en el pulso estructural con sus bandas (paso 2), la
armonía leída en el dúo (paso 3), el bajo en el pulso (paso 4) y los pedales (paso 5). La melodía ya está
dada: el dúo es tu bajo contra ella. Comprueba tu dúo con la lista del paso 6, contando a mano las medidas.

En la plantilla, escribe el bajo en el pentagrama más grave y la armonía en los demás, en acordes sencillos
(blancas o negras). **La textura y la figuración no se juzgan**: solo el bajo y la armonía. Antes de la
plantilla, escribe tu plan de cada frase como comentario `% plan: ...` y tu dúo estructural como comentario
`% duo: ...`.
""",
}


def preparar():
    for letra, cod in FRAGMENTOS.items():
        c, p, f = fragmento_maestro(cod)
        plan, ly, info = PR.plantilla(letra, c, f, p)
        plan = plan.split("## Encargo")[0].replace("tú escribes la armonía, el bajo y el acompañamiento.",
                                                   "tú escribes el bajo y la armonía.")
        for cond, enc in ENCARGO.items():
            d = KIT / "compositores" / cond
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{letra}-plan.md").write_text(plan.replace(f"Pieza {letra}", f"Pieza {letra}") + enc,
                                                encoding="utf-8")
            destino = d / f"{letra}.ly"
            if not destino.exists():
                destino.write_text(ly, encoding="utf-8")
            (d / f"{letra}-plantilla.ly").write_text(ly, encoding="utf-8")
        info["par"] = cod
        (KIT / "compositores" / f"{letra}.json").write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
        print(letra, cod, info["original"], info["compases"], info["n_compases"], info["textura"])
    return 0


def cargar_compositor(cond: str, letra: str):
    info = json.loads((KIT / "compositores" / f"{letra}.json").read_text(encoding="utf-8"))
    ly = KIT / "compositores" / cond / f"{letra}.ly"
    p = K.cargar(ly, info["tonalidad"], info["pulso"], ["melodia"], f"{letra}-{cond}",
                 carpeta=AQUI / "salida" / f"{letra}-{cond}")
    return p.fragmento(p.compases[0], p.compases[-1], f"{letra}-{cond}")


def mismas_notas(a, b) -> bool:
    fa = [(round(n.t - a.t0, 3), n.midi) for n in sorted(a.mel, key=lambda n: n.t)]
    fb = [(round(n.t - b.t0, 3), n.midi) for n in sorted(b.mel, key=lambda n: n.t)]
    return fa == fb


def versiones(letra: str) -> dict:
    cod = FRAGMENTOS[letra]
    _, _, fm = fragmento_maestro(cod)
    fp = fragmento_pastiche(cod, fm)
    res = {"O": fm, "P": fp, "EM": neutro(fm, f"{letra}-EM"), "EP": neutro(fp, f"{letra}-EP")}
    for cond, v in (("con-metodo", "EC"), ("sin-metodo", "ES")):
        try:
            fc = cargar_compositor(cond, letra)
        except (SystemExit, Exception) as e:  # noqa: BLE001
            print("sin", cond, letra, e)
            continue
        if not mismas_notas(fc, fm):
            print(f"AVISO: la melodía de {letra} {cond} no es la del maestro")
        res[v] = neutro(fc, f"{letra}-{v}")
        res[v + "-crudo"] = fc
    return res


# --------------------------------------------------------------------------- kits

PRUEBAS = {"esqueleto": ("EM", "EP"), "metodo": ("EC", "ES")}


def montar():
    rng = random.Random(20261215)
    clave = {}
    for letra in FRAGMENTOS:
        vs = versiones(letra)
        for prueba, (x, y) in PRUEBAS.items():
            if x not in vs or y not in vs:
                continue
            p0 = vs[x]
            tonicas = [t for t in bfs.TONICAS_KIT if t != p0.tonica]
            dest = rng.choice(tonicas)
            desp = bfs.desplazamiento(p0, dest)
            for orden in (1, 2):
                a, b = (x, y) if orden == 1 else (y, x)
                nombre = f"{prueba}-{letra}-{orden}"
                d = KIT / "juicios" / nombre
                d.mkdir(parents=True, exist_ok=True)
                for letra_ab, v in (("A", a), ("B", b)):
                    (d / f"{letra_ab}.md").write_text(bfs.texto(vs[v], letra_ab, desp, "completa"), encoding="utf-8")
                clave[nombre] = {"A": a, "B": b}
    (KIT / "clave.b64").write_text(base64.b64encode(json.dumps(clave).encode()).decode(), encoding="ascii")
    print(len(clave), "juicios")
    return 0


def revelar():
    clave = json.loads(base64.b64decode((KIT / "clave.b64").read_text(encoding="ascii")))
    res = {}
    for nombre, ab in clave.items():
        r = KIT / "respuestas" / f"{nombre}.md"
        if not r.exists():
            continue
        txt = r.read_text(encoding="utf-8")
        m = re.search(r"Mejor:\s*\**\s*([AB])\b", txt)
        cf = re.search(r"Confianza:\s*\**\s*([1-5])", txt)
        rec = re.search(r"¿Reconoces alguna\?:\s*(.*)", txt)
        if not m:
            continue
        res[nombre] = {"elige": ab[m.group(1)], "confianza": int(cf.group(1)) if cf else None,
                       "reconoce": rec.group(1).strip() if rec else None}
    resumen = {}
    for prueba, (x, y) in PRUEBAS.items():
        v = [r for n, r in res.items() if n.startswith(prueba)]
        resumen[prueba] = {"juicios": len(v), f"elige_{x}": sum(r["elige"] == x for r in v),
                           "confianza_media": sum(r["confianza"] or 0 for r in v) / max(1, len(v))}
    out = {"juicios": res, "resumen": resumen}
    (CB.DATOS / "experimento-juez.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(resumen, ensure_ascii=False, indent=1))
    for n in sorted(res):
        print(n, res[n])
    return 0


# --------------------------------------------------------------------------- medidas

CLAVES_DIST = ["b_repite", "b_cambia_pc", "iv_grado", "iv_otro", "m_directo", "m_oblicuo", "m_contrario",
               "v_perfecta", "v_imperfecta", "e_repite", "e_grado", "e_contrario", "e_oblicuo", "e_imperfecta",
               "pedal_frac", "estructura"]


def coincidencia(fa, fb) -> float:
    """Pulsos en que el bajo de las dos versiones tiene la misma clase de altura."""
    ts = CB.pulsos(fa)
    ba, bb = CB.bajo_por_pulso(fa, ts), CB.bajo_por_pulso(fb, ts)
    pares = [(x, y) for x, y in zip(ba, bb) if x is not None and y is not None]
    return sum(x % 12 == y % 12 for x, y in pares) / max(1, len(pares))


def medir():
    import numpy as np
    import rasgos as R
    import lesiones as L
    resumen = json.loads((CB.DATOS / "anatomia-resumen.json").read_text(encoding="utf-8"))
    banda = resumen["banda"]
    iqr = {k: max(1e-3, banda[k]["p75"] - banda[k]["p25"]) for k in CLAVES_DIST}
    mod = json.loads((CB.DAC / "datos" / "modelo-pares.json").read_text(encoding="utf-8"))
    out = {}
    for letra, cod in FRAGMENTOS.items():
        vs = versiones(letra)
        fila = {}
        loo = mod["loo"].get(cod)
        for v in ("EM", "O", "P", "EP", "EC", "ES"):
            if v not in vs:
                continue
            m = MB.medir(vs[v], C.acordes)
            fila[v] = {k: m.get(k) for k in CLAVES_DIST}
            fila[v]["coincide_EM"] = coincidencia(vs["EM"], vs[v])
            if v != "EM":
                fila[v]["dist_EM"] = float(np.mean([abs((m[k] - fila["EM"][k]) / iqr[k]) for k in CLAVES_DIST
                                                    if MB.ok(m.get(k)) and MB.ok(fila["EM"].get(k))]))
            fila[v]["fuera_banda"] = [k for k in CLAVES_DIST if MB.ok(m.get(k)) and
                                      not banda[k]["p10"] <= m[k] <= banda[k]["p90"]]
            if loo:
                r = R.rasgos(vs[v])
                if r:
                    x = L.vector(r, mod)
                    fila[v]["modelo"] = float(x / np.array(loo["sd"]) @ np.array(loo["w"]))
        out[letra] = fila
        print(letra, {v: (round(x.get("dist_EM", 0), 2), round(x["coincide_EM"], 2), round(x.get("modelo", 0), 1))
                      for v, x in fila.items()})
    (CB.DATOS / "experimento-medidas.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


def comprobar(cond: str, letra: str) -> int:
    """Para el compositor: compila su .ly y comprueba que la melodía y los compases no han cambiado."""
    info = json.loads((KIT / "compositores" / f"{letra}.json").read_text(encoding="utf-8"))
    _, _, fm = fragmento_maestro(info["par"])
    fc = cargar_compositor(cond, letra)
    ok = True
    if not mismas_notas(fc, fm):
        print("ERROR: la melodía no es la de la plantilla")
        ok = False
    if len(fc.compases) != len(fm.compases):
        print(f"ERROR: {len(fc.compases)} compases; deben ser {len(fm.compases)}")
        ok = False
    if not fc.armonia:
        print("ERROR: no hay bajo ni armonía")
        ok = False
    print("bien: compila y la melodía está intacta" if ok else "corrige lo de arriba")
    return 0 if ok else 1


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    if argv[0] == "comprobar":
        return comprobar(argv[1], argv[2])
    return {"preparar": preparar, "montar": montar, "revelar": revelar, "medir": medir}[argv[0]]()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
