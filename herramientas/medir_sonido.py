"""Medidas objetivas del sonido (Claude no oye): sonoridad, rango, cresta, picos, equilibrio de la
melodía frente al piano y brillo del p frente al f de la cuerda.

    python herramientas/medir_sonido.py obras/<obra>/<obra>.ly [--mp3 a.mp3 b.mp3] [--cadena sala|antigua]

- Generales, de cada MP3 dado (por defecto, los de salida/<obra>/): LUFS integrados, LRA, pico
  verdadero, pico de muestra, muestras recortadas (|x| ≥ 0,999) y cresta (pico − RMS, dB).
- Por pistas, del MIDI interpretado (salida/<obra>/<obra>.interpretado.mid), con la cadena dada:
  - «sala» (la de ahora): cada instrumento renderizado y mezclado solo, con su panorama, su
    ecualización y su parte de sala (la mezcla es lineal: la suma es la obra); la cuerda con sfizz
    si está («sala-fluidsynth»: con FluidSynth);
  - «antigua»: cada instrumento solo en FluidSynth, con su reverberación (como antes del 14-12-2026).
  - **Melodía − piano**: sonoridad momentánea (ponderación K, 400 ms) cada 0,5 s; mediana de cuerda −
    piano en los tramos en que, según el plan, la melodía es de la cuerda y suenan los dos, y por
    tercios (suave, medio, fuerte) de la sonoridad de la suma (como en la sección 6.5 del informe).
  - **Brillo**: centroide espectral (100 Hz–12 kHz) de las notas de la cuerda de 0,3 s o más, en la
    pista seca, para el p (velocidad ≤ 70) y el f (≥ 88). Se comparan por altura (misma nota MIDI),
    para que no influya el registro.
- Si está su entorno (`tools/audiobox/venv`), los cuatro ejes de Audiobox Aesthetics de cada MP3
  (`medir_audiobox.py`; PQ es la calidad de producción).
"""

from __future__ import annotations

import argparse
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

SR = 48000


