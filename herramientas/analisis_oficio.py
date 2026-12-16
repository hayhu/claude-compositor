"""Comprobaciones de oficio del analizador (H9): lo que el crítico, el falsificador y el oyente
señalaron una y otra vez y H5 no veía. Inventario: `docs/investigacion/inventario-defectos.md`.

Todas son **avisos**, como las de H5, y una licencia del plan las cubre. Los umbrales salen de
medir las obras reales del corpus (`repertorio/corpus.toml`) y las nuestras:
`docs/investigacion/calibracion-h9.md` (`python -m herramientas.calibrar_oficio`).

- `[acompañamiento]`: la misma figura (ritmo, número de notas e intervalos sobre la primera
  nota del compás) en una mano del piano durante demasiados compases seguidos: una plantilla.
- `[bajo]`: el bajo con el mismo ritmo compás tras compás (rejilla), y pocos acordes invertidos.
- `[regreso]`: un tramo de 4 compases cuyo bajo calca nota a nota otro anterior bajo otra melodía.
  Si la melodía también es la misma, es la repetición del bloque, que es de maestro, y ya no se
  avisa: el aviso viejo («que vuelva cambiada») se invirtió en `[repetición rearmonizada]`
  (`analisis_bajo.py`), que avisa cuando la melodía repite y el acompañamiento no.
- `[duplicación]`: la 7.ª o la sensible del acorde suenan a la vez en dos partes (dos manos, o el
  solista y el piano).
- `[armonía]` (ampliada): falta la 7.ª de un acorde de 7.ª, o la sensible de una dominante.
- `[registro relativo]`: el piano dobla al solista al unísono o canta por encima de él.
- `[melodía]` (ampliada): melodía de arpegio (demasiadas 3.as) y tema sin células que vuelvan.
- `[clímax]`: la cima dura menos de un compás o la dinámica máxima no cae con ella.

Al final, `analisis_global.comprobar` añade los avisos globales (cima reservada, fórmulas y
línea larga), `analisis_piano.comprobar` el `[piano socio]` («oom-pah», piano socio, doblaje y
enmascaramiento), `analisis_voz_interior.comprobar` el `[piano sin voz interior]` y `analisis_economia.comprobar` la economía y la repetición (regreso literal, ideas
por minuto, reexposición nueva y tempo), `analisis_bajo.comprobar` la banda del bajo (bajo
inquieto, clavado o saltarín, plantilla de bajo y repetición rearmonizada) y `analisis_gramatica.comprobar`
la gramática local (cadencia de fórmula, sin apoyaturas, diatonismo plano o cromatismo de catálogo, piano
cambiante y salto de manual), y `analisis_forma.comprobar` la forma (forma de catálogo y un solo ritmo), cada uno
en su try/except.
"""
from __future__ import annotations

import statistics
from collections import Counter, defaultdict

EPS = 1e-6
Q = 1 / 64          # resolución rítmica de las firmas (semifusa)

# Umbrales: ver docs/investigacion/calibracion-h9.md y, por carácter, calibracion-caracter.md
UMBRAL_FIGURA = 12         # compases seguidos con la misma figura (Dvořák llega a 10; Vivaldi, en
                           # sus ostinatos, a 38: es un tope, no un rasgo que nos distinga)
UMBRAL_BAJO_RITMO = 12     # compases seguidos con el mismo ritmo de bajo (Dvořák ≤ 10)
UMBRAL_BAJO_COMUN = 45.0   # % de compases con el ritmo de bajo más común, salvo en estilo barroco
                           # (Dvořák 22–41 %; nuestras obras románticas 37–66 %)
# Por carácter (15-12-2026): con los 12 de arriba, la rejilla saltaba en el 25 % de los maestros lentos (47 % de
# los nocturnos y barcarolas) y en el 40 % de los rápidos, el calco en el 17 % de los lentos y la figura en el 23 %
# de los rápidos. Umbral = P90 de los maestros de la casilla (P95 si el P90 deja más del 10 %); en la familia
# «canto» lenta (nocturno, barcarola, canción…: `analisis_global.familia`), la rejilla del bajo es el género
# (mediana 11 compases seguidos): queda como tope, por encima del máximo de los maestros (el Gondellied op. 30
# n.º 6, 33). docs/investigacion/calibracion-caracter.md (`calibrar_caracter.py`).
UMBRALES_CARACTER = {
    #               figura seguida · ritmo de bajo seguido · % del ritmo de bajo común · % de calco
    "lento":       {"figura": 12, "bajo_ritmo": 18, "bajo_comun": 85.0, "calco": 12.0},
    "lento-canto": {"figura": 18, "bajo_ritmo": 34, "bajo_comun": 92.0, "calco": 12.0},
    "rapido":      {"figura": 18, "bajo_ritmo": 28, "bajo_comun": 70.0, "calco": 13.0},
}


def umbrales_caracter(a) -> tuple[str, dict]:
    """(casilla, umbrales de oficio) de la obra: lento, lento-canto o rápido."""
    from herramientas import analisis_global as gl
    car = gl.caracter(gl.negras_por_minuto(a, None)[1])
    cas = gl.casilla(a, car)
    return cas, UMBRALES_CARACTER[cas]
