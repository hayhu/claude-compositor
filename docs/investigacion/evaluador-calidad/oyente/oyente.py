"""El oyente entrenado: PIR puntual de una melodía bajo un oyente fijo (experimento, no herramienta del flujo).

Hipótesis (revisión crítica de la ley del aprendizaje, 16-12-2026): la «sorpresa que se cobra» es la
información que cada nota da sobre el resto de la obra. Su versión de Abdallah y Plumbley es la PIR,
b = H(X_t | pasado) − H(X_t | pasado, futuro), que vale cero en el azar y en lo determinista.

Medida puntual, con el modelo de `herramientas/expectativa.py` (LTM del corpus + STM de la pieza):
    IC_ade(t) = IC de la nota t para el oyente que solo ha oído lo anterior (LTM + STM en línea);
    IC_todo(t) = IC de la nota t para el oyente que ya ha oído la obra entera salvo esa nota
                 (LTM + STM entrenado con toda la pieza, menos lo que aporta la propia nota t);
    PIR(t) = IC_ade(t) − IC_todo(t)   (bits; cuánto «explica» el resto de la obra a esa nota).

    python -I oyente.py prueba0                 # secuencias sintéticas: debe dar ≈ 0 en azar y bucle
    python -I oyente.py revisiones              # original frente a revisión aparente de Claude (18)
"""
from __future__ import annotations

import json
import math
import random
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(RAIZ))
from herramientas import expectativa as e  # noqa: E402

AQUI = Path(__file__).resolve().parent
REVISIONES = RAIZ / "docs" / "investigacion" / "juez-claude" / "revisiones"
# piezas del corpus que son la misma obra que una revisión: fuera del LTM al medirla
MISMA_OBRA = {"handel-hwv361-4": ["handel-hwv361-4"], "beethoven-op69-3-allegro": ["beethoven-op69-3"]}


# --------------------------------------------------------------------------- STM con y sin una nota

def _actualizar(ppm: e.PPM, historia: list[str], s: str, signo: int) -> None:
    for k in range(0, min(ppm.orden, len(historia)) + 1):
        ctx = tuple(historia[len(historia) - k:]) if k else ()
        c = ppm.cuentas.setdefault(ctx, {})
        c[s] = c.get(s, 0) + signo
        ppm.totales[ctx] = ppm.totales.get(ctx, 0) + signo
        if c[s] <= 0:
            del c[s]
        if ppm.totales[ctx] <= 0:
            del ppm.totales[ctx]
            del ppm.cuentas[ctx]
    if signo > 0:
        ppm.alfabeto.add(s)


def _historias(mel: e.Melodia, sims: dict) -> list[dict[str, list[str]]]:
    """Historia (contexto) de cada punto de vista justo antes de cada nota, como en e.predecir."""
    hist = {v: [] for v in sims}
    res = []
    for i in range(len(mel.notas)):
        if i in mel.cortes:
            hist = {v: [] for v in sims}
        res.append({v: list(h[-e.ORDEN_MAX:]) for v, h in hist.items()})
        for v in sims:
            if sims[v][i] is not None:
                hist[v].append(sims[v][i])
    return res


def _ic(mel, i, modelos, hist, sims, s_puntos, s_ltm_stm):
    ult = mel.notas[i - 1].midi
    cands = list(range(ult - e.VENTANA, ult + e.VENTANA + 1))
    n_fuera = e._fuera_de_ventana(cands)
    por_modelo = []
    for m in modelos:
        dists = []
        for v, f in e.PUNTOS_ALTURA.items():
            if sims[v][i] is None:
                continue
            d = e._proyectar(m, v, hist[v], {c: f(mel, i, c) for c in cands})
            if d:
                dists.append(d)
        por_modelo.append(e.combinar(dists, s_puntos))
    final = e.combinar(por_modelo, s_ltm_stm)
    return e.ic_propio(final, mel.notas[i].midi, n_fuera), mel.notas[i].midi not in final


def _copias(mel: e.Melodia, sims: dict, w: int) -> list[list[int]]:
    """Para cada nota, las otras posiciones con la misma ventana literal (intervalos y ritmo, ±w notas).
    En los bordes y tras los cortes se comparan solo las posiciones definidas en las dos (al menos w + 1):
    si no, las copias del principio y del final se escaparían."""
    s = sims["cpint×ioi"]
    n = len(s)
    ven = [[s[j] if 0 <= j < n else None for j in range(i - w, i + w + 1)] for i in range(n)]
    por_centro: dict = {}
    for i in range(n):
        por_centro.setdefault(s[i], []).append(i)
    res = []
    for i in range(n):
        if s[i] is None:
            res.append([]); continue
        cs = []
        for j in por_centro[s[i]]:
            if j == i:
                continue
            comunes = [(a, b) for a, b in zip(ven[i], ven[j]) if a is not None and b is not None]
            if len(comunes) >= w + 1 and all(a == b for a, b in comunes):
                cs.append(j)
        res.append(cs)
    return res


def medir(mel: e.Melodia, ltm: e.Modelo, generaliza: bool = False, w: int = 4) -> list[dict]:
    """Por nota con nota previa: IC adelante, IC con toda la obra salvo ella, PIR.

    generaliza=True: el oyente no puede apoyarse en las repeticiones literales del pasaje (las otras
    posiciones con la misma ventana de ±w notas se quitan de sus dos memorias al predecir esa nota):
    solo cuenta lo que se cobra a través de una variación."""
    s_p, s_l = e.SESGO_PUNTOS, e.SESGO_LTM_STM
    sims = e.simbolos(mel)
    hists = _historias(mel, sims)
    copias = _copias(mel, sims, w) if generaliza else [[] for _ in mel.notas]

    def mover(modelo, js, signo):
        for j in js:
            for v in sims:
                if sims[v][j] is not None:
                    _actualizar(modelo.ppm[v], hists[j][v], sims[v][j], signo)

    stm_todo = e.Modelo(e.ORDEN_MAX)
    mover(stm_todo, range(len(mel.notas)), +1)
    stm = e.Modelo(e.ORDEN_MAX)
    res = []
    for i, n in enumerate(mel.notas):
        if mel.previa(i):
            # cada copia se quita con su ventana entera: si no, sus vecinas filtran el mismo pasaje
            seg = sorted({k for j in copias[i] for k in range(j - w, j + w + 1)
                          if 0 <= k < len(mel.notas) and k != i})
            pasadas = [k for k in seg if k < i]
            mover(stm, pasadas, -1)
            ic_a, fuera = _ic(mel, i, [ltm, stm], hists[i], sims, s_p, s_l)
            mover(stm, pasadas, +1)
            quitar = [i, *seg]
            mover(stm_todo, quitar, -1)
            ic_t, _ = _ic(mel, i, [ltm, stm_todo], hists[i], sims, s_p, s_l)
            mover(stm_todo, quitar, +1)
            if not fuera:
                c, _ = mel.compas_y_pos(n.t)
                res.append({"i": i, "compas": c, "ic": ic_a, "ic_todo": ic_t, "pir": ic_a - ic_t})
        mover(stm, [i], +1)
    return res


# --------------------------------------------------------------------------- partitura en texto → melodía

NOTA = re.compile(r"^([A-G])(#{1,2}|b{1,2}|x)?(-?\d)$")
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def _midi(tok: str) -> int:
    m = NOTA.match(tok)
    if not m:
        raise ValueError(tok)
    alt = m.group(2) or ""
    return 12 * (int(m.group(3)) + 1) + PC[m.group(1)] + alt.count("#") + 2 * alt.count("x") - alt.count("b")


def _dur(tok: str) -> float:
    digitos = "".join(ch for ch in tok if ch.isascii() and ch.isdigit())
    fraccion = sum(unicodedata.numeric(ch) for ch in tok if not ch.isascii())
    return (int(digitos) if digitos else 0) + fraccion


def leer_texto(ruta: Path, linea: str = "melodia") -> tuple[dict[int, list[tuple[int | None, float, bool]]], list[int]]:
    """Compás → eventos (altura o None, duración en negras, ligada) de la voz superior de la melodía
    (Solista o, si no hay, Piano m.d.), y todas las alturas (para estimar la tonalidad)."""
    compases: dict[int, dict[str, str]] = {}
    actual = None
    for fila in ruta.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\*\*c\. (\d+)\*\*", fila.strip())
        if m:
            actual = int(m.group(1)); compases[actual] = {}
            continue
        m = re.match(r"- ([^:]+): (.*)", fila.strip())
        if m and actual is not None:
            compases[actual][m.group(1)] = m.group(2)
    nombres = {k for d in compases.values() for k in d}
    if linea == "bajo":
        clave = next((k for k in ("Piano (m.i.)", "down", "Violonchelo") if k in nombres), sorted(nombres)[-1])
    else:
        clave = next((k for k in ("Solista", "Violín", "Violonchelo", "Viola") if k in nombres), "Piano (m.d.)")
    eventos, todas = {}, []
    for c, d in sorted(compases.items()):
        for k, txt in d.items():
            if k != "Indicaciones":
                todas += [_midi(t) for t in re.findall(r"[A-G](?:#{1,2}|b{1,2}|x)?-?\d", txt)]
        voces = d.get(clave, "").split("‖")
        voz = (voces[-1] if linea == "bajo" else voces[0]).strip()
        evs = []
        for el in [x.strip() for x in voz.split("·") if x.strip()]:
            rep = 1
            mm = re.search(r"×(\d+)$", el)
            if mm:
                rep = int(mm.group(1)); el = el[:mm.start()].strip()
            ligada = el.endswith("~") or "~ " in el
            el = el.replace("~", "")
            mm = re.match(r"^(\[[^\]]*\]|—|\S+)\s+(\S+)$", el)
            if not mm:
                continue
            alt, du = mm.group(1), _dur(mm.group(2))
            if alt == "—":
                h = None
            elif alt.startswith("["):
                h = (min if linea == "bajo" else max)(_midi(t) for t in alt[1:-1].split())
            else:
                h = _midi(alt)
            evs += [(h, du, ligada)] * rep
        eventos[c] = evs
    return eventos, todas


