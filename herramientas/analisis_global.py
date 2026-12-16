"""Comprobaciones globales del analizador (tras H9): miran la obra entera, no un compás.

Salen de los defectos que el crítico repitió en la Tarantela, la Humoresque y el Rondó
(`docs/hoja-de-ruta-maestria.md`, «Defectos que se repiten»). Todas son **avisos**, como las de
H5 y H9, y sus umbrales salen del corpus (`docs/investigacion/calibracion-h9.md`, sección
«Avisos globales»; `python -m herramientas.calibrar_global`).

- `[cima reservada]`: la nota más aguda de la melodía en el clímax del plan (`[climax]`) no se gasta
  pronto: no suena, ni nada a ≤ 2 semitonos de ella, antes del clímax **sin el tema**. Con el tema
  sí puede volver (mediana del corpus: 2 ataques en la cima; `obra-completa.md` §9): no cuentan los
  compases de la primera sección temática ni los que repiten, literal o transportada, su melodía.
  Da también los récords de registro de cada sección: el techo puede subir por secciones si cada
  récord cae en un punto formal, no por una escalera de compases iguales.
- `[fórmulas]`: densidad de fórmulas de catálogo (Cad64, Alberti, 7.ª disminuida en trémolo o
  arpegio sobre un pedal, 6.ª aumentada al V o al Cad64, secuencias de 3 eslabones o más), con el
  desglose. Avisa si pasa a la vez el umbral por minuto y el umbral por cada 100 negras de su carácter.
- `[línea larga]`: proporción de frases «compás a compás»: sin una figura rítmica nueva antes de
  la cadencia, o con una secuencia de 3 eslabones idénticos.
- `[cadencias]`: la misma cadencia (camino armónico, grado, voz superior y ritmo), o el mismo
  camino armónico hasta el mismo grado, en demasiadas cadencias. Las frases que vuelven enteras (el
  estribillo) cuentan una vez.

El carácter se deduce del tempo medio: **rápido** si pasa de ♩ = 100 (en negras por minuto, así
que un 6/8 a ♩. = 138 es rápido y un 2/4 a ♩ = 66 es lento). Los umbrales salen de 19 obras lentas
y 9 rápidas del corpus; la Ungarische Melodie (moderada, ♩ = 76) queda fuera de los dos grupos y,
juzgada como lenta, no da ningún aviso. Se recalibra con `python -m herramientas.calibrar_global`.
"""
from __future__ import annotations

import math
from collections import Counter, defaultdict

from herramientas import analisis_oficio as of

EPS = 1e-6
ZONA_CIMA = 2              # semitonos por debajo de la cima que ya la «gastan»
APROXIMACION = 4           # como mucho, compases de subida final al clímax que no cuentan
RAPIDO = 100.0             # negras por minuto a partir de las que la obra es «rápida»

# Umbrales por carácter (calibración: docs/investigacion/calibracion-h9.md, «Avisos globales»).
MIN_CADENCIAS = 4          # cadencias distintas a partir de las que se mira si se repiten

UMBRALES = {
    "lento": {                   # corpus: 19 obras lentas (calibracion-h9.md, «Avisos globales»)
        "cima_compases": 3,      # compases antes del clímax en la zona de la cima (máx. 3)
        "formulas_min": 3.5,     # fórmulas por minuto (P90 2,9, máx. 3,5)…
        "formulas_100n": 6.8,    # …y por cada 100 negras (P90 5,0, máx. 6,8): avisa si pasa los dos
        "compas_a_compas": 38.0, # % de frases «compás a compás»: P90 de los 46 lentos sin los de canto (antes 25,
                                 # con 19 obras: saltaba en el 20 % de los 75 lentos; calibracion-caracter.md)
        "cadencia_misma": 50.0,  # % de cadencias con la misma fórmula exacta (máx. 50 %)
        "cadencia_armonia": 50.0,  # % con el mismo camino armónico y grado (máx. 50 %)
    },
    "rapido": {                  # corpus: 9 obras rápidas (sin la Ungarische Melodie, moderada)
        "cima_compases": 3,      # mediana 0; solo el Rondo alla turca pasa (12, ver la calibración)
        "formulas_min": 7.2,     # P90 6,9, máx. 7,15 (op. 10 n.º 2)
        "formulas_100n": 4.8,    # P90 3,6, máx. 4,8
        "compas_a_compas": 65.0, # P90 de los 91 rápidos (antes 50, con 9 obras; saltaba en el 16 %): lo rápido
                                 # es uniforme por carácter
        "cadencia_misma": 40.0,  # corpus rápido completo con las repeticiones desplegadas: P90 36 %
                                 # (antes 30, con 9 obras; correccion-corpus.md)
        "cadencia_armonia": 40.0,  # máx. 40 %
    },
}


# Nocturnos, barcarolas y canciones lentas (`familia` «canto»): la frase larga de figura única es el género
# (mediana 18 %, P90 73 % de 14 maestros). P95, porque el P90 deja el 14 %. calibracion-caracter.md.
CANTO_LENTO = {"compas_a_compas": 80.0}


def _rango(cs) -> str:
    cs = sorted(set(cs))
    if not cs:
        return "—"
    grupos, ini, prev = [], cs[0], cs[0]
    for c in cs[1:]:
        if c != prev + 1:
            grupos.append((ini, prev))
            ini = c
        prev = c
    grupos.append((ini, prev))
    return ", ".join(f"{x}" if x == y else f"{x}–{y}" for x, y in grupos)