UMBRAL_INVERSION = {"barroco": 20.0}   # % mínimo de acordes del plan invertidos (≥ 16 compases)
UMBRAL_INVERSION_DEFECTO = 30.0
VENTANA_REGRESO = 4        # compases del tramo que se compara
UMBRAL_CALCO = 10.0        # % máximo de compases con el bajo calcado bajo otra melodía (Dvořák ≤ 4 %)
# (UMBRAL_LITERAL, el % máximo de compases que repetían sin cambio melodía y bajo, se retiró el
# 15-12-2026 con su aviso: castigaba la repetición del bloque; docs/investigacion/calibracion-bajo.md.)
UMBRAL_TERCERAS = 25.0     # % máximo de 3.as en la melodía (corpus 6–20 %, salvo un caso)
UMBRAL_CELULAS = 40.0      # % mínimo de células de 4 notas que reaparecen (corpus 40–91 %, salvo uno)
UMBRAL_ENCIMA = 10.0       # % máximo de pulsos con la m.d. tapando al solista (Dvořák 0 %)


def _q(x: float) -> int:
    return round(x / Q)


def _rango(cs: list[int]) -> str:
    return f"{cs[0]}–{cs[-1]}" if len(cs) > 1 else str(cs[0])


# --------------------------------------------------------------------------- firmas por compás

def por_compas(notas, a) -> dict[int, list]:
    res: dict[int, list] = defaultdict(list)
    for n in notas:
        res[a.compas_de(n.t)].append(n)
    return res


def firma(notas, t0: float, intervalos: bool = True, alturas: bool = False):
    """Ataques del compás o de la unidad: (posición, duración, n.º de notas[, contorno]).

    Con `intervalos`, el contorno es la dirección (−1, 0, +1) de la nota grave y de la aguda de
    cada ataque respecto del anterior: así se reconoce la misma figura sobre acordes distintos
    (sol–re–sol–re y mi♭–sol–do–sol son la misma octava quebrada). Con `alturas`, las alturas
    exactas (para comparar un bajo nota a nota)."""
    grupos: dict[float, list] = defaultdict(list)
    for n in notas:
        grupos[round(n.t, 6)].append(n)
    if not grupos:
        return None
    sig, previo = [], None
    for t in sorted(grupos):
        g = grupos[t]
        item = (_q(t - t0), _q(max(x.dur for x in g)), len(g))
        lo, hi = min(x.midi for x in g), max(x.midi for x in g)
        if alturas:
            item += (tuple(sorted(x.midi for x in g)),)
        elif intervalos:
            item += ((0, 0) if previo is None else
                     ((lo > previo[0]) - (lo < previo[0]), (hi > previo[1]) - (hi < previo[1])),)
        previo = (lo, hi)
        sig.append(item)
    return tuple(sig)


def rachas(firmas: dict[int, tuple | None], minimo_ataques: int = 2) -> list[list[int]]:
    """Grupos de compases seguidos con la misma firma (de al menos `minimo_ataques` ataques)."""
    res, actual, previa = [], [], None
    for c in sorted(firmas):
        f = firmas[c]
        if f is not None and len(f) >= minimo_ataques and f == previa and actual and actual[-1] == c - 1:
            actual.append(c)
        else:
            if len(actual) > 1:
                res.append(actual)
            actual = [c] if f is not None and len(f) >= minimo_ataques else []
        previa = f
    if len(actual) > 1:
        res.append(actual)
    return res


# --------------------------------------------------------------------------- medidas

def pentagramas(a, mel: list[str] | None = None, bajo: list[str] | None = None):
    """(melodía, acompañamiento, bajo): nombres de pentagrama."""
    nombres = [p.pentagrama for p in a.partes if p.notas]
    pianos = [p.pentagrama for p in a.partes if p.instrumento == "piano" and p.notas]
    if mel is None:
        mel = [p for p in nombres if p not in pianos][:1] or pianos[:1]
    if bajo is None:
        izq = [p.pentagrama for p in a.partes if p.instrumento == "piano" and "m.i." in p.etiqueta and p.notas]
        bajo = izq or nombres[-1:]
    acomp = [p for p in nombres if p not in mel]
    return mel, acomp, bajo


def _notas(a, pent: str):
    return next((p.notas for p in a.partes if p.pentagrama == pent), [])


def compases_con_melodia_en_piano(a) -> set[int]:
    cs = set()
    for s in a.secciones:
        if str(s.get("melodia", "")).lower().startswith("piano"):
            cs |= set(range(int(s["inicio"]), int(s["fin"]) + 1))
    return cs


def unidades(a, c: int) -> list[tuple[float, float]]:
    """Unidades de figura del compás: dos mitades si tiene un número par de pulsos ≥ 4 (4/4, 6/8
    con pulso de corchea…), si no el compás entero. Una figura de acompañamiento suele durar
    medio compás: compararla por compás entero no ve la plantilla cuando cambia el acorde."""
    t0, largo = a.inicio[c], a.largo[c]
    pulsos = round(largo / a.unidad)
    if pulsos >= 4 and pulsos % 2 == 0:
        return [(t0, t0 + largo / 2), (t0 + largo / 2, t0 + largo)]
    return [(t0, t0 + largo)]


