"""Aviso `[piano sin voz interior]`: el piano que solo rellena mientras canta la melodía.

Es la lección principal del Nocturno de las dos orillas (`obras/2026-12-15-nocturno-dos-orillas/evaluacion.md`):
en lo lento, la m.d. del piano quedaba muda o de relleno en 39 de 64 compases, y Schumann (Romanza op. 28 n.º 2)
le ganaba justo ahí, con «el tenor y el bajo en un dúo». Calibración: `docs/investigacion/calibracion-caracter.md`
(`python -I herramientas/calibrar_caracter.py`).

**Qué se mide.** En las obras con piano (cuerda y piano, o piano solo con melodía), compás a compás, mientras
suena la melodía (en cuerda y piano, solo cuando la lleva la cuerda):
- el **acompañamiento** es todo lo que toca el piano menos la melodía y menos el bajo. El bajo, en cada pulso, es
  la nota más grave que ataca el pentagrama del bajo, con sus 8.as en el mismo ataque;
- en cada pentagrama del piano, la **voz interior** es la nota más aguda de cada ataque de ese acompañamiento
  (las notas ligadas, unidas);
- un **paso propio** es un movimiento de la voz interior por grado (1–2 semitonos) que llega en el compás,
  sin un silencio de más de un pulso, y que **no va en paralelo con la melodía**: en ese instante la melodía no
  ataca (se queda), o ataca en otra dirección.

El compás tiene **línea propia** con 2 pasos propios o más. Así no cuentan el silencio, los acordes repetidos
(como mucho un paso al cambiar de acorde), el arpegio de la barcarola o el Alberti (saltos), ni las 3.as o 6.as
que doblan la melodía en su mismo ritmo.

**El aviso** salta si la fracción de compases con línea propia queda por debajo del P10 de los maestros del mismo
carácter (lento o rápido) y la misma textura, con al menos `MIN_COMPASES` compases medidos.
"""
from __future__ import annotations

from collections import defaultdict

EPS = 1e-6
MIN_COMPASES = 16          # compases con melodía y piano: por debajo, no se avisa
MIN_PASOS = 2              # pasos propios por compás para que haya línea propia
TRAMO = 4                  # tramos sin voz interior que se nombran (compases seguidos)

# P10 de los maestros (fracción de compases con línea propia), por carácter y textura, con ≥ 16 compases medidos.
# Calibración: docs/investigacion/calibracion-caracter.md (`calibrar_caracter.py`). En piano solo el P10 es 0
# (el pianista que canta, como el Gondellied, lleva la melodía y la figura, sin voz interior): no se avisa.
UMBRALES = {
    "lento": {"cuerda-piano": 0.27, "piano": 0.0},     # 13 dúos lentos: mediana 0,54; Dvořák op. 75 n.º 2, 0,21
    "rapido": {"cuerda-piano": 0.16, "piano": 0.0},    # 18 dúos rápidos: mediana 0,45
}


def _es_piano(p) -> bool:
    return p.instrumento == "piano" or "piano" in p.pentagrama.lower() or \
        p.pentagrama.lower() in ("up", "down", "right", "left", "rh", "lh", "der", "izq")


def _caracter(a) -> str:
    from herramientas import analisis_global as gl
    _, negras = gl.negras_por_minuto(a, None)
    return gl.caracter(negras)