def _agrupar(cs, hueco: int = 1) -> list[list[int]]:
    """Compases en grupos (dos compases a ≤ `hueco` de distancia van juntos)."""
    res: list[list[int]] = []
    for c in sorted(set(cs)):
        if res and c - res[-1][-1] <= hueco:
            res[-1].append(c)
        else:
            res.append([c])
    return res


# --------------------------------------------------------------------------- datos comunes

def linea_melodia(a, mel: list[str] | None = None) -> list[tuple[float, float, int, int]]:
    """[(t, fin, midi, compás)] de la melodía: con plan, la del instrumento que la lleva en cada
    sección (`secciones[].melodia`, como H5 y H9); sin plan, la nota más aguda de `mel`."""
    if a.secciones:
        return [(x.t, x.fin, x.midi, c) for c, ts in sorted(a._lineas_melodia().items()) for x in ts]
    if mel is None:
        mel, _, _ = of.pentagramas(a)
    por_t: dict[float, object] = {}
    for p in mel:
        for n in of._notas(a, p):
            k = round(n.t, 6)
            if k not in por_t or n.midi > por_t[k].midi:
                por_t[k] = n
    ts = sorted(por_t)
    res = []
    for i, k in enumerate(ts):
        n = por_t[k]
        fin = n.t + n.dur if i + 1 == len(ts) else min(n.t + n.dur, ts[i + 1])
        res.append((n.t, fin, n.midi, a.compas_de(n.t)))
    return res


def negras_por_minuto(a, minutos: float | None) -> tuple[float, float]:
    """(minutos, negras por minuto). Sin `minutos`, los calcula con los tempos de la partitura."""
    largo = sum(a.largo[c] for c in a.compases)          # en redondas
    if minutos is None:
        from herramientas.analizar import calcular_duracion
        fin = max((n.t + n.dur for p in a.partes for n in p.notas), default=0.0)
        minutos = calcular_duracion(a.eventos, fin) / 60
    minutos = max(minutos, 1e-6)
    return minutos, 4 * largo / minutos


def caracter(negras_min: float) -> str:
    return "rapido" if negras_min >= RAPIDO else "lento"


# Familia de textura «canto» (la melodía acompañada por una figura que es el género: nocturno, barcarola,
# canción sin palabras, romanza…), por el carácter de la obra (`obra.caracter` del plan; en el corpus, el
# `tipo` de la ficha). Sus umbrales de rejilla y de figura salen de los maestros lentos de la misma familia:
# docs/investigacion/calibracion-caracter.md.
FAMILIA_CANTO = ("nocturno", "barcarola", "barcarolle", "gondel", "cancion", "canción", "lied", "romanza",
                 "romance", "siciliana", "siciliano", "sicilienne", "coral", "lirica", "lírica", "intermezzo",
                 "zarabanda", "loure", "dumka", "berceuse", "nana", "elegia", "elegía", "arioso", "lamento")


def familia(a) -> str:
    """«canto» o «otra», por el carácter de la obra que da el plan."""
    obra = a.plan.get("obra", {}) if getattr(a, "plan", None) else {}
    texto = f"{obra.get('caracter', '')} {obra.get('tipo', '')}".lower().replace("-", " ")
    return "canto" if any(k in texto for k in FAMILIA_CANTO) else "otra"


def casilla(a, car: str) -> str:
    """La casilla de umbrales por carácter: «lento-canto» (nocturno, barcarola… lentos), «lento» o «rapido»."""
    return "lento-canto" if car == "lento" and familia(a) == "canto" else car


# --------------------------------------------------------------------------- 1. cima reservada

def _quien_lleva(a) -> dict[int, str]:
    """Compás → quién lleva la melodía según el plan («piano» o el instrumento). La cima reservada
    se compara en el mismo instrumento del clímax: un canto del piano en Fa♯6 no le gasta el
    registro al violonchelo que culmina en Mi5 («Primera luz»), porque no es la misma voz."""
    res: dict[int, str] = {}
    for s in a.secciones:
        m = str(s.get("melodia", "")).lower()
        m = "piano" if m.startswith("piano") else m
        for c in range(int(s["inicio"]), int(s["fin"]) + 1):
            res[c] = m
    return res


def registro_del_climax(a, linea, climax: int) -> str:
    """«agudo» o «grave». Lo dice `[climax].registro` del plan; si no, es grave cuando la melodía
    toca en el clímax su nota más grave de toda la obra y no la más aguda (Humoresque: Re2)."""
    r = str(a.plan.get("climax", {}).get("registro", "")).lower()
    if r in ("agudo", "grave"):
        return r
    cerca = [x[2] for x in linea if climax - 1 <= x[3] <= climax + 3]
    if not cerca:
        return "agudo"
    todos = [x[2] for x in linea]
    if min(cerca) == min(todos) and max(cerca) < max(todos) - ZONA_CIMA:
        return "grave"
    return "agudo"


