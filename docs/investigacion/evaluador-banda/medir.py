"""Rasgos de las cuatro familias en los fragmentos de los tres grupos, de las lesiones y de nuestras obras.

    python -I docs/investigacion/evaluador-banda/medir.py            # → datos/rasgos.json, datos/pliegues.json

**Fragmento** (el mismo para los tres grupos): la pieza con las repeticiones inmediatas plegadas
(`bfs.plegar`: la segunda vuelta literal de un bloque de ≥ 4 compases, en todos los pentagramas), desde el primer
compás con melodía, con la longitud de la superficie (16 compases de 4/4, 3/4 o 6/8; 24 de 2/4; 32 de 3/8),
alargada hasta el cierre de frase. Los pastiches se pliegan igual (casi nunca tienen nada que plegar).

**Familias** (ver `FAMILIAS`):
- `superficie`: la melodía (`superficie_nucleo.rasgos`, los 42 del modelo congelado y cuatro más), con la
  expectativa (IC y entropía) de un LTM que no vio la pieza: el de su pliegue de validación cruzada, o el de todos
  los maestros de entrenamiento para la prueba y nuestras obras.
- `bajo`: el bajo como línea frente al canto (movimiento directo, oblicuo y contrario; 3.as y 6.as; `estructura`
  y `superficie` de `sencillez-justa/medir_grupos.py`; el bajo por grados y por semitonos de `bueno-frente-a-simple`).
- `capas`: armonía y capas (los 60 rasgos de `discriminador-armonia-capas/rasgos.py`, copiado en `ac/`, y el
  vocabulario armónico de `bueno-frente-a-simple/analizar.py`).
- `forma`: la economía del fragmento, con la lógica de `herramientas/analisis_economia.py` (`clasificar`,
  `tiradas_literales`, `figura_piano`) aplicada al fragmento: compases literales, transportados, variados y nuevos;
  la figura del acompañamiento; la textura literal; dónde está y cuántas veces vuelve la cima.

**Validez por grupo.** Los pastiches de melodía (PS, PV, PI) tienen el acompañamiento en un solo pentagrama: sus
rasgos de `capas` (registro, voces, espacio sobre el bajo) no son comparables y no entran en esa familia. Los de
acompañamiento (AC) llevan la melodía del maestro: no entran en `superficie` ni en `forma`.

Lee piezas descargadas: se ejecuta con `python -I`.
"""
from __future__ import annotations

import importlib.util
import json
import math
import pickle
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
INV = RAIZ / "docs" / "investigacion"
for p in (str(RAIZ), str(INV / "bueno-frente-a-simple"), str(AQUI / "ac")):
    if p not in sys.path:
        sys.path.insert(0, p)

import bfs  # noqa: E402
import capas as K  # noqa: E402  (ac/capas.py)
import rasgos as ACR  # noqa: E402  (ac/rasgos.py)

S = bfs.S
EPS = S.EPS
DATOS = AQUI / "datos"
CACHE = AQUI / "salida" / "_cache"
SALIDA = AQUI / "salida"


def _modulo(nombre: str, ruta: Path):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MG = _modulo("medir_grupos_sj", INV / "sencillez-justa" / "medir_grupos.py")
BA = _modulo("analizar_bfs", INV / "bueno-frente-a-simple" / "analizar.py")
MB = _modulo("medidas_bajo_bcl", INV / "bajo-como-linea" / "medidas_bajo.py")   # sin modificar el script
# las cinco medidas del bajo que caen en banda por los dos lados (bajo-como-linea.md), con el prefijo bl_
BAJO_LINEA = ["b_repite", "b_cambia_pc", "m_directo", "m_oblicuo", "estructura"]