def figuras(a, acomp: list[str]) -> dict[str, list[list[int]]]:
    """Rachas de figura idéntica (por unidad de medio compás) en cada pentagrama de
    acompañamiento, en compases."""
    en_piano = compases_con_melodia_en_piano(a)
    res = {}
    for p in acomp:
        parte = next(x for x in a.partes if x.pentagrama == p)
        pc = por_compas(parte.notas, a)
        quitar = en_piano if "m.d." in parte.etiqueta else set()
        seq = []                      # (compás, firma de la unidad)
        for c in a.compases:
            for u0, u1 in unidades(a, c):
                ns = [n for n in pc.get(c, []) if u0 - EPS <= n.t < u1 - EPS]
                seq.append((c, firma(ns, u0) if ns and c not in quitar else None))
        grupos, actual, previa = [], [], None
        for c, f in seq:
            if f is not None and len(f) >= 2 and f == previa:
                actual.append(c)
            else:
                if len(set(actual)) > 1:
                    grupos.append(sorted(set(actual)))
                actual = [c] if f is not None and len(f) >= 2 else []
            previa = f
        if len(set(actual)) > 1:
            grupos.append(sorted(set(actual)))
        res[parte.etiqueta] = grupos
    return res


def ritmo_bajo(a, bajo: list[str]) -> tuple[list[list[int]], float]:
    """Rachas del mismo ritmo de bajo (la nota más grave de cada ataque) y % del ritmo más común."""
    notas = [n for p in bajo for n in _notas(a, p)]
    graves: dict[float, object] = {}
    for n in notas:
        k = round(n.t, 6)
        if k not in graves or n.midi < graves[k].midi:
            graves[k] = n
    pc = por_compas(graves.values(), a)
    fs = {c: (firma(pc[c], a.inicio[c], intervalos=False) if c in pc else None) for c in a.compases}
    validos = [f for f in fs.values() if f is not None]
    comun = Counter(validos).most_common(1)[0][1] / len(validos) * 100 if validos else 0.0
    return rachas(fs, minimo_ataques=1), comun


def regresos(a, mel: list[str], bajo: list[str], w: int = VENTANA_REGRESO):
    """Tramos de w compases cuyo bajo (alturas y ritmo) calca nota a nota otro anterior que no se
    solapa. Con un compás de tolerancia, Dvořák también «calca» (op. 75 n.º 2: 21 % de los
    compases; es la variación de la melodía sobre el mismo bajo). Nota a nota, no pasa del 4 %, y
    nuestras obras llegan al 9–18 %: `docs/investigacion/calibracion-h9.md`.

    Devuelve [(compases del tramo, compases del original, también la melodía)]."""
    def firmas_de(pents):
        notas = [n for p in pents for n in _notas(a, p)]
        pc = por_compas(notas, a)
        return {c: (firma(pc[c], a.inicio[c], alturas=True) if c in pc else None) for c in a.compases}
    fb, fm = firmas_de(bajo), firmas_de(mel)
    cs = a.compases
    res, usados = [], set()
    for i in range(len(cs) - w + 1):
        tramo = cs[i:i + w]
        if tramo[-1] - tramo[0] != w - 1 or any(fb[c] is None for c in tramo) or tramo[0] in usados:
            continue
        if len({fb[c] for c in tramo}) == 1:       # un pedal o un bajo inmóvil no es un regreso
            continue
        for j in range(0, i - w + 1):
            orig = cs[j:j + w]
            if orig[-1] - orig[0] != w - 1:
                continue
            if all(fb[x] == fb[y] for x, y in zip(tramo, orig)):
                misma_mel = all(fm[x] == fm[y] for x, y in zip(tramo, orig))
                res.append((tramo, orig, misma_mel))
                usados |= set(tramo)
                break
    return res


def encima_del_solista(a, mel: list[str]) -> tuple[float, list[int]]:
    """% de pulsos en que la m.d. del piano tapa al solista: al unísono con él o, si el solista es
    un violín, por encima de él. Con el violonchelo (o la viola) es normal que la m.d. vaya por
    encima: el Arioso de Bach arreglado para chelo la lleva arriba en el 91 % de los pulsos."""
    der = [p for p in a.partes if p.instrumento == "piano" and "m.d." in p.etiqueta and p.notas]
    solo = [p for p in a.partes if p.pentagrama in mel and p.instrumento != "piano"]
    if not der or not solo:
        return 0.0, []
    agudo = solo[0].instrumento == "violin"
    en_piano = compases_con_melodia_en_piano(a)

    def sonando(notas, t):
        return [n for n in notas if n.t <= t + EPS and n.t + n.dur > t + EPS]
    total, malos, cs = 0, 0, []
    for c in a.compases:
        if c in en_piano:
            continue
        pulsos = max(1, round(a.largo[c] / a.unidad))
        for k in range(pulsos):
            t = a.inicio[c] + k * a.unidad
            s = sonando(solo[0].notas, t)
            d = sonando(der[0].notas, t)
            if not s or not d:
                continue
            total += 1
            arriba, sm = max(x.midi for x in d), max(x.midi for x in s)
            if (agudo and arriba >= sm) or any(x.midi == sm for x in d):
                malos += 1
                cs.append(c)
    return (100 * malos / total if total else 0.0), sorted(set(cs))