def cima_reservada(a, linea, climax: int | None = None) -> dict | None:
    """La cima del clímax y dónde se gasta antes.

    Con plan, el clímax es `[climax].compas` y la cima, la nota más aguda de la melodía entre un
    compás antes y tres después (la más grave, si el clímax es grave). Sin plan (corpus), el
    clímax es el compás donde suena por primera vez la nota más aguda de toda la melodía.

    Solo cuentan los compases en que la melodía la lleva el mismo instrumento que en el clímax.

    Devuelve: cima (midi), registro, climax (compás), antes (compases anteriores a
    la subida final con una nota a ≤ ZONA_CIMA semitonos de la cima, o más allá; la subida final
    son los compases justo antes del clímax cuyas cimas no bajan hacia él, como mucho APROXIMACION),
    iguales (los que la tocan o la pasan), secciones ([(id, inicio, cima de la sección)] hasta el
    clímax), escalon (en qué fracción del tramo previo al clímax se alcanza ya su cima más alta:
    cerca de 1 = se sube hasta el final), tema (los de `antes` que son del tema: `compases_del_tema`)
    y fuera (los de `antes` sin el tema: los que cuentan para el aviso)."""
    if not linea:
        return None
    quien = _quien_lleva(a)
    if climax is None:
        tope = max(x[2] for x in linea)
        climax = min(x[3] for x in linea if x[2] == tope)
        registro = "agudo"
        propia = linea
    else:
        # La cima, el registro y la subida, en la voz que el plan da a la melodía en el clímax: si el piano canta
        # en el clímax y el violín acompaña, la cima es la del piano, y su registro se mide con el resto del canto
        # del piano, no con las notas del violín de otras secciones (16-12-2026, neoclásico de m29: «cima» Mi4,
        # «grave», porque el canto del piano era lo más grave de una línea que mezclaba los dos). Sin plan (el
        # corpus de la calibración), la línea entera, como antes.
        mismo_c = quien.get(climax)
        propia = [x for x in linea if quien.get(x[3]) == mismo_c] if mismo_c else linea
        propia = propia or linea
        registro = registro_del_climax(a, propia, climax)
    sg = 1 if registro == "agudo" else -1
    cerca = [sg * x[2] for x in propia if climax - 1 <= x[3] <= climax + 3]
    if not cerca:
        return None
    cima = max(cerca)
    picos: dict[int, int] = {}
    for x in propia:
        picos[x[3]] = max(picos.get(x[3], -999), sg * x[2])
    limite, siguiente = climax, cima
    while climax - limite < APROXIMACION and (limite - 1) in picos and picos[limite - 1] <= siguiente:
        limite -= 1
        siguiente = picos[limite]
    mismo = quien.get(climax)
    previas = [x for x in linea if x[3] < limite and quien.get(x[3]) == mismo]
    antes = sorted({x[3] for x in previas if sg * x[2] >= cima - ZONA_CIMA})
    iguales = sorted({x[3] for x in previas if sg * x[2] >= cima})
    secciones = []
    for s in a.secciones:
        ini = int(s["inicio"])
        if ini >= climax:
            break
        alt = [sg * x[2] for x in linea if ini <= x[3] <= min(int(s["fin"]), climax - 1)
               and quien.get(x[3]) == mismo]
        if alt:
            secciones.append((str(s.get("id", "?")), ini, sg * max(alt)))
    escalon = None
    pre = [x for x in linea if x[3] < climax]
    if pre:
        primero = min(x[3] for x in pre)
        tope_pre = max(sg * x[2] for x in pre)
        llega = min(x[3] for x in pre if sg * x[2] == tope_pre)
        escalon = (llega - primero) / max(1, climax - primero)
    tema = compases_del_tema(a, linea)
    return {"cima": sg * cima, "registro": registro, "climax": climax, "antes": antes,
            "iguales": iguales, "secciones": secciones, "escalon": escalon,
            "tema": [c for c in antes if c in tema], "fuera": [c for c in antes if c not in tema]}


def compases_del_tema(a, linea) -> set[int]:
    """Compases en que la melodía es el tema: los de la primera sección temática del plan (la primera
    cuya `funcion` no es una introducción) y los que repiten, literal o transportada (mismo ritmo y
    mismos intervalos, 3 notas o más), la melodía de uno de ellos. Sin plan, ninguno: en el corpus
    el aviso sigue contando todos los compases, como en su calibración."""
    if not a.secciones:
        return set()
    sec = next((s for s in a.secciones if "intro" not in str(s.get("funcion", "")).lower()), a.secciones[0])
    ini, fin = int(sec["inicio"]), int(sec["fin"])
    por_compas: dict[int, list] = {}
    for x in linea:
        por_compas.setdefault(x[3], []).append(x)

    def firma(c):
        ns = sorted(por_compas.get(c, []))
        if len(ns) < 3:
            return None
        t0 = a.inicio.get(c, ns[0][0])
        return tuple((round(t - t0, 4), round(f - t, 4), m - ns[0][2]) for t, f, m, _ in ns)

    tema = set(range(ini, fin + 1))
    firmas = {f for c in tema if (f := firma(c))}
    tema |= {c for c in por_compas if c not in tema and firma(c) in firmas}
    return tema


# --------------------------------------------------------------------------- 2. fórmulas