KK_M = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
KK_m = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]


def tonalidad(alturas: list[int]) -> tuple[int, bool]:
    h = [0.0] * 12
    for a in alturas:
        h[a % 12] += 1
    def r(perfil, t):
        x = [perfil[(i - t) % 12] for i in range(12)]
        mx, mh = sum(x) / 12, sum(h) / 12
        num = sum((a - mx) * (b - mh) for a, b in zip(x, h))
        return num / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - mh) ** 2 for b in h))
    mejor = max(((r(KK_M, t), t, True) for t in range(12)), key=lambda z: z[0])
    mejor_m = max(((r(KK_m, t), t, False) for t in range(12)), key=lambda z: z[0])
    _, t, mayor = max(mejor, mejor_m, key=lambda z: z[0])
    return t, mayor


def melodia_de_texto(ruta: Path, ident: str, tonica: int | None = None, mayor: bool | None = None,
                     linea: str = "melodia") -> e.Melodia:
    eventos, todas = leer_texto(ruta, linea)
    if tonica is None:
        tonica, mayor = tonalidad(todas)
    notas, inicio, t, previa_ligada = [], {}, 0.0, False
    for c in sorted(eventos):
        inicio[c] = t
        for h, du, lig in eventos[c]:
            dur = du / 4
            if h is not None and previa_ligada and notas and notas[-1].midi == h:
                notas[-1].dur += dur
            elif h is not None:
                notas.append(e.Nota(t, dur, h))
            previa_ligada = lig and h is not None
            t += dur
    return e.Melodia(ident, notas, tonica, mayor, 0.25, inicio, set())


# --------------------------------------------------------------------------- LTM

_CORPUS = None


def ltm_sin(excluir: list[str]) -> e.Modelo:
    global _CORPUS
    if _CORPUS is None:
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
    return e.Modelo(e.ORDEN_MAX).entrenar([m for m in _CORPUS if m.id not in excluir])


# --------------------------------------------------------------------------- prueba 0

ESCALA = [60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79, 81, 83]   # do mayor, dos octavas