MODELO_SUP = json.loads((RAIZ / "repertorio" / "perfiles" / "superficie-modelo.json").read_text(encoding="utf-8"))
SUP_42 = list(MODELO_SUP["rasgos"])
FAMILIAS = {
    "superficie": SUP_42 + ["arpegio_frac", "cromatismo", "nct_bordadura", "nct_paso"],
    "bajo": ["mov_directo", "mov_oblicuo", "mov_contrario", "imperfecta_en_tiempo", "perfecta_en_fuerte",
             "paralelas_perfectas_por_compas", "distancia_mel_bajo", "bajo_notas_por_pulso", "relleno_mel_por_bajo",
             "sincronia_ataques", "estructura", "superficie_ataques", "reparto", "imperfectas", "crom_por_pulso",
             "bajo_semitonos", "bajo_por_grados", "bajo_ambito"] + [f"bl_{k}" for k in BAJO_LINEA],
    "capas": None,      # los 60 de ac/rasgos.py (se rellena al medir) + vocabulario
    "forma": ["eco_literal", "eco_transportado", "eco_variado", "eco_ritmo", "eco_nuevo", "eco_tirada",
              "eco_retorno4", "eco_figura_acomp", "textura_compas_literal", "cima_pos", "cima_compases"],
}
EXTRA_CAPAS = ["h_acordes_por_compas", "h_vocabulario", "h_no_diatonico", "h_tonica_dominante", "h_septima_o_dism",
               "cromatismo_textura", "claves_distintas", "compases_fuera_de_tono", "densidad_acomp"]
VALIDA = {  # familia → grupos de LLM que la representan
    "superficie": {"melodia"}, "forma": {"melodia"}, "bajo": {"melodia", "acompanamiento"}, "capas": {"acompanamiento"}}

NUESTRAS = ACR.NUESTRAS
SOLISTAS = ACR.SOLISTAS


# --------------------------------------------------------------------------- carga

def empalmar(p, compases: list[int], nuevo_id: str):
    """`bfs.empalmar` para cualquier pieza (la de superficie o la de capas): esos compases seguidos."""
    mel, baj, arm = [], [], []
    inicio, largo = {}, {}
    t = 0.0
    for i, c in enumerate(compases, 1):
        t0, L = p.inicio[c], p.largo[c]
        cont = i < len(compases) and compases[i] == c + 1
        for fuente, dest in ((p.mel, mel), (p.bajo, baj), (p.armonia, arm)):
            for n in fuente:
                if t0 - EPS <= n.t < t0 + L - EPS:
                    d = n.dur if cont else min(n.dur, t0 + L - n.t)
                    dest.append(type(n)(t + n.t - t0, d, n.midi, n.pent))
        inicio[i], largo[i] = t, L
        t += L
    return type(p)(nuevo_id, mel, baj, arm, inicio, largo, p.tonica, p.mayor, p.u, dict(p.meta, compases_origen=compases))


def carpeta_eventos(x: dict) -> Path:
    ly = RAIZ / x["ly"]
    if x["grupo"] != "llm":
        return RAIZ / "salida" / ly.stem
    estudio = ly.parents[2]
    c = estudio / "salida" / x["id"]
    return c if (c / f"{x['id']}.eventos.tsv").exists() else SALIDA / x["id"]


def cargar_dos(x: dict):
    """La pieza entera con los dos cargadores: superficie (S) y capas (K)."""
    ly = RAIZ / x["ly"]
    carpeta = carpeta_eventos(x)
    ps = S.cargar(ly, x["tonalidad"], x["pulso"], x["melodia"], x["bajo"], x["id"], carpeta=carpeta)
    pk = K.cargar(ly, x["tonalidad"], x["pulso"], x["melodia"], x["id"], carpeta=carpeta)
    return ps, pk


def fragmentos(ps, pk, ident: str, plegar: bool = True):
    """El fragmento del estudio en las dos piezas, con los mismos compases."""
    cs = bfs.plegar(ps) if plegar else list(ps.compases)
    q = empalmar(ps, cs, ident)
    Q = empalmar(pk, cs, ident)
    a = S.primer_compas_con_melodia(q)
    n = S.compases_fragmento(q.L)
    b = S.fin_de_frase(q, min(a + n - 1, q.compases[-1]))
    anac = a == q.compases[0]
    return q.fragmento(a, b, ident, con_anacrusa=anac), Q.fragmento(a, b, ident, con_anacrusa=anac), \
        [cs[i - 1] for i in range(a, b + 1)]