def _unidades(a, todas, bajo_notas):
    """Unidades armónicas (un pulso del plan; la negra sin plan): compás, t0, t1, clases que suenan
    (al menos un cuarto de la unidad, o atacadas en ella), el bajo (midi) y los ataques."""
    por_compas: dict[int, list] = defaultdict(list)
    for n in todas:
        c0, c1 = a.compas_de(n.t), a.compas_de(n.t + n.dur - EPS)
        for c in range(c0, c1 + 1):
            if c in a.inicio:
                por_compas[c].append(n)
    # El bajo como lo oye el pedal (H5): la nota más grave del compás o del acorde del plan, que
    # suena hasta que entra otra más grave; así un bajo arpegiado no cambia de bajo a cada nota.
    from herramientas.analisis_musical import linea_bajo
    limites = sorted({a.inicio[c] for c in a.compases} | {s.t for s in a.segmentos})
    voz = linea_bajo(bajo_notas, limites, a.fin_compas, a.en_pulso, a.unidad) if bajo_notas else None
    res = []
    for c in a.compases:
        pulsos = max(1, round(a.largo[c] / a.unidad))
        paso = a.largo[c] / pulsos
        for k in range(pulsos):
            t0 = a.inicio[c] + k * paso
            t1 = t0 + paso
            ns = [n for n in por_compas[c] if n.t < t1 - EPS and n.t + n.dur > t0 + EPS]
            pcs, fuertes = set(), set()
            for n in ns:
                solape = min(n.t + n.dur, t1) - max(n.t, t0)
                if solape >= paso / 4 - EPS or n.t >= t0 - EPS:
                    pcs.add(n.midi % 12)
                if solape >= paso / 2 - EPS or n.t <= t0 + EPS:
                    fuertes.add(n.midi % 12)      # en el pulso o durante media unidad: no de paso
            tramo = voz.en(t0) if voz else None
            if tramo is None and voz:
                tramo = next((x for x in voz.tramos if t0 - EPS <= x.t < t0 + paso / 2 - EPS), None)
            bajo = tramo.nota if tramo else None
            res.append({"c": c, "t0": t0, "t1": t1, "pcs": pcs, "fuertes": fuertes, "bajo": bajo,
                        "ataques": [n for n in ns if n.t >= t0 - EPS]})
    return res


def _bajo_pc(u):
    return None if u["bajo"] is None else u["bajo"].midi % 12


def cad64_notas(us) -> list[int]:
    """6/4 cadencial en las notas: sobre un bajo b, la 4.ª y la 6.ª (b+5, b+8/9) sin la 3.ª
    (b+4); después, sobre el mismo bajo, la 3.ª del V (b+4), y el bajo que resuelve
    (a b+5, al I6 en b+9, o rota a b+1/b+2) o calla. Así no cuenta el 6/4 de pedal (I–IV64–I),
    cuyo bajo no se mueve. Una de las dos (la 4.ª o la 6.ª) debe sonar en el pulso o media
    unidad: las de una escala de paso no hacen un 6/4. El bajo del V puede saltar a su 5.ª."""
    res = []
    i = 0
    while i < len(us):
        b = _bajo_pc(us[i])
        p, fu = us[i]["pcs"], us[i]["fuertes"]
        if b is None:
            i += 1
            continue
        sexta = {(b + 8) % 12, (b + 9) % 12}
        if ( (b + 5) % 12 not in p or not (sexta & p) or (b + 4) % 12 in p
                or not ({(b + 5) % 12} | sexta) & fu):
            i += 1
            continue
        hallado = False
        quinta = (b + 7) % 12
        for j in range(i + 1, min(i + 5, len(us))):
            if _bajo_pc(us[j]) not in (b, quinta):     # el bajo del V puede saltar a su 5.ª
                break
            if (b + 4) % 12 in us[j]["pcs"]:
                for k in range(j + 1, min(j + 9, len(us))):
                    bk = _bajo_pc(us[k])
                    if bk in (b, quinta):
                        continue
                    if bk is None or bk in ((b + 5) % 12, (b + 9) % 12, (b + 1) % 12, (b + 2) % 12):
                        hallado = True
                    break
                else:
                    hallado = True            # el V se mantiene hasta el final del tramo mirado
                break
        if hallado:
            res.append(us[i]["c"])
            i += 4
        else:
            i += 1
    return res


def alberti(a, partes) -> list[int]:
    """Compases con bajo de Alberti en una parte de acompañamiento: cuatro notas sueltas seguidas,
    de la misma duración (≤ medio pulso), grave–aguda–media–aguda (x1 < x3 < x2 = x4), y al menos
    dos figuras así en la racha."""
    cs: list[int] = []
    for p in partes:
        notas = of._notas(a, p)
        grupos: dict[float, list] = defaultdict(list)
        for n in notas:
            grupos[round(n.t, 6)].append(n)
        ts = sorted(grupos)
        sueltas = [grupos[t][0] if len(grupos[t]) == 1 else None for t in ts]
        hallados = []
        i = 0
        while i + 3 < len(sueltas):
            v = sueltas[i:i + 4]
            if None in v:
                i += 1
                continue
            d = v[0].dur
            ok = (d <= a.unidad / 2 + EPS and all(abs(x.dur - d) < EPS for x in v)
                  and all(abs(v[k + 1].t - v[k].t - d) < EPS for k in range(3))
                  and v[0].midi < v[2].midi < v[1].midi and v[1].midi == v[3].midi)
            if ok:
                hallados.append(a.compas_de(v[0].t))
                i += 4
            else:
                i += 1
        for g in _agrupar(hallados, 1):
            if sum(1 for c in hallados if g[0] <= c <= g[-1]) >= 2:
                cs += list(range(g[0], g[-1] + 1))
    return sorted(set(cs))


def _dism(pcs) -> set | None:
    for x in range(3):
        s = {x, x + 3, x + 6, x + 9}
        if s <= pcs:
            return s
    return None


def dim7_pedal(us) -> list[int]:
    """7.ª disminuida completa (4 clases) en trémolo o arpegio (≥ 3 ataques de sus notas en la
    unidad) sobre un bajo ajeno al acorde que se mantiene antes y después: un pedal."""
    res = []
    for i in range(1, len(us) - 1):
        u = us[i]
        if u["bajo"] is None:
            continue
        b = u["bajo"].midi
        arriba = {n.midi % 12 for n in u["ataques"] if n is not u["bajo"]} | \
                 {pc for pc in u["pcs"] if pc != b % 12}
        s = _dism(arriba)
        if s is None or b % 12 in s:
            continue
        ataques = {round(n.t, 6) for n in u["ataques"] if n.midi % 12 in s}
        if len(ataques) < 3:
            continue
        vecinos = [us[i - 1]["bajo"], us[i + 1]["bajo"]]
        if any(v is not None and v.midi % 12 == b % 12 for v in vecinos):
            res.append(u["c"])
    return res


