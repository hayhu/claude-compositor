"""Común del estudio «el bajo como línea»: carga de los cuatro grupos y muestreo por pulsos.

Grupos (los mismos fragmentos que midieron los estudios anteriores, para poder comparar):
- maestro y menor: los 32 pares de `bueno-frente-a-simple` (`bfs.fragmento`, plegado);
- maestro y pastiche LLM: los 30 pares de `discriminador-armonia-capas` (la misma melodía, nota a nota);
- maestro (resto del corpus): el comienzo de cada pieza de `corpus.toml` con melodía acompañada;
- menor (resto): las 51 piezas `nivel = "menor"` de `corpus-pedagogico.toml`;
- nuestras: los fragmentos de 16 compases de las 10 obras, en la versión de git (copias de
  `discriminador-armonia-capas/nuestras/`).

No modifica nada fuera de esta carpeta: importa (sin escribir) los módulos de los otros estudios.
Se ejecuta con `python -I -B` (lee fuentes descargadas; -B para no dejar `__pycache__` en otras carpetas).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
INV = AQUI.parent
RAIZ = INV.parents[1]
for p in (RAIZ, INV / "bueno-frente-a-simple", INV / "discriminador-armonia-capas"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import bfs  # noqa: E402
import capas as K  # noqa: E402
import comun as C  # noqa: E402  (discriminador-armonia-capas)
import comprobar as CO  # noqa: E402
import preparar as PR  # noqa: E402

S = bfs.S
EPS = 1e-6
DATOS = AQUI / "datos"
DAC = INV / "discriminador-armonia-capas"


def sonando(ns, t):
    for n in ns:
        if n.t - EPS <= t < n.t + n.dur - EPS:
            return n
    return None


def pulsos(f):
    """Instantes de pulso del fragmento (desde el primer compás entero)."""
    cs = list(f.compases)
    t0 = f.inicio[cs[0]]
    t1 = f.inicio[cs[-1]] + f.largo[cs[-1]]
    ts = []
    t = t0
    while t < t1 - EPS:
        ts.append(t)
        t += f.u
    return ts


def bajo_por_pulso(f, ts):
    """La nota más grave del bajo que suena o se ataca dentro de cada pulso (como en armonía y capas)."""
    bajo = sorted(f.bajo, key=lambda n: n.t)
    res = []
    for t in ts:
        cand = [n.midi for n in bajo if n.t < t + f.u - EPS and n.t + n.dur > t + EPS]
        res.append(min(cand) if cand else None)
    return res


def mel_por_pulso(f, ts):
    mel = sorted(f.mel, key=lambda n: n.t)
    res = []
    for t in ts:
        n = sonando(mel, t)
        if n is None:   # la melodía entra a mitad de pulso: la primera nota del pulso
            dentro = [m for m in mel if t - EPS <= m.t < t + f.u - EPS]
            n = dentro[0] if dentro else None
        res.append(n.midi if n else None)
    return res


# --------------------------------------------------------------------------- grupos

def pares_menor():
    """[(par, f_maestro, f_menor)] con los fragmentos de bueno-frente-a-simple."""
    res = []
    for par in bfs.pares():
        fm, _ = bfs.fragmento(par["maestro"], par)
        fn, _ = bfs.fragmento(par["menor"], par)
        res.append((par["id"], fm, fn))
    return res


def clave_pastiches() -> dict:
    return json.loads((DAC / "datos" / "clave.json").read_text(encoding="utf-8"))


def pares_pastiche():
    cfgs = PR.corpus_cfgs()
    res = []
    for cod, info in sorted(clave_pastiches().items()):
        pm = PR.cargar_cfg(cfgs[info["original"]])
        fm = pm.fragmento(*info["compases"])
        pp, _ = CO.cargar_pastiche(cod)
        fp = pp.fragmento(pp.compases[0], pp.compases[-1], cod)
        res.append((cod, fm, fp))
    return res


def maestros_corpus():
    """(id, cfg, fragmento) de los maestros de corpus.toml con melodía acompañada."""
    cfgs = PR.corpus_cfgs()
    orig = {v["original"]: v for v in clave_pastiches().values()}
    for pid, c in cfgs.items():
        if set(c["melodia"]) & set(c["bajo"]):
            continue
        try:
            p = PR.cargar_cfg(c)
        except (SystemExit, Exception) as e:  # noqa: BLE001
            print("falla", pid, e)
            continue
        if not p.armonia:
            continue
        comp = orig[pid]["compases"] if pid in orig else PR.elegir_fragmento(p)
        yield pid, c, p.fragmento(*comp)


def menores():
    cs = bfs.cfgs()
    for pid, c in cs.items():
        if c.get("nivel") != "menor":
            continue
        try:
            f, _ = bfs.fragmento(pid)
        except (SystemExit, Exception) as e:  # noqa: BLE001
            print("falla", pid, e)
            continue
        yield pid, c, f


def nuestras():
    import rasgos as R
    for carpeta, slug, ton, pulso in R.NUESTRAS:
        ly = DAC / "nuestras" / slug / f"{slug}.ly"
        if not ly.exists():
            continue
        p = K.cargar(ly, ton, pulso, R.SOLISTAS, slug, carpeta=DAC / "salida" / f"nuestra-{slug}")
        for f in R.fragmentos_nuestra(p, slug):
            yield slug, f