def decodificar(audio: Path, sr: int = SR) -> np.ndarray:
    """Audio → estéreo float32 (n, 2), por tubería."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2)


def _biquad(x: np.ndarray, b, a) -> np.ndarray:
    from scipy.signal import lfilter
    return lfilter(b, a, x, axis=0)


def ponderar_k(x: np.ndarray) -> np.ndarray:
    """Filtro K de la ITU-R BS.1770 (coeficientes a 48 kHz)."""
    y = _biquad(x, [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585])
    return _biquad(y, [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621])


def momentanea(x: np.ndarray, paso: float = 0.5, ventana: float = 0.4) -> np.ndarray:
    """Sonoridad momentánea (LUFS) cada `paso` s, centrada en t = k·paso."""
    y = ponderar_k(x.astype(np.float64)) ** 2
    acum = np.concatenate([np.zeros((1, y.shape[1])), np.cumsum(y, axis=0)])
    n = int(ventana * SR)
    res = []
    for k in range(int(len(x) / SR / paso) + 1):
        c = int(k * paso * SR)
        a, b = max(0, c - n // 2), min(len(x), c + n // 2)
        if b <= a:
            res.append(-120.0)
            continue
        ms = (acum[b] - acum[a]) / (b - a)
        res.append(-0.691 + 10 * np.log10(max(1e-12, float(ms.sum()))))
    return np.array(res)


def generales(audio: Path) -> dict:
    import shutil

    from herramientas.mezcla import medir
    m = medir(shutil.which("ffmpeg"), audio)
    x = decodificar(audio)
    pico = float(np.abs(x).max())
    rms = float(np.sqrt(np.mean(x.astype(np.float64) ** 2)))
    m.update({"pico_muestra_dbfs": round(float(20 * np.log10(max(pico, 1e-9))), 2),
              "recortadas": int(np.sum(np.abs(x) >= 0.999)),
              "cresta_db": round(float(20 * np.log10(max(pico, 1e-9) / max(rms, 1e-9))), 1),
              "duracion_s": round(len(x) / SR, 1)})
    return m


# --------------------------------------------------------------------------- pistas

def pistas_sala(midi: Path, carpeta: Path, cuerda_sfz: bool = True, plan: dict | None = None) -> dict[str, tuple[Path, Path]]:
    """Por instrumento: (pista seca, contribución a la mezcla en sala), con la cadena actual."""
    import shutil

    from herramientas import mezcla
    from herramientas.compilar import _renderizar
    import json
    _renderizar(midi, carpeta / "obra", False, carpeta_pistas=carpeta / "secas", cuerda_sfz=cuerda_sfz, plan=plan)
    puestos = json.loads((carpeta / "secas" / "puestos.json").read_text(encoding="utf-8"))
    res = {}
    for clave, pu in puestos.items():
        pu.pop("motor", None)
        seca = carpeta / "secas" / f"{clave}.wav"
        sola = carpeta / f"{clave}.sala.wav"
        mezcla.mezclar(shutil.which("ffmpeg"), [mezcla.PistaMezcla(seca, clave, mezcla.Puesto(**pu))], sola)
        res[clave] = (seca, sola)
    return res


def pistas_antiguas(midi: Path, carpeta: Path) -> dict[str, tuple[Path, Path]]:
    """Por instrumento, la cadena de antes: FluidSynth con su reverberación (seca = con sala)."""
    from herramientas import mezcla
    from herramientas.compilar import _cmd_fluidsynth, _ejecutar_en_paralelo
    from herramientas.soundfonts import GENERALUSER, Pila, pila_sonido, preparar_midi
    pila = pila_sonido()
    grupos = mezcla.separar_pistas(midi.read_bytes())
    cmds, res = [], {}
    for g in grupos:
        prep = preparar_midi(g.datos, pila)
        fuentes = {pila.mapa[p].sf2 for p in g.programas if p in pila.mapa}
        sub = Pila([GENERALUSER] + [f for f in pila.fuentes[1:] if f in fuentes], pila.mapa)
        (carpeta / f"{g.clave}.mid").write_bytes(prep.datos)
        w = carpeta / f"{g.clave}.antigua.wav"
        cmds.append(_cmd_fluidsynth(sub, carpeta / f"{g.clave}.mid", w, carpeta / f"{g.clave}.txt",
                                    pila.frecuencia, sin_reverb=False))
        res[g.clave] = (w, w)
    _ejecutar_en_paralelo(cmds)
    return res


def _tramos_melodia_cuerda(midi_ruta: Path, plan: dict | None, n: int, paso: float) -> np.ndarray:
    """Máscara de los instantes (cada `paso` s) en que la melodía, según el plan, es de la cuerda."""
    from herramientas.interpretar import MapaTempo, construir_compases, leer_midi
    if not plan:
        return np.ones(n, dtype=bool)
    midi = leer_midi(midi_ruta)
    mapa = MapaTempo.de_midi(midi)
    fin = max((e.tick for p in midi.pistas for e in p), default=0)
    compases = construir_compases(midi, None, fin)
    de_cuerda = {}
    for s in plan.get("secciones", []):
        mel = s.get("melodia")
        mel = (mel[0] if isinstance(mel, list) and mel else mel) or ""
        for c in range(int(s.get("inicio", 1)), int(s.get("fin", 1)) + 1):
            de_cuerda[c] = not str(mel).lower().startswith("piano")
    inis = [mapa.segundos(c.ini) for c in compases]
    import bisect
    mascara = np.zeros(n, dtype=bool)
    for k in range(n):
        i = max(0, bisect.bisect_right(inis, k * paso) - 1)
        mascara[k] = de_cuerda.get(compases[i].numero, True) if compases else True
    return mascara


def melodia_menos_piano(cuerda: Path, piano: Path, midi: Path, plan: dict | None) -> dict:
    a, b = decodificar(cuerda), decodificar(piano)
    n = max(len(a), len(b))
    a = np.pad(a, ((0, n - len(a)), (0, 0)))
    b = np.pad(b, ((0, n - len(b)), (0, 0)))
    la, lb, lm = momentanea(a), momentanea(b), momentanea(a + b)
    mask = (la > -50) & (lb > -50) & _tramos_melodia_cuerda(midi, plan, len(la), 0.5)
    d, m = (la - lb)[mask], lm[mask]
    if not len(d):
        return {}
    t1, t2 = np.percentile(m, [33.3, 66.7])
    tercio = lambda sel: round(float(np.median(d[sel])), 1) if sel.any() else None  # noqa: E731
    return {"mediana_db": round(float(np.median(d)), 1), "suave": tercio(m <= t1),
            "medio": tercio((m > t1) & (m <= t2)), "fuerte": tercio(m > t2), "tramos": int(len(d))}


def brillo_p_f(seca: Path, midi_ruta: Path, clave: str) -> dict:
    """Centroide espectral de las notas largas de la cuerda en p y en f, por altura."""
    from herramientas import mezcla
    from herramientas.interpretar import MapaTempo, leer_midi
    x = decodificar(seca).mean(axis=1)
    midi = leer_midi(midi_ruta)
    mapa = MapaTempo.de_midi(midi)
    grupo = next(g for g in mezcla.separar_pistas(midi_ruta.read_bytes()) if g.clave == clave)
    notas = []
    for i in grupo.pistas:
        abiertas = {}
        for e in sorted(midi.pistas[i], key=lambda e: e.tick):
            if e.es_nota_on:
                abiertas[e.datos[1]] = (e.tick, e.datos[2])
            elif e.es_nota_off and e.datos[1] in abiertas:
                t0, v = abiertas.pop(e.datos[1])
                notas.append((mapa.segundos(t0), mapa.segundos(e.tick), e.datos[1], v))
    # Solo las notas solas (sin otra nota que empiece dentro de su ventana): dobles cuerdas fuera.
    notas.sort()
    medidas: dict[int, dict[str, list[float]]] = {}
    for k, (on, off, h, v) in enumerate(notas):
        if off - on < 0.3 or not (v <= 70 or v >= 88):
            continue
        a, b = on + 0.08, min(off, on + 0.6)
        cerca = notas[max(0, k - 4):k] + notas[k + 1:k + 5]
        if any(on - 0.02 < o2 < b for o2, _, _, _ in cerca):
            continue
        seg = x[int(a * SR):int(b * SR)]
        if len(seg) < 2048:
            continue
        esp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2
        f = np.fft.rfftfreq(len(seg), 1 / SR)
        sel = (f >= 100) & (f <= 12000)
        c = float((f[sel] * esp[sel]).sum() / max(1e-12, esp[sel].sum()))
        medidas.setdefault(h, {"p": [], "f": []})["p" if v <= 70 else "f"].append(c)
    pares = [(statistics.median(m["p"]), statistics.median(m["f"])) for m in medidas.values() if m["p"] and m["f"]]
    todas_p = [c for m in medidas.values() for c in m["p"]]
    todas_f = [c for m in medidas.values() for c in m["f"]]
    res = {"notas_p": len(todas_p), "notas_f": len(todas_f), "alturas_comunes": len(pares)}
    if todas_p and todas_f:
        res.update({"centroide_p_hz": round(statistics.median(todas_p)), "centroide_f_hz": round(statistics.median(todas_f))})
    if pares:
        res["p_menos_f_misma_altura_hz"] = round(statistics.median(p - f for p, f in pares))
        res["p_sobre_f_misma_altura"] = round(statistics.median(p / f for p, f in pares), 3)
    return res


def medir_pistas(midi: Path, plan: dict | None, cadena: str) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        if cadena == "antigua":
            pistas = pistas_antiguas(midi, tmp)
        else:
            pistas = pistas_sala(midi, tmp, cuerda_sfz=cadena == "sala", plan=plan)
        cuerdas = [k for k in pistas if k != "piano"]
        res: dict = {"cadena": cadena}
        for k in cuerdas:
            if "piano" in pistas:
                res[f"{k}_menos_piano"] = melodia_menos_piano(pistas[k][1], pistas["piano"][1], midi, plan)
            res[f"{k}_brillo"] = brillo_p_f(pistas[k][0], midi, k)
        return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ly", type=Path)
    ap.add_argument("--mp3", type=Path, nargs="*", help="MP3 que medir (por defecto, los de salida/<obra>/)")
    ap.add_argument("--midi", type=Path, help="MIDI para las pistas (por defecto, el interpretado)")
    ap.add_argument("--cadena", choices=("sala", "sala-fluidsynth", "antigua", "ninguna"), default="sala",
                    help="sala: la de ahora (cuerda con sfizz si está); sala-fluidsynth: la sala con la cuerda de "
                         "FluidSynth (fase A); antigua: FluidSynth con su reverberación")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    from herramientas.compilar import carpeta_salida, plan_de
    carpeta = carpeta_salida(args.ly)
    mp3s = args.mp3 if args.mp3 is not None else sorted(carpeta.glob(f"{args.ly.stem}*.mp3"))
    for m in mp3s:
        print(f"{m.name}: {generales(m)}")
    from herramientas import medir_audiobox
    if mp3s and medir_audiobox.disponible():           # PQ, PC, CE, CU (docs/investigacion/audiobox.md)
        for f in medir_audiobox.medir(mp3s):
            print(f"{Path(f['audio']).name}: audiobox PQ {f['PQ']:.2f} ({medir_audiobox.veredicto(f['PQ'])}), "
                  f"PC {f['PC']:.2f}, CE {f['CE']:.2f}, CU {f['CU']:.2f}")
    if args.cadena != "ninguna":
        import tomllib
        plan_ruta = plan_de(args.ly)
        plan = tomllib.loads(plan_ruta.read_text(encoding="utf-8")) if plan_ruta else None
        midi = args.midi or carpeta / f"{args.ly.stem}.interpretado.mid"
        print(f"pistas de {midi.name}: {medir_pistas(midi, plan, args.cadena)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