def sexta_aumentada_notas(us) -> list[int]:
    """6.ª aumentada en las notas: sobre el bajo b, b+4 y b+10 (sin b+11), y el bajo que baja
    medio tono a un acorde mayor (el V: su 3.ª es b+3) o a un 6/4 (b+4 y b+8)."""
    res = []
    for i, u in enumerate(us):
        b = _bajo_pc(u)
        p = u["pcs"]
        if b is None or not {(b + 4) % 12, (b + 10) % 12} <= p or (b + 11) % 12 in p:
            continue
        for j in range(i + 1, min(i + 4, len(us))):
            bj = _bajo_pc(us[j])
            if bj == b:
                continue
            if bj == (b - 1) % 12 and ((b + 3) % 12 in us[j]["pcs"]
                                       or {(b + 4) % 12, (b + 8) % 12} <= us[j]["pcs"]):
                res.append(u["c"])
            break
    return sorted(set(res))


def _limpio(cifrado: str) -> str:
    return cifrado.split(":")[-1]


def formulas_del_plan(a) -> dict[str, list[int]]:
    cad, sexta = [], []
    segs = a.segmentos
    for k, s in enumerate(segs):
        c = _limpio(s.cifrado)
        if c.startswith("Cad64"):
            cad.append(s.compas)
        if c[:2] in ("It", "Fr", "Al", "Ge"):
            sig = next((x for x in segs[k + 1:] if _limpio(x.cifrado) not in ("%", c)), None)
            if sig is not None:
                cs = _limpio(sig.cifrado)
                if cs.startswith("Cad64") or (cs.startswith("V") and not cs.startswith("VI")):
                    sexta.append(s.compas)
    return {"cad64": cad, "sexta": sexta}


def _union(*listas, hueco: int = 1) -> list[int]:
    """Un episodio por grupo de compases cercanos (a ≤ `hueco`): devuelve el primer compás de cada uno."""
    return [g[0] for g in _agrupar([c for l in listas for c in l], hueco)]


def formulas(a, mel=None, bajo=None) -> dict:
    """Fórmulas de catálogo: {nombre: [compases donde empieza cada una]} y los compases de Alberti."""
    mel_p, acomp, bajo_p = of.pentagramas(a, mel, bajo)
    todas = [n for p in a.partes for n in p.notas]
    bajo_notas = [n for p in bajo_p for n in of._notas(a, p)] or todas
    us = _unidades(a, todas, bajo_notas)
    plan = formulas_del_plan(a)
    alb = alberti(a, acomp)
    eps_alb = []
    for g in _agrupar(alb, 1):
        eps_alb += [g[k] for k in range(0, len(g), 4)]      # una fórmula por cada 4 compases seguidos
    res = {
        "cad64": _union(cad64_notas(us), plan["cad64"]),
        "alberti": eps_alb,
        "dim7_pedal": _union(dim7_pedal(us)),
        "sexta_al_v": _union(sexta_aumentada_notas(us), plan["sexta"]),
        "secuencia": [cad[0] for cad in of.escaleras(a, mel_p) if len(cad) >= 3],
    }
    return {"episodios": res, "alberti_compases": alb, "_us": us,
            "cad64_plan": len(_union(plan["cad64"])), "cad64_notas": len(_union(cad64_notas(us)))}


NOMBRES_FORMULA = {"cad64": "Cad64", "alberti": "Alberti", "dim7_pedal": "7.ª dism. sobre pedal",
                   "sexta_al_v": "6.ª aum. → V/Cad64", "secuencia": "secuencia ≥ 3 eslabones"}


# --------------------------------------------------------------------------- 3. línea larga

def frases(a) -> list[tuple[int, int]]:
    """Frases: de cadencia a cadencia del plan; sin cadencias, ventanas de 8 compases."""
    cads = sorted({c for c, _ in of.cadencias_del_plan(a)}) if a.secciones else []
    res = []
    if len(cads) >= 2:
        ini = a.compases[0]
        for c in cads:
            if c - ini + 1 >= 4:
                res.append((ini, c))
            ini = c + 1
        return res
    cs = a.compases
    for i in range(0, len(cs), 8):
        tramo = cs[i:i + 8]
        if len(tramo) >= 4:
            res.append((tramo[0], tramo[-1]))
    return res


def _figura(durs) -> float:
    """Valor rítmico predominante (el más frecuente; a igualdad, el más breve)."""
    cuenta = Counter(round(d, 4) for d in durs)
    return min(cuenta, key=lambda d: (-cuenta[d], d))


