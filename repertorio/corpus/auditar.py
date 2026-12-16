"""Auditoría del corpus: repeticiones, *da capo*, tempo y compases de cada pieza.

    python -I repertorio/corpus/auditar.py [--md tabla.md] [--json auditoria.json] [id ...]

Recorre las piezas de `repertorio/corpus.toml` (los maestros) y de `repertorio/corpus-pedagogico.toml`
y, para cada envoltorio, mira:

1. **La forma escrita en la fuente.** Compila una sonda del envoltorio con `\\plegarRepeticiones`
   (corpus.ily) en vez de `\\desplegar`: la música queda «como se imprime» y el registro trae, con
   su momento en esa línea de tiempo plegada, cada `\\repeat volta` (o segno) con sus casillas, las
   barras de repetición escritas a mano (`\\bar ":|."`), los `repeatCommands`, los textos (D.C.,
   *Fine*, *segno*, *coda*…) y los `\\tempo`, pista a pista.
2. **Si el envoltorio los despliega.** Las pistas con repeticiones solo en algunas voces (una voz de
   silencios invisibles, una mano) se desalinean al desplegar; las barras de repetición y los
   `\\repeat volta 1` no se despliegan; el *da capo* no lo escribe nadie.
3. **El tempo.** Si los eventos del envoltorio no traen ningún `\\tempo` de metrónomo, el MIDI va a
   negra = 60; se propone el del `\\midi` de la fuente o el `tempo_negra` del manifiesto.
4. **Los compases.** Si suman en cada voz de los eventos (notas y silencios; los silencios
   invisibles `s` no son eventos) y si suman como los escribe `partitura_texto.py`, que funde las
   voces de un pentagrama por ataque.
5. **El número de compases** frente a lo esperado: sin desplegar habiendo repeticiones, la duración
   con `tempo_negra` y el número que dice `fragmento`.

`tramos(...)` calcula, con la forma de la sonda, los tramos de la línea de tiempo plegada que hay que
tocar seguidos (`\\desplegarTramos`); lo usa `tuberia.py reparar`. Ver
docs/investigacion/correccion-corpus.md.

Las fuentes son datos no fiables: se ejecuta con `-I`, las sondas se escriben junto al envoltorio
(para que valgan sus `\\include` relativos) y se borran al terminar.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
for p in (str(RAIZ), str(AQUI)):
    if p not in sys.path:
        sys.path.insert(0, p)

MANIFIESTOS = [RAIZ / "repertorio" / "corpus.toml", RAIZ / "repertorio" / "corpus-pedagogico.toml"]
SALIDA_SONDAS = RAIZ / "salida" / "_auditoria"
EPS = Fraction(1, 1024)
RE_FORMA = re.compile(r"d\.\s*c\.|da\s*capo|d\.\s*s\.|dal\s*segno|\bfine\b|segno|coda|FineEvent|SegnoMark|CodaMark"
                      r"|men\.?\s*d\.?\s*c|al\s+fine|scripts\.(segno|coda|varcoda)", re.I)
B = "\\"


def F(x: str | float) -> Fraction:
    if isinstance(x, float):
        return Fraction(x).limit_denominator(3840)
    try:
        return Fraction(x)
    except (ValueError, ZeroDivisionError):
        return Fraction(float(x)).limit_denominator(3840)


# --------------------------------------------------------------------------- piezas

def piezas(ids: set[str] | None = None) -> list[dict]:
    res = []
    for man in MANIFIESTOS:
        if not man.exists():
            continue
        for p in tomllib.loads(man.read_text(encoding="utf-8"))["pieza"]:
            if ids and p["id"] not in ids:
                continue
            p = dict(p)
            p["_manifiesto"] = man.name
            res.append(p)
    return res


# --------------------------------------------------------------------------- sonda

def texto_sonda(ly: Path) -> str:
    """El envoltorio con \\plegarRepeticiones donde despliega (o, si no despliega, sobre la música
    de su \\score)."""
    t = ly.read_text(encoding="utf-8")
    t = re.sub(r"\\desplegarTramos\s+(\\tramos|#'\([^\n]*\))", lambda m: B + "plegarRepeticiones", t, count=1)
    for patron in (r"\\desplegar\b", r"\\unfoldRepeats\b"):
        if "plegarRepeticiones" not in t and re.search(patron, t):
            t = re.sub(patron, lambda m: B + "plegarRepeticiones", t, count=1)
    if "plegarRepeticiones" not in t:
        t = re.sub(r"\\score\s*\{", lambda m: B + "score { " + B + "plegarRepeticiones ", t, count=1)
    if "corpus.ily" not in t:
        t = t.replace("\n", "\n" + B + 'include "' + (AQUI / "corpus.ily").as_posix() + '"\n', 1)
    return t


def sonda(ly: Path) -> dict:
    """Compila la sonda y devuelve la forma plegada y el mapa de compases plegados."""
    from herramientas.analizar import leer_eventos
    from herramientas.compilar import compilar
    ly = ly.resolve()
    s = ly.parent / f"_sonda-{ly.stem}.ly"
    s.write_text(texto_sonda(ly), encoding="utf-8")
    try:
        for _ in range(3):              # Windows a veces no deja entrar en la carpeta recién creada
            res = compilar(s, eventos=True, audio=False, carpeta=SALIDA_SONDAS / ly.stem)
            if res.ok or "unable to change directory" not in (res.log or ""):
                break
    finally:
        s.unlink(missing_ok=True)
    out: dict = {"ok": res.ok, "pistas": {}, "repeticiones": [], "barras": [], "ordenes": [], "textos": [],
                 "tempos": [], "compases": {}}
    if not res.ok:
        out["error"] = (res.log or "")[-800:]
    for linea in (res.log or "").splitlines():
        c = linea.rstrip("\r").split("\t")
        if not c[0].startswith("CORPUS-") or len(c) < 3:
            continue
        et, pista, pos = c[0][7:], int(c[1]), F(c[2])
        r = c[3:]
        if et == "PISTA":
            out["pistas"][pista] = {"tipo": r[0], "nombre": r[1], "inicio": pos, "plegado": F(r[2]),
                                    "desplegado": F(r[3])}
        elif et == "REPETICION":
            out["repeticiones"].append({"pista": pista, "pos": pos, "vueltas": int(r[0]), "cuerpo": F(r[1]),
                                        "casillas": [F(x) for x in r[2:] if x]})
        elif et == "BARRA":
            out["barras"].append({"pista": pista, "pos": pos, "tipo": r[0]})
        elif et == "ORDEN":
            out["ordenes"].append({"pista": pista, "pos": pos, "valor": r[0] if r else ""})
        elif et == "TEXTO":
            out["textos"].append({"pista": pista, "pos": pos, "texto": "\t".join(r)})
        elif et == "TEMPO":
            out["tempos"].append({"pista": pista, "pos": pos, "cuenta": r[0], "unidad": r[1] if len(r) > 1 else "",
                                  "texto": r[2] if len(r) > 2 else ""})
    if res.eventos:
        comp: dict[int, list] = {}
        for e in leer_eventos(res.eventos):
            ini = F(e.t) - F(e.pos)
            if e.compas not in comp:
                comp[e.compas] = [ini, F(e.long_compas)]
            else:
                comp[e.compas][0] = min(comp[e.compas][0], ini)
        out["compases"] = comp
    return out


def fin_de_compas(s: dict, n: int) -> Fraction:
    """Momento plegado en que acaba el compás n (numeración de la fuente plegada)."""
    comp = s["compases"]
    if n in comp:
        ini, largo = comp[n]
        sig = comp.get(n + 1)
        return sig[0] if sig else ini + largo
    raise KeyError(f"la sonda no tiene el compás {n}")


def inicio_de_compas(s: dict, n: int) -> Fraction:
    comp = s["compases"]
    if comp and n < min(comp):          # «c. 0»: la anacrusa, el principio de la obra
        return Fraction(0)
    if n in comp:
        return max(Fraction(0), comp[n][0])
    raise KeyError(f"la sonda no tiene el compás {n}")


# --------------------------------------------------------------------------- forma → tramos

def _pistas_musicales(s: dict) -> list[int]:
    return [n for n, p in s["pistas"].items() if p["tipo"] in ("Staff", "Voice", "TabStaff", "DrumStaff")]


def _redundante(b: dict, reps: list[dict]) -> bool:
    """Una barra de repetición en el mismo sitio que un \\repeat volta (la fuente pone las dos)."""
    for r in reps:
        bordes = [r["pos"], r["pos"] + r["cuerpo"]]
        p = r["pos"] + r["cuerpo"]
        for c in r["casillas"]:
            p += c
            bordes.append(p)
        if any(abs(b["pos"] - x) <= EPS for x in bordes):
            return True
    return False


def bloques_de(s: dict, pista: int, volta_minima: int = 2, barras: bool = True) -> list[tuple]:
    """Bloques de repetición de una pista: (inicio, fin, [vueltas: [tramos]])."""
    # La misma repetición en cada voz de un pentagrama (<< { \repeat … } \\ { \repeat … } >>) es una sola.
    # Si dos voces abren una repetición en el mismo sitio y una es más corta (una voz interior que
    # acaba antes), manda la más larga.
    vistas, reps = set(), []
    for r in sorted((r for r in s["repeticiones"] if r["pista"] == pista),
                    key=lambda r: (r["pos"], -(r["cuerpo"] + sum(r["casillas"])))):
        if r["pos"] not in vistas:
            vistas.add(r["pos"])
            reps.append(r)
    bloques = []
    for r in reps:
        n = r["vueltas"]
        if n < volta_minima and not r["casillas"]:
            n = volta_minima                 # \repeat volta 1: las barras de una fuente antigua
        k, p = len(r["casillas"]), r["pos"] + r["cuerpo"]
        alts = []
        for c in r["casillas"]:
            alts.append((p, p + c))
            p += c
        vueltas = []
        for i in range(n):
            v = [(r["pos"], r["pos"] + r["cuerpo"])]
            if k:
                v.append(alts[0] if i < n - k else alts[i - (n - k)])
            vueltas.append(v)
        bloques.append((r["pos"], p, vueltas))
    if barras:
        # Las barras se leen en orden, junto con los finales de los \repeat volta (que también
        # abren el tramo siguiente). Una barra de fin en el borde de un \repeat volta es la misma
        # repetición escrita dos veces; la parte de comienzo («.|:» de «:..:») sí cuenta.
        marcas = [(b["pos"], 1, b["tipo"].split("-")[0]) for b in s["barras"] if b["pista"] == pista]
        marcas += [(fin, 0, "") for _, fin, _ in bloques]
        inicio = Fraction(0)
        nuevos = []
        for pos, es_barra, t in sorted(marcas):
            if not es_barra:
                inicio = pos
                continue
            fin_rep, ini_rep = t.startswith(":"), t.endswith(":")
            if fin_rep and not _redundante({"pos": pos}, reps) and pos > inicio:
                nuevos.append((inicio, pos, [[(inicio, pos)], [(inicio, pos)]]))
            if fin_rep or ini_rep:
                inicio = pos
        bloques += nuevos
    return sorted(bloques, key=lambda x: x[0])


def _unir(tramos: list[tuple]) -> list[tuple]:
    res: list[list] = []
    for a, b in tramos:
        if b - a <= EPS:
            continue
        if res and abs(res[-1][1] - a) <= EPS:
            res[-1][1] = b
        else:
            res.append([a, b])
    return [(a, b) for a, b in res]


def tramos_de_bloques(bloques: list[tuple], total: Fraction, hasta: Fraction | None = None,
                      ultima_vuelta: bool = False, desde: Fraction = Fraction(0)) -> list[tuple]:
    """Los tramos seguidos; con `hasta`, solo hasta ese momento; con `ultima_vuelta`, cada bloque
    una sola vez con su última casilla (el *da capo* «senza replica»)."""
    fin = total if hasta is None else hasta
    res, c = [], Fraction(0)
    for a, b, vueltas in bloques:
        if a >= fin - EPS:
            break
        if a < c - EPS:
            raise ValueError(f"repeticiones anidadas o solapadas en {float(a):g}")
        if a > c:
            res.append((c, a))
        for v in (vueltas[-1:] if ultima_vuelta else vueltas):
            res += [(x, min(y, fin)) for x, y in v if x < fin - EPS]
        c = b
    if c < fin:
        res.append((c, fin))
    if desde > 0:                       # dal segno: desde el segno
        res = [(max(x, desde), y) for x, y in res if y > desde + EPS]
    return _unir(res)


RE_DC = re.compile(r"d\.\s*c\.|da\s*capo|\bd\.\s*c\b|d\.\s*s\.|dal\s*segno", re.I)
RE_DS = re.compile(r"d\.\s*s\.|dal\s*segno", re.I)
RE_FINE = re.compile(r"^\s*fine\b|FineEvent", re.I)
RE_SEGNO = re.compile(r"segno|SegnoMark", re.I)
RE_TRIO = re.compile(r"^\s*trio\b|^\s*trío\b", re.I)


def compas_de(s: dict, pos: Fraction) -> int:
    return max((n for n, (ini, _) in s["compases"].items() if ini <= pos + EPS), default=1)


def da_capo_auto(s: dict) -> tuple[Fraction, Fraction, str] | None:
    """El *da capo* que escribe la fuente: (desde, hasta, explicación), o None.

    Un texto «D.C.» (o «Da capo», «Men. d. C.», «D.S.») en el último tercio de la pieza manda volver;
    se vuelve hasta el final del compás del primer «Fine» anterior o, si no lo hay, hasta donde
    empieza el «Trio»; «D.S.», desde el *segno*. Si no hay ni «Fine» ni «Trio», no se adivina: hace
    falta `da_capo` o `da_capo_bloques` en el manifiesto."""
    total = forma(s)["total"]
    dcs = [t for t in s["textos"] if RE_DC.search(t["texto"]) and t["pos"] >= total * 2 / 3]
    if not dcs:
        return None
    dc = max(dcs, key=lambda t: t["pos"])
    desde = Fraction(0)
    if RE_DS.search(dc["texto"]):
        segnos = [t for t in s["textos"] if RE_SEGNO.search(t["texto"]) and t["pos"] < dc["pos"]]
        if not segnos:
            return None
        desde = min(t["pos"] for t in segnos)
    fines = [t for t in s["textos"] if RE_FINE.search(t["texto"]) and t["pos"] < dc["pos"]]
    if fines:
        f = min(fines, key=lambda t: t["pos"])
        c = compas_de(s, f["pos"])
        fin_c = fin_de_compas(s, c)
        # El «Fine» acaba en la barra siguiente: la de una repetición si la hay en ese compás (con
        # anacrusa, la barra cae antes del final del compás), si no, la del compás.
        fo = forma(s)
        bordes = [b["pos"] for b in s["barras"]]
        for bl in fo["por_pista"].values():
            for a, b, vueltas in bl:
                bordes += [a, b] + [y for v in vueltas for _, y in v]
        dentro = [x for x in bordes if f["pos"] < x <= fin_c + EPS]
        return desde, min(dentro, default=fin_c), f"«{dc['texto'].strip()}» hasta el «Fine» (c. {c} de la fuente)"
    trios = [t for t in s["textos"] if RE_TRIO.search(t["texto"]) and 0 < t["pos"] < dc["pos"]]
    if trios:
        tr = min(trios, key=lambda t: t["pos"])
        return desde, tr["pos"], f"«{dc['texto'].strip()}» hasta el «Trio» (c. {compas_de(s, tr['pos'])} de la fuente)"
    return None


def forma(s: dict, volta_minima: int = 2, barras: bool = True) -> dict:
    """Resume la forma de la sonda: qué pista manda, sus bloques, si hay desajustes y qué no
    despliega \\desplegar."""
    musicales = _pistas_musicales(s)
    total = max((s["pistas"][n]["inicio"] + s["pistas"][n]["plegado"] for n in musicales), default=Fraction(0))
    por_pista = {n: bloques_de(s, n, volta_minima, barras) for n in s["pistas"]}
    tramos_pista = {}
    problemas = []
    for n, bl in por_pista.items():
        try:
            tramos_pista[n] = tramos_de_bloques(bl, total) if bl else None
        except ValueError as e:
            problemas.append(f"pista {n}: {e}")
            tramos_pista[n] = "error"
    con = [n for n in s["pistas"] if tramos_pista.get(n)]
    distintos = {json.dumps([(str(a), str(b)) for a, b in tramos_pista[n]]) if tramos_pista[n] != "error" else "error"
                 for n in con}
    musicales_con = [n for n in musicales if tramos_pista.get(n)]
    musicales_sin = [n for n in musicales if not tramos_pista.get(n) and s["pistas"][n]["plegado"] > 0]
    # La pista que manda: la que tiene más bloques (entre las musicales; si no, cualquiera).
    candidatas = musicales_con or con
    manda = max(candidatas, key=lambda n: (len(por_pista[n]), -n)) if candidatas else None
    hay_barras = any(not _redundante(b, [r for r in s["repeticiones"] if r["pista"] == b["pista"]])
                     for b in s["barras"])
    volta1 = [r for r in s["repeticiones"] if r["vueltas"] < 2 and not r["casillas"]]
    largos = {n: s["pistas"][n]["desplegado"] for n in musicales}
    desajuste = bool(largos) and max(largos.values()) - min(largos.values()) > Fraction(1, 8) and \
        max(s["pistas"][n]["plegado"] for n in musicales) - min(s["pistas"][n]["plegado"] for n in musicales) \
        <= Fraction(1, 8)
    return {"total": total, "por_pista": por_pista, "tramos_pista": tramos_pista, "manda": manda,
            "conflicto": len(distintos) > 1, "musicales_con": musicales_con, "musicales_sin": musicales_sin,
            "hay_barras": hay_barras, "volta1": volta1, "desajuste": desajuste, "problemas": problemas,
            "tramos": tramos_pista.get(manda) if manda is not None and tramos_pista.get(manda) != "error" else None}


def tramos(s: dict, *, da_capo: int | None = None, da_capo_bloques: int | None = None,
           da_capo_repeticiones: bool = False, tramos_compases: list | None = None, volta_minima: int = 2,
           barras: bool = True, pista: int | None = None) -> tuple[list[tuple] | None, list[str]]:
    """Los tramos para \\desplegarTramos y una explicación; None si basta \\desplegar.

    `da_capo`: el último compás (numeración de la fuente plegada) que se vuelve a tocar al final;
    `da_capo_bloques`: lo mismo, como «hasta el final del n.º bloque de repetición» (un minueto
    con su trío: 2). Sin repeticiones en el *da capo* salvo `da_capo_repeticiones`."""
    notas: list[str] = []
    f = forma(s, volta_minima, barras)
    total = f["total"]
    if da_capo_bloques:
        bl = f["por_pista"].get(pista if pista is not None else f["manda"], [])
        if len(bl) < da_capo_bloques:
            raise ValueError(f"da_capo_bloques = {da_capo_bloques}, pero la fuente solo tiene {len(bl)} bloques")
        fin_dc = bl[da_capo_bloques - 1][1]
    elif da_capo:
        fin_dc = fin_de_compas(s, da_capo)
    else:
        fin_dc = None
    desde_dc, expl_dc = Fraction(0), None
    if fin_dc is None and da_capo is None:          # da_capo = 0 en el manifiesto: sin da capo
        auto = da_capo_auto(s)
        if auto:
            desde_dc, fin_dc, expl_dc = auto
    if tramos_compases:
        res = [(inicio_de_compas(s, a), fin_de_compas(s, b)) for a, b in tramos_compases]
        notas.append("tramos a mano (`tramos_compases`): " + ", ".join(f"c. {a}–{b}" for a, b in tramos_compases))
        return _unir(res), notas
    manda = pista if pista is not None else f["manda"]
    bloques = f["por_pista"].get(manda, []) if manda is not None else []
    # Lo que ya hace \desplegar (solo los \repeat, con sus vueltas) frente a lo que pide la fuente.
    como_lily = tramos_de_bloques(bloques_de(s, manda, 1, False) if manda is not None else [], total)
    completo = tramos_de_bloques(bloques, total)
    necesita = f["desajuste"] or completo != como_lily or fin_dc is not None
    if not necesita:
        return None, notas
    if f["desajuste"]:
        notas.append(f"las repeticiones solo están en {', '.join(s['pistas'][n]['nombre'] or str(n) for n in f['musicales_con'])}: "
                     "se aplican a todas las pistas")
    if f["hay_barras"]:
        notas.append("repeticiones escritas con barras (\\bar \":|.\"), sin \\repeat")
    if f["volta1"]:
        notas.append(f"{len(f['volta1'])} \\repeat volta 1 (barras de repetición de una fuente antigua): se tocan dos veces")
    res = tramos_de_bloques(bloques, total)
    if fin_dc is not None:
        dc = tramos_de_bloques(bloques, total, hasta=fin_dc, ultima_vuelta=not da_capo_repeticiones, desde=desde_dc)
        res = _unir(res + dc)
        donde = (f"el final del bloque de repetición n.º {da_capo_bloques}" if da_capo_bloques
                 else f"el c. {da_capo} de la fuente" if da_capo else expl_dc)
        notas.append(f"da capo: {donde}" + (" con repeticiones" if da_capo_repeticiones
                                                                         else ", sin repeticiones"))
    return res, notas


def tramos_scheme(ts: list[tuple]) -> str:
    return "#'(" + " ".join(f"({a} . {b})" for a, b in ts) + ")"


# --------------------------------------------------------------------------- eventos del envoltorio

def eventos_actuales(ly: Path):
    from herramientas import perfil_estilo as pe
    return pe._eventos(ly)


def compases_que_suman(ev) -> dict:
    """Por voz (pentagrama y voz de los eventos) y como los escribe partitura_texto (las voces de un
    pentagrama fundidas por ataque): % de compases interiores cuyas duraciones no suman."""
    por_voz: dict = defaultdict(lambda: defaultdict(dict))
    por_pent: dict = defaultdict(lambda: defaultdict(dict))
    largo: dict[int, float] = {}
    for e in ev:
        if e.gracia or e.tipo not in ("nota", "silencio", "multi"):
            continue
        dur = float(e.valores[4]) if e.tipo == "nota" else float(e.valores[0])
        largo.setdefault(e.compas, e.long_compas)
        if e.tipo == "multi":
            n = max(1, round(dur / e.long_compas)) if e.long_compas else 1
            for k in range(n):
                por_voz[(e.pentagrama, e.voz)][e.compas + k][0.0] = e.long_compas
                por_pent[e.pentagrama][e.compas + k][(0.0, "s")] = e.long_compas
            continue
        k = round(e.pos, 6)
        d = por_voz[(e.pentagrama, e.voz)][e.compas]
        d[k] = max(d.get(k, 0.0), dur)
        # partitura_texto: por ataque; si hay notas, las notas (una por duración distinta); si no, el silencio
        dp = por_pent[e.pentagrama][e.compas]
        if e.tipo == "nota":
            dp.pop((k, "s"), None)
            dp[(k, round(dur, 6))] = dur
        elif not any(kk[0] == k and kk[1] != "s" for kk in dp):
            dp.setdefault((k, "s"), dur)

    def tasa(tabla) -> tuple[int, int, int]:
        cortos = largos = n = 0
        for _, compases in tabla.items():
            cs = sorted(compases)
            for c in cs[1:-1]:
                total = sum(compases[c].values())
                lc = largo.get(c, 0)
                if not lc:
                    continue
                n += 1
                if total < lc - 1e-4:
                    cortos += 1
                elif total > lc + 1e-4:
                    largos += 1
        return n, cortos, largos
    nv, cv, lv = tasa(por_voz)
    nt, ct, lt = tasa(por_pent)
    return {"voz_n": nv, "voz_cortos": cv, "voz_largos": lv, "texto_n": nt, "texto_cortos": ct, "texto_largos": lt}


def tempo_de_la_fuente(ly: Path) -> tuple[str, int] | None:
    """El \\tempo del \\midi de la fuente (lo que se pierde al capturar solo la música)."""
    t = ly.read_text(encoding="utf-8")
    m = re.search(r'\\include\s+"(fuentes-convertidas/[^"]+)"', t)
    if not m:
        return None
    f = ly.parent / m.group(1)
    if not f.exists():
        return None
    src = f.read_text(encoding="utf-8", errors="replace")
    src = re.sub(r"%\{.*?%\}", "", src, flags=re.S)
    src = re.sub(r"%[^\n]*", "", src)
    for mm in re.finditer(r"\\midi\s*\{", src):
        trozo = src[mm.end():mm.end() + 400]
        t1 = re.search(r"\\tempo\s+(\d+\.?)\s*=\s*(\d+)", trozo)
        if t1:
            return t1.group(1), int(t1.group(2))
        t2 = re.search(r"tempoWholesPerMinute\s*=\s*#\(ly:make-moment\s+(\d+)\s*/?\s*(\d+)?", trozo)
        if t2:
            return "4", int(int(t2.group(1)) / (int(t2.group(2) or 1) / 4))
    return None


# --------------------------------------------------------------------------- auditoría

def auditar(p: dict) -> dict:
    ly = RAIZ / p["ly"]
    r: dict = {"id": p["id"], "ly": p["ly"], "manifiesto": p["_manifiesto"], "tipo": p.get("tipo", ""),
               "fragmento": p.get("fragmento", ""), "tempo_negra": p.get("tempo_negra")}
    texto = ly.read_text(encoding="utf-8")
    r["envoltorio"] = ("tramos" if "desplegarTramos" in texto else "desplegar" if B + "desplegar" in texto
                       else "unfoldRepeats" if B + "unfoldRepeats" in texto else "sin desplegar")
    r["recorta"] = "recortarCompases" in texto
    s = sonda(ly)
    r["sonda_ok"] = s["ok"]
    if not s["ok"]:
        r["avisos"] = ["la sonda no compila: " + s.get("error", "")[-300:]]
        return r
    f = forma(s)
    r["repeticiones"] = len(s["repeticiones"])
    r["casillas"] = sum(len(x["casillas"]) for x in s["repeticiones"])
    r["barras"] = [b["tipo"] for b in s["barras"] if not _redundante(b, s["repeticiones"])]
    r["ordenes"] = [o["valor"] for o in s["ordenes"]]
    r["textos_forma"] = sorted({t["texto"].strip()[:40] for t in s["textos"] if RE_FORMA.search(t["texto"])})
    r["desajuste"] = f["desajuste"]
    r["volta1"] = len(f["volta1"])
    r["conflicto"] = f["conflicto"]
    r["pistas_con"] = [s["pistas"][n]["nombre"] for n in f["musicales_con"]]
    r["pistas_sin"] = [s["pistas"][n]["nombre"] for n in f["musicales_sin"]]
    r["compases_plegados"] = max(s["compases"], default=0)
    avisos = []
    try:
        ev = eventos_actuales(ly)
    except SystemExit as e:
        r["avisos"] = [f"el envoltorio no compila: {e}"]
        return r
    r["compases"] = max((e.compas for e in ev), default=0)
    fines = defaultdict(float)
    for e in ev:
        if e.tipo == "nota":
            fines[e.pentagrama] = max(fines[e.pentagrama], e.t + float(e.valores[4]))
    r["fin_pentagramas"] = {k: round(v, 3) for k, v in fines.items()}
    tempos = [e for e in ev if e.tipo == "tempo"]
    r["tempo_eventos"] = (round(float(tempos[0].valores[0]) * float(tempos[0].valores[1]) * 4)
                          if tempos else None)
    r["tempo_midi_fuente"] = tempo_de_la_fuente(ly)
    r |= compases_que_suman(ev)
    redondas = max((e.t for e in ev), default=0)
    r["minutos"] = round(4 * redondas / p["tempo_negra"], 2) if p.get("tempo_negra") else None
    # --- avisos (los de la forma de la fuente, marcados «resuelto» si el envoltorio va por tramos)
    hecho = " [resuelto: \\desplegarTramos]" if r["envoltorio"] == "tramos" else ""
    r["dc_auto"] = bool(da_capo_auto(s))
    if f["desajuste"]:
        avisos.append("repeticiones solo en " + ", ".join(r["pistas_con"]) + ": al desplegar, "
                      + ", ".join(r["pistas_sin"]) + " se desalinea" + hecho)
    if f["hay_barras"]:
        avisos.append("repeticiones con barras sin \\repeat: " + " ".join(r["barras"]) + hecho)
    if f["volta1"]:
        avisos.append(f"{len(f['volta1'])} \\repeat volta 1 (no se repiten)" + hecho)
    if r["ordenes"]:
        avisos.append("repeatCommands: " + "; ".join(r["ordenes"])[:80])
    if f["conflicto"]:
        avisos.append("las pistas no tienen la misma forma: " + "; ".join(
            f"{s['pistas'][n]['nombre']}={len(f['por_pista'][n])} bloques" for n in s["pistas"] if f["por_pista"][n]))
    if r["textos_forma"]:
        avisos.append("textos de forma: " + " | ".join(r["textos_forma"])
                      + (" [da capo desplegado]" if "da capo:" in texto else ""))
    if r["envoltorio"] in ("sin desplegar",) and (s["repeticiones"] or r["barras"]):
        avisos.append("el envoltorio no despliega y la fuente tiene repeticiones")
    if not tempos:
        avisos.append("sin \\tempo de metrónomo: el MIDI va a negra = 60"
                      + (f" (el \\midi de la fuente dice {r['tempo_midi_fuente'][0]} = {r['tempo_midi_fuente'][1]})"
                         if r["tempo_midi_fuente"] else ""))
    if len(fines) > 1:
        mx, mn = max(fines.values()), min(fines.values())
        if mx - mn > 1.0 and mn < 0.8 * mx:
            avisos.append("un pentagrama acaba mucho antes que otro: " +
                          ", ".join(f"{k} {v:.0f}" for k, v in fines.items()))
    m = re.search(r"\((\d+) c\.", r["fragmento"])
    if m and int(m.group(1)) != r["compases"]:
        avisos.append(f"`fragmento` dice {m.group(1)} c. y salen {r['compases']}")
    if r["minutos"] is not None and (r["minutos"] < 0.4 or r["minutos"] > 20):
        avisos.append(f"duración anómala: {r['minutos']} min")
    if r["voz_n"] and r["voz_largos"] / r["voz_n"] > 0.05:
        avisos.append(f"compases que suman de más en una voz: {r['voz_largos']} de {r['voz_n']}")
    r["avisos"] = avisos
    return r


def fila(r: dict) -> str:
    def c(x):
        return "—" if x in (None, "", [], 0) else str(x)
    av = "; ".join(r.get("avisos", [])).replace("|", "/")
    pct = (f"{100 * r['texto_cortos'] / r['texto_n']:.0f} / {100 * r['texto_largos'] / r['texto_n']:.0f}"
           if r.get("texto_n") else "—")
    pctv = (f"{100 * r['voz_cortos'] / r['voz_n']:.0f} / {100 * r['voz_largos'] / r['voz_n']:.0f}"
            if r.get("voz_n") else "—")
    return (f"| {r['id']} | {r.get('envoltorio', '')} | {c(r.get('repeticiones'))} | {c(len(r.get('barras', [])))} | "
            f"{c(r.get('compases_plegados'))} | {c(r.get('compases'))} | {c(r.get('tempo_eventos'))} | "
            f"{c(r.get('minutos'))} | {pctv} | {pct} | {av} |")


CABECERA = ["| Pieza | envoltorio | rep. | barras | c. plegados | c. | ♩ MIDI | min | voz: cortos / largos % "
            "| texto: cortos / largos % | avisos |", "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]


def _json(x):
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, (set, tuple)):
        return list(x)
    raise TypeError(type(x))


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--md", type=Path)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--hilos", type=int, default=6)
    ap.add_argument("--tramos", action="store_true",
                    help="solo proponer el \\desplegarTramos de cada pieza (para los envoltorios escritos a mano)")
    args = ap.parse_args(argv)
    lista = piezas(set(args.ids) or None)
    if args.tramos:
        for p in lista:
            s = sonda(RAIZ / p["ly"])
            ts, notas = tramos(s)
            print(f"{p['id']}: " + ("basta \\desplegar" if ts is None else tramos_scheme(ts)))
            for n in notas:
                print(f"   - {n}")
        return 0

    def _a(p):
        try:
            return auditar(p)
        except Exception as e:                       # noqa: BLE001
            return {"id": p["id"], "ly": p["ly"], "manifiesto": p["_manifiesto"], "avisos": [f"error: {e!r}"]}
    with ThreadPoolExecutor(args.hilos) as ex:
        res = list(ex.map(_a, lista))
    print("\n".join(CABECERA))
    for r in res:
        print(fila(r), flush=True)
    con = [r for r in res if r.get("avisos")]
    print(f"\n{len(res)} piezas; {len(con)} con avisos")
    if args.md:
        lineas = ["# Auditoría del corpus (generada por repertorio/corpus/auditar.py)", ""]
        for man in sorted({r["manifiesto"] for r in res}):
            lineas += ["", f"## {man}", ""] + CABECERA + [fila(r) for r in res if r["manifiesto"] == man]
        args.md.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    if args.json:
        args.json.write_text(json.dumps(res, ensure_ascii=False, indent=1, default=_json), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