def desde_capas(fk, ident: str | None = None):
    """Una pieza de superficie hecha con las capas (para lesiones): melodía, bajo y acompañamiento de `fk`."""
    return S.Pieza(ident or fk.id, [S.N(n.t, n.dur, n.midi, n.pent) for n in fk.mel],
                   [S.N(n.t, n.dur, n.midi, n.pent) for n in fk.bajo],
                   [S.N(n.t, n.dur, n.midi, n.pent) for n in fk.armonia], dict(fk.inicio), dict(fk.largo),
                   fk.tonica, fk.mayor, fk.u, dict(fk.meta))


# --------------------------------------------------------------------------- economía del fragmento

Q = 96


def economia(f) -> dict:
    """`analisis_economia.Economia.clasificar`, `tiradas_literales` y `figura_piano`, sobre el fragmento."""
    cs = list(f.compases)
    por: dict[int, list] = defaultdict(list)
    for x in sorted(f.mel, key=lambda n: n.t):
        c = f.compas_de(x.t)
        ini = f.inicio[c]
        por[c].append((round((x.t - ini) * Q), round((min(x.fin, ini + f.largo[c]) - x.t) * Q), x.midi))
    lit, tra, rit, con, octv = {}, {}, {}, {}, {}
    for c in cs:
        xs = tuple(por.get(c, []))
        lit[c] = xs
        if xs:
            m0 = xs[0][2]
            tra[c] = tuple((o, d, m - m0) for o, d, m in xs)
            rit[c] = tuple((o, d) for o, d, _ in xs)
            con[c] = rit[c] + tuple((y[2] > x[2]) - (y[2] < x[2]) for x, y in zip(xs, xs[1:]))
            octv[c] = (tra[c], m0 % 12)
        else:
            tra[c] = rit[c] = con[c] = octv[c] = ()
    cat = {}
    vl, vt, vc, vr = {}, {}, {}, {}
    previos: list[int] = []
    for c in cs:
        if not lit[c]:
            cat[c] = "silencio"
        elif lit[c] in vl:
            cat[c] = "literal"
        elif tra[c] in vt:
            cat[c] = "transportada"
        elif con[c] in vc:
            cat[c] = "variada"
        else:
            mejor = 0.0
            ps = [m for _, _, m in lit[c]]
            for j in previos[-64:]:
                pj = [m for _, _, m in lit[j]]
                if not pj or abs(len(pj) - len(ps)) > max(len(ps), len(pj)) * 0.6:
                    continue
                mejor = max(mejor, SequenceMatcher(None, ps, pj, autojunk=False).ratio())
            if mejor >= 0.75 and len(ps) >= 3:
                cat[c] = "variada"
            elif rit[c] in vr:
                cat[c] = "ritmo"
            else:
                cat[c] = "nueva"
        if lit[c]:
            vl.setdefault(lit[c], c)
            vt.setdefault(tra[c], c)
            vc.setdefault(con[c], c)
            vr.setdefault(rit[c], c)
            previos.append(c)
    cuenta = Counter(cat.values())
    n_mel = max(1, len(cs) - cuenta["silencio"])
    r = {"eco_literal": cuenta["literal"] / n_mel, "eco_transportado": cuenta["transportada"] / n_mel,
         "eco_variado": cuenta["variada"] / n_mel, "eco_ritmo": cuenta["ritmo"] / n_mel,
         "eco_nuevo": cuenta["nueva"] / n_mel}
    # regresos literales de ≥ 4 compases (sin solaparse con su original)
    k = [octv[c] if octv[c] else () for c in cs]
    n = len(cs)
    tiradas = []
    for d in range(4, n):
        i = d
        while i < n:
            if not (k[i] and k[i] == k[i - d]):
                i += 1
                continue
            j = i
            while j < n and k[j] == k[j - d]:
                j += 1
            fin = j
            while fin > i and not k[fin - 1]:
                fin -= 1
            largo = min(fin - i, d)
            if largo >= 4:
                tiradas.append((i, largo))
            i = j + 1
    cubiertos = set()
    for i, largo in tiradas:
        cubiertos |= set(range(i, i + largo))
    r["eco_tirada"] = max((t[1] for t in tiradas), default=0) / max(1, n)
    r["eco_retorno4"] = len(cubiertos) / max(1, n)
    # figura del acompañamiento: compases que dura de media antes de cambiar
    pat: dict[int, set] = defaultdict(set)
    for x in f.armonia:
        c = f.compas_de(x.t)
        pat[c].add(round((x.t - f.inicio[c]) * Q))
    fam = [tuple(sorted(pat[c])) for c in cs]
    tir, run = [], 1
    for x, y in zip(fam, fam[1:]):
        if y == x and y:
            run += 1
        else:
            tir.append(run)
            run = 1
    tir.append(run)
    r["eco_figura_acomp"] = statistics.mean(tir)
    return r