def linea_larga(a, linea, mel=None) -> list[dict]:
    """Por frase: culminante clara (la nota más aguda en un solo sitio), cambio de figura antes
    de la cadencia (el valor predominante cambia, o hay una nota larga o un silencio de un pulso)
    y secuencia (3 o más eslabones idénticos seguidos)."""
    mel_p, _, _ = of.pentagramas(a, mel)
    cadenas = [c for c in of.escaleras(a, mel_p) if len(c) >= 3]
    por_c: dict[int, list] = defaultdict(list)
    for x in linea:
        por_c[x[3]].append(x)
    res = []
    for ini, fin in frases(a):
        notas = [x for c in range(ini, fin + 1) for x in por_c.get(c, [])]
        cuerpo = [x for x in notas if x[3] < fin]
        if len(notas) < 4 or len(cuerpo) < 3:
            continue
        tope = max(x[2] for x in notas)
        grupos = _agrupar([x[3] for x in notas if x[2] == tope], 1)
        clara = len(grupos) == 1
        durs = [x[1] - x[0] for x in cuerpo]
        base = _figura(durs)
        figs = {_figura([x[1] - x[0] for x in por_c[c]]) for c in range(ini, fin) if por_c.get(c)}
        larga = any(d >= max(4 * base, a.unidad) - EPS for d in durs)
        silencio = any(y[0] - x[1] >= a.unidad - EPS for x, y in zip(cuerpo, cuerpo[1:]))
        cambio = len(figs) >= 2 or larga or silencio
        secuencia = any(ini <= c <= fin for cad in cadenas for c in cad)
        res.append({"inicio": ini, "fin": fin, "clara": clara, "cambio": cambio, "secuencia": secuencia,
                    "compas_a_compas": (not cambio) or secuencia})
    return res


# --------------------------------------------------------------------------- 4. cadencias repetidas

def _tonica(a, tonalidad_texto: str | None = None) -> int | None:
    from herramientas.cifrados import tonalidad
    texto = tonalidad_texto or a.plan.get("obra", {}).get("tonalidad")
    try:
        return tonalidad(texto).tonica if texto else None
    except ValueError:
        return None


def cadencias(a, us, linea) -> list[dict]:
    """Cadencias auténticas en las notas: el bajo va de la 5.ª (con la sensible encima) a la
    fundamental en el 1.er tiempo de un compás, sobre un acorde con su 3.ª, y la melodía se para
    en ese compás (una nota de medio compás o más, o un silencio de un pulso). Para cada una, su
    fórmula: si lleva Cad64, si el V lleva 7.ª, el bajo del acorde que prepara (relativo a la
    llegada), el grado de llegada, la voz superior (las 3 últimas notas, relativas a la llegada) y el
    ritmo de la melodía en el compás anterior y en la llegada."""
    cad64 = set(cad64_notas(us))
    pos = {round(u["t0"], 6): k for k, u in enumerate(us)}
    res = []
    ultimo = -99
    for c in a.compases:
        k = pos.get(round(a.inicio[c], 6))
        if k is None or k == 0 or c - ultimo < 2:
            continue
        u = us[k]
        r = _bajo_pc(u)
        llegan = u["fuertes"] | (us[k + 1]["pcs"] if k + 1 < len(us) and _bajo_pc(us[k + 1]) == r else set())
        if r is None or not ({(r + 3) % 12, (r + 4) % 12} & llegan):
            continue
        d = (r + 7) % 12
        i = k - 1
        while i >= 0 and _bajo_pc(us[i]) == r and k - i < 2:
            i -= 1                                   # una anticipación del bajo no cuenta
        if i < 0 or _bajo_pc(us[i]) != d:
            continue
        grupo = []
        while i >= 0 and _bajo_pc(us[i]) == d and len(grupo) < 8:
            grupo.append(us[i])
            i -= 1
        if not any((d + 4) % 12 in g["pcs"] for g in grupo):
            continue                                 # sin sensible no es una dominante
        mel_llegada = [x for x in linea if abs(x[0] - a.inicio[c]) < EPS or (x[0] < a.inicio[c] < x[1])]
        if not mel_llegada:
            continue
        llegada = mel_llegada[-1]
        fin_c = a.inicio[c] + a.largo[c]
        en_c = [x for x in linea if a.inicio[c] - EPS <= x[0] < fin_c - EPS] or [llegada]
        tras = [x for x in linea if x[0] >= fin_c - EPS]
        huecos = [y[0] - x[1] for x, y in zip(en_c, en_c[1:] + tras[:1])]
        largo = max(a.unidad, a.largo[c] / 2)
        para = (any(x[1] - x[0] >= largo - EPS for x in en_c) or not tras
                or any(h >= a.unidad - EPS for h in huecos))     # la melodía se para en el compás
        if not para:
            continue
        previas = [x for x in linea if x[0] < a.inicio[c] - EPS][-2:]
        top = tuple((x[2] - r) % 12 for x in previas + [llegada])
        t0 = a.inicio[c - 1] if c - 1 in a.inicio else a.inicio[c]
        ritmo = tuple((_q_rel(x[0] - t0), _q_rel(min(x[1], a.inicio[c]) - x[0]))
                      for x in linea if t0 - EPS <= x[0] < a.inicio[c] - EPS)
        pre = _bajo_pc(us[i]) if i >= 0 else None
        t4 = a.inicio.get(c - 3, a.inicio[a.compases[0]])      # los 3 compases que llevan a la cadencia
        contexto = tuple((_q_rel(x[0] - t4), x[2]) for x in linea if t4 - EPS <= x[0] < a.inicio[c] - EPS)
        res.append({"compas": c, "cad64": any(x in cad64 for x in (c - 2, c - 1, c)),
                    "septima": any((d + 10) % 12 in g["pcs"] for g in grupo),
                    "pre": None if pre is None else (pre - r) % 12, "llegada": r,
                    "top": top, "ritmo": ritmo, "contexto": contexto,
                    "dur_llegada": _q_rel(min(llegada[1] - a.inicio[c], a.largo[c]))})
        ultimo = c
    return res


def _q_rel(x: float) -> int:
    return round(x * 48)                             # en 1/48 de redonda: tresillos y semicorcheas


def formula_de(cad: dict, tonica: int | None) -> tuple:
    grado = None if tonica is None else (cad["llegada"] - tonica) % 12
    return (cad["cad64"], cad["septima"], cad["pre"], grado, cad["top"], cad["ritmo"])