def melodia_huella(a, mel: list[str]) -> dict[str, float]:
    """% de 3.as y % de células de 4 notas (intervalos) que reaparecen, en la línea superior."""
    if a.secciones:     # la melodía de cada sección, en el instrumento que la lleva según el plan
        linea = [(x.t, x.fin, x.midi) for c, ts in sorted(a._lineas_melodia().items()) for x in ts]
    else:
        notas = [n for p in mel for n in _notas(a, p)]
        por_t: dict[float, object] = {}
        for n in notas:
            k = round(n.t, 6)
            if k not in por_t or n.midi > por_t[k].midi:
                por_t[k] = n
        linea = [(n.t, n.t + n.dur, n.midi) for n in (por_t[k] for k in sorted(por_t))]
    iv = [b[2] - x[2] for x, b in zip(linea, linea[1:]) if b[0] - x[1] < a.unidad - EPS]
    r = {}
    if len(iv) >= 12:
        r["terceras"] = 100 * sum(3 <= abs(x) <= 4 for x in iv) / len(iv)
        cel = [tuple(iv[i:i + 3]) for i in range(len(iv) - 2)]
        cuenta = Counter(cel)
        r["celulas"] = 100 * sum(1 for x in cel if cuenta[x] > 1) / len(cel)
    return r


# --------------------------------------------------------------------------- avisos

def comprobar(a) -> None:
    """Añade los avisos de oficio al análisis `a` (analisis_musical.Analisis)."""
    mel, acomp, bajo = pentagramas(a)
    cas, uc = umbrales_caracter(a)
    donde = {"lento": "maestros lentos", "lento-canto": "nocturnos, barcarolas y canciones lentas",
             "rapido": "maestros rápidos"}[cas]
    for etiqueta, rs in figuras(a, acomp).items():
        for r in rs:
            if len(r) >= uc["figura"]:
                a.aviso("acompañamiento", f"{etiqueta}: la misma figura {len(r)} compases seguidos "
                        f"(c. {_rango(r)}; umbral {uc['figura']}, {donde}). Una plantilla repetida suena "
                        f"mecánica: varíala (registro, ritmo, inversión, una nota de paso).", r)
    estilo = str(a.plan.get("obra", {}).get("estilo", "")).lower()
    rs, comun = ritmo_bajo(a, bajo)
    if estilo != "barroco" and len(a.compases) >= 16 and comun > uc["bajo_comun"]:
        a.aviso("bajo", f"El {comun:.0f} % de los compases tienen el mismo ritmo de bajo (umbral "
                f"{uc['bajo_comun']:.0f} %, P90 de los {donde}): bajo en rejilla. Dale ritmo propio "
                f"según la frase (notas de paso, un salto al acorde, una síncopa, una nota tenida).", [])
    for r in rs:
        if len(r) >= uc["bajo_ritmo"]:
            a.aviso("bajo", f"El bajo repite el mismo ritmo {len(r)} compases seguidos (c. {_rango(r)}; "
                    f"umbral {uc['bajo_ritmo']}, {donde}): bajo en rejilla. Dale ritmo propio (notas de paso, "
                    f"un salto al acorde, una síncopa).", r)
    if a.segmentos and len(a.compases) >= 16:
        inv = [s for s in a.segmentos if s.acorde.bajo != s.acorde.fundamental]
        pct = 100 * len(inv) / len(a.segmentos)
        minimo = UMBRAL_INVERSION.get(estilo, UMBRAL_INVERSION_DEFECTO)
        if pct < minimo:
            a.aviso("bajo", f"Solo el {pct:.0f} % de los acordes del plan están invertidos (umbral "
                    f"{minimo:.0f} %; Dvořák ≈ 43 %, Vivaldi ≈ 29 %): un bajo de "
                    f"fundamentales suena a cifrado realizado.", [])
    reg = regresos(a, mel, bajo)
    solo_bajo = [(tramo, orig) for tramo, orig, misma in reg if not misma]
    copiados = sorted({c for tramo, _ in solo_bajo for c in tramo})
    if a.compases and 100 * len(copiados) / len(a.compases) > uc["calco"]:
        tramos = "; ".join(f"c. {_rango(tr)} = c. {_rango(o)}" for tr, o in solo_bajo)
        a.aviso("regreso", f"El bajo calca nota a nota tramos anteriores bajo otra melodía en el "
                f"{100 * len(copiados) / len(a.compases):.0f} % de los compases (umbral "
                f"{uc['calco']:.0f} %, P90 de los {donde}; Dvořák ≤ 4 %): {tramos}. Una estrofa nueva sobre el mismo "
                f"bajo se oye como la misma: varía el bajo (una inversión, una nota de paso, otro "
                f"ritmo) aunque la armonía sea la misma.", copiados)
    # (Retirado el 15-12-2026: el aviso de «compases que repiten sin cambio melodía y bajo un tramo
    # anterior; que vuelva cambiada». Castigaba la repetición del bloque, que es de maestro. Se ha
    # invertido en `[repetición rearmonizada]` (analisis_bajo): avisa cuando la melodía repite y el
    # acompañamiento no. docs/investigacion/calibracion-bajo.md.)
    pct, cs = encima_del_solista(a, mel)
    if pct > UMBRAL_ENCIMA:
        a.aviso("registro relativo", f"La m.d. del piano suena al unísono con el solista o por encima "
                f"de él en el {pct:.0f} % de los pulsos (umbral {UMBRAL_ENCIMA:.0f} %): le tapa la "
                f"melodía.", cs)
    h = melodia_huella(a, mel)
    if h.get("terceras", 0) > UMBRAL_TERCERAS:
        a.aviso("melodía", f"El {h['terceras']:.0f} % de los intervalos de la melodía son 3.as (umbral "
                f"{UMBRAL_TERCERAS:.0f} %; el repertorio ronda el 12–16 %): melodía de arpegio. Más "
                f"grados conjuntos y notas de paso.", [])
    if "celulas" in h and h["celulas"] < UMBRAL_CELULAS:
        a.aviso("melodía", f"Solo el {h['celulas']:.0f} % de las células de 4 notas de la melodía "
                f"reaparecen (umbral {UMBRAL_CELULAS:.0f} %; Dvořák ≈ 55 %): material siempre nuevo. "
                f"Haz que una célula propia vuelva transformada.", [])
    duplicaciones(a)
    incompletos(a)
    climax(a)
    comprobar_tanda2(a)
    try:                      # avisos globales: cima reservada, fórmulas, línea larga
        from herramientas import analisis_global
        analisis_global.comprobar(a)
    except Exception as e:    # nunca deben tumbar el analizador
        a.tablas.append(f"## Comprobaciones globales\n\nNo se pudieron calcular: {e!r}\n")
    try:                      # aviso global [piano socio]: oom-pah, doblaje, enmascaramiento
        from herramientas import analisis_piano
        analisis_piano.comprobar(a)
    except Exception as e:    # tampoco este
        a.tablas.append(f"## Piano socio\n\nNo se pudo calcular: {e!r}\n")
    try:                      # [piano sin voz interior]: la línea propia del piano mientras canta la melodía
        from herramientas import analisis_voz_interior
        analisis_voz_interior.comprobar(a)
    except Exception as e:    # ni este
        a.tablas.append(f"## Voz interior del piano\n\nNo se pudo calcular: {e!r}\n")
    try:                      # economía y repetición: regreso literal, ideas por minuto, reexposición, tempo
        from herramientas import analisis_economia
        analisis_economia.comprobar(a)
    except Exception as e:    # ni este
        a.tablas.append(f"## Economía y repetición\n\nNo se pudo calcular: {e!r}\n")
    try:                      # banda del bajo: inquieto, clavado, saltarín, plantilla, repetición rearmonizada
        from herramientas import analisis_bajo
        analisis_bajo.comprobar(a)
    except Exception as e:    # tampoco este
        a.tablas.append(f"## Bajo como línea\n\nNo se pudo calcular: {e!r}\n")
    try:                      # gramática local: cadencias, apoyaturas, cromatismo, piano, salto de manual
        from herramientas import analisis_gramatica
        analisis_gramatica.comprobar(a)
    except Exception as e:    # ni este
        a.tablas.append(f"## Gramática local\n\nNo se pudo calcular: {e!r}\n")
    try:                      # forma: catálogo de secciones y un solo ritmo
        from herramientas import analisis_forma
        analisis_forma.comprobar(a)
    except Exception as e:    # tampoco este
        a.tablas.append(f"## Forma\n\nNo se pudo calcular: {e!r}\n")
    try:                      # repetición frente a los maestros: solo información (percentiles), sin avisos
        from herramientas import analisis_repeticion
        analisis_repeticion.comprobar(a)
    except Exception as e:    # ni este
        a.tablas.append(f"## Repetición frente a los maestros\n\nNo se pudo calcular: {e!r}\n")


