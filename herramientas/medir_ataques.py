# -*- coding: utf-8 -*-
"""Ataques de dos pistas del mismo MIDI, nota a nota: ¿llega una tarde respecto a la otra?

Se ejecuta en el entorno de pedalboard (tiene mido):

    tools/vst/venv/Scripts/python.exe -I herramientas/medir_ataques.py <pista.mid> <referencia.wav> <otra.wav>
    tools/vst/venv/Scripts/python.exe -I herramientas/medir_ataques.py --altura <pista.mid> <pista.wav>

Para cada nota «separada» (sin otra sonando y tras más de 50 ms de silencio en el MIDI), mide en cada pista el
instante en que la envolvente (2 ms) cruza −20 dB y −10 dB del pico de la nota (ventana de −30 a +250 ms). Da la
mediana y los cuartiles de la diferencia (otra − referencia), en JSON, y el `adelanto_ms` recomendado: la mediana
a −10 dB (cuando la nota ya se oye), entre 0 y 30 ms.

Medido el 15-12-2026 (SWAM frente a sfizz): a −20 dB las dos empiezan a la vez (mediana 0 ms en el Nocturno, el
Vals y el Rondó); a −10 dB el arco de SWAM coge cuerpo 50 ms más tarde en el Vals y a la vez en los otros dos. No es
un retraso fijo: es el ataque del arco. Ver docs/investigacion/sonido-opciones-compra.md, §7.4.

Además (§7.9), para el control de calidad de la cuerda:
- **altura** (`altura`): en cada nota que suena sola al menos 120 ms, si el sonido está en la octava escrita, una
  por encima o una por debajo. Puntúa cada candidata c (la escrita, la mitad y el doble) con la media del espectro
  en sus armónicos (k·c) menos la media entre ellos ((k − ½)·c): la octava buena da todos los picos y ningún hueco;
  la de abajo, la mitad de los picos; la de arriba, tantos picos en los huecos como en los armónicos. Lo detecta el
  `Transpose −12` del violonchelo de SWAM (§7.7);
- **mudas** (`mudas`): notas que en la otra pista suenan 25 dB más bajo (respecto a su pico) que en la referencia;
- **deriva** (`deriva_ms_por_min`): la pendiente de la diferencia de ataques a −20 dB a lo largo de la obra; si el
  render acumula redondeos de tempo, se separa de la referencia minuto a minuto.
"""
from __future__ import annotations

import json
import sys

import mido
import numpy as np
from pedalboard.io import AudioFile

TOPE_MS = 30


def notas_separadas(ruta: str) -> list[float]:
    t, ons, sonando, fin_ant = 0.0, [], 0, -1.0
    for m in mido.MidiFile(ruta, clip=True):
        t += m.time
        if m.type == "note_on" and m.velocity > 0:
            if sonando == 0 and t - fin_ant > 0.05:
                ons.append(t)
            sonando += 1
        elif m.type == "note_off" or (m.type == "note_on" and m.velocity == 0):
            sonando = max(0, sonando - 1)
            if sonando == 0:
                fin_ant = t
    return ons


def notas(ruta: str) -> list[tuple[float, float, int]]:
    """(inicio, fin, altura MIDI) de cada nota, en segundos, con el tempo aplicado."""
    t, abiertas, out = 0.0, {}, []
    for m in mido.MidiFile(ruta, clip=True):
        t += m.time
        if m.type == "note_on" and m.velocity > 0:
            abiertas.setdefault((m.channel, m.note), []).append(t)
        elif m.type == "note_off" or (m.type == "note_on" and m.velocity == 0):
            pila = abiertas.get((m.channel, m.note))
            if pila:
                out.append((pila.pop(0), t, m.note))
    return sorted(out)


def _leer(ruta: str) -> tuple[np.ndarray, int]:
    with AudioFile(ruta) as a:
        return a.read(a.frames).mean(axis=0), a.samplerate