def cadencias_repetidas(a, us, linea, tonica: int | None) -> dict:
    """Cuántas cadencias repiten la misma fórmula (armonía, grado, voz superior y ritmo).

    Una cadencia que llega tras los mismos 3 compases de melodía que otra anterior es la frase
    entera que vuelve (el estribillo de un rondó, una repetición): es forma, no fórmula, y cuenta
    una sola vez."""
    todas = cadencias(a, us, linea)
    vistos, cads = set(), []
    for x in todas:
        clave = (x["contexto"], x["llegada"])
        if x["contexto"] and clave in vistos:
            continue
        vistos.add(clave)
        cads.append(x)
    formulas_ = [formula_de(x, tonica) for x in cads]
    cuenta = Counter(formulas_)
    repetidas = [x for x, f in zip(cads, formulas_) if cuenta[f] > 1]
    comun, n_comun = cuenta.most_common(1)[0] if cuenta else (None, 0)
    armonia = Counter(f[:4] for f in formulas_)
    comun_arm = armonia.most_common(1)[0][0] if armonia else None
    return {"cadencias": cads, "n": len(cads), "n_todas": len(todas),
            "repetidas_literal_pct": (100 * sum(Counter(formula_de(x, tonica) for x in todas)[formula_de(x, tonica)] > 1
                                                for x in todas) / len(todas)) if todas else 0.0,
            "repetidas_pct": 100 * len(repetidas) / len(cads) if cads else 0.0,
            "comun": n_comun, "comun_pct": 100 * n_comun / len(cads) if cads else 0.0,
            "comun_compases": [x["compas"] for x, f in zip(cads, formulas_) if f == comun],
            "armonia_pct": 100 * armonia.most_common(1)[0][1] / len(cads) if cads else 0.0,
            "armonia_compases": [x["compas"] for x, f in zip(cads, formulas_) if f[:4] == comun_arm]}


# --------------------------------------------------------------------------- todo junto

def medir(a, mel=None, bajo=None, minutos: float | None = None, climax: int | None = None,
          tonalidad: str | None = None) -> dict:
    """Todas las medidas globales (para el aviso y para la calibración)."""
    linea = linea_melodia(a, mel)
    if climax is None and a.plan.get("climax", {}).get("compas"):
        climax = int(a.plan["climax"]["compas"])
    mins, negras = negras_por_minuto(a, minutos)
    f = formulas(a, mel, bajo)
    ll = linea_larga(a, linea, mel)
    rep = cadencias_repetidas(a, f["_us"], linea, _tonica(a, tonalidad))
    return {"minutos": mins, "negras_min": negras, "caracter": caracter(negras),
            "cima": cima_reservada(a, linea, climax), "formulas": f, "frases": ll, "cadencias": rep}