def _voces_con(notas, clase: int) -> int:
    """Voces que tocan una clase de altura: una octava en la misma mano cuenta como una."""
    por_parte: dict[str, set[int]] = defaultdict(set)
    for n in notas:
        if n.midi % 12 == clase:
            por_parte[n.pentagrama].add(n.midi)
    voces = 0
    for alt in por_parte.values():
        al = sorted(alt)
        voces += 1 if len(al) == 2 and al[1] - al[0] == 12 else len(al)
    return voces


def duplicaciones(a) -> None:
    """La 7.ª (en todo el acorde) o la sensible (después del 1.er tiempo, que ya mira H5) suenan
    a la vez en dos voces durante al menos medio pulso."""
    todas = [n for p in a.partes for n in p.notas]
    for s in a.segmentos:
        ac = s.acorde
        ya = any(h.comprobacion == "sensible" and "duplicada" in h.mensaje and s.compas in h.compases
                 for h in a.hallazgos)
        for clase, nombre, desde in ((ac.septima, "7.ª", s.t), (ac.sensible, "sensible", s.t + a.unidad)):
            if clase is None or (nombre == "sensible" and ya):
                continue
            ataques = sorted({round(n.t, 6) for n in todas if desde - EPS <= n.t < s.fin - EPS} | {round(desde, 6)})
            for t in ataques:
                if t >= s.fin - EPS:
                    continue
                suenan = [n for n in todas if n.t <= t + EPS and n.t + n.dur >= t + a.unidad / 2 - EPS]
                if _voces_con(suenan, clase) >= 2:
                    ns = [n for n in suenan if n.midi % 12 == clase]
                    from herramientas.analisis_musical import es
                    a.aviso("duplicación", f"c. {s.compas} ({ac.cifrado}): la {nombre} suena duplicada "
                            f"({', '.join(sorted({es(n.nombre) for n in ns}))}); debe ir en una sola voz.",
                            [s.compas], ns)
                    break