def altura(ruta_mid: str, ruta_wav: str, minimo: float = 0.12) -> dict:
    """Octava de cada nota que suena sola: cuántas en la escrita (0), una por debajo (−1) y una por encima (+1)."""
    x, sr = _leer(ruta_wav)
    ns = notas(ruta_mid)
    cuenta = {-1: 0, 0: 0, 1: 0}
    n_fft = 1 << 16
    for i, (on, off, nota) in enumerate(ns):
        ini, fin = on + 0.08, off - 0.02
        for j, (on2, off2, _) in enumerate(ns):        # solo el tramo en que no suena otra nota
            if j != i and on2 < fin and off2 > ini:
                if on2 <= ini:
                    ini = max(ini, off2 + 0.03)
                else:
                    fin = min(fin, on2)
        if fin - ini < minimo or int(fin * sr) > len(x):
            continue
        seg = x[int(ini * sr):int(min(fin, ini + 0.4) * sr)]
        if np.sqrt(np.mean(seg ** 2)) < 1e-5:
            continue
        esp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), n_fft))
        df = sr / n_fft

        def s(f: float) -> float:
            a, b = int(f * 0.97 / df), int(f * 1.03 / df) + 1
            return float(esp[a:b].max()) if b < len(esp) else 0.0
        f0 = 440.0 * 2 ** ((nota - 69) / 12)
        puntos = {}
        for o in (-1, 0, 1):
            c = f0 * 2.0 ** o
            ks = [k for k in range(1, 13) if k * c <= min(5000.0, sr / 2 - 100)]
            if len(ks) < 3:
                ks = [1, 2, 3] if 3 * c < sr / 2 - 100 else [1]
            puntos[o] = np.mean([s(k * c) for k in ks]) - np.mean([s((k - 0.5) * c) for k in ks])
        cuenta[max(puntos, key=puntos.get)] += 1
    n = sum(cuenta.values())
    return {"medidas": n, "en_su_octava": round(cuenta[0] / n, 3) if n else None,
            "octava_abajo": round(cuenta[-1] / n, 3) if n else None,
            "octava_arriba": round(cuenta[1] / n, 3) if n else None}


def mudas(ruta_mid: str, ea: np.ndarray, eb: np.ndarray, paso: float = 0.002, margen_db: float = 25.0) -> dict:
    """Notas que en la otra pista (eb) suenan `margen_db` más bajo que en la referencia (ea), cada una respecto a su
    pico: la nota que el plugin se come."""
    pa, pb = ea.max(), eb.max()
    total, malas = 0, []
    for on, off, nota in notas(ruta_mid):
        i0, i1 = int(on / paso), int(min(off, on + 0.4) / paso) + 1
        if i1 > min(len(ea), len(eb)) or i1 - i0 < 5:
            continue
        a, b = ea[i0:i1].max() - pa, eb[i0:i1].max() - pb
        if a < -40:                       # la referencia tampoco la hace oír: no cuenta
            continue
        total += 1
        if b < a - margen_db:
            malas.append(round(on, 2))
    return {"notas": total, "mudas": len(malas), "fraccion": round(len(malas) / total, 3) if total else None,
            "primeras_s": malas[:8]}


def deriva(d: np.ndarray, ons_validos: list[float]) -> float | None:
    """Pendiente (ms por minuto) de la diferencia de ataques a lo largo de la obra."""
    if len(d) < 8:
        return None
    t = np.array(ons_validos) / 60.0
    return round(float(np.polyfit(t, d, 1)[0]), 2)


def envolvente(ruta: str, paso: float = 0.002) -> np.ndarray:
    with AudioFile(ruta) as a:
        x = a.read(a.frames).mean(axis=0)
        sr = a.samplerate
    w = int(sr * paso)
    k = len(x) // w
    return 20 * np.log10(np.sqrt((x[:k * w].reshape(k, w) ** 2).mean(axis=1)) + 1e-9)


def diferencias(ons: list[float], ea: np.ndarray, eb: np.ndarray, bajo_pico_db: float, paso: float = 0.002,
                usados: list[float] | None = None) -> np.ndarray:
    out = []
    for o in ons:
        i0, i1 = int((o - 0.03) / paso), int((o + 0.25) / paso)
        if i0 < 0 or i1 >= min(len(ea), len(eb)):
            continue
        if usados is not None:
            usados.append(o)
        t = []
        for e in (ea, eb):
            seg = e[i0:i1]
            t.append((i0 + int(np.argmax(seg > seg.max() - bajo_pico_db))) * paso)
        out.append(1000 * (t[1] - t[0]))
    return np.array(out)


def main(argv: list[str]) -> int:
    if argv[1] == "--altura":
        print(json.dumps(altura(argv[2], argv[3]), ensure_ascii=False))
        return 0
    mid, ref, otra = argv[1:4]
    ons = notas_separadas(mid)
    ea, eb = envolvente(ref), envolvente(otra)
    res = {"notas": len(ons)}
    usados: list[float] = []
    d20 = diferencias(ons, ea, eb, 20, usados=usados)
    res["deriva_ms_por_min"] = deriva(d20, usados)
    res["altura"] = altura(mid, otra)
    res["mudas"] = mudas(mid, ea, eb)
    for u in (20, 10):
        d = diferencias(ons, ea, eb, u)
        res[f"a_{u}db"] = ({"medidas": len(d), "mediana_ms": round(float(np.median(d)), 1),
                            "cuartiles_ms": [round(float(np.percentile(d, q)), 1) for q in (25, 75)]}
                           if len(d) else None)
    med = res["a_10db"]["mediana_ms"] if res["a_10db"] else 0.0
    res["adelanto_ms"] = int(round(min(TOPE_MS, max(0.0, med))))
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