def sintetica(nombre: str, secuencia: list[int]) -> e.Melodia:
    notas = [e.Nota(i * 0.25, 0.25, h) for i, h in enumerate(secuencia)]
    return e.Melodia(nombre, notas, 0, True, 0.25, {c: c * 1.0 for c in range(len(secuencia) // 4 + 1)}, set())


def generadores(N: int, semilla: int) -> dict[str, list[int]]:
    r = random.Random(semilla)
    motivo = [r.randrange(len(ESCALA)) for _ in range(8)]
    out = {"azar": [ESCALA[r.randrange(len(ESCALA))] for _ in range(N)],
           "bucle literal": [ESCALA[motivo[i % 8]] for i in range(N)]}
    for p in (0.1, 0.3):
        out[f"motivo, variación {int(p * 100)} %"] = [ESCALA[motivo[i % 8]] if r.random() > p else
                                                     ESCALA[r.randrange(len(ESCALA))] for i in range(N)]
    for k in (2, 3, 5):
        succ = [r.sample(range(len(ESCALA)), k) for _ in ESCALA]
        s = [0]
        for _ in range(N - 1):
            s.append(r.choice(succ[s[-1]]))
        out[f"Markov, {k} sucesores"] = [ESCALA[x] for x in s]
    # frases: A A' B A'' (cuatro motivos de 8, cada regreso con un cambio)
    A, B = motivo, [r.randrange(len(ESCALA)) for _ in range(8)]
    frase = []
    while len(frase) < N:
        Ap = A[:]; Ap[r.randrange(8)] = r.randrange(len(ESCALA))
        frase += A + Ap + B + A
    out["forma A A' B A"] = [ESCALA[x] for x in frase[:N]]
    return out


def prueba0(N: int = 400, semillas=(1, 2, 3)) -> str:
    ltm = ltm_sin([])
    filas = {}
    for s in semillas:
        for nombre, seq in generadores(N, s).items():
            r = medir(sintetica(nombre, seq), ltm)
            filas.setdefault(nombre, []).append((sum(x["pir"] for x in r) / len(r),
                                                 sum(x["ic"] for x in r) / len(r)))
    out = [f"Prueba 0: {N} notas, semillas {list(semillas)}; PIR e IC medios por nota (bits)", "",
           "| Secuencia | PIR media | IC media |", "|---|---|---|"]
    for nombre, v in filas.items():
        pm = sum(a for a, _ in v) / len(v); im = sum(b for _, b in v) / len(v)
        rango = f"{min(a for a, _ in v):.3f}…{max(a for a, _ in v):.3f}"
        out.append(f"| {nombre} | {pm:.3f} ({rango}) | {im:.2f} |")
    return "\n".join(out)


# --------------------------------------------------------------------------- prueba 1

def revisiones() -> tuple[str, list[dict]]:
    filas = []
    for d in sorted(REVISIONES.iterdir()):
        info = json.loads((d / "info.json").read_text(encoding="utf-8"))
        ltm = ltm_sin(MISMA_OBRA.get(d.name, []))
        eventos, todas = leer_texto(d / "original.md")
        ton, may = tonalidad(todas)
        mo = melodia_de_texto(d / "original.md", d.name, ton, may)
        mr = melodia_de_texto(d / "revisada.md", d.name + "-rev", ton, may)
        ro, rr = medir(mo, ltm), medir(mr, ltm)
        cc = {int(x) for x in info["compases_cambiados"]}
        loc = lambda r: [x for x in r if x["compas"] in cc]
        f = {"id": d.name, "encargo": info["encargo"], "n_o": len(ro), "n_r": len(rr),
             "pir_tot_o": sum(x["pir"] for x in ro), "pir_tot_r": sum(x["pir"] for x in rr),
             "ic_tot_o": sum(x["ic"] for x in ro), "ic_tot_r": sum(x["ic"] for x in rr),
             "pir_loc_o": sum(x["pir"] for x in loc(ro)), "pir_loc_r": sum(x["pir"] for x in loc(rr)),
             "ic_loc_o": sum(x["ic"] for x in loc(ro)), "ic_loc_r": sum(x["ic"] for x in loc(rr)),
             "n_loc_o": len(loc(ro)), "n_loc_r": len(loc(rr)),
             "igual": [(x["i"], round(x["ic"], 6)) for x in ro] == [(x["i"], round(x["ic"], 6)) for x in rr]}
        filas.append(f)
    out = ["| Obra | Carácter | notas O/R | PIR total O | PIR total R | Δ total | PIR cambiados O | R | IC cambiados O | R |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for f in filas:
        out.append(f"| {f['id']} | {f['encargo']} | {f['n_o']}/{f['n_r']} | {f['pir_tot_o']:.1f} | {f['pir_tot_r']:.1f} | "
                   f"{f['pir_tot_o'] - f['pir_tot_r']:+.1f} | {f['pir_loc_o']:.1f} | {f['pir_loc_r']:.1f} | "
                   f"{f['ic_loc_o']:.1f} | {f['ic_loc_r']:.1f} |" + (" melodía idéntica" if f["igual"] else ""))
    validas = [f for f in filas if not f["igual"]]
    gana_t = sum(f["pir_tot_o"] > f["pir_tot_r"] for f in validas)
    gana_l = sum(f["pir_loc_o"] > f["pir_loc_r"] for f in validas)
    gana_ic = sum(f["ic_loc_o"] > f["ic_loc_r"] for f in validas)
    out += ["", f"Pares con melodía distinta: {len(validas)} de {len(filas)}.",
            f"PIR total mayor en el original (medida primaria): {gana_t} de {len(validas)}.",
            f"PIR de los compases cambiados mayor en el original: {gana_l} de {len(validas)}.",
            f"IC (sorpresa) de los compases cambiados mayor en el original: {gana_ic} de {len(validas)}."]
    return "\n".join(out), filas

# --------------------------------------------------------------------------- prueba 2: banco FLIP/STAY

BANCO = RAIZ / "docs" / "investigacion" / "jueces-audio" / "banco"
VARIANTES = ["original", "F1-regresos-literales", "F2-climax-plano", "F4-b-ritmo-de-a",
             "F3-bajo-clavado", "F5-acomp-arpegiado", "S1-transporte", "S2-ligaduras-partidas", "S3-enarmonia"]


def melodia_de_banco(obra: str, variante: str) -> e.Melodia:
    import tomllib
    plan = tomllib.loads((BANCO / obra / "plan.toml").read_text(encoding="utf-8"))
    ly = BANCO / obra / "ly" / f"banco-{obra}-{variante}.ly"
    ton, pul = plan["obra"]["tonalidad"], str(plan["obra"].get("unidad_tempo", "4"))
    m = e._medidor(ly, ton, pul, [], None)
    defecto = next((x for x in ("violin", "cello") if x in m.notas), next(iter(m.notas), None))
    estilo = plan.get("estilo", {}).get("melodia")
    secciones = [s for s in plan.get("secciones", []) if "inicio" in s and "fin" in s]
    base = list(estilo) if estilo else [defecto]
    tramos = [(int(s["inicio"]), int(s["fin"]),
               e._pentagrama_de_seccion(s["melodia"]) if s.get("melodia") else base) for s in secciones]
    notas, cortes = e.ensamblar_tramos(m.notas, m.inicio, tramos)
    tonica, mayor = tonalidad([n.midi for n in notas])        # también vale para el transporte
    return e.Melodia(variante, notas, tonica, mayor, m.u, dict(m.inicio), cortes)


def banco() -> tuple[str, list[dict]]:
    ltm = ltm_sin([])
    filas = []
    for obra in ("rondo", "tarantela", "vals4"):
        base = None
        for v in VARIANTES:
            if not (BANCO / obra / "ly" / f"banco-{obra}-{v}.ly").exists():
                continue
            r = medir(melodia_de_banco(obra, v), ltm)
            f = {"obra": obra, "variante": v, "n": len(r), "pir": sum(x["pir"] for x in r),
                 "pir_media": sum(x["pir"] for x in r) / len(r), "ic_media": sum(x["ic"] for x in r) / len(r)}
            if v == "original":
                base = f
            f["d_pir"] = f["pir"] - base["pir"]
            f["d_pir_media"] = f["pir_media"] - base["pir_media"]
            f["d_ic_media"] = f["ic_media"] - base["ic_media"]
            filas.append(f)
    out = ["| Obra | Variante | notas | PIR total | Δ PIR total | Δ PIR media | Δ IC medio |", "|---|---|---|---|---|---|---|"]
    for f in filas:
        out.append(f"| {f['obra']} | {f['variante']} | {f['n']} | {f['pir']:.1f} | {f['d_pir']:+.1f} | "
                   f"{f['d_pir_media']:+.4f} | {f['d_ic_media']:+.3f} |")
    return "\n".join(out), filas

# --------------------------------------------------------------------------- prueba 3: maestro frente a menor

def _mann_whitney(a: list[float], b: list[float]) -> tuple[float, float]:
    """AUC = P(a > b) y p unilateral (aprox. normal) de que a > b."""
    n1, n2 = len(a), len(b)
    u = sum((x > y) + 0.5 * (x == y) for x in a for y in b)
    mu, sd = n1 * n2 / 2, math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
    z = (u - mu) / sd
    return u / (n1 * n2), 0.5 * math.erfc(z / math.sqrt(2))


def pedagogico() -> tuple[str, list[dict]]:
    from herramientas import perfil_estilo as pe
    global _CORPUS
    if _CORPUS is None:
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
    piezas = pe.leer_manifiesto(RAIZ / "repertorio" / "corpus-pedagogico.toml")
    ltms: dict[str, e.Modelo] = {}
    filas = []
    for p in piezas:
        try:
            mel = e.melodia_de_pieza(p)
        except (SystemExit, Exception) as err:  # noqa: BLE001
            print("saltada", p["id"], err); continue
        if len(mel.notas) < 16:
            continue
        comp = p["id"].split("-")[0]
        if comp not in ltms:
            ltms[comp] = e.Modelo(e.ORDEN_MAX).entrenar([m for m in _CORPUS if m.id.split("-")[0] != comp])
        f = {"id": p["id"], "nivel": p.get("nivel"), "caracter": p.get("caracter")}
        for etiqueta, gen in (("simple", False), ("h2", True)):
            r = medir(mel, ltms[comp], generaliza=gen)
            f[f"pir_{etiqueta}"] = sum(x["pir"] for x in r) / len(r)
            f["ic"] = sum(x["ic"] for x in r) / len(r)
        f["n"] = len(r)
        filas.append(f)
    ma = [f for f in filas if f["nivel"] == "maestro"]; me = [f for f in filas if f["nivel"] == "menor"]
    out = [f"Maestros: {len(ma)}; menores: {len(me)}.", "",
           "| Medida | media maestros | media menores | AUC (maestro > menor) | p unilateral |", "|---|---|---|---|---|"]
    for k in ("pir_simple", "pir_h2", "ic"):
        a, b = [f[k] for f in ma], [f[k] for f in me]
        auc, pv = _mann_whitney(a, b)
        out.append(f"| {k} | {sum(a) / len(a):.3f} | {sum(b) / len(b):.3f} | {auc:.2f} | {pv:.3f} |")
    return "\n".join(out), filas

# --------------------------------------------------------------------------- prueba 4: el bajo como línea

def bajo_de(ly: Path, ton: str, pul: str, pents: list[str], ident: str) -> e.Melodia:
    from herramientas import perfil_estilo as pe
    m = pe.Medidor(ly, ton, pul, [], list(pents))
    notas = [e.Nota(n.t, n.dur, n.midi) for n in m.bajo]
    return e.Melodia(ident, notas, m.ton.tonica, m.ton.mayor, m.u, dict(m.inicio), set())


_BAJOS = None


def bajos_corpus() -> list[e.Melodia]:
    global _BAJOS
    if _BAJOS is None:
        from herramientas import perfil_estilo as pe
        _BAJOS = []
        for p in pe.leer_manifiesto(RAIZ / "repertorio" / "corpus.toml"):
            try:
                b = bajo_de(RAIZ / p["ly"], p["tonalidad"], str(p.get("pulso", "4")), list(p.get("bajo", [])), p["id"])
            except (SystemExit, Exception):  # noqa: BLE001
                continue
            if len(b.notas) >= 16:
                _BAJOS.append(b)
    return _BAJOS


def ltm_bajo_sin(compositor: str | None = None) -> e.Modelo:
    return e.Modelo(e.ORDEN_MAX).entrenar([b for b in bajos_corpus() if b.id.split("-")[0] != compositor])


def banco_bajo() -> tuple[str, list[dict]]:
    import tomllib
    ltm = ltm_bajo_sin(None)
    filas = []
    for obra in ("rondo", "tarantela", "vals4"):
        plan = tomllib.loads((BANCO / obra / "plan.toml").read_text(encoding="utf-8"))
        ton, pul = plan["obra"]["tonalidad"], str(plan["obra"].get("unidad_tempo", "4"))
        base = None
        for v in VARIANTES:
            ly = BANCO / obra / "ly" / f"banco-{obra}-{v}.ly"
            if not ly.exists():
                continue
            b = bajo_de(ly, ton, pul, ["piano-izq"], v)
            b.tonica, b.mayor = tonalidad([n.midi for n in b.notas])   # vale también para el transporte
            if v == "original":
                ton_o = (b.tonica, b.mayor)
            elif v != "S1-transporte":
                b.tonica, b.mayor = ton_o
            r = medir(b, ltm, generaliza=True)
            f = {"obra": obra, "variante": v, "n": len(r), "pir": sum(x["pir"] for x in r),
                 "pir_media": sum(x["pir"] for x in r) / len(r), "ic_media": sum(x["ic"] for x in r) / len(r)}
            base = base or f
            f["d_pir"] = f["pir"] - base["pir"]; f["d_ic_media"] = f["ic_media"] - base["ic_media"]
            filas.append(f)
    out = ["| Obra | Variante | notas del bajo | PIR H2 total | Δ PIR | IC medio | Δ IC medio |", "|---|---|---|---|---|---|---|"]
    for f in filas:
        out.append(f"| {f['obra']} | {f['variante']} | {f['n']} | {f['pir']:.1f} | {f['d_pir']:+.1f} | "
                   f"{f['ic_media']:.2f} | {f['d_ic_media']:+.3f} |")
    return "\n".join(out), filas


def pedagogico_bajo() -> tuple[str, list[dict]]:
    from herramientas import perfil_estilo as pe
    piezas = pe.leer_manifiesto(RAIZ / "repertorio" / "corpus-pedagogico.toml")
    ltms: dict[str, e.Modelo] = {}
    filas = []
    for p in piezas:
        try:
            b = bajo_de(RAIZ / p["ly"], p["tonalidad"], str(p.get("pulso", "4")), list(p.get("bajo", [])), p["id"])
        except (SystemExit, Exception) as err:  # noqa: BLE001
            print("saltada", p["id"], err); continue
        if len(b.notas) < 16:
            continue
        comp = p["id"].split("-")[0]
        if comp not in ltms:
            ltms[comp] = ltm_bajo_sin(comp)
        r = medir(b, ltms[comp], generaliza=True)
        filas.append({"id": p["id"], "nivel": p.get("nivel"), "n": len(r),
                      "pir_h2": sum(x["pir"] for x in r) / len(r), "ic": sum(x["ic"] for x in r) / len(r)})
    ma = [f for f in filas if f["nivel"] == "maestro"]; me = [f for f in filas if f["nivel"] == "menor"]
    out = [f"Bajo. Maestros: {len(ma)}; menores: {len(me)}.", "",
           "| Medida | media maestros | media menores | AUC (maestro > menor) | p unilateral |", "|---|---|---|---|---|"]
    for k in ("pir_h2", "ic"):
        a, c = [f[k] for f in ma], [f[k] for f in me]
        auc, pv = _mann_whitney(a, c)
        out.append(f"| {k} | {sum(a) / len(a):.3f} | {sum(c) / len(c):.3f} | {auc:.2f} | {pv:.3f} |")
    return "\n".join(out), filas

# --------------------------------------------------------------------------- prueba 5: ¿ordena como G1?

G1 = {  # fuerza frente a los maestros (logits), examen/informe-G1.md del 16-12-2026
    "lento-chelo": {"real:brahms-op7-3": 0.43, "real:viardot-lamento": 0.05, "real:schubert-d772": -0.48,
                    "real:muller-siciliano": -1.19, "m27": -0.96, "m26": -2.07, "m25": -2.31, "m28": -2.68, "m24": -3.07},
    "lento-violin": {"real:beethoven-op52-3": 0.38, "real:mendelssohn-op86-3": 0.29, "real:brahms-op6-5": -0.67,
                     "real:claribel-strangers-yet": -1.27, "m27": -1.70, "m28": -2.09, "m26": -2.32, "m24": -2.90, "m25": -3.57},
}


def _pieza_ref(ident: str, ly: str | None = None) -> dict:
    from herramientas import perfil_estilo as pe
    for man in ("corpus-examen.toml", "corpus-pedagogico.toml", "corpus.toml"):
        for p in pe.leer_manifiesto(RAIZ / "repertorio" / man):
            if p["id"] == ident or (ly and p.get("ly") == ly):
                return p
    raise KeyError(ident)


def _ref_examen(ident: str, compases: str, ly: str | None = None) -> tuple[e.Melodia, e.Melodia]:
    from herramientas import perfil_estilo as pe
    p = _pieza_ref(ident, ly)
    rangos = [tuple(int(x) for x in r.split("-")) for r in compases.split(",")]
    pul = str(p.get("pulso", "4"))
    mel = e.melodia_de_tramos(RAIZ / p["ly"], p["tonalidad"], pul,
                              [(a, b, list(p.get("melodia", []))) for a, b in rangos], ident)
    m = pe.Medidor(RAIZ / p["ly"], p["tonalidad"], pul, [], list(p.get("bajo", [])), (rangos[0][0], rangos[-1][1]))
    baj = e.Melodia(ident, [e.Nota(n.t, n.dur, n.midi) for n in m.bajo], m.ton.tonica, m.ton.mayor, m.u, dict(m.inicio))
    return mel, baj


def _obra_examen(ly: Path) -> tuple[e.Melodia, e.Melodia]:
    import tomllib
    plan = tomllib.loads((ly.parent / "plan.toml").read_text(encoding="utf-8"))
    mel = e.melodia_de_obra(ly)
    baj = bajo_de(ly, plan["obra"]["tonalidad"], str(plan["obra"].get("unidad_tempo", "4")),
                  list(plan.get("estilo", {}).get("bajo", []) or ["piano-izq"]), ly.stem)
    return mel, baj


def _spearman(x: list[float], y: list[float]) -> float:
    rx, ry = e._rangos(x), e._rangos(y)
    return e.spearman(x, y) if hasattr(e, "spearman") else 0.0


def examen_g1() -> tuple[str, list[dict]]:
    import statistics as st, tomllib
    refs = tomllib.loads((RAIZ / "examen" / "referencias.toml").read_text(encoding="utf-8"))["referencia"]
    ltm_m = {}; ltm_b = {}
    filas = []
    for enc, fuerzas in G1.items():
        for clave, fuerza in fuerzas.items():
            if clave.startswith("real:"):
                r = next(x for x in refs if x["id"] == clave and x["encargo"] == enc)
                mel, baj = _ref_examen(clave[5:], r["compases"], r.get("ly")); comp = clave[5:].split("-")[0]
            else:
                mel, baj = _obra_examen(RAIZ / "examen" / "obras" / clave / enc / f"{enc}.ly"); comp = None
            if comp not in ltm_m:
                ltm_m[comp] = ltm_sin([m.id for m in (_CORPUS or e.cargar_corpus(avisar=lambda *a: None)[0])
                                       if m.id.split("-")[0] == comp] if comp else [])
                ltm_b[comp] = ltm_bajo_sin(comp)
            rm, rb = medir(mel, ltm_m[comp], generaliza=True), medir(baj, ltm_b[comp], generaliza=True)
            filas.append({"encargo": enc, "pieza": clave, "g1": fuerza,
                          "pir_mel": sum(x["pir"] for x in rm) / len(rm), "pir_bajo": sum(x["pir"] for x in rb) / len(rb),
                          "ic_mel": sum(x["ic"] for x in rm) / len(rm), "ic_bajo": sum(x["ic"] for x in rb) / len(rb),
                          "n_mel": len(rm), "n_bajo": len(rb)})
    for enc in G1:
        fs = [f for f in filas if f["encargo"] == enc]
        for k in ("pir_mel", "pir_bajo", "ic_mel", "ic_bajo"):
            m, s = st.mean(f[k] for f in fs), st.pstdev(f[k] for f in fs) or 1
            for f in fs:
                f["z_" + k] = (f[k] - m) / s
        for f in fs:
            f["oyente"] = f["z_pir_mel"] + f["z_pir_bajo"]
            f["sorpresa"] = f["z_ic_mel"] + f["z_ic_bajo"]
    out = ["| Encargo | Pieza | G1 | PIR mel | PIR bajo | IC mel | IC bajo | Oyente (z) |", "|---|---|---|---|---|---|---|---|"]
    for f in sorted(filas, key=lambda f: (f["encargo"], -f["g1"])):
        out.append(f"| {f['encargo']} | {f['pieza']} | {f['g1']:+.2f} | {f['pir_mel']:.3f} | {f['pir_bajo']:.3f} | "
                   f"{f['ic_mel']:.2f} | {f['ic_bajo']:.2f} | {f['oyente']:+.2f} |")
    out.append("")
    def rho(fs, k):
        return e.spearman([f[k] for f in fs], [f["g1"] for f in fs])
    nuestras = [f for f in filas if not f["pieza"].startswith("real:")]
    out.append(f"Spearman oyente–G1, 18 piezas: {rho(filas, 'oyente'):+.2f}; solo nuestras 10: {rho(nuestras, 'oyente'):+.2f}")
    for enc in G1:
        fs = [f for f in filas if f["encargo"] == enc]; nu = [f for f in fs if not f["pieza"].startswith("real:")]
        out.append(f"  {enc}: todas {rho(fs, 'oyente'):+.2f}, nuestras {rho(nu, 'oyente'):+.2f}; "
                   f"sorpresa–G1: todas {rho(fs, 'sorpresa'):+.2f}, nuestras {rho(nu, 'sorpresa'):+.2f}")
    ma = [f["oyente"] for f in filas if f["pieza"].startswith("real:") and f["g1"] > -1.0]
    nu = [f["oyente"] for f in nuestras]
    auc, pv = _mann_whitney(ma, nu)
    out.append(f"Maestros (6) frente a nuestras (10): AUC = {auc:.2f}, p = {pv:.3f}")
    return "\n".join(out), filas

# --------------------------------------------------------------------------- prueba 6: distancia a la nube de maestros

def rasgos_corpus() -> list[dict]:
    """IC y PIR H2 medios de melodía y bajo de cada pieza de corpus.toml, con los LTM sin su compositor."""
    destino = AQUI / "rasgos-corpus.json"
    if destino.exists():
        return json.loads(destino.read_text(encoding="utf-8"))
    global _CORPUS
    if _CORPUS is None:
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
    bajos = {b.id: b for b in bajos_corpus()}
    ltm_m, ltm_b, filas = {}, {}, []
    for mel in _CORPUS:
        if mel.id not in bajos or len(mel.notas) < 16:
            continue
        comp = mel.id.split("-")[0]
        if comp not in ltm_m:
            ltm_m[comp] = e.Modelo(e.ORDEN_MAX).entrenar([m for m in _CORPUS if m.id.split("-")[0] != comp])
            ltm_b[comp] = ltm_bajo_sin(comp)
        rm, rb = medir(mel, ltm_m[comp], generaliza=True), medir(bajos[mel.id], ltm_b[comp], generaliza=True)
        if not rm or not rb:
            continue
        filas.append({"id": mel.id, "ic_mel": sum(x["ic"] for x in rm) / len(rm), "pir_mel": sum(x["pir"] for x in rm) / len(rm),
                      "ic_bajo": sum(x["ic"] for x in rb) / len(rb), "pir_bajo": sum(x["pir"] for x in rb) / len(rb)})
    destino.write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return filas


def distancia(f: dict, nube: list[dict], claves: tuple[str, ...]) -> float:
    import statistics as st
    comp = f["id"].split("-")[0]
    nn = [g for g in nube if g["id"].split("-")[0] != comp]
    d = 0.0
    for k in claves:
        v = [g[k] for g in nn]
        d += ((f[k] - st.mean(v)) / (st.pstdev(v) or 1)) ** 2
    return math.sqrt(d)


def prueba6() -> str:
    nube = rasgos_corpus()
    ped = {d["id"]: d for d in json.loads((AQUI / "pedagogico.json").read_text(encoding="utf-8"))}
    pb = {d["id"]: d for d in json.loads((AQUI / "pedagogico-bajo.json").read_text(encoding="utf-8"))}
    filas = [{"id": i, "nivel": ped[i]["nivel"], "ic_mel": ped[i]["ic"], "pir_mel": ped[i]["pir_h2"],
              "ic_bajo": pb[i]["ic"], "pir_bajo": pb[i]["pir_h2"]} for i in ped if i in pb]
    out = [f"Nube de maestros: {len(nube)} piezas de corpus.toml. Pedagógico: {len(filas)} piezas.", "",
           "| Rasgos | AUC (maestro más cerca) | p unilateral |", "|---|---|---|"]
    for claves in (("ic_mel", "pir_mel", "ic_bajo", "pir_bajo"), ("ic_mel", "pir_mel"), ("ic_bajo", "pir_bajo"),
                   ("ic_mel", "ic_bajo"), ("pir_mel", "pir_bajo")):
        ma = [-distancia(f, nube, claves) for f in filas if f["nivel"] == "maestro"]
        me = [-distancia(f, nube, claves) for f in filas if f["nivel"] == "menor"]
        auc, pv = _mann_whitney(ma, me)
        out.append(f"| {' + '.join(claves)} | {auc:.2f} | {pv:.3f} |")
    return "\n".join(out)


def prueba6b() -> str:
    """Revisiones aparentes: ¿el original está más cerca de la nube (melodía: IC y PIR H2 medios) que la revisión?"""
    nube = rasgos_corpus()
    filas = json.loads((AQUI / "generaliza" / "revisiones.json").read_text(encoding="utf-8"))
    out = ["| Obra | distancia original | distancia revisión | más cerca |", "|---|---|---|---|"]
    gana = n = 0
    for f in filas:
        if f["igual"]:
            continue
        o = {"id": f["id"], "ic_mel": f["ic_tot_o"] / f["n_o"], "pir_mel": f["pir_tot_o"] / f["n_o"]}
        r = {"id": f["id"], "ic_mel": f["ic_tot_r"] / f["n_r"], "pir_mel": f["pir_tot_r"] / f["n_r"]}
        do, dr = distancia(o, nube, ("ic_mel", "pir_mel")), distancia(r, nube, ("ic_mel", "pir_mel"))
        n += 1; gana += do < dr
        out.append(f"| {f['id']} | {do:.2f} | {dr:.2f} | {'original' if do < dr else 'revisión'} |")
    out.append(f"\nOriginal más cerca de la nube de maestros: {gana} de {n}.")
    return "\n".join(out)


def prueba7(n_piezas: int = 60, semilla: int = 7) -> str:
    import copy
    global _CORPUS
    if _CORPUS is None:
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
    r = random.Random(semilla)
    ltms, filas = {}, []
    for mel in _CORPUS:
        if len(filas) >= n_piezas:
            break
        cs = sorted({mel.compas_y_pos(n.t)[0] for n in mel.notas})
        if len(cs) < 12:
            continue
        c0 = cs[len(cs) // 2 - 2]; zona = set(cs[cs.index(c0):cs.index(c0) + 4])
        escala = {(mel.tonica + i) % 12 for i in ((0, 2, 4, 5, 7, 9, 11) if mel.mayor else (0, 2, 3, 5, 7, 8, 10, 11))}
        mal = copy.deepcopy(mel)
        for nota in mal.notas:
            if mel.compas_y_pos(nota.t)[0] in zona:
                opciones = [h for h in range(nota.midi - 5, nota.midi + 6) if h % 12 in escala and h != nota.midi]
                nota.midi = r.choice(opciones)
        comp = mel.id.split("-")[0]
        if comp not in ltms:
            ltms[comp] = e.Modelo(e.ORDEN_MAX).entrenar([m for m in _CORPUS if m.id.split("-")[0] != comp])
        ro, rm = medir(mel, ltms[comp], generaliza=True), medir(mal, ltms[comp], generaliza=True)
        loc = lambda rr, k: sum(x[k] for x in rr if x["compas"] in zona)
        filas.append({"id": mel.id, "d_ic": loc(rm, "ic") - loc(ro, "ic"), "d_pir": loc(rm, "pir") - loc(ro, "pir"),
                      "d_pir_fuera": sum(x["pir"] for x in rm if x["compas"] not in zona)
                                     - sum(x["pir"] for x in ro if x["compas"] not in zona)})
    n = len(filas)
    baja = sum(f["d_pir"] < 0 for f in filas); sube = sum(f["d_ic"] > 0 for f in filas)
    ambos = sum(f["d_pir"] < 0 and f["d_ic"] > 0 for f in filas); fuera = sum(f["d_pir_fuera"] < 0 for f in filas)
    (AQUI / "prueba7.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return (f"Piezas: {n}. En los 4 compases estropeados: IC sube en {sube} ({100 * sube / n:.0f} %); "
            f"PIR baja en {baja} ({100 * baja / n:.0f} %); las dos cosas en {ambos} ({100 * ambos / n:.0f} %). "
            f"Fuera de esos compases, la PIR baja en {fuera} ({100 * fuera / n:.0f} %): lo que la zona dejaba de cobrar.")


def idiolecto(mel: e.Melodia, ltm: e.Modelo, w: int = 4, solo: set[int] | None = None) -> float:
    """IC medio solo con el LTM menos IC medio con LTM + STM sin copias literales (bits por nota)."""
    sims = e.simbolos(mel); hists = _historias(mel, sims); copias = _copias(mel, sims, w)
    stm = e.Modelo(e.ORDEN_MAX); s_p, s_l = e.SESGO_PUNTOS, e.SESGO_LTM_STM
    def mover(js, signo):
        for j in js:
            for v in sims:
                if sims[v][j] is not None:
                    _actualizar(stm.ppm[v], hists[j][v], sims[v][j], signo)
    gan = []
    for i in range(len(mel.notas)):
        if mel.previa(i):
            seg = sorted({k for j in copias[i] for k in range(j - w, j + w + 1) if 0 <= k < i})
            mover(seg, -1)
            ic_l, fuera = _ic(mel, i, [ltm], hists[i], sims, s_p, s_l)
            ic_s, _ = _ic(mel, i, [ltm, stm], hists[i], sims, s_p, s_l)
            mover(seg, +1)
            if not fuera and (solo is None or mel.compas_y_pos(mel.notas[i].t)[0] in solo):
                gan.append(ic_l - ic_s)
        mover([i], +1)
    return sum(gan) / len(gan) if gan else 0.0


def prueba8() -> str:
    import statistics as st
    from herramientas import perfil_estilo as pe
    global _CORPUS
    if _CORPUS is None:
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
    filas, ltm_m, ltm_b = [], {}, {}
    for p in pe.leer_manifiesto(RAIZ / "repertorio" / "corpus-pedagogico.toml"):
        try:
            mel = e.melodia_de_pieza(p)
            baj = bajo_de(RAIZ / p["ly"], p["tonalidad"], str(p.get("pulso", "4")), list(p.get("bajo", [])), p["id"])
        except (SystemExit, Exception):  # noqa: BLE001
            continue
        if len(mel.notas) < 16 or len(baj.notas) < 16:
            continue
        comp = p["id"].split("-")[0]
        if comp not in ltm_m:
            ltm_m[comp] = e.Modelo(e.ORDEN_MAX).entrenar([m for m in _CORPUS if m.id.split("-")[0] != comp])
            ltm_b[comp] = ltm_bajo_sin(comp)
        filas.append({"id": p["id"], "nivel": p.get("nivel"),
                      "id_mel": idiolecto(mel, ltm_m[comp]), "id_bajo": idiolecto(baj, ltm_b[comp])})
    for k in ("id_mel", "id_bajo"):
        m, s = st.mean(f[k] for f in filas), st.pstdev(f[k] for f in filas)
        for f in filas:
            f["z_" + k] = (f[k] - m) / s
    for f in filas:
        f["id_suma"] = f["z_id_mel"] + f["z_id_bajo"]
    (AQUI / "prueba8.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["| Medida | media maestros | media menores | AUC (maestro > menor) | p unilateral |", "|---|---|---|---|---|"]
    for k in ("id_mel", "id_bajo", "id_suma"):
        a = [f[k] for f in filas if f["nivel"] == "maestro"]; b = [f[k] for f in filas if f["nivel"] == "menor"]
        auc, pv = _mann_whitney(a, b)
        out.append(f"| {k} | {st.mean(a):.3f} | {st.mean(b):.3f} | {auc:.2f} | {pv:.3f} |")
    return "\n".join(out)


def prueba8b() -> str:
    import statistics as st, tomllib
    out, gana, n = [], 0, 0
    for d in sorted(REVISIONES.iterdir()):
        ltm = ltm_sin(MISMA_OBRA.get(d.name, []))
        _, todas = leer_texto(d / "original.md"); ton, may = tonalidad(todas)
        mo = melodia_de_texto(d / "original.md", d.name, ton, may); mr = melodia_de_texto(d / "revisada.md", d.name, ton, may)
        if [x.midi for x in mo.notas] == [x.midi for x in mr.notas]:
            continue
        io, ir = idiolecto(mo, ltm), idiolecto(mr, ltm)
        n += 1; gana += io > ir
        out.append(f"| {d.name} | {io:.3f} | {ir:.3f} |")
    out = ["| Obra | idiolecto original | idiolecto revisión |", "|---|---|---|"] + out + ["", f"Original mayor: {gana} de {n}.", ""]
    refs = tomllib.loads((RAIZ / "examen" / "referencias.toml").read_text(encoding="utf-8"))["referencia"]
    filas = []
    for enc, fuerzas in G1.items():
        for clave, fuerza in fuerzas.items():
            if clave.startswith("real:"):
                r = next(x for x in refs if x["id"] == clave and x["encargo"] == enc)
                mel, baj = _ref_examen(clave[5:], r["compases"], r.get("ly")); comp = clave[5:].split("-")[0]
            else:
                mel, baj = _obra_examen(RAIZ / "examen" / "obras" / clave / enc / f"{enc}.ly"); comp = None
            excl = [m.id for m in _CORPUS if comp and m.id.split("-")[0] == comp] if _CORPUS else []
            filas.append({"encargo": enc, "pieza": clave, "g1": fuerza,
                          "id_mel": idiolecto(mel, ltm_sin(excl)), "id_bajo": idiolecto(baj, ltm_bajo_sin(comp))})
    for enc in G1:
        fs = [f for f in filas if f["encargo"] == enc]
        for k in ("id_mel", "id_bajo"):
            m, s = st.mean(f[k] for f in fs), st.pstdev(f[k] for f in fs) or 1
            for f in fs:
                f["z_" + k] = (f[k] - m) / s
        for f in fs:
            f["suma"] = f["z_id_mel"] + f["z_id_bajo"]
    out += ["| Encargo | Pieza | G1 | idiolecto mel | idiolecto bajo | suma z |", "|---|---|---|---|---|---|"]
    for f in sorted(filas, key=lambda f: (f["encargo"], -f["g1"])):
        out.append(f"| {f['encargo']} | {f['pieza']} | {f['g1']:+.2f} | {f['id_mel']:.3f} | {f['id_bajo']:.3f} | {f['suma']:+.2f} |")
    nu = [f for f in filas if not f["pieza"].startswith("real:")]
    out.append("")
    out.append(f"Spearman suma–G1: 18 piezas {e.spearman([f['suma'] for f in filas], [f['g1'] for f in filas]):+.2f}; "
               f"nuestras 10 {e.spearman([f['suma'] for f in nu], [f['g1'] for f in nu]):+.2f}")
    ma = [f["suma"] for f in filas if f["pieza"].startswith("real:") and f["g1"] > -1.0]
    auc, pv = _mann_whitney(ma, [f["suma"] for f in nu])
    out.append(f"Maestros (6) frente a nuestras (10): AUC = {auc:.2f}, p = {pv:.3f}")
    (AQUI / "prueba8b.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return "\n".join(out)


def prueba9() -> str:
    lote = json.loads((RAIZ / "docs" / "investigacion" / "juez-claude" / "lote-gusto.json").read_text(encoding="utf-8"))
    excluir = {"Dvořák": "dvorak", "Vivaldi": "vivaldi"}
    ltm_m, ltm_b, filas = {}, {}, []
    for x in lote:
        if x["orden"] != 1:
            continue
        carpeta = Path(x["carpeta"])
        res = {}
        for lado in ("A", "B"):
            nombre = x[lado]; ok = nombre.startswith("ok:")
            comp = next((v for k, v in excluir.items() if k in nombre), None)
            if comp not in ltm_m:
                ltm_m[comp] = ltm_sin([m.id for m in _CORPUS if comp and m.id.split("-")[0] == comp])
                ltm_b[comp] = ltm_bajo_sin(comp)
            ruta = carpeta / f"{lado}.md"
            _, todas = leer_texto(ruta); ton, may = tonalidad(todas)
            mel = melodia_de_texto(ruta, nombre, ton, may, "melodia"); baj = melodia_de_texto(ruta, nombre, ton, may, "bajo")
            rm = medir(mel, ltm_m[comp], generaliza=True)
            res["ok" if ok else "no"] = {"nombre": nombre[3:], "idio": idiolecto(mel, ltm_m[comp]) + idiolecto(baj, ltm_b[comp]),
                                         "pir": sum(r["pir"] for r in rm) / len(rm), "ic": sum(r["ic"] for r in rm) / len(rm)}
        filas.append({"par": x["par"][:3], "tipo": x["encargo"], **{f"{k}_{c}": v[c] for k, v in res.items() for c in v}})
    out = ["| Par | Tipo | Elegida por el usuario | idiolecto | Descartada | idiolecto | acierta |", "|---|---|---|---|---|---|---|"]
    for f in filas:
        out.append(f"| {f['par']} | {f['tipo']} | {f['ok_nombre']} | {f['ok_idio']:.3f} | {f['no_nombre']} | {f['no_idio']:.3f} | "
                   f"{'sí' if f['ok_idio'] > f['no_idio'] else 'no'} |")
    out.append("")
    for medida, signo in (("idio", 1), ("pir", 1), ("ic", 1), ("ic", -1)):
        for tipo in (None, "revision", "veredicto"):
            fs = [f for f in filas if tipo in (None, f["tipo"])]
            a = sum(signo * (f[f"ok_{medida}"] - f[f"no_{medida}"]) > 0 for f in fs)
            out.append(f"{medida} ({'mayor' if signo > 0 else 'menor'} en la elegida), {tipo or 'todos'}: {a} de {len(fs)}")
    (AQUI / "prueba9.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return "\n".join(out)


def prueba10() -> str:
    from herramientas import perfil_estilo as pe
    clave = json.loads((RAIZ / "docs" / "investigacion" / "juez-claude" / "celebres" / "clave.json").read_text(encoding="utf-8"))
    piezas = {}
    for man in ("corpus.toml", "corpus-pedagogico.toml", "corpus-examen.toml"):
        for q in pe.leer_manifiesto(RAIZ / "repertorio" / man):
            piezas.setdefault(q["id"], q)
    out = ["| Par | Célebre | IC mel | Olvidada | IC mel | IC bajo C/O | idiolecto C/O | PIR C/O |", "|---|---|---|---|---|---|---|---|"]
    cuenta = {"ic_mel": 0, "ic_bajo": 0, "idio": 0, "pir": 0}; n = 0
    filas = []
    for par, d in sorted(clave["pares"].items()):
        res = {}
        for lado in ("celebre_id", "olvidada_id"):
            q = piezas[d[lado]]; comp = d[lado].split("-")[0]
            mel = e.melodia_de_pieza(q)
            baj = bajo_de(RAIZ / q["ly"], q["tonalidad"], str(q.get("pulso", "4")), list(q.get("bajo", [])), q["id"])
            lm = ltm_sin([m.id for m in _CORPUS if m.id.split("-")[0] == comp]); lb = ltm_bajo_sin(comp)
            rm, rb = medir(mel, lm, generaliza=True), medir(baj, lb, generaliza=True)
            res[lado] = {"ic_mel": sum(x["ic"] for x in rm) / len(rm), "ic_bajo": sum(x["ic"] for x in rb) / len(rb),
                         "idio": idiolecto(mel, lm) + idiolecto(baj, lb), "pir": sum(x["pir"] for x in rm) / len(rm)}
        c, o = res["celebre_id"], res["olvidada_id"]; n += 1
        cuenta["ic_mel"] += c["ic_mel"] < o["ic_mel"]; cuenta["ic_bajo"] += c["ic_bajo"] < o["ic_bajo"]
        cuenta["idio"] += c["idio"] > o["idio"]; cuenta["pir"] += c["pir"] > o["pir"]
        filas.append({"par": par, "celebre": d["celebre_id"], "olvidada": d["olvidada_id"], "c": c, "o": o})
        out.append(f"| {par} | {d['celebre_id']} | {c['ic_mel']:.2f} | {d['olvidada_id']} | {o['ic_mel']:.2f} | "
                   f"{c['ic_bajo']:.2f}/{o['ic_bajo']:.2f} | {c['idio']:.2f}/{o['idio']:.2f} | {c['pir']:.3f}/{o['pir']:.3f} |")
    out += ["", f"Célebre con menos IC de melodía (primaria): {cuenta['ic_mel']} de {n}; menos IC del bajo: {cuenta['ic_bajo']} de {n}; "
            f"más idiolecto: {cuenta['idio']} de {n}; más PIR H2: {cuenta['pir']} de {n}."]
    (AQUI / "prueba10.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return "\n".join(out)


def rasgos_colecciones() -> list[dict]:
    """Rasgos de las piezas de colecciones (lista de la prueba 11): IC, PIR H2 e idiolecto, melodía y bajo."""
    from herramientas import perfil_estilo as pe
    destino = AQUI / "rasgos-colecciones.json"
    ids = [l.split("	")[0] for l in (AQUI.parent / "popularidad" / "lista.tsv").read_text(encoding="utf-8").splitlines()]
    piezas = {}
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for q in pe.leer_manifiesto(RAIZ / "repertorio" / man):
            piezas.setdefault(q["id"], q)
    ltm_m, ltm_b, filas = {}, {}, []
    for i in ids:
        q = piezas[i]; comp = i.split("-")[0]
        try:
            mel = e.melodia_de_pieza(q)
            baj = bajo_de(RAIZ / q["ly"], q["tonalidad"], str(q.get("pulso", "4")), list(q.get("bajo", [])), i)
        except (SystemExit, Exception) as err:  # noqa: BLE001
            print("saltada", i, err); continue
        if comp not in ltm_m:
            ltm_m[comp] = ltm_sin([m.id for m in _CORPUS if m.id.split("-")[0] == comp]); ltm_b[comp] = ltm_bajo_sin(comp)
        rm, rb = medir(mel, ltm_m[comp], generaliza=True), medir(baj, ltm_b[comp], generaliza=True)
        if not rm or not rb:
            continue
        filas.append({"id": i, "ic_mel": sum(x["ic"] for x in rm) / len(rm), "pir_mel": sum(x["pir"] for x in rm) / len(rm),
                      "ic_bajo": sum(x["ic"] for x in rb) / len(rb), "pir_bajo": sum(x["pir"] for x in rb) / len(rb),
                      "idio_mel": idiolecto(mel, ltm_m[comp]), "idio_bajo": idiolecto(baj, ltm_b[comp])})
        destino.write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return filas


def prueba11() -> str:
    """Spearman dentro de cada colección entre la popularidad (log reproducciones, centrado por álbum) y cada rasgo."""
    from collections import defaultdict
    datos = json.loads((AQUI.parent / "popularidad" / "reproducciones.json").read_text(encoding="utf-8"))
    rasgos = {d["id"]: d for d in json.loads((AQUI / "rasgos-colecciones.json").read_text(encoding="utf-8"))}
    celebres = set()
    for d in json.loads((RAIZ / "docs" / "investigacion" / "juez-claude" / "celebres" / "clave.json").read_text(encoding="utf-8"))["pares"].values():
        celebres |= {d["celebre_id"], d["olvidada_id"]}
    por_album = defaultdict(list)
    for d in datos:
        if d.get("reproducciones") and d.get("reproducciones") > 0 and not d.get("cifra_compartida"):
            por_album[(d["coleccion"], d.get("album_url"))].append(d)
    pop = defaultdict(lambda: defaultdict(list))      # colección → id → [log centrado]
    for (col, _), ds in por_album.items():
        logs = [math.log(d["reproducciones"]) for d in ds]
        m = sum(logs) / len(logs)
        for d, l in zip(ds, logs):
            if d.get("id") and d["id"] in rasgos:
                pop[col][d["id"]].append(l - m)
    claves = ("pir_mel", "ic_mel", "idio_mel", "ic_bajo", "pir_bajo", "idio_bajo")
    out = []
    for sin_celebres in (False, True):
        filas = []
        for col, ids in pop.items():
            ids = {i: v for i, v in ids.items() if not (sin_celebres and i in celebres)}
            if len(ids) < 3:
                continue
            ys = [sum(v) / len(v) for v in ids.values()]
            filas.append((col, len(ids), {k: e.spearman([rasgos[i][k] for i in ids], ys) for k in claves}))
        n = sum(f[1] for f in filas)
        out += ["", f"{'Sin' if sin_celebres else 'Con'} las piezas de los pares célebre/olvidada: {len(filas)} colecciones, {n} piezas.", "",
                "| Colección | piezas | " + " | ".join(claves) + " |", "|---|---|" + "---|" * len(claves)]
        for col, k_, r in sorted(filas):
            out.append(f"| {col} | {k_} | " + " | ".join(f"{r[k]:+.2f}" for k in claves) + " |")
        medias = {k: sum(f[1] * f[2][k] for f in filas) / n for k in claves}
        pos = {k: sum(f[2][k] > 0 for f in filas) for k in claves}
        out.append("| **media ponderada** | " + str(n) + " | " + " | ".join(f"**{medias[k]:+.2f}**" for k in claves) + " |")
        out.append("| colecciones con signo + | | " + " | ".join(f"{pos[k]} de {len(filas)}" for k in claves) + " |")
    return "\n".join(out)


def rasgos_pegadizos(ids: list[str] | None = None, destino: str = "rasgos-pegadizos.json") -> list[dict]:
    """Prueba 12: tempo (notas/s), arco por ventanas de 4 compases, rareza de intervalos, duración y ámbito."""
    from collections import Counter
    from herramientas import perfil_estilo as pe
    if ids is None:
        ids = [d["id"] for d in json.loads((AQUI / "rasgos-colecciones.json").read_text(encoding="utf-8"))]
    piezas = {}
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for q in pe.leer_manifiesto(RAIZ / "repertorio" / man):
            piezas.setdefault(q["id"], q)
    frec = Counter()
    for m in _CORPUS:
        for i in range(1, len(m.notas)):
            if m.previa(i):
                frec[m.notas[i].midi - m.notas[i - 1].midi] += 1
    total = sum(frec.values())
    filas = []
    for i in ids:
        q = piezas[i]
        try:
            mel = e.melodia_de_pieza(q)
        except (SystemExit, Exception) as err:  # noqa: BLE001
            print("saltada", i, err); continue
        n = mel.notas
        if len(n) < 8:
            continue
        tempo = q.get("tempo_negra") or 80
        seg = (n[-1].fin - n[0].t) * 4 * 60 / tempo
        ints = [n[k].midi - n[k - 1].midi for k in range(1, len(n)) if mel.previa(k)]
        raro = sum(-math.log2((frec[x] + 1) / (total + 50)) for x in ints) / len(ints)
        compas = 4 * mel.u * (int(str(q.get("pulso", "4")).split("/")[0]) if "/" in str(q.get("pulso", "")) else 4)
        if mel.inicio and len(mel.inicio) > 1:
            ks = sorted(mel.inicio); compas = (mel.inicio[ks[-1]] - mel.inicio[ks[0]]) / (ks[-1] - ks[0])
        arcos = []; t0 = n[0].t
        while t0 < n[-1].fin:
            v = [x for x in n if t0 <= x.t < t0 + 4 * compas]
            if len(v) >= 4:
                top = max(range(len(v)), key=lambda k: v[k].midi)
                arcos.append(0 < top < len(v) - 1)
            t0 += 4 * compas
        filas.append({"id": i, "tempo_nps": len(n) / seg, "arco": sum(arcos) / max(1, len(arcos)), "raro": raro,
                      "segundos": seg, "ambito": max(x.midi for x in n) - min(x.midi for x in n)})
    (AQUI / destino).write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return filas


def prueba12() -> str:
    from collections import defaultdict
    datos = json.loads((AQUI.parent / "popularidad" / "reproducciones.json").read_text(encoding="utf-8"))
    rasgos = {d["id"]: d for d in rasgos_pegadizos()}
    por_album = defaultdict(list)
    for d in datos:
        if d.get("reproducciones") and d["reproducciones"] > 0 and not d.get("cifra_compartida"):
            por_album[(d["coleccion"], d.get("album_url"))].append(d)
    pop = defaultdict(lambda: defaultdict(list))
    for (col, _), ds in por_album.items():
        logs = [math.log(d["reproducciones"]) for d in ds]; m = sum(logs) / len(logs)
        for d, l in zip(ds, logs):
            if d.get("id") in rasgos:
                pop[col][d["id"]].append(l - m)
    claves = ("tempo_nps", "arco", "raro", "segundos", "ambito")
    filas = []
    for col, ids in pop.items():
        if len(ids) < 3:
            continue
        ys = [sum(v) / len(v) for v in ids.values()]
        filas.append((col, len(ids), {k: e.spearman([rasgos[i][k] for i in ids], ys) for k in claves}))
    n = sum(f[1] for f in filas)
    out = [f"{len(filas)} colecciones, {n} piezas.", "", "| Colección | piezas | " + " | ".join(claves) + " |", "|---|---|" + "---|" * len(claves)]
    for col, k_, r in sorted(filas):
        out.append(f"| {col} | {k_} | " + " | ".join(f"{r[k]:+.2f}" for k in claves) + " |")
    out.append("| **media ponderada** | " + str(n) + " | " + " | ".join(f"**{sum(f[1] * f[2][k] for f in filas) / n:+.2f}**" for k in claves) + " |")
    out.append("| colecciones con signo + | | " + " | ".join(f"{sum(f[2][k] > 0 for f in filas)} de {len(filas)}" for k in claves) + " |")
    return "\n".join(out)


def rasgos_reserva() -> list[dict]:
    """Prueba 14: IC medio de la melodía (LTM sin el compositor) y los rasgos de la prueba 12, piezas de reserva."""
    from herramientas import perfil_estilo as pe
    ids = [l.split("\t")[0] for l in (AQUI.parent / "popularidad" / "lista-reserva.tsv").read_text(encoding="utf-8").splitlines() if l.strip()]
    peg = {d["id"]: d for d in rasgos_pegadizos(ids, "rasgos-reserva-pegadizos.json")}
    piezas = {}
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for q in pe.leer_manifiesto(RAIZ / "repertorio" / man):
            piezas.setdefault(q["id"], q)
    ltm, filas = {}, []
    for i in ids:
        if i not in peg:
            continue
        comp = i.split("-")[0]
        if comp not in ltm:
            ltm[comp] = ltm_sin([m.id for m in _CORPUS if m.id.split("-")[0] == comp])
        mel = e.melodia_de_pieza(piezas[i])
        r = medir(mel, ltm[comp], generaliza=True)
        filas.append({**peg[i], "ic_mel": sum(x["ic"] for x in r) / len(r)})
        (AQUI / "rasgos-reserva.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return filas


def prueba14() -> str:
    """Índice de fluidez preregistrado frente a la popularidad de reserva, dentro de cada colección."""
    from collections import defaultdict
    datos = json.loads((AQUI.parent / "popularidad" / "reproducciones-reserva.json").read_text(encoding="utf-8"))
    rasgos = {d["id"]: d for d in json.loads((AQUI / "rasgos-reserva.json").read_text(encoding="utf-8"))}
    por_album = defaultdict(list)
    for d in datos:
        if d.get("reproducciones") and d["reproducciones"] > 0 and not d.get("cifra_compartida"):
            por_album[(d["coleccion"], d.get("album_url"))].append(d)
    pop = defaultdict(lambda: defaultdict(list))
    for (col, _), ds in por_album.items():
        logs = [math.log(d["reproducciones"]) for d in ds]; m = sum(logs) / len(logs)
        for d, l in zip(ds, logs):
            if d.get("id") in rasgos:
                pop[col][d["id"]].append(l - m)

    def z(v):
        m = sum(v) / len(v); s = (sum((x - m) ** 2 for x in v) / len(v)) ** 0.5 or 1
        return [(x - m) / s for x in v]
    claves = ("fluidez", "ic_mel", "raro", "ambito", "arco")
    filas = []
    for col, d in pop.items():
        if len(d) < 3:
            continue
        ids = list(d); ys = [sum(d[i]) / len(d[i]) for i in ids]
        comp = [sum(xs) for xs in zip(z([-rasgos[i]["ic_mel"] for i in ids]), z([-rasgos[i]["raro"] for i in ids]),
                                      z([-rasgos[i]["ambito"] for i in ids]), z([rasgos[i]["arco"] for i in ids]))]
        r = {"fluidez": e.spearman(comp, ys)}
        r.update({k: e.spearman([rasgos[i][k] for i in ids], ys) for k in claves[1:]})
        filas.append((col, len(ids), r))
    n = sum(f[1] for f in filas)
    out = [f"{len(filas)} colecciones, {n} piezas.", "", "| Colección | piezas | " + " | ".join(claves) + " |", "|---|---|" + "---|" * len(claves)]
    for col, k_, r in sorted(filas):
        out.append(f"| {col} | {k_} | " + " | ".join(f"{r[k]:+.2f}" for k in claves) + " |")
    out.append("| **media ponderada** | " + str(n) + " | " + " | ".join(f"**{sum(f[1] * f[2][k] for f in filas) / n:+.2f}**" for k in claves) + " |")
    out.append("| colecciones con signo + | | " + " | ".join(f"{sum(f[2][k] > 0 for f in filas)} de {len(filas)}" for k in claves) + " |")
    return "\n".join(out)


def prueba15() -> str:
    """Réplica de la alarma: idiolecto (melodía, bajo) y PIR H2 en el original frente a la revisión de Claude."""
    from math import comb
    base = AQUI / "revisiones2"
    out = ["| Pieza | compases cambiados | idio mel O | R | idio bajo O | R | PIR O | R |", "|---|---|---|---|---|---|---|---|"]
    gm = nm = gb = nb = gp = 0; filas = []
    ltm_m, ltm_b = {}, {}
    for d in sorted(x for x in base.iterdir() if (x / "revisada.md").exists()):
        comp = d.name.split("-")[0]
        if comp not in ltm_m:
            ltm_m[comp] = ltm_sin([m.id for m in _CORPUS if m.id.split("-")[0] == comp]); ltm_b[comp] = ltm_bajo_sin(comp)
        info = json.loads((d / "info.json").read_text(encoding="utf-8"))
        _, todas = leer_texto(d / "original.md"); ton, may = tonalidad(todas)
        mo, mr = (melodia_de_texto(d / f, d.name, ton, may) for f in ("original.md", "revisada.md"))
        bo, br = (melodia_de_texto(d / f, d.name, ton, may, "bajo") for f in ("original.md", "revisada.md"))
        if [x.midi for x in bo.notas] == [x.midi for x in mo.notas]:      # un solo pentagrama: no hay bajo aparte
            bo = br = mo
        f = {"id": d.name, "cambiados": info["compases_cambiados"]}
        if [x.midi for x in mo.notas] != [x.midi for x in mr.notas] or [x.dur for x in mo.notas] != [x.dur for x in mr.notas]:
            f["mel_o"], f["mel_r"] = idiolecto(mo, ltm_m[comp]), idiolecto(mr, ltm_m[comp])
            ro, rr = medir(mo, ltm_m[comp], generaliza=True), medir(mr, ltm_m[comp], generaliza=True)
            f["pir_o"], f["pir_r"] = sum(x["pir"] for x in ro) / len(ro), sum(x["pir"] for x in rr) / len(rr)
            nm += 1; gm += f["mel_o"] > f["mel_r"]; gp += f["pir_o"] > f["pir_r"]
        if [x.midi for x in bo.notas] != [x.midi for x in br.notas] or [x.dur for x in bo.notas] != [x.dur for x in br.notas]:
            f["baj_o"], f["baj_r"] = idiolecto(bo, ltm_b[comp]), idiolecto(br, ltm_b[comp])
            nb += 1; gb += f["baj_o"] > f["baj_r"]
        filas.append(f)
        g = lambda k: f"{f[k]:.3f}" if k in f else "="
        out.append(f"| {d.name} | {len(info['compases_cambiados'])} | {g('mel_o')} | {g('mel_r')} | {g('baj_o')} | {g('baj_r')} | {g('pir_o')} | {g('pir_r')} |")
    p = lambda k, n: sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n if n else 1.0
    out += ["", f"Revisiones válidas: {len(filas)}.",
            f"Idiolecto de la melodía mayor en el original (primaria): {gm} de {nm} ({gm / max(nm, 1):.0%}; p unilateral = {p(gm, nm):.3f}).",
            f"Idiolecto del bajo mayor en el original: {gb} de {nb} (p = {p(gb, nb):.3f}).",
            f"PIR H2 de la melodía mayor en el original: {gp} de {nm} (p = {p(gp, nm):.3f})."]
    (AQUI / "prueba15.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    return "\n".join(out)


def prueba18_19() -> str:
    """Cheung (incertidumbre × sorpresa) y distintividad de m-types frente a la popularidad (dos conjuntos)."""
    from collections import defaultdict
    from herramientas import perfil_estilo as pe
    piezas = {}
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for q in pe.leer_manifiesto(RAIZ / "repertorio" / man):
            piezas.setdefault(q["id"], q)
    pop = defaultdict(lambda: defaultdict(list))
    for fichero in ("reproducciones.json", "reproducciones-reserva.json"):
        datos = json.loads((AQUI.parent / "popularidad" / fichero).read_text(encoding="utf-8"))
        por_album = defaultdict(list)
        for d in datos:
            if d.get("reproducciones") and d["reproducciones"] > 0 and not d.get("cifra_compartida"):
                por_album[(d["coleccion"], d.get("album_url"))].append(d)
        for (col, _), ds in por_album.items():
            logs = [math.log(d["reproducciones"]) for d in ds]; m = sum(logs) / len(logs)
            for d, l in zip(ds, logs):
                if d.get("id") in piezas:
                    pop[col][d["id"]].append(l - m)
    ids = sorted({i for c in pop.values() for i in c})
    mels, ltm = {}, {}
    for i in ids:
        try:
            mels[i] = e.melodia_de_pieza(piezas[i])
        except (SystemExit, Exception):  # noqa: BLE001
            continue
    # m-types: n-gramas de 3 a 5 de cpint×ioi
    def mtypes(mel):
        s = e.simbolos(mel)["cpint×ioi"]; out = []
        for n in (3, 4, 5):
            for k in range(len(s) - n + 1):
                g = s[k:k + n]
                if None not in g:
                    out.append(tuple(g))
        return out
    corpus_tipos = {m.id: set(mtypes(m)) for m in _CORPUS}
    for i, m in mels.items():
        corpus_tipos.setdefault(i, set(mtypes(m)))
    df = defaultdict(int)
    for ts in corpus_tipos.values():
        for g in ts:
            df[g] += 1
    N = len(corpus_tipos)
    col_de = {i: col for col, c in pop.items() for i in c}
    rasgos, notas = {}, {}
    for i, mel in mels.items():
        comp = i.split("-")[0]
        if comp not in ltm:
            ltm[comp] = ltm_sin([m.id for m in _CORPUS if m.id.split("-")[0] == comp])
        notas[i] = [(p.h, p.ic) for p in e.predecir(mel, ltm[comp]) if not p.fuera]
        mt = mtypes(mel); propios = set(mt)
        if not mt or not notas[i]:
            continue
        dist = sum(math.log2(N / (1 + df[g] - (g in propios))) for g in mt) / len(mt)
        hermanas = [corpus_tipos[j] for j in pop[col_de[i]] if j != i and j in corpus_tipos]
        dist_h = sum(math.log2((len(hermanas) + 1) / (1 + sum(g in h for h in hermanas))) for g in mt) / len(mt)
        rasgos[i] = {"distintividad": dist, "distintividad_hermanas": dist_h}
    todas = [x for i in rasgos for x in notas[i]]
    mh = sum(h for h, _ in todas) / len(todas); sh = (sum((h - mh) ** 2 for h, _ in todas) / len(todas)) ** 0.5
    mi = sum(c for _, c in todas) / len(todas); si = (sum((c - mi) ** 2 for _, c in todas) / len(todas)) ** 0.5
    for i in rasgos:
        xs = notas[i]
        rasgos[i]["placer_cheung"] = -sum(((h - mh) / sh) * ((c - mi) / si) for h, c in xs) / len(xs)
        ic = sum(c for _, c in xs) / len(xs)
        rasgos[i]["u_invertida"] = -(ic - mi) ** 2
    claves = ("placer_cheung", "u_invertida", "distintividad", "distintividad_hermanas")
    filas = []
    for col, d in pop.items():
        d = {i: v for i, v in d.items() if i in rasgos}
        if len(d) < 3:
            continue
        ys = [sum(v) / len(v) for v in d.values()]
        filas.append((col, len(d), {k: e.spearman([rasgos[i][k] for i in d], ys) for k in claves}))
    n = sum(f[1] for f in filas)
    out = [f"{len(filas)} colecciones, {n} piezas.", "", "| Colección | piezas | " + " | ".join(claves) + " |", "|---|---|" + "---|" * len(claves)]
    for col, k_, r in sorted(filas):
        out.append(f"| {col} | {k_} | " + " | ".join(f"{r[k]:+.2f}" for k in claves) + " |")
    out.append("| **media ponderada** | " + str(n) + " | " + " | ".join(f"**{sum(f[1] * f[2][k] for f in filas) / n:+.2f}**" for k in claves) + " |")
    out.append("| colecciones con signo + | | " + " | ".join(f"{sum(f[2][k] > 0 for f in filas)} de {len(filas)}" for k in claves) + " |")
    (AQUI / "prueba18-19.json").write_text(json.dumps(rasgos, ensure_ascii=False, indent=1), encoding="utf-8")
    return "\n".join(out)


if __name__ == "__main__":
    GEN = "--generaliza" in sys.argv
    if GEN:
        sys.argv.remove("--generaliza")
        _medir = medir
        medir = lambda mel, ltm: _medir(mel, ltm, generaliza=True)  # noqa: E731
        AQUI = AQUI / "generaliza"; AQUI.mkdir(exist_ok=True)
    orden = sys.argv[1] if len(sys.argv) > 1 else "prueba0"
    if orden == "prueba0":
        txt = prueba0()
        (AQUI / "prueba0.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "pedagogico":
        txt, filas = pedagogico()
        (AQUI / "pedagogico.md").write_text(txt + "\n", encoding="utf-8")
        (AQUI / "pedagogico.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    elif orden in ("banco-bajo", "pedagogico-bajo"):
        txt, filas = (banco_bajo if orden == "banco-bajo" else pedagogico_bajo)()
        (AQUI / f"{orden}.md").write_text(txt + "\n", encoding="utf-8")
        (AQUI / f"{orden}.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    elif orden == "examen":
        txt, filas = examen_g1()
        (AQUI / "examen-g1.md").write_text(txt + "\n", encoding="utf-8")
        (AQUI / "examen-g1.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    elif orden == "prueba6":
        txt = prueba6()
        (AQUI / "prueba6.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba6b":
        txt = prueba6b()
        (AQUI / "prueba6b.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba7":
        txt = prueba7()
        (AQUI / "prueba7.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba8":
        txt = prueba8()
        (AQUI / "prueba8.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba8b":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = prueba8b()
        (AQUI / "prueba8b.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba9":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = prueba9()
        (AQUI / "prueba9.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba10":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = prueba10()
        (AQUI / "prueba10.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "rasgos-colecciones":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = f"{len(rasgos_colecciones())} piezas con rasgos (rasgos-colecciones.json)"
    elif orden == "prueba11":
        txt = prueba11()
        (AQUI / "prueba11.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba12":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = prueba12()
    elif orden == "rasgos-reserva":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = f"{len(rasgos_reserva())} piezas de reserva con rasgos"
    elif orden == "prueba14":
        txt = prueba14()
        (AQUI / "prueba14.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba15":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = prueba15()
        (AQUI / "prueba15.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "prueba18":
        _CORPUS, _ = e.cargar_corpus(avisar=lambda *a: None)
        txt = prueba18_19()
        (AQUI / "prueba18-19.md").write_text(txt + "\n", encoding="utf-8")
    elif orden == "banco":
        txt, filas = banco()
        (AQUI / "banco.md").write_text(txt + "\n", encoding="utf-8")
        (AQUI / "banco.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    else:
        txt, filas = revisiones()
        (AQUI / "revisiones.md").write_text(txt + "\n", encoding="utf-8")
        (AQUI / "revisiones.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(txt)