def incompletos(a) -> None:
    """Acorde de 7.ª sin su 7.ª, o dominante sin su sensible, en todo lo que dura."""
    from herramientas.cifrados import NOMBRE_CLASE
    todas = [n for p in a.partes for n in p.notas]
    for s in a.segmentos:
        ac = s.acorde
        if ac.especial or a.anacrusa_sin_acorde(s):
            continue
        suenan = {n.midi % 12 for n in todas if n.t < s.fin - EPS and n.t + n.dur > s.t + EPS}
        if not suenan:
            continue
        for clase, nombre in ((ac.septima, "la 7.ª"), (ac.sensible, "la sensible")):
            if clase is not None and clase not in suenan:
                a.aviso("armonía", f"c. {s.compas} ({ac.cifrado}): falta {nombre} "
                        f"({NOMBRE_CLASE[clase]}): el acorde que pide el plan no suena completo.", [s.compas])


def climax(a) -> None:
    """La cima de la melodía no es una nota de paso, y la dinámica máxima cae con el clímax."""
    from herramientas.analisis_musical import DINAMICAS, es
    plan_c = a.plan.get("climax", {}).get("compas")
    mel, _, _ = pentagramas(a)
    notas = [n for p in mel for n in _notas(a, p)]
    if plan_c and a.secciones:
        # La melodía que dice el plan en cada compás (`secciones[].melodia`): si el piano canta en el clímax, su
        # cima es la del piano, no la de la cuerda que acompaña (16-12-2026, m29).
        lineas = a._lineas_melodia()
        notas = [x.nota for c in range(int(plan_c) - 1, int(plan_c) + 2) for x in lineas.get(c, [])] or notas
    if plan_c and notas:
        c0 = int(plan_c)
        cerca = [n for n in notas if abs(a.compas_de(n.t) - c0) <= 1]
        if cerca:
            tope = max(cerca, key=lambda n: (n.midi, n.dur))
            if tope.dur < a.unidad - EPS:
                quien = next((p.etiqueta for p in a.partes if p.pentagrama == tope.pentagrama), tope.pentagrama)
                a.aviso("clímax", f"La nota más aguda del clímax ({es(tope.nombre)}, {quien}, c. "
                        f"{a.compas_de(tope.t)}) dura menos de un pulso: una cima de paso no se oye "
                        f"como cima. Que dure al menos un pulso y caiga en tiempo fuerte.",
                        [a.compas_de(tope.t)], [tope])
    dyn = [(DINAMICAS[e.valores[0]], e.compas) for e in a.eventos
           if e.tipo == "dinamica" and e.valores and e.valores[0] in DINAMICAS]
    if plan_c and dyn:
        maximo = max(v for v, _ in dyn)
        cs = sorted({c for v, c in dyn if v == maximo})
        if all(abs(c - int(plan_c)) > 2 for c in cs):
            a.aviso("clímax", f"La dinámica más fuerte del plan no cae en el clímax (c. {plan_c}): "
                    f"aparece en c. {', '.join(map(str, cs))}. Reserva la dinámica máxima para la cima.", cs)


# =========================================================================== tanda 2 (H9)
#
# - `[paralelas]` en voces interiores: 5.as y 8.as entre cualquier par de voces reales (cada nota
#   del acorde sigue a la más cercana de su misma parte), salvo las que ya mira H5 (dos voces
#   externas) y las octavas de refuerzo (la misma clase de altura en la misma mano, o el piano
#   doblando al solista).
# - `[séptima]` en voces interiores: la 7.ª que no baja por grado.
# - `[escalera]`: el mismo compás de melodía (ritmo e intervalos) transportado varias veces seguidas.
# - `[catálogo]`: demasiados recursos de color distintos en 8 compases.
# - `[forma]`: frases cuadradas, cadencias cada 4 u 8 compases.
# - (no se avisa) una dinámica que repite la vigente: las partituras reales lo hacen a menudo
#   (Largo de la 9.ª: 103 veces); `dinamicas_redundantes` queda solo para medir.
# - `[registro]`: el bajo por debajo del suelo del repertorio.

UMBRAL_ESCALERA = 4        # compases seguidos transportados (calibración: docs/investigacion/calibracion-h9.md)
UMBRAL_COLORES = 3         # tipos de color distintos en 8 compases
SUELO_BAJO = 26            # Re1: Dvořák (op. 75) baja hasta Re1; Vivaldi no pasa de La1
CADENCIAS = ("CAP", "CAI", "SC", "CR", "PL", "CF")


def _extremos(a, t: float) -> set[int]:
    """Notas «externas» en t: la más aguda de cada parte que no es la m.i. y la más grave de la m.i."""
    res = set()
    for p in a.partes:
        ns = [n for n in p.notas if n.t <= t + EPS and n.t + n.dur > t + EPS]
        if not ns:
            continue
        res.add(id(min(ns, key=lambda n: n.midi) if "m.i." in p.etiqueta else max(ns, key=lambda n: n.midi)))
    return res


