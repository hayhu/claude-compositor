"""Tempo real de una grabación: alinea una partitura con una interpretación (DTW sobre croma).

Renderiza la partitura (MIDI → audio con FluidSynth, como compilar.py), calcula rasgos de croma
y de ataque de los dos audios, los alinea con DTW y traduce el camino a segundos de la
grabación para cada pulso y cada compás. Así se aprende la agógica de un intérprete real.

    python herramientas/alinear_audio.py <obra.ly> <grabacion.mp3> [--pulso 4] [--salida informe.md]

Escribe un informe en Markdown (por defecto, junto a la partitura: <obra>.tempo-real.md) con el
tempo por compás y por frase, la media, la variabilidad, la relación de tempo en las cadencias
(los 2 últimos pulsos de cada frase frente al resto: el «rit.»), si la grabación toca
repeticiones que la partitura no tiene, y una lista de `\\tempoOculto` por compás que reproduce
el tiempo del intérprete; y un JSON con el mapa pulso → segundos.

Si la grabación repite (forma binaria con casillas, da capo…) y la partitura no, hay que alinear
una versión con `\\unfoldRepeats` (cualquier .ly vale). Las frases se detectan por los silencios
de la melodía (o se dan con --frases "1-2,3-6,..."). Precisión (prueba sintética con agógica
conocida): tempo por media parte con un error mediano del 0,3 % (p90 1 %); instantes absolutos,
±50–100 ms. La nota final y su resonancia no tienen final medible: no se miden.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas.compilar import compilar  # noqa: E402

SR, NFFT, HOP = 22050, 4096, 1024          # salto de 46 ms
T_MARCO = HOP / SR


# --- Audio y rasgos ---------------------------------------------------------------------------

def decodificar(audio: Path) -> np.ndarray:
    """Audio → mono, 22 050 Hz, float32 (ffmpeg por tubería: no deja ficheros)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def _matriz_croma() -> np.ndarray:
    f = np.arange(NFFT // 2 + 1) * SR / NFFT
    m = np.zeros((12, f.size), dtype=np.float32)
    ok = (f >= 60) & (f <= 5000)
    altura = 69 + 12 * np.log2(f[ok] / 440)
    peso = np.exp(-((altura - np.round(altura)) / 0.3) ** 2)   # menos peso entre semitonos
    m[np.round(altura).astype(int) % 12, np.flatnonzero(ok)] = peso
    return m


def _normalizar(v: np.ndarray) -> np.ndarray:
    v = v + 1e-2 * max(float(v.max()), 1e-9)                    # silencio → vector uniforme
    return (v / np.linalg.norm(v, axis=1, keepdims=True)).astype(np.float32)


def rasgos(x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Croma (12) y ataques por clase de altura (12), normalizados; energía por marco (dB).
    El marco k está centrado en k·HOP."""
    x = np.pad(x, (NFFT // 2, NFFT // 2))
    marcos = np.lib.stride_tricks.sliding_window_view(x, NFFT)[::HOP]
    ventana, mc = np.hanning(NFFT).astype(np.float32), _matriz_croma()
    croma, energia = [], []
    for i in range(0, len(marcos), 512):
        mag = np.abs(np.fft.rfft(marcos[i:i + 512] * ventana, axis=1)).astype(np.float32)
        croma.append(mag @ mc.T)
        energia.append((mag ** 2).sum(axis=1))
    croma = np.concatenate(croma)
    log = np.log1p(1000 * croma / max(float(croma.max()), 1e-9))
    ataque = np.maximum(0, np.diff(log, axis=0, prepend=log[:1]))
    db = 10 * np.log10(np.concatenate(energia) + 1e-12)
    return _normalizar(log), _normalizar(ataque), db


def recorte(db: np.ndarray, umbral: float = 45) -> tuple[int, int]:
    """Primer y último marco con sonido (energía a menos de `umbral` dB del máximo)."""
    activos = np.flatnonzero(db > db.max() - umbral)
    return int(activos[0]), int(activos[-1]) + 1


def comprobar_ataques(x: np.ndarray, tiempos: np.ndarray) -> tuple[float, float]:
    """Comprobación independiente del DTW: flujo espectral fino (salto de 12 ms) en los ataques
    previstos, desplazados de −140 a +140 ms. Si la alineación acierta, el máximo cae cerca de 0.
    Devuelve (desfase óptimo en s, flujo en el óptimo / flujo a más de 100 ms)."""
    h, n = 256, 2048
    marcos = np.lib.stride_tricks.sliding_window_view(np.pad(x, (n // 2, n // 2)), n)[::h]
    flujo = [np.zeros(1, np.float32)]
    for i in range(0, len(marcos) - 1, 2048):
        log = np.log1p(100 * np.abs(np.fft.rfft(marcos[i:i + 2049] * np.hanning(n), axis=1)))
        flujo.append(np.maximum(0, np.diff(log, axis=0)).sum(axis=1))
    flujo = np.concatenate(flujo)
    flujo = (flujo - np.median(flujo)) / (flujo.std() + 1e-9)
    desplaz = np.arange(-12, 13)
    k = np.round(tiempos * SR / h).astype(int)
    perfil = np.array([np.mean(np.max([flujo[np.clip(k + d + e, 0, len(flujo) - 1)] for e in (-1, 0, 1)],
                                      axis=0)) for d in desplaz])
    fondo = perfil[np.abs(desplaz) >= 9].mean()
    return float(desplaz[np.argmax(perfil)] * h / SR), float(perfil.max() / fondo)


# --- DTW --------------------------------------------------------------------------------------

def coste(a: tuple, b: tuple, peso_ataques: float) -> np.ndarray:
    """Distancia coseno de croma (+ peso × la de ataques) entre todos los pares de marcos."""
    c = 1 - a[0] @ b[0].T
    if peso_ataques:
        c += peso_ataques * (1 - a[1] @ b[1].T)
    return c.astype(np.float32)


def dtw(c: np.ndarray) -> np.ndarray:
    """DTW completo con pasos (1,1), (1,0), (0,1); se recorre por antidiagonales (vectorizado)
    y la matriz acumulada se escribe sobre la de costes. Devuelve el camino [(i, j), ...]."""
    n, m = c.shape
    d = np.full((n + 1, m + 1), np.inf, dtype=np.float32)
    d[0, 0] = 0
    d[1:, 1:] = c
    plano, ancho = d.ravel(), m + 1
    for k in range(2, n + m + 1):                               # k = i + j (índices desde 1)
        i = np.arange(max(1, k - m), min(n, k - 1) + 1)
        idx = i * ancho + (k - i)
        plano[idx] += np.minimum(np.minimum(plano[idx - ancho - 1], plano[idx - ancho]), plano[idx - 1])
    i, j, camino = n, m, [(n - 1, m - 1)]
    while (i, j) != (1, 1):
        paso = int(np.argmin([d[i - 1, j - 1], d[i - 1, j], d[i, j - 1]]))
        i, j = (i - 1, j - 1) if paso == 0 else (i - 1, j) if paso == 1 else (i, j - 1)
        camino.append((i - 1, j - 1))
    return np.array(camino[::-1])


def subsecuencia(c: np.ndarray, separacion: int, maximo: int = 8) -> list[tuple[int, int, float]]:
    """Dónde aparece la consulta (filas) dentro de la serie (columnas): DTW de subsecuencia con
    pasos (1,1), (2,1), (1,2). Devuelve [(marco inicial, marco final, coste medio)], de mejor a
    peor, separados al menos `separacion` marcos y con coste por debajo del umbral."""
    n, m = c.shape
    d = np.full((n, m), np.inf, dtype=np.float32)
    ini = np.tile(np.arange(m), (n, 1))
    d[0] = c[0]
    for i in range(1, n):
        cand = np.full((3, m), np.inf, dtype=np.float32)
        cand[0, 1:] = d[i - 1, :-1]
        if i >= 2:
            cand[1, 1:] = d[i - 2, :-1]
        cand[2, 2:] = d[i - 1, :-2]
        mejor = np.argmin(cand, axis=0)
        d[i] = c[i] + cand[mejor, np.arange(m)]
        fila_previa = np.where(mejor == 1, max(i - 2, 0), i - 1)
        desplaz = np.where(mejor == 2, 2, 1)
        ini[i] = ini[fila_previa, np.maximum(np.arange(m) - desplaz, 0)]
    curva = d[-1] / n
    umbral = curva.min() + 0.5 * (np.median(curva[np.isfinite(curva)]) - curva.min())
    hallados, curva = [], curva.copy()
    while len(hallados) < maximo and curva.min() <= umbral:
        j = int(np.argmin(curva))
        hallados.append((int(ini[-1, j]), j, float(curva[j])))
        curva[max(0, j - separacion):j + separacion] = np.inf
    return sorted(hallados)


# --- Partitura: tiempo MIDI y rejilla de pulsos ----------------------------------------------

def _vlq(d: bytes, i: int) -> tuple[int, int]:
    v = 0
    while True:
        v, i = (v << 7) | (d[i] & 0x7F), i + 1
        if not d[i - 1] & 0x80:
            return v, i


def mapa_tempo(midi: Path):
    """Función momento (redondas) → segundos del MIDI, con todos sus cambios de tempo."""
    d = midi.read_bytes()
    ppq, pos, cambios = int.from_bytes(d[12:14], "big"), 8 + int.from_bytes(d[4:8], "big"), []
    while pos < len(d):
        tipo, n = d[pos:pos + 4], int.from_bytes(d[pos + 4:pos + 8], "big")
        pista, pos, i, tick, estado = d[pos + 8:pos + 8 + n], pos + 8 + n, 0, 0, 0
        while tipo == b"MTrk" and i < len(pista):
            delta, i = _vlq(pista, i)
            tick, b = tick + delta, pista[i]
            if b == 0xFF:
                meta, (largo, i) = pista[i + 1], _vlq(pista, i + 2)
                if meta == 0x51:
                    cambios.append((tick, int.from_bytes(pista[i:i + 3], "big")))
                i += largo
            elif b in (0xF0, 0xF7):
                largo, i = _vlq(pista, i + 1)
                i += largo
            else:
                if b & 0x80:
                    estado, i = b, i + 1
                i += 1 if estado & 0xF0 in (0xC0, 0xD0) else 2
    ticks, us = zip(*sorted(dict(sorted(cambios) or [(0, 500000)]).items()))
    ticks, us = np.array(ticks, float), np.array(us, float)
    if ticks[0] > 0:
        ticks, us = np.r_[0, ticks], np.r_[500000, us]
    seg = np.r_[0, np.cumsum(np.diff(ticks) * us[:-1] / ppq / 1e6)]

    def segundos(momento):
        t = np.asarray(momento, float) * 4 * ppq
        k = np.searchsorted(ticks, t, side="right") - 1
        return seg[k] + (t - ticks[k]) * us[k] / ppq / 1e6
    return segundos


def leer_eventos(tsv: Path) -> list[tuple]:
    """(pentagrama, compás, pos, long, momento, tipo, duración) de los eventos sin adorno."""
    vistos = set()
    for linea in tsv.read_text(encoding="utf-8", errors="replace").splitlines():
        c = linea.split("\t")
        if len(c) >= 10 and c[7] == "0" and c[8] in ("nota", "silencio", "multi"):
            dur = float(c[13] if c[8] == "nota" else c[9])
            vistos.add((c[0], int(c[3]), float(c[4]), float(c[5]), round(float(c[6]), 6), c[8], dur))
    return sorted(vistos, key=lambda e: (e[4], e[0]))


def rejilla(eventos: list[tuple], unidad: float):
    """Segmentos de compás [(etiqueta, inicio, fin, longitud)] y pulsos [(momento, etiqueta, n)].
    Un compás partido (casillas, \\partial, measurePosition negativo) da dos segmentos (7a, 7b)."""
    fin = max(e[4] + e[6] for e in eventos)
    limites = {round(t - pos, 6) for _, _, pos, _, t, *_ in eventos}
    limites |= {min(e[4] for e in eventos if e[1] == c) for c in {e[1] for e in eventos}}
    limites = sorted(x for x in limites if min(e[4] for e in eventos) <= x < fin) + [fin]
    segmentos = []
    for a, b in zip(limites, limites[1:]):
        dentro = [e for e in eventos if a <= e[4] < b] or [max((e for e in eventos if e[4] < a), key=lambda e: e[4])]
        c, pos, lc, t = Counter(e[1] for e in dentro).most_common(1)[0][0], *dentro[0][2:5]
        segmentos.append([str(c), a, b, lc, round(t - pos, 6)])
    cuenta = Counter(s[0] for s in segmentos)
    sufijo = defaultdict(int)
    for s in segmentos:
        if cuenta[s[0]] > 1:
            s[0] += "abcdefgh"[sufijo[s[0]]]
            sufijo[s[0][:-1]] += 1
    pulsos = []
    for etiqueta, a, b, lc, barra in segmentos:
        k = np.ceil((a - barra) / unidad - 1e-6)
        while barra + k * unidad < b - 1e-6:
            pulsos.append((barra + k * unidad, etiqueta, int(round(k % round(lc / unidad))) + 1))
            k += 1
    return [tuple(s[:4]) for s in segmentos], pulsos, fin


def frases_por_silencios(eventos, melodia: str, unidad: float):
    """Frases [(inicio, fin)] en momentos: terminan donde la melodía calla (silencio ≥ 1/8 o
    ≥ un pulso). La última termina en el ataque de la nota final (su final no es medible)."""
    mel = [e for e in eventos if e[0] == melodia]
    notas = [e for e in mel if e[5] == "nota"]
    frases, inicio, t_prev = [], notas[0][4], -1.0
    for e in mel:
        if e[5] != "nota" and e[6] >= min(0.125, unidad) - 1e-6 and e[4] > t_prev:
            siguientes = [n[4] for n in notas if n[4] > e[4]]
            if e[4] - inicio >= 4 * unidad and siguientes:
                frases.append((inicio, e[4]))
                inicio = siguientes[0]
            t_prev = e[4] + e[6]
    frases.append((inicio, notas[-1][4]))
    return frases


# --- Medida e informe -------------------------------------------------------------------------

def _tempo(t_rec, a: float, b: float, unidad: float) -> float:
    """Pulsos por minuto entre los momentos a y b de la partitura."""
    return 60 * (b - a) / unidad / max(float(t_rec(b) - t_rec(a)), 1e-6)


def _donde(m: float, pulsos) -> str:
    p = max((p for p in pulsos if p[0] <= m + 1e-6), key=lambda p: p[0])
    return f"c. {p[1]}, pulso {p[2]}" + (f" (+{m - p[0]:.3g})" if m - p[0] > 1e-6 else "")


def _mapa(camino: np.ndarray, ip0: int, ig0: int, segundos):
    """Camino DTW → función momento → segundos de la grabación (media de j para cada i)."""
    cortes = np.flatnonzero(np.diff(camino[:, 0])) + 1
    ts = (np.unique(camino[:, 0]) + ip0) * T_MARCO
    tg = (np.array([g.mean() for g in np.split(camino[:, 1], cortes)]) + ig0) * T_MARCO
    return lambda m: np.interp(segundos(m), ts, tg)


def _tramo_parado(camino: np.ndarray, ig0: int) -> tuple[float, float, str]:
    """El tramo más largo en que una de las dos señales no avanza mientras la otra sí:
    (segundos, dónde empieza en la grabación, cuál se para)."""
    mejor = (0.0, 0.0, "")
    for eje, quien in ((0, "partitura"), (1, "grabación")):
        quieto = np.r_[False, np.diff(camino[:, eje]) == 0, False]
        bordes = np.flatnonzero(np.diff(quieto.astype(int)))
        for a, b in zip(bordes[::2], bordes[1::2]):
            if (b - a) * T_MARCO > mejor[0]:
                mejor = ((b - a) * T_MARCO, (camino[a, 1] + ig0) * T_MARCO, quien)
    return mejor


def alinear(ly: Path, grabacion: Path, pulso: str = "4", salida: Path | None = None,
            melodia: str | None = None, frases_txt: str | None = None, peso_ataques: float = 0.5,
            compases_tema: int = 2) -> Path:
    unidad = (1 / int(pulso.rstrip("."))) * (1.5 if pulso.endswith(".") else 1)
    with tempfile.TemporaryDirectory() as tmp:
        res = compilar(ly, eventos=True, conservar_wav=True, carpeta=Path(tmp))
        if not res.ok or res.midi is None or res.eventos is None:
            sys.exit(f"No se pudo compilar {ly} con MIDI y eventos:\n{res.log[-2000:]}")
        segundos, eventos = mapa_tempo(res.midi), leer_eventos(res.eventos)
        rp = rasgos(decodificar(res.wav or res.mp3))
    x_g = decodificar(grabacion)
    rg = rasgos(x_g)
    (ip0, ip1), (ig0, ig1) = recorte(rp[2]), recorte(rg[2])
    a, b = tuple(r[ip0:ip1] for r in rp[:2]), tuple(r[ig0:ig1] for r in rg[:2])

    # Alineación principal (croma + ataques) y de contraste (solo croma).
    c = coste(a, b, peso_ataques)
    coste_global = float(c.mean())
    camino = dtw(c)
    del c
    coste_camino = float(np.mean(np.sum(a[0][camino[:, 0]] * b[0][camino[:, 1]], axis=1)))
    coste_camino = 1 - coste_camino + peso_ataques * (
        1 - float(np.mean(np.sum(a[1][camino[:, 0]] * b[1][camino[:, 1]], axis=1))))
    t_rec = _mapa(camino, ip0, ig0, segundos)
    t_rec2 = _mapa(dtw(coste(a, b, 0.0)), ip0, ig0, segundos)
    parado = _tramo_parado(camino, ig0)

    segmentos, pulsos, fin = rejilla(eventos, unidad)
    if melodia is None:
        pentagramas = list(dict.fromkeys(e[0] for e in eventos))
        melodia = next((p for p in pentagramas if not p.startswith("piano")), pentagramas[0])
    # Lo medible acaba en el ataque de la última nota de la melodía (su final no se oye).
    fin_medible = max(e[4] for e in eventos if e[0] == melodia and e[5] == "nota")
    medibles = [p for p in pulsos if p[0] + unidad <= fin_medible + 1e-6]
    tempos_pulso = np.array([_tempo(t_rec, p[0], p[0] + unidad, unidad) for p in medibles])
    inicio = pulsos[0][0]
    media = _tempo(t_rec, inicio, fin_medible, unidad)
    momentos = np.array([p[0] for p in medibles] + [fin_medible])
    dif = np.abs(t_rec(momentos) - t_rec2(momentos))
    ataques = np.array(sorted({e[4] for e in eventos if e[5] == "nota" and inicio <= e[4] <= fin_medible}))
    desfase, pico = comprobar_ataques(x_g, t_rec(ataques))

    if frases_txt:
        ini_de, fin_de = {s[0]: s[1] for s in segmentos}, {s[0]: s[2] for s in segmentos}
        frases = [(ini_de[x.split("-")[0]], min(fin_de[x.split("-")[1]], fin_medible))
                  for x in frases_txt.split(",")]
    else:
        frases = frases_por_silencios(eventos, melodia, unidad)

    # Repeticiones: ¿cuántas veces suena el comienzo en la partitura y en la grabación? La
    # grabación se busca a sí misma (mismo timbre): es independiente de la alineación.
    largo_tema = min(compases_tema * segmentos[0][3], fin_medible - inicio)
    q0, q1 = (int(round(float(segundos(m)) / T_MARCO)) for m in (inicio, inicio + largo_tema))
    tema = tuple(r[q0:q1] for r in rp[:2])
    en_partitura = subsecuencia(coste(tema, rp[:2], 0.0), int(0.75 * (q1 - q0)))
    # En la grabación: primero se busca el tema de la partitura (otro timbre) y, con su mejor
    # aparición, la grabación se busca a sí misma. No depende de la alineación completa.
    _, g0, g1 = min((h[2], h[0], h[1]) for h in subsecuencia(coste(tema, rg[:2], 0.0), int(0.6 * (q1 - q0))))
    en_grabacion = subsecuencia(coste(tuple(r[g0:g1] for r in rg[:2]), rg[:2], 0.0), int(0.75 * (g1 - g0)))
    rejilla_m = np.linspace(0, fin, 4000)
    momento_de = lambda s: float(np.interp(s, segundos(rejilla_m), rejilla_m))  # noqa: E731

    compases = []                                   # (etiqueta, inicio, fin medible, tempo)
    for et, s0, s1, _ in segmentos:
        if min(s1, fin_medible) - s0 >= unidad - 1e-6:
            compases.append((et, s0, min(s1, fin_medible), _tempo(t_rec, s0, min(s1, fin_medible), unidad)))
    vals = np.array([x[3] for x in compases])
    mediana = float(np.median(vals))

    # --- Markdown ---
    n_p, n_g = len(en_partitura), len(en_grabacion)
    aviso = ("" if n_g == n_p else " **La grabación toca más veces el comienzo que la partitura: "
             "repite lo que la partitura no repite. Alinea una versión con `\\unfoldRepeats`; esta "
             "alineación no es fiable.**" if n_g > n_p else " **La grabación toca menos veces el "
             "comienzo: omite repeticiones de la partitura. Alinea una versión sin ellas; esta "
             "alineación no es fiable.**")
    L = [f"# Tempo real: {grabacion.name}", "",
         f"Partitura: `{ly.name}`. Grabación: `{grabacion.name}` ({len(x_g) / SR:.1f} s; suena de "
         f"{ig0 * T_MARCO:.1f} a {ig1 * T_MARCO:.1f} s). Pulso: {pulso} (tempos en pulsos por minuto; "
         "`\\tempoOculto`, en negras).", "", "## Resumen", "",
         f"- Tempo medio: **{media:.1f}** (mediana por compás {mediana:.1f}); tempo del MIDI al "
         f"empezar: {_tempo(segundos, inicio, inicio + unidad, unidad):.1f}.",
         f"- Variabilidad: desviación típica {100 * tempos_pulso.std() / tempos_pulso.mean():.0f} % por "
         f"pulso y {100 * vals.std() / vals.mean():.0f} % por compás; compases de {vals.min():.1f} a {vals.max():.1f}.",
         f"- Duración hasta la nota final: {float(t_rec(fin_medible) - t_rec(inicio)):.1f} s en la grabación, "
         f"{float(segundos(fin_medible) - segundos(inicio)):.1f} s en el MIDI.",
         f"- Repeticiones: el comienzo ({compases_tema} compases) suena {n_p} veces en la partitura y "
         f"{n_g} en la grabación.{aviso}"]
    if parado[0] > 5:
        L.append(f"- **Alineación dudosa: la {parado[2]} se queda parada {parado[0]:.0f} s (desde el s "
                 f"{parado[1]:.0f} de la grabación). ¿Faltan o sobran repeticiones o compases?**")
    filas, ratios = [], []
    for k, (f0, f1) in enumerate(frases, 1):
        c0 = max(f0, f1 - 2 * unidad)
        resto = _tempo(t_rec, f0, c0, unidad) if c0 - f0 >= unidad - 1e-6 else float("nan")
        cad = _tempo(t_rec, c0, f1, unidad)
        ratios.append(cad / resto)
        filas.append(f"| {k} | {_donde(f0, pulsos)} → {_donde(f1, pulsos)} | {_tempo(t_rec, f0, f1, unidad):.1f} "
                     f"| {resto:.1f} | {cad:.1f} | {cad / resto:.2f} | {cad / media:.2f} |")
    validos = [r for r in ratios if r == r]
    if validos:
        L.append(f"- Cadencias: en los 2 últimos pulsos de cada frase el tempo baja, de media, al "
                 f"**{100 * np.mean(validos):.0f} %** del resto de la frase (extremos {100 * min(validos):.0f}–"
                 f"{100 * max(validos):.0f} %).")
    L += ["", "## Fiabilidad de la alineación", "",
          f"- Coste medio en el camino {coste_camino:.3f} frente a {coste_global:.3f} en toda la matriz "
          f"(cociente {coste_camino / coste_global:.2f}; por encima de ~0,7, desconfía).",
          f"- Tramo más largo en que solo avanza una señal: {parado[0]:.1f} s (se para la {parado[2]}, "
          f"desde el s {parado[1]:.1f} de la grabación; más de 3–4 s suele ser un error o un calderón larguísimo).",
          f"- Contraste con una alineación solo de croma: diferencia mediana {1000 * np.median(dif):.0f} ms, "
          f"percentil 95 {1000 * np.percentile(dif, 95):.0f} ms, máxima {1000 * dif.max():.0f} ms "
          f"(en {_donde(momentos[np.argmax(dif)], pulsos)}).",
          f"- Ataques (comprobación independiente): los {len(ataques)} ataques de la partitura, llevados a "
          f"la grabación, caen sobre picos de flujo espectral con un desfase óptimo de {1000 * desfase:+.0f} ms "
          f"(pico/fondo {pico:.1f}; bien si el desfase es de pocas decenas de ms y el cociente pasa de ~2).",
          "- Apariciones del comienzo en la partitura, llevadas a la grabación por la alineación, frente a "
          "las que halla la grabación comparándose consigo misma:", "",
          "| Aparición en la partitura | Su centro, por la alineación (s) | Por autosimilitud (s) | Diferencia (s) |", "|---|---|---|---|"]
    for i0, i1, _ in en_partitura:                 # se compara el centro de cada aparición
        t = float(t_rec(momento_de((i0 + i1) / 2 * T_MARCO)))
        h = min(((g0 + g1) / 2 * T_MARCO for g0, g1, _ in en_grabacion), key=lambda h: abs(h - t))
        L.append(f"| {_donde(round(momento_de(i0 * T_MARCO) * 32) / 32, pulsos)} | {t:.1f} | {h:.1f} | {h - t:+.1f} |")
    L += ["", "## Frases", "", ("Frases dadas" if frases_txt else f"Frases por los silencios de `{melodia}`")
          + "; la cadencia son sus 2 últimos pulsos (la última frase acaba en el ataque de la nota final).", "",
          "| Frase | Desde → hasta | Tempo | Sin cadencia | Cadencia | Cad./resto | Cad./media |",
          "|---|---|---|---|---|---|---|", *filas,
          "", "## Compases", "", "| Compás | Inicio (s) | Tempo | % de la media | Pulsos |", "|---|---|---|---|---|"]
    for et, s0, s1, v in compases:
        ps = " ".join(f"{t:.0f}" for p, t in zip(medibles, tempos_pulso) if s0 - 1e-6 <= p[0] < s1 - 1e-6)
        dudoso = " (dudoso)" if not mediana / 2 < v < 2 * mediana else ""
        L.append(f"| {et} | {float(t_rec(s0)):.2f} | {v:.1f}{dudoso} | {100 * v / media:.0f} | {ps} |")
    L += ["", "## `\\tempoOculto` sugeridos", "",
          "Para la voz `marcas`: uno por compás, o dos si sus mitades difieren más de un 5 %. El",
          "redondeo a negras enteras cambia la duración de cada compás menos de un 2 %. El compás final no",
          "es medible: se repite el valor anterior.", "", "```lilypond"]
    previo = round(media * unidad * 4)
    for et, s0, s1, _ in segmentos:
        dur, s1m = Fraction(s1 - s0).limit_denominator(96), min(s1, fin_medible)
        v = previo if s1m - s0 < unidad - 1e-6 else round(_tempo(t_rec, s0, s1m, 0.25))
        mitad = s0 + float(dur) / 2
        if s1m >= s1 - 1e-6 and float(dur) / 2 >= unidad - 1e-6:
            v1, v2 = round(_tempo(t_rec, s0, mitad, 0.25)), round(_tempo(t_rec, mitad, s1, 0.25))
            if abs(v1 - v2) / v > 0.05:
                L.append(f"\\tempoOculto {v1} s1*{dur / 2} \\tempoOculto {v2} s1*{dur / 2} | % c. {et}")
                previo = v2
                continue
        L.append(f"\\tempoOculto {v} s1*{dur} | % c. {et}")
        previo = v
    L += ["```", ""]

    salida = salida or ly.with_name(f"{ly.stem}.tempo-real.md")
    salida.write_text("\n".join(L), encoding="utf-8")
    datos = {"partitura": str(ly), "grabacion": str(grabacion), "unidad_redondas": unidad,
             "tempo_medio": round(media, 2),
             "pulsos": [{"compas": p[1], "pulso": p[2], "momento": round(float(p[0]), 6),
                         "t_partitura": round(float(segundos(p[0])), 3), "t_grabacion": round(float(t_rec(p[0])), 3),
                         "medible": bool(p[0] < fin_medible + 1e-6)} for p in pulsos],
             "frases": [{"inicio": f0, "fin": f1, "ratio_cadencia": None if r != r else round(r, 3)}
                        for (f0, f1), r in zip(frases, ratios)]}
    salida.with_suffix(".json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    return salida


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")      # consola cp1252 de Windows
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ly", type=Path, help="partitura (.ly); con \\unfoldRepeats si la grabación repite")
    ap.add_argument("grabacion", type=Path, help="grabación (mp3, wav, flac…)")
    ap.add_argument("--pulso", default="4", help="unidad del pulso: 4 = negra, 8 = corchea, 4. = negra con puntillo")
    ap.add_argument("--salida", type=Path, help="informe .md (por defecto <obra>.tempo-real.md junto a la partitura)")
    ap.add_argument("--melodia", help="pentagrama de la melodía (por defecto, el primero que no es de piano)")
    ap.add_argument("--frases", help='frases por compases, ambos incluidos, p. ej. "1-2,3-6" (por defecto, por los silencios)')
    ap.add_argument("--peso-ataques", type=float, default=0.5, help="peso de los ataques en el coste (0 = solo croma)")
    ap.add_argument("--compases-tema", type=int, default=2, help="compases del comienzo que se buscan (repeticiones)")
    args = ap.parse_args(argv)
    salida = alinear(args.ly.resolve(), args.grabacion.resolve(), args.pulso, args.salida, args.melodia,
                     args.frases, args.peso_ataques, args.compases_tema)
    print(f"Informe: {salida}\nMapa de pulsos: {salida.with_suffix('.json')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