# --------------------------------------------------------------------------- rasgos

def rasgos(fs, fk, ltm) -> dict:
    """Todas las familias de un fragmento: `fs` (superficie) y `fk` (capas), con los mismos compases."""
    from herramientas import superficie as SUP
    acs = S.acordes(fs)
    r = S.rasgos(fs, acs, S.claves_locales(fs, acs))
    if not r:
        return {}
    r.update(SUP.expectativa(fs, ltm))
    m = MG.medidas(fs, S.acordes)
    r["estructura"], r["superficie_ataques"], r["reparto"] = m["estructura"], m["superficie"], m["reparto"]
    r["imperfectas"], r["crom_por_pulso"] = m["imperfectas"], m["crom_por_pulso"]
    r["cima_pos"], r["cima_compases"] = m.get("cima_pos", float("nan")), m.get("cima_compases", float("nan"))
    ex = BA.rasgos_extra(fs)
    for k in ("bajo_semitonos", "bajo_por_grados", "bajo_ambito", "textura_compas_literal") + tuple(EXTRA_CAPAS):
        r[k] = ex[k]
    r.update(economia(fs))
    r.update(bajo_linea(fs))
    rc = ACR.rasgos(fk) or {}
    r.update({f"ac_{k}": v for k, v in rc.items()})
    return {k: (None if isinstance(v, float) and math.isnan(v) else float(v)) for k, v in r.items()}


def bajo_linea(fs) -> dict:
    mb = MB.medir(fs) or {}
    return {f"bl_{k}": mb.get(k, float("nan")) for k in BAJO_LINEA}


def familias(claves_ac: list[str]) -> dict[str, list[str]]:
    fam = dict(FAMILIAS)
    fam["capas"] = [f"ac_{k}" for k in claves_ac] + EXTRA_CAPAS
    return fam


# --------------------------------------------------------------------------- pliegues y LTM

def pliegues(its: list[dict], k: int = 5) -> dict[str, int]:
    """Pliegues de validación cruzada del entrenamiento, por compositor (los pastiches con el de su original):
    reparto voraz que equilibra los tres grupos."""
    comps: dict[str, Counter] = defaultdict(Counter)
    for x in its:
        if not x["prueba"]:
            comps[x["compositor"]][x["grupo"]] += 1
    carga = [Counter() for _ in range(k)]
    asign = {}
    tot = Counter()
    for c in comps.values():
        tot.update(c)
    for comp, c in sorted(comps.items(), key=lambda kv: -sum(kv[1].values())):
        def coste(i):
            nueva = carga[i] + c
            return sum((nueva[g] / tot[g]) ** 2 for g in tot)
        i = min(range(k), key=coste)
        carga[i].update(c)
        asign[comp] = i
    return {x["id"]: asign[x["compositor"]] for x in its if not x["prueba"]}


def entrenar_ltm(mels):
    from herramientas.expectativa import ORDEN_MAX, Modelo
    return Modelo(ORDEN_MAX).entrenar(mels)


def git_ly(carpeta: str, slug: str) -> Path:
    destino = AQUI / "nuestras" / slug
    destino.mkdir(parents=True, exist_ok=True)
    ly = destino / f"{slug}.ly"
    texto = subprocess.run(["git", "show", f"HEAD:obras/{carpeta}/{slug}.ly"], cwd=RAIZ, capture_output=True,
                           text=True, encoding="utf-8").stdout
    if not ly.exists() or ly.read_text(encoding="utf-8") != texto:
        ly.write_text(texto, encoding="utf-8")
    return ly