def paralelas_interiores(a) -> list[tuple]:
    """[(x1, y1, x2, y2, intervalo)] con al menos una de las dos voces interior."""
    from herramientas.analisis_musical import es  # noqa: F401
    solistas = {p.pentagrama for p in a.partes if p.instrumento not in ("piano", None)}
    por_t: dict[float, list] = defaultdict(list)
    for p in a.partes:
        for n in p.notas:
            if n.dur >= 0.125 - EPS:
                por_t[round(n.t, 6)].append(n)
    ts = sorted(por_t)
    casos = []
    for t1, t2 in zip(ts, ts[1:]):
        s1, s2 = por_t[t1], por_t[t2]
        if len(s1) < 2 or len(s2) < 2:
            continue
        mov = {}
        for x in s1:
            if x.t + x.dur > t2 + EPS:
                continue                            # sigue sonando: no se mueve
            cand = [y for y in s2 if y.pentagrama == x.pentagrama and abs(y.midi - x.midi) <= 7]
            if not cand:
                continue
            d = sorted(cand, key=lambda y: abs(y.midi - x.midi))
            if len(d) > 1 and abs(d[0].midi - x.midi) == abs(d[1].midi - x.midi):
                continue                            # dos destinos igual de cerca: no se sabe
            mov[id(x)] = (x, d[0])
        ext = _extremos(a, t1)
        pares = list(mov.values())
        for i, (x1, x2) in enumerate(pares):
            for y1, y2 in pares[i + 1:]:
                if x2 is y2 or (id(x1) in ext and id(y1) in ext):
                    continue
                if x1.pentagrama == y1.pentagrama and x1.midi % 12 == y1.midi % 12:
                    continue                        # octava de refuerzo en la misma mano
                if {x1.pentagrama, y1.pentagrama} & solistas and x1.midi % 12 == y1.midi % 12:
                    continue                        # el piano doblando al solista: es otro aviso
                dx, dy = x2.midi - x1.midi, y2.midi - y1.midi
                if dx == 0 or dy == 0 or (dx > 0) != (dy > 0):
                    continue
                i1, i2 = abs(x1.midi - y1.midi) % 12, abs(x2.midi - y2.midi) % 12
                if i1 == i2 and i1 in (0, 7):
                    casos.append((x1, y1, x2, y2, i1))
    return casos


def septimas_interiores(a) -> list[tuple]:
    """[(segmento, nota, siguiente)]: la 7.ª de una voz interior que no baja por grado (salvo la del ♭II7 de la
    cadencia torcida neoclásica, que sube a la tónica: `analisis_musical.cadencia_torcida`)."""
    from herramientas.analisis_musical import cadencia_torcida
    casos = []
    segs = a.segmentos
    for s, sig in zip(segs, segs[1:]):
        ac, bc = s.acorde, sig.acorde
        if ac.especial or ac.septima is None or bc.septima == ac.septima or abs(sig.t - s.fin) > EPS:
            continue
        if ac is bc or (s.cifrado == sig.cifrado) or sig.cifrado == "%":
            continue
        ext = _extremos(a, sig.t - Q)     # justo antes del cambio de acorde
        for p in a.partes:
            antes = [n for n in p.notas if n.midi % 12 == ac.septima and n.t < sig.t - EPS
                     and n.t + n.dur >= sig.t - EPS and n.t + n.dur > s.t + EPS]
            for x in antes:
                if id(x) in ext:
                    continue                        # voz externa: la mira H5
                cand = [y for y in p.notas if sig.t - EPS <= y.t < sig.t + a.unidad - EPS and abs(y.midi - x.midi) <= 7]
                if not cand:
                    continue
                y = min(cand, key=lambda y: abs(y.midi - x.midi))
                dd = y.midi - x.midi
                if dd not in (0, -1, -2) and not cadencia_torcida(a.plan, s, sig, dd, y.midi):
                    casos.append((s, sig, x, y))
    return casos


def escaleras(a, mel: list[str]) -> list[list[int]]:
    """Cadenas de compases seguidos con la misma melodía (ritmo e intervalos) transportada."""
    if a.secciones:
        lineas = {c: [(x.t, x.fin, x.midi) for x in ts] for c, ts in a._lineas_melodia().items()}
    else:
        lineas = defaultdict(list)
        for p in mel:
            por_t = {}
            for n in _notas(a, p):
                k = round(n.t, 6)
                if k not in por_t or n.midi > por_t[k][2]:
                    por_t[k] = (n.t, n.t + n.dur, n.midi)
            for v in por_t.values():
                lineas[a.compas_de(v[0])].append(v)
    firmas = {}
    for c, ns in lineas.items():
        ns = sorted(ns)
        if len(ns) < 3:
            continue
        t0 = a.inicio[c]
        firmas[c] = (tuple((_q(t - t0), _q(f - t)) for t, f, _ in ns),
                     tuple(y[2] - x[2] for x, y in zip(ns, ns[1:])), ns[0][2])
    cadenas, actual, paso = [], [], None
    for c in sorted(firmas):
        f = firmas[c]
        if actual and c == actual[-1] + 1 and f[:2] == firmas[actual[-1]][:2]:
            d = f[2] - firmas[actual[-1]][2]
            if d != 0 and (paso is None or d == paso):
                actual.append(c)
                paso = d
                continue
        if len(actual) > 2:
            cadenas.append(actual)
        actual, paso = [c], None
    if len(actual) > 2:
        cadenas.append(actual)
    return cadenas


def tipo_de_color(cifrado: str, mayor: bool) -> str | None:
    c = cifrado.split(":")[-1]
    if c.startswith("N"):
        return "napolitana"
    if c[:2] in ("It", "Fr", "Al", "Ge"):
        return "sexta aumentada"
    if "o7" in c and "/o7" not in c:
        return "séptima disminuida"
    if c.startswith("b"):
        return "préstamo (♭III, ♭VI, ♭VII)"
    if mayor and (c.startswith("iv") or c.startswith("v") and not c.startswith("vi") and not c.startswith("vii")):
        return "préstamo del menor"
    if c.startswith("#") or c.startswith("III") and mayor or c.startswith("VI") and mayor:
        return "mediante cromática"
    return None