def medir(a, mel: list[str] | None = None, bajo: list[str] | None = None) -> dict | None:
    """{textura, n, pct, con, sin, pasos}; None si no hay piano o no hay melodía."""
    from herramientas import analisis_global as gl
    from herramientas import analisis_oficio as of
    from herramientas.analisis_piano import _ligadas
    partes = [p for p in a.partes if p.notas]
    pianos = [p for p in partes if _es_piano(p)]
    if not pianos:
        return None
    textura = "cuerda-piano" if any(not _es_piano(p) for p in partes) else "piano"
    mel_p, _, bajo_p = of.pentagramas(a, mel, bajo)
    linea = gl.linea_melodia(a, mel_p)                  # [(t, fin, midi, compás)]
    if not linea:
        return None
    en_piano = of.compases_con_melodia_en_piano(a) if textura == "cuerda-piano" else set()
    pianos_mel = {p.pentagrama for p in pianos} & set(mel_p)
    # la melodía en cada ataque: (altura, dirección desde la nota anterior)
    clave_mel = {(round(t, 5), m) for t, _, m, _ in linea}
    dir_mel: dict[float, int] = {}
    for x, y in zip(linea, linea[1:]):
        dir_mel[round(y[0], 5)] = (y[2] > x[2]) - (y[2] < x[2])
    if linea:
        dir_mel.setdefault(round(linea[0][0], 5), 0)
    canta: set[int] = set()
    for t, fin, _, c in linea:
        for k in a.compases:
            if a.inicio[k] < fin - EPS and a.inicio[k] + a.largo[k] > t + EPS:
                canta.add(k)
    if textura == "cuerda-piano":
        # mientras canta la cuerda: sin los compases del plan con la melodía en el piano, y sin plan, la
        # melodía es la de la parte de cuerda
        canta = {c for c in canta if c not in en_piano}
        if not a.secciones and pianos_mel:
            return None
    # el acompañamiento de cada pentagrama del piano: sin la melodía
    acomp: dict[str, list] = {}
    for p in pianos:
        acomp[p.pentagrama] = [n for n in _ligadas(a, p) if (round(n.t, 5), n.midi) not in clave_mel]
    # sin el bajo: en cada pulso, la nota más grave que ataca el pentagrama del bajo (y sus 8.as en el ataque)
    quitar: set[tuple[str, float, int]] = set()
    u = a.unidad
    for pb in bajo_p:
        ns = sorted(acomp.get(pb, []), key=lambda n: n.t)
        if not ns:
            continue
        por_pulso: dict[tuple[int, int], list] = defaultdict(list)
        for n in ns:
            c = a.compas_de(n.t)
            por_pulso[(c, int((n.t - a.inicio[c]) / u + EPS))].append(n)
        for grupo in por_pulso.values():
            grave = min(grupo, key=lambda n: (n.midi, n.t))
            for n in grupo:
                if abs(n.t - grave.t) < EPS and n.midi % 12 == grave.midi % 12:
                    quitar.add((pb, round(n.t, 5), n.midi))
    pasos: dict[int, int] = defaultdict(int)
    for pent, ns in acomp.items():
        resto = [n for n in ns if (pent, round(n.t, 5), n.midi) not in quitar]
        por_t: dict[float, object] = {}
        for n in resto:
            k = round(n.t, 5)
            if k not in por_t or n.midi > por_t[k].midi:
                por_t[k] = n
        voz = [por_t[k] for k in sorted(por_t)]
        for x, y in zip(voz, voz[1:]):
            d = y.midi - x.midi
            if not 1 <= abs(d) <= 2 or y.t - x.fin > u + EPS:
                continue
            dm = dir_mel.get(round(y.t, 5))
            if dm is not None and dm == (d > 0) - (d < 0):
                continue                               # en paralelo con la melodía: la dobla, no es suya
            pasos[a.compas_de(y.t)] += 1
    medidos = sorted(canta)
    con = [c for c in medidos if pasos.get(c, 0) >= MIN_PASOS]
    sin = [c for c in medidos if pasos.get(c, 0) < MIN_PASOS]
    return {"textura": textura, "n": len(medidos), "pct": len(con) / len(medidos) if medidos else float("nan"),
            "con": con, "sin": sin, "pasos": dict(pasos)}


def comprobar(a, caracter: str | None = None) -> None:
    """Añade el aviso `[piano sin voz interior]` y una línea de tabla a `a` (analisis_musical.Analisis)."""
    from herramientas.analisis_global import _agrupar, _rango
    m = medir(a)
    if m is None or m["n"] < MIN_COMPASES:
        return
    caracter = caracter or _caracter(a)
    umbral = UMBRALES.get(caracter, UMBRALES["lento"])[m["textura"]]
    tramos = [g for g in _agrupar(m["sin"], 1) if g[-1] - g[0] + 1 >= TRAMO]
    a.tablas.append("## Voz interior del piano\n\n"
                    f"Carácter **{'rápido' if caracter == 'rapido' else 'lento'}**, textura {m['textura']}. Compases con "
                    f"una línea propia en el piano (≥ {MIN_PASOS} pasos por grado que no doblan la melodía, sin el bajo) "
                    f"mientras canta la melodía: **{100 * m['pct']:.0f} %** de {m['n']} (P10 de los maestros: "
                    f"{100 * umbral:.0f} %; `docs/investigacion/calibracion-caracter.md`)."
                    + (f" Tramos sin voz interior: c. {', '.join(_rango(g) for g in tramos)}." if tramos else "") + "\n")
    if m["pct"] < umbral:
        a.aviso("piano sin voz interior",
                f"El piano no tiene línea propia mientras canta la melodía: solo en el {100 * m['pct']:.0f} % de "
                f"{m['n']} compases (P10 de los maestros {'rápidos' if caracter == 'rapido' else 'lentos'}: "
                f"{100 * umbral:.0f} %). Fuera del bajo, el piano calla, repite acordes o arpegia"
                + (f"; tramos: c. {', '.join(_rango(g) for g in tramos[:8])}" if tramos else "")
                + ". Dale una voz de tenor o de alto que se mueva por grados cuando la melodía se queda (el dúo "
                  "en décimas con el bajo, una respuesta a la célula), sin doblar la melodía en su ritmo.",
                [c for g in tramos for c in g])