def ventanas_obra(ps, pk, slug: str) -> list[tuple]:
    """Tramos de la longitud del fragmento en que suena el solista (como `ac/rasgos.fragmentos_nuestra`)."""
    n = max(16, S.compases_fragmento(ps.L))
    cs = ps.compases
    res = []
    i = cs.index(S.primer_compas_con_melodia(ps))
    while i + n - 1 < len(cs):
        a, b = cs[i], cs[i + n - 1]
        fs = ps.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(i == 0))
        con_mel = len({fs.compas_de(x.t) for x in fs.mel})
        if con_mel >= 0.7 * n and len(fs.mel) >= 2 * n and len(fs.armonia) >= 2 * n:
            res.append((fs, pk.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(i == 0)), (a, b)))
        i += n
    return res


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(AQUI))
    import grupos as G
    its, part = G.cargar_grupos()
    plg = pliegues(its)
    DATOS.mkdir(exist_ok=True)
    (DATOS / "pliegues.json").write_text(json.dumps(plg, ensure_ascii=False, indent=0), encoding="utf-8")
    CACHE.mkdir(parents=True, exist_ok=True)
    ruta_p = CACHE / "piezas.pkl"
    piezas = pickle.loads(ruta_p.read_bytes()) if ruta_p.exists() else {}
    for x in its:
        if x["id"] in piezas:
            continue
        try:
            piezas[x["id"]] = cargar_dos(x)
        except (SystemExit, Exception) as e:  # noqa: BLE001
            print("falla al cargar", x["id"], e)
            piezas[x["id"]] = None
        print("cargada", x["id"], flush=True)
    ruta_p.write_bytes(pickle.dumps(piezas))
    # LTM: 5 de pliegue (maestros de entrenamiento fuera del pliegue) y 1 con todos los de entrenamiento
    ruta_l = CACHE / "ltm.pkl"
    if ruta_l.exists():
        ltms = pickle.loads(ruta_l.read_bytes())
    else:
        mels = {x["id"]: S.melodia_exp(piezas[x["id"]][0], x["id"]) for x in its
                if x["grupo"] == "maestro" and not x["prueba"] and piezas.get(x["id"])}
        ltms = {k: entrenar_ltm([m for i, m in mels.items() if plg[i] != k]) for k in range(5)}
        ltms["todos"] = entrenar_ltm(list(mels.values()))
        ruta_l.write_bytes(pickle.dumps(ltms))
    filas = []
    claves_ac = None
    for x in its:
        pz = piezas.get(x["id"])
        if not pz:
            continue
        ltm = ltms[plg[x["id"]]] if x["id"] in plg else ltms["todos"]
        fs, fk, orig = fragmentos(*pz, x["id"])
        r = rasgos(fs, fk, ltm)
        if not r:
            print("sin rasgos", x["id"])
            continue
        if claves_ac is None:
            claves_ac = sorted(ACR.rasgos(fk).keys())
        filas.append({**{k: x[k] for k in ("id", "grupo", "compositor", "caracter", "prueba")},
                      "tipo_llm": x.get("tipo_llm"), "original": x.get("original"),
                      "pliegue": plg.get(x["id"]), "compases": orig, "n_compases": len(fs.compases),
                      "rasgos": r})
        print(x["grupo"], x["id"], len(fs.compases), flush=True)
    # nuestras obras (versión de git), por tramos
    for carpeta, slug, ton, pulso in NUESTRAS:
        ly = git_ly(carpeta, slug)
        carp = SALIDA / f"nuestra-{slug}"
        ps = S.cargar(ly, ton, pulso, SOLISTAS, ["piano-izq"], slug, carpeta=carp)
        pk = K.cargar(ly, ton, pulso, SOLISTAS, slug, carpeta=carp)
        for k, (fs, fk, (a, b)) in enumerate(ventanas_obra(ps, pk, slug)):
            r = rasgos(fs, fk, ltms["todos"])
            if r:
                filas.append({"id": fs.id, "grupo": "nuestra", "obra": slug, "orden": k, "compases": [a, b],
                              "prueba": None, "rasgos": r})
        print("nuestra", slug, flush=True)
    fam = familias(claves_ac)
    (DATOS / "rasgos.json").write_text(json.dumps({"familias": fam, "valida": {k: sorted(v) for k, v in VALIDA.items()},
                                                   "filas": filas}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(len(filas), "fragmentos;", {k: len(v) for k, v in fam.items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