def comprobar(a) -> None:
    """Añade los avisos globales al análisis `a` y la tabla «Comprobaciones globales»."""
    if len(a.compases) < 16:
        return
    m = medir(a)
    u = UMBRALES[m["caracter"]]
    if casilla(a, m["caracter"]) == "lento-canto":
        u = u | CANTO_LENTO
    rapido = m["caracter"] == "rapido"
    tabla = ["## Comprobaciones globales", "",
             f"Carácter: **{'rápido' if rapido else 'lento'}** (♩ ≈ {m['negras_min']:.0f} de media, "
             f"{m['minutos']:.1f} min). Umbrales: `docs/investigacion/calibracion-h9.md`, «Avisos globales»"
             + ".",
             ""]
    # 1. cima reservada
    ci = m["cima"]
    if ci and a.plan.get("climax", {}).get("compas"):
        nombre = _nombre(ci["cima"])
        grave = ci["registro"] == "grave"
        zona = _nombre(ci["cima"] + (ZONA_CIMA if grave else -ZONA_CIMA))
        tabla.append(f"- Cima del clímax (c. {ci['climax']}, registro {ci['registro']}): {nombre}. Compases "
                     f"anteriores en su zona ({'≤' if grave else '≥'} {zona}): "
                     f"{_rango(ci['antes']) if ci['antes'] else 'ninguno'} (umbral {u['cima_compases']}).")
        escalera = " → ".join(f"{i} {_nombre(x)}" for i, _, x in ci["secciones"])
        if escalera:
            tabla.append(f"- Récord de registro de cada sección hasta el clímax: {escalera}. Puede subir por "
                         f"secciones si cada récord cae en un punto formal.")
        if ci["tema"]:
            tabla.append(f"- En la zona de la cima con el tema (no cuentan): c. {_rango(ci['tema'])}.")
        if len(ci["fuera"]) > u["cima_compases"]:
            fuera = set(ci["fuera"])
            iguales = [c for c in ci["iguales"] if c in fuera]
            iguales = (f"; la cima misma{' o más allá' if iguales else ''}, en c. {_rango(iguales)}"
                       if iguales else "")
            con_tema = f"; con el tema, en c. {_rango(ci['tema'])}, no cuenta" if ci["tema"] else ""
            a.aviso("cima reservada", f"La cima del clímax ({nombre}, c. {ci['climax']}) se gasta antes sin el "
                    f"tema: suena ella o algo a ≤ {ZONA_CIMA} semitonos en {len(ci['fuera'])} compases anteriores "
                    f"que no son del tema (c. {_rango(ci['fuera'])}{iguales}; umbral {u['cima_compases']}{con_tema}). "
                    f"No la gastes pronto ni rondes su zona sin el tema: que vuelva con el tema, o guárdala. "
                    f"El techo puede subir por secciones si cada récord cae en un punto formal"
                    + (f" (hoy: {escalera})" if escalera else "")
                    + "; y en el clímax, que no corone con todo a la vez (nota larga en tiempo fuerte tras una "
                    "escalera de compases iguales, ff y rit.): se gana con una línea, con el tema o por sorpresa.",
                    ci["fuera"] + [ci["climax"]])
    # 2. fórmulas: por minuto Y por negra. Por minuto, una obra rápida da más fórmulas a igual
    # escritura; por negra, la Ungarische Melodie (moderada) queda dentro del corpus lento.
    f = m["formulas"]["episodios"]
    total = sum(len(v) for v in f.values())
    por_min = total / m["minutos"]
    por_100n = 100 * total / max(1e-6, m["negras_min"] * m["minutos"])
    desglose = ", ".join(f"{NOMBRES_FORMULA[k]} {len(v)}" for k, v in f.items())
    tabla.append(f"- Fórmulas de catálogo: **{total}** ({por_min:.1f} por minuto, umbral {u['formulas_min']:.1f}; "
                 f"{por_100n:.1f} por cada 100 negras, umbral {u['formulas_100n']:.1f}): {desglose}.")
    for k, v in f.items():
        if v:
            tabla.append(f"  - {NOMBRES_FORMULA[k]}: c. {', '.join(map(str, v))}.")
    if por_min > u["formulas_min"] and por_100n > u["formulas_100n"]:
        a.aviso("fórmulas", f"Superficie de catálogo: {total} fórmulas en {m['minutos']:.1f} min "
                f"({por_min:.1f} por minuto y {por_100n:.1f} por cada 100 negras; umbrales "
                f"{u['formulas_min']:.1f} y {u['formulas_100n']:.1f} en una obra {'rápida' if rapido else 'lenta'}): "
                f"{desglose}. Cambia las más repetidas por un color propio de la obra (otra cadencia, "
                f"otra figura de piano, otro camino al V). Los compases de cada una están en la tabla "
                f"«Comprobaciones globales».", [])     # sin compases: un aviso global no lo tapa
                                                       # la licencia de un compás
    # 4. cadencias repetidas
    cr = m["cadencias"]
    if cr["n_todas"]:
        tabla.append(f"- Cadencias auténticas en las notas: {cr['n_todas']}; {cr['n']} sin contar las frases que "
                     f"vuelven iguales (c. {', '.join(str(x['compas']) for x in cr['cadencias'])}). La fórmula más "
                     f"repetida, {cr['comun_pct']:.0f} % (umbral {u['cadencia_misma']:.0f} %); la misma armonía, "
                     f"{cr['armonia_pct']:.0f} % (umbral {u['cadencia_armonia']:.0f} %)"
                     + ("." if cr["n"] >= MIN_CADENCIAS else f"; con menos de {MIN_CADENCIAS} no se avisa."))
    if cr["n"] >= MIN_CADENCIAS:
        misma = cr["comun_pct"] > u["cadencia_misma"]
        armonia = cr["armonia_pct"] > u["cadencia_armonia"]
        if misma or armonia:
            cs = cr["comun_compases"] if misma else cr["armonia_compases"]
            que = ("con el mismo camino armónico, el mismo ritmo y la misma voz superior" if misma
                   else "con el mismo camino armónico hasta el mismo grado")
            pct = cr["comun_pct"] if misma else cr["armonia_pct"]
            a.aviso("cadencias", f"La misma cadencia {len(cs)} veces de {cr['n']} ({pct:.0f} %; umbral "
                    f"{u['cadencia_misma' if misma else 'cadencia_armonia']:.0f} %), {que}: c. {', '.join(map(str, cs))}. "
                    f"Sin contar las frases que vuelven enteras. La misma sorpresa repetida deja de "
                    f"sorprender: cambia el camino (otro predominante, sin 6/4, una rota, una "
                    f"plagal) o la voz superior en alguna.", cs)
    # 3. línea larga
    fr = m["frases"]
    if len(fr) >= 4:
        malas = [x for x in fr if x["compas_a_compas"]]
        pct = 100 * len(malas) / len(fr)
        sin_cul = [x for x in fr if not x["clara"]]
        tabla.append(f"- Frases: {len(fr)}; «compás a compás» {len(malas)} ({pct:.0f} %; umbral "
                     f"{u['compas_a_compas']:.0f} %); sin culminante clara {len(sin_cul)}"
                     + (f" (c. {', '.join(str(x['inicio']) + '–' + str(x['fin']) for x in sin_cul)})" if sin_cul else "")
                     + ".")
        if pct > u["compas_a_compas"]:
            detalle = "; ".join(f"c. {x['inicio']}–{x['fin']} ("
                                + ", ".join(t for t, ok in (("sin cambio de figura", not x["cambio"]),
                                                            ("secuencia de 3 eslabones", x["secuencia"])) if ok)
                                + ")" for x in malas)
            a.aviso("línea larga", f"{len(malas)} de {len(fr)} frases avanzan compás a compás ({pct:.0f} %; "
                    f"umbral {u['compas_a_compas']:.0f} %): {detalle}. Cambia la figura antes de la "
                    f"cadencia (una nota larga, un silencio, otro valor) y rompe la secuencia en el 3.er eslabón.",
                    [c for x in malas for c in range(x["inicio"], x["fin"] + 1)])
    a.tablas.append("\n".join(tabla) + "\n")


def _nombre(midi: int) -> str:
    nombres = ["Do", "Do♯", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "La♭", "La", "Si♭", "Si"]
    return f"{nombres[midi % 12]}{midi // 12 - 1}"