def catalogos(a) -> list[tuple[list[int], list[str]]]:
    """Ventanas de 8 compases con UMBRAL_COLORES o más tipos de color distintos."""
    por_compas: dict[int, set[str]] = defaultdict(set)
    for s in a.segmentos:
        t = tipo_de_color(s.cifrado, s.ton.mayor)
        if t:
            por_compas[s.compas].add(t)
    res, hasta = [], 0
    for c in sorted(por_compas):
        if c < hasta:
            continue
        ventana = range(c, c + 8)
        tipos = set().union(*(por_compas.get(x, set()) for x in ventana))
        if len(tipos) >= UMBRAL_COLORES:
            cs = [x for x in ventana if x in por_compas]
            res.append((cs, sorted(tipos)))
            hasta = c + 8
    return res


def cadencias_del_plan(a) -> list[tuple[int, str]]:
    from herramientas.validar_plan import segmentos_armonia
    res = []
    for s in a.secciones:
        for i, tokens in enumerate(segmentos_armonia(s.get("armonia", ""))):
            for tok in tokens:
                pre = tok.split(":")[0]
                if ":" in tok and pre in CADENCIAS:
                    res.append((int(s["inicio"]) + i, pre))
    return sorted(set(res))


def dinamicas_redundantes(a) -> list[tuple[int, str]]:
    """Dinámicas que repiten la vigente en su flujo sin un regulador entre medias."""
    from herramientas.analisis_musical import DINAMICAS
    res = []
    por_flujo: dict[str, list] = defaultdict(list)
    for e in sorted(a.eventos, key=lambda e: e.t):
        if e.tipo in ("dinamica", "cresc", "decresc"):
            por_flujo[e.pentagrama].append(e)
    for evs in por_flujo.values():
        vigente, regulador = None, False
        for e in evs:
            if e.tipo != "dinamica":
                regulador = True
                continue
            v = e.valores[0] if e.valores else ""
            if v not in DINAMICAS or v in ("fp", "sf", "sfz", "sfp", "rfz"):
                regulador = True              # un acento o un fp no fija un nivel nuevo
                continue
            if v == vigente and not regulador:
                res.append((e.compas, v))
            vigente, regulador = v, False
    return res


def comprobar_tanda2(a) -> None:
    from herramientas.analisis_musical import es
    for x1, y1, x2, y2, iv in paralelas_interiores(a):
        tipo = "5.as" if iv == 7 else ("unísonos" if x1.midi == y1.midi else "8.as")
        cs = sorted({x1.compas, x2.compas})
        a.aviso("paralelas", f"{tipo} paralelas con una voz interior: {es(x1.nombre)}/{es(y1.nombre)} → "
                f"{es(x2.nombre)}/{es(y2.nombre)} (c. {'→'.join(map(str, cs))}).", cs, [x1, y1, x2, y2])
    for s, sig, x, y in septimas_interiores(a):
        a.aviso("séptima", f"c. {s.compas} ({s.cifrado} → {sig.cifrado}): la 7.ª {es(x.nombre)} de una voz "
                f"interior va a {es(y.nombre)} en vez de bajar por grado.", [s.compas, sig.compas], [x, y])
    mel, _, bajo = pentagramas(a)
    for cad in escaleras(a, mel):
        if len(cad) >= UMBRAL_ESCALERA:
            a.aviso("escalera", f"c. {_rango(cad)}: el mismo compás de melodía transportado {len(cad)} veces "
                    f"seguidas (umbral {UMBRAL_ESCALERA}): una secuencia mecánica. Rompe la cadena antes del "
                    f"tercer eslabón (cambia el ritmo, el intervalo o la dirección).", cad)
    for cs, tipos in catalogos(a):
        a.aviso("catálogo", f"c. {_rango(cs)}: {len(tipos)} recursos de color distintos en 8 compases "
                f"({', '.join(tipos)}; umbral {UMBRAL_COLORES}). Suena a muestrario: elige uno y "
                f"prepáralo.", cs)
    cads = cadencias_del_plan(a)
    if len(cads) >= 4:
        gaps = [b[0] - x[0] for x, b in zip(cads, cads[1:])]
        cuadradas = sum(g in (4, 8) for g in gaps)
        perfectas = sum(1 for _, t in cads if t == "CAP")
        if cuadradas / len(gaps) >= 0.8 and perfectas >= len(cads) / 2:
            a.aviso("forma", f"Frases cuadradas: {cuadradas} de {len(gaps)} distancias entre cadencias son "
                    f"de 4 u 8 compases, y {perfectas} de {len(cads)} cadencias son perfectas. Alarga o "
                    f"acorta una frase (extensión, elisión, cadencia evitada).", [c for c, _ in cads])
    graves = [n for p in bajo for n in _notas(a, p)]
    if graves:
        g = min(graves, key=lambda n: n.midi)
        if g.midi < SUELO_BAJO:
            a.aviso("registro", f"El bajo baja hasta {es(g.nombre)} (c. {g.compas}): por debajo del suelo del "
                    f"repertorio (Re1). Tan grave, el piano retumba y la armonía no se oye.", [g.compas], [g])
