"""Sala y mezcla: cada instrumento en su pista, escenario, ecualización suave, reverberación por
convolución con la respuesta al impulso de una sala real y limitador de pico verdadero.

Lo que hace (docs/investigacion/interpretacion-y-sonido.md, secciones 8.3, 8.4 y 9):
- `preparar_ir`: la respuesta al impulso B-format de la Jack Lyons Concert Hall (OpenAIR, CC BY
  4.0) → estéreo a 48 kHz con dos cardioides virtuales a ±50°, sin el silencio inicial ni el sonido
  directo (lo pone la pista seca), con la cola acortada a T30 ≈ 1,6 s y energía unidad por canal.
  Se hace una vez: `python -I herramientas/mezcla.py preparar-ir`.
- `grafo_mezcla`: el grafo de ffmpeg. Cada pista seca va con su ecualización, panorama y anchura;
  un envío por pista (con su *predelay* y su nivel) alimenta un único `afir` (bus de envío); la
  vuelta de la sala se suma a las secas. Como la IR tiene energía 1, el envío en dB es la relación
  entre sala y directo de cada instrumento (el piano, 3 dB más: más lejos); se informa su C80.
- `normalizar`: ganancia lineal a −18 LUFS y limitador sobremuestreado a 192 kHz, con techo de
  −1,5 dBTP (como mucho LIMITE_MAX_DB de reducción; si hiciera falta más, la obra queda más baja).

`compilar.py` lo usa por defecto si existe la respuesta al impulso preparada (`IR_ESTEREO`); si no,
se queda con el render de siempre (FluidSynth con su reverberación) y avisa.
"""

from __future__ import annotations

import json
import math
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

if str(Path(__file__).resolve().parent.parent) not in __import__("sys").path:   # python -I herramientas/<este>.py
    __import__("sys").path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas.soundfonts import CREDITOS  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
TOOLS = RAIZ / "tools"
IR_ORIGEN = TOOLS / "descargas" / "ir" / "rir_jack_lyons_lp2_96k.wav"
IR_ESTEREO = TOOLS / "ir" / "jack_lyons_lp2_estereo_48k.wav"
IR_DATOS = IR_ESTEREO.with_suffix(".json")          # perfil de energía de la IR (para el C80)
FRECUENCIA = 48000

CREDITO_IR = CREDITOS["sala"]            # el texto, en soundfonts.CREDITOS

# --------------------------------------------------------------------------- respuesta al impulso

T60_OBJETIVO = 1.6          # s, en medios: sala de cámara (Beranek 2004: 1,4–1,8 s)
LARGO_IR = 3.0              # s
QUITAR_DIRECTO_MS = 2.5     # desde el pico del directo
FUNDIDO_MS = 2.0


def preparar_ir(origen: Path = IR_ORIGEN, destino: Path = IR_ESTEREO) -> dict:
    """B-format (W, X, Y, Z; FuMa, W a −3 dB) → estéreo preparado. Devuelve sus medidas.

    Orden de los canales comprobado en el fichero (el Read Me no lo dice): en el sonido directo
    (100–3000 Hz) el vector principal es [0,85; 1; −0,16; −0,13]: c0 y c1 en fase y dominantes
    (W y X, la fuente está delante), c2 y c3 casi nulos (Y y Z). c0 tiene el suelo de ruido más
    bajo (−78 dBFS, frente a −71 de c2 y c3, que salen de diferencias de cápsulas)."""
    import wave

    import numpy as np
    from scipy.signal import resample_poly

    with wave.open(str(origen), "rb") as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        if ch != 4 or w.getsampwidth() != 2:
            raise ValueError(f"{origen.name}: se esperaba B-format de 4 canales y 16 bits")
        x = np.frombuffer(w.readframes(n), dtype="<i2").reshape(-1, 4).astype(np.float64) / 32768
    W, X, Y, _ = x.T
    # Dos cardioides virtuales coincidentes a ±50° (sección 8.3).
    L = 0.707 * W + 0.321 * X + 0.383 * Y
    R = 0.707 * W + 0.321 * X - 0.383 * Y
    st = np.stack([L, R], axis=1)
    llegada = int(np.argmax(np.abs(W) > 0.1 * np.abs(W).max()))
    pico = llegada + int(np.argmax(np.abs(W[llegada:llegada + int(0.002 * sr)])))
    medidas = {"llegada_directo_ms": round(llegada / sr * 1000, 2), "pico_directo_ms": round(pico / sr * 1000, 2)}
    st = st[max(0, llegada - int(0.0003 * sr)):]
    # Fuera el directo: ceros hasta 2,5 ms después del pico y un fundido de 2 ms.
    corte = pico - llegada + int(0.0003 * sr) + int(QUITAR_DIRECTO_MS / 1000 * sr)
    fundido = int(FUNDIDO_MS / 1000 * sr)
    env = np.ones(len(st))
    env[:corte] = 0
    env[corte:corte + fundido] = np.sin(np.linspace(0, np.pi / 2, fundido)) ** 2
    st *= env[:, None]
    # Cola: de T30 ≈ 1,8 s en medios a T60_OBJETIVO, con una envolvente exponencial (no un corte).
    t30 = _t30(W[llegada:int(3.4 * sr)], sr, banda=(355, 2830))
    extra_db_s = max(0.0, 60 / T60_OBJETIVO - 60 / t30)
    t = np.arange(len(st)) / sr
    st *= (10 ** (-extra_db_s * t / 20))[:, None]
    st = st[:int(LARGO_IR * sr)]
    fin = int(0.25 * sr)
    st[-fin:] *= np.cos(np.linspace(0, np.pi / 2, fin))[:, None] ** 2
    st = resample_poly(st, FRECUENCIA, sr, axis=0)
    # Ganancia 1 donde está la música: la media de |H(f)|² con peso de ruido rosa (1/f) entre 100 Hz
    # y 8 kHz. Con la energía total a 1 (ruido blanco), la cola grave y media sumaba de más: en la
    # Humoresque, +3,6 dB al violonchelo y +7,6 al piano con un envío de −7 y −4 dB.
    H = np.abs(np.fft.rfft(st, axis=0)) ** 2
    f = np.fft.rfftfreq(len(st), 1 / FRECUENCIA)
    banda = (f >= 100) & (f <= 8000)
    peso = 1 / f[banda]
    st /= math.sqrt(float(np.mean((H[banda] * peso[:, None]).sum(axis=0) / peso.sum())))
    destino.parent.mkdir(parents=True, exist_ok=True)
    _escribir_wav_float(destino, st, FRECUENCIA)
    # Perfil de energía: fracción acumulada de la energía de la IR, cada ms (para el C80).
    e = np.mean(st ** 2, axis=1)
    acum = np.cumsum(e) / e.sum()
    paso = FRECUENCIA // 1000
    perfil = [round(float(acum[min(len(acum) - 1, k * paso)]), 6) for k in range(len(acum) // paso)]
    wq = st[:, 0] + st[:, 1]
    medidas.update({
        "t30_origen_s": round(t30, 2),
        "t30_s": round(_t30(wq, FRECUENCIA, banda=(355, 2830)), 2),
        "t30_bandas_s": {f: round(_t30(wq, FRECUENCIA, banda=(f / 1.414, f * 1.414)), 2)
                         for f in (125, 250, 500, 1000, 2000, 4000)},
        "correlacion_lr_cola": round(float(np.corrcoef(st[4800:72000, 0], st[4800:72000, 1])[0, 1]), 2),
        "pico": round(float(np.abs(st).max()), 3),
        "energia_acumulada_ms": perfil,
    })
    IR_DATOS.write_text(json.dumps(medidas, ensure_ascii=False), encoding="utf-8")
    return medidas


def _t30(s, sr: int, banda: tuple[float, float]) -> float:
    """T30 (s) con la integral de Schroeder, en la banda dada."""
    import numpy as np
    from scipy.signal import butter, sosfiltfilt
    s = sosfiltfilt(butter(3, banda, btype="band", fs=sr, output="sos"), s)
    e = np.cumsum((s ** 2)[::-1])[::-1]
    d = 10 * np.log10(e / e[0] + 1e-30)
    t = np.arange(len(d)) / sr
    t5, t35 = t[np.argmax(d <= -5)], t[np.argmax(d <= -35)]
    return float(2 * (t35 - t5))


def _escribir_wav_float(ruta: Path, x, sr: int) -> None:
    """WAV de coma flotante de 32 bits (formato 3), sin depender de scipy.io."""
    import struct

    import numpy as np
    datos = np.asarray(x, dtype="<f4").tobytes()
    ch = x.shape[1]
    cab = (b"RIFF" + struct.pack("<I", 36 + len(datos)) + b"WAVE" + b"fmt " +
           struct.pack("<IHHIIHH", 16, 3, ch, sr, sr * ch * 4, ch * 4, 32) + b"data" + struct.pack("<I", len(datos)))
    ruta.write_bytes(cab + datos)


def datos_ir() -> dict | None:
    if not (IR_ESTEREO.exists() and IR_DATOS.exists()):
        return None
    try:
        return json.loads(IR_DATOS.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


# --------------------------------------------------------------------------- pistas

@dataclass
class Grupo:
    """Las pistas MIDI de un instrumento (el piano junta sus dos pentagramas)."""
    clave: str                   # «violin», «cello», «piano»… (único)
    tipo: str                    # cuerda | piano | otro
    instrumento: str
    pistas: list[int]
    programas: set[int]
    datos: bytes = b""           # el MIDI con solo este instrumento (y todas las metas: el tempo)


def separar_pistas(datos: bytes) -> list[Grupo]:
    """Un MIDI por instrumento. Las demás pistas se quedan con sus eventos meta (tempo, compás,
    nombres), así que todas las pistas comparten el mismo mapa de tempo y quedan alineadas."""
    import sys
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from herramientas.interpretar import Midi, describir_pistas, leer_midi, midi_a_bytes
    midi = leer_midi(datos)
    grupos: dict[str, Grupo] = {}
    for p in describir_pistas(midi):
        evs = midi.pistas[p.indice]
        if not any(e.es_nota_on for e in evs):
            continue
        progs = {e.datos[1] for e in evs if e.es_canal and e.tipo == 0xC0}
        if p.tipo == "piano":
            clave = "piano"
        else:
            base = (p.nombre or p.instrumento or f"pista{p.indice}").lower().replace(" ", "-")
            clave, k = base, 2
            while clave in grupos:
                clave, k = f"{base}-{k}", k + 1
        g = grupos.setdefault(clave, Grupo(clave, p.tipo, p.instrumento or p.nombre, [], set()))
        g.pistas.append(p.indice)
        g.programas |= progs
    for g in grupos.values():
        nuevo = Midi(midi.formato, midi.division,
                     [list(evs) if i in g.pistas else [e for e in evs if not e.es_canal]
                      for i, evs in enumerate(midi.pistas)])
        g.datos = midi_a_bytes(nuevo)
    return list(grupos.values())


# --------------------------------------------------------------------------- escenario

@dataclass
class Puesto:
    """Dónde y cómo suena una pista en la sala."""
    pan: float = 0.0             # −1 izquierda … +1 derecha (ley de seno y coseno, centro a ganancia 1)
    ancho: float = 1.0           # 1: el estéreo de la muestra; 0: mono
    eq: str = ""                 # filtros de ffmpeg de la pista seca
    envio_db: float = -7.0       # nivel del envío a la sala respecto a la pista seca (con la IR de energía 1,
                                 # es la relación entre sala y directo); más envío = más lejos
    predelay_ms: float = 20.0    # más largo acerca la fuente
    ganancia_db: float = 0.0     # corrección de nivel a mano (además de la igualación de `mezclar`)
    adelanto_ms: float = 0.0     # se quitan estos ms del principio de la pista: compensa el silencio previo de
                                 # las muestras (el Salamander, LATENCIA_SALAMANDER_MS)


# El piano Salamander (FluidSynth) empieza a sonar 10,6–14,4 ms después de la nota (mediana ~13,8 ms; 6 notas,
# umbral −30 dB del pico de cada una): el silencio previo de sus muestras. La cuerda de sfizz, 0–2 ms (hasta
# 11 en algún ataque suave). Se adelanta el piano 13 ms en la mezcla (sección 10 del informe).
LATENCIA_SALAMANDER_MS = 13.0

# Recital: el violinista delante a la izquierda del público; el violonchelista sentado, un poco a
# la izquierda; el piano detrás, a la derecha. Ecualización: solo cortes suaves y justificados
# (sección 8.4): paso alto bajo la nota más grave de cada instrumento.
PUESTOS = {
    "violin": Puesto(pan=-0.2, ancho=0.5, eq="highpass=f=155:poles=2", envio_db=-7, predelay_ms=20),
    "viola": Puesto(pan=-0.1, ancho=0.5, eq="highpass=f=110:poles=2", envio_db=-7, predelay_ms=20),
    "cello": Puesto(pan=-0.15, ancho=0.5, eq="highpass=f=55:poles=2", envio_db=-7, predelay_ms=18),
    "contrabajo": Puesto(pan=0.0, ancho=0.5, eq="highpass=f=35:poles=2", envio_db=-6, predelay_ms=15),
    # El piano: 3 dB más de sala, menos predelay y −1 dB de agudo (profundidad).
    "piano": Puesto(pan=0.1, ancho=0.7, eq="highpass=f=30:poles=2,treble=g=-1:f=8000", envio_db=-4, predelay_ms=10),
    "otro": Puesto(pan=0.0, ancho=0.7, envio_db=-5, predelay_ms=12),
}


def puesto_de(nombre: str, tipo: str, instrumento: str = "") -> Puesto:
    texto = f"{nombre} {instrumento}".lower()
    if tipo == "piano":
        return PUESTOS["piano"]
    for clave, palabras in (("violin", ("violin",)), ("viola", ("viola",)),
                            ("cello", ("cello", "violonchelo")), ("contrabajo", ("contrabass", "contrabajo"))):
        if any(p in texto for p in palabras) and not (clave == "violin" and "violonchelo" in texto):
            return PUESTOS[clave]
    return PUESTOS["otro"]


def puestos_para(grupos: list[Grupo]) -> dict[str, Puesto]:
    """El puesto de cada grupo; si dos comparten instrumento (un cuarteto), se separan 0,25."""
    from dataclasses import replace
    res, usados = {}, {}
    for g in grupos:
        pu = puesto_de(g.clave, g.tipo, g.instrumento)
        k = usados.get(id(pu), 0)
        usados[id(pu)] = k + 1
        res[g.clave] = replace(pu, pan=max(-1.0, min(1.0, pu.pan + 0.25 * k))) if k else pu
    return res


def _pan_ancho(pan: float, ancho: float) -> str:
    """Coeficientes de `pan` de ffmpeg: anchura (L′ = a·L + b·R) y después panorama."""
    a, b = (1 + ancho) / 2, (1 - ancho) / 2
    th = (pan + 1) * math.pi / 4
    gl, gr = math.sqrt(2) * math.cos(th), math.sqrt(2) * math.sin(th)
    return (f"pan=stereo|c0={gl * a:.4f}*c0+{gl * b:.4f}*c1|c1={gr * b:.4f}*c0+{gr * a:.4f}*c1")


def c80_de(envio_db: float, predelay_ms: float, perfil: list[float]) -> float:
    """C80 (dB) del instrumento en la sala virtual: el directo con energía 1 y la IR (energía 1) con
    el envío g y el predelay: C80 = 10·log10((1 + g²·E[0, 80 − pd]) / (g²·E[80 − pd, ∞)))."""
    k = max(0, min(len(perfil) - 1, int(round(80 - predelay_ms))))
    g2 = 10 ** (envio_db / 10)
    return 10 * math.log10((1 + g2 * perfil[k]) / max(1e-9, g2 * (1 - perfil[k])))


@dataclass
class PistaMezcla:
    wav: Path
    nombre: str
    puesto: Puesto


def grafo_mezcla(pistas: list[PistaMezcla], perfil: list[float], *, sala_db: float = 0.0, cola_s: float = 2.5,
                 retorno_eq: str = "highpass=f=60:poles=1") -> tuple[str, list[dict]]:
    """Filtro complejo de ffmpeg. Entradas 0…n−1: las pistas; entrada n: la IR estéreo.
    Salida [mezcla], estéreo a 48 kHz en coma flotante. `sala_db` sube o baja todos los envíos (para
    comparar a ciegas más o menos sala). Devuelve también, por pista, el envío y el C80 resultantes."""
    n = len(pistas)
    partes, envios, secas, info = [], [], [], []
    fmt = f"aformat=sample_fmts=fltp:sample_rates={FRECUENCIA}:channel_layouts=stereo"
    for i, p in enumerate(pistas):
        pu = p.puesto
        cadena = [fmt]
        if pu.adelanto_ms > 0:
            cadena.append(f"atrim=start_sample={round(pu.adelanto_ms * FRECUENCIA / 1000)},asetpts=PTS-STARTPTS")
        if pu.eq:
            cadena.append(pu.eq)
        cadena.append(_pan_ancho(pu.pan, pu.ancho))
        if pu.ganancia_db:
            cadena.append(f"volume={pu.ganancia_db:.2f}dB")
        cadena.append(f"apad=pad_dur={cola_s}")
        partes.append(f"[{i}:a]{','.join(cadena)},asplit=2[s{i}][e{i}]")
        envio = pu.envio_db + sala_db
        pd = max(0, round(pu.predelay_ms * FRECUENCIA / 1000))
        partes.append(f"[e{i}]adelay={pd}S|{pd}S,volume={envio:.2f}dB[ev{i}]")
        envios.append(f"[ev{i}]")
        secas.append(f"[s{i}]")
        info.append({"pista": p.nombre, "envio_db": round(envio, 1),
                     "c80_db": round(c80_de(envio, pu.predelay_ms, perfil), 1),
                     "predelay_ms": pu.predelay_ms, "pan": pu.pan, "ancho": pu.ancho})
    if n > 1:
        partes.append(f"{''.join(envios)}amix=inputs={n}:normalize=0:duration=longest[bus]")
    else:
        partes.append(f"{envios[0]}anull[bus]")
    partes.append(f"[{n}:a]{fmt}[ir]")
    partes.append(f"[bus][ir]afir=gtype=none:irnorm=-1:irfmt=input,{retorno_eq}[sala]")
    partes.append(f"{''.join(secas)}[sala]amix=inputs={n + 1}:normalize=0:duration=longest[mezcla]")
    return ";\n".join(partes), info


def _resumen_ebur128(texto: str) -> float:
    resumen = texto[texto.rfind("Summary:"):]
    m = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", resumen)
    return float(m[1]) if m and m[1] != "-inf" else -70.0


def igualar(ffmpeg: str, pistas: list[PistaMezcla], perfil: list[float], ir: Path = IR_ESTEREO,
            sala_db: float = 0.0) -> list[float]:
    """Corrección (dB) de cada pista para que, ya en su puesto y con su parte de sala, suene con la
    misma sonoridad integrada (EBU R128) que su pista seca. La sala decide la distancia, no el
    volumen: así se conserva el equilibrio que calibra el intérprete (la melodía sobre el piano,
    sección 6.5 del informe). Sin esto, en la Humoresque la melodía perdía 1,7 dB: la anchura
    reducida le quita al violonchelo ~1 dB y la sala le suma 1 dB al piano. La `ganancia_db` del
    puesto (p. ej. la calibración de un SFZ) se suma aparte: no se iguala."""
    from dataclasses import replace
    procs = []
    for p in pistas:
        procs.append(subprocess.Popen([ffmpeg, "-hide_banner", "-nostats", "-i", str(p.wav), "-af", "ebur128",
                                       "-f", "null", "-"], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE))
        sin_ganancia = PistaMezcla(p.wav, p.nombre, replace(p.puesto, ganancia_db=0.0))
        grafo, _ = grafo_mezcla([sin_ganancia], perfil, sala_db=sala_db)
        procs.append(subprocess.Popen([ffmpeg, "-hide_banner", "-nostats", "-i", str(p.wav), "-i", str(ir),
                                       "-filter_complex", grafo + ";[mezcla]ebur128[fin]", "-map", "[fin]",
                                       "-f", "null", "-"], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE))
    medidas = [_resumen_ebur128(pr.communicate()[1].decode("utf-8", "replace")) for pr in procs]
    return [round(seca - procesada, 2) if seca > -69 and procesada > -69 else 0.0
            for seca, procesada in zip(medidas[0::2], medidas[1::2])]


def mezclar(ffmpeg: str, pistas: list[PistaMezcla], salida: Path, ir: Path = IR_ESTEREO,
            sala_db: float = 0.0, igualada: bool = True) -> list[dict]:
    """Mezcla las pistas en un WAV estéreo de coma flotante (sin normalizar). Con `igualada`, cada
    pista conserva su sonoridad (ver `igualar`)."""
    from dataclasses import replace
    datos = datos_ir()
    if datos is None:
        raise FileNotFoundError(f"falta la respuesta al impulso preparada: {ir}")
    perfil = datos["energia_acumulada_ms"]
    correcciones = igualar(ffmpeg, pistas, perfil, ir, sala_db) if igualada else [0.0] * len(pistas)
    pistas = [replace(p, puesto=replace(p.puesto, ganancia_db=p.puesto.ganancia_db + c))
              for p, c in zip(pistas, correcciones)]
    grafo, info = grafo_mezcla(pistas, perfil, sala_db=sala_db)
    for i, c in zip(info, correcciones):
        i["igualacion_db"] = c
    cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error"]
    for p in pistas:
        cmd += ["-i", str(p.wav)]
    cmd += ["-i", str(ir), "-filter_complex", grafo, "-map", "[mezcla]", "-ar", str(FRECUENCIA),
            "-c:a", "pcm_f32le", str(salida)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0 or not salida.exists():
        raise RuntimeError(f"ffmpeg (mezcla): {r.stderr.strip()[-800:]}")
    return info


# --------------------------------------------------------------------------- el solista, delante

SOLISTA_OBJETIVO_DB = 5.0    # melodía de la cuerda − piano en las pistas secas (sonoridad K momentánea, mediana);
                             # en la sala sale ~1 dB menos (la cola del piano rellena): ≈ +4 dB, sección 6.5
SOLISTA_SUBIDA_MAX_DB = 3.0


def equilibrio_solista(cuerda: Path, piano: Path, ganancia_cuerda_db: float, midi: Path,
                       plan: dict | None) -> tuple[float, float | None]:
    """Lo que hay que subir la pista de la cuerda para que, donde el plan le da la melodía y suenan
    los dos, quede al menos SOLISTA_OBJETIVO_DB sobre el piano (mediana de la sonoridad momentánea,
    como en la sección 6.5 del informe). Solo sube, y como mucho SOLISTA_SUBIDA_MAX_DB: es lo que
    hace el ingeniero con el solista de cada obra. Se mide en las pistas secas (la sala conserva la
    sonoridad de cada pista: ver `igualar`). Devuelve (subida en dB, mediana antes)."""
    import numpy as np

    from herramientas.medir_sonido import _tramos_melodia_cuerda, decodificar, momentanea
    a = decodificar(cuerda) * 10 ** (ganancia_cuerda_db / 20)
    b = decodificar(piano)
    n = max(len(a), len(b))
    a = np.pad(a, ((0, n - len(a)), (0, 0)))
    b = np.pad(b, ((0, n - len(b)), (0, 0)))
    la, lb = momentanea(a), momentanea(b)
    mascara = (la > -50) & (lb > -50) & _tramos_melodia_cuerda(midi, plan, len(la), 0.5)
    if mascara.sum() < 10:
        return 0.0, None
    mediana = float(np.median((la - lb)[mascara]))
    return round(min(SOLISTA_SUBIDA_MAX_DB, max(0.0, SOLISTA_OBJETIVO_DB - mediana)), 1), round(mediana, 1)


# --------------------------------------------------------------------------- entrega

OBJETIVO_LUFS = -18.0
PICO_MAX_DBTP = -1.5
LIMITE_MAX_DB = 4.0          # como mucho, 4 dB de reducción en el limitador: la cámara no se aplasta


def medir(ffmpeg: str, audio: Path) -> dict:
    """Sonoridad integrada (LUFS), rango de sonoridad (LRA, LU) y pico verdadero (dBTP) (EBU R128)."""
    r = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", str(audio), "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    resumen = r.stderr[r.stderr.rfind("Summary:"):]

    def num(patron: str) -> float:
        m = re.search(patron, resumen)
        return float(m[1]) if m and m[1] != "-inf" else -70.0
    return {"lufs": num(r"I:\s+(-?[\d.]+|-inf) LUFS"), "lra": num(r"LRA:\s+(-?[\d.]+) LU"),
            "pico_dbtp": num(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS")}


def normalizar(ffmpeg: str, bruto: Path, salida: Path) -> dict:
    """Ganancia lineal hasta −18 LUFS y limitador de pico verdadero (sobremuestreo ×4) a −1,5 dBTP.
    Si para llegar a −18 el limitador tuviera que quitar más de LIMITE_MAX_DB, la ganancia se
    queda corta (la obra, más baja). Escribe un WAV de coma flotante."""
    m = medir(ffmpeg, bruto)
    ganancia = min(OBJETIVO_LUFS - m["lufs"], PICO_MAX_DBTP - m["pico_dbtp"] + LIMITE_MAX_DB)
    techo = 10 ** (PICO_MAX_DBTP / 20)
    filtro = (f"volume={ganancia:.2f}dB,aresample={4 * FRECUENCIA},"
              f"alimiter=limit={techo:.4f}:attack=2:release=80:level=false:latency=true,"
              f"aresample={FRECUENCIA}")
    r = subprocess.run([ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-i", str(bruto), "-af", filtro,
                        "-c:a", "pcm_f32le", str(salida)], capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg (limitador): {r.stderr.strip()[-800:]}")
    final = medir(ffmpeg, salida)
    return {"bruto": m, "ganancia_db": round(ganancia, 2),
            "reduccion_max_db": round(max(0.0, m["pico_dbtp"] + ganancia - PICO_MAX_DBTP), 1), "final": final}


def main(argv: list[str] | None = None) -> int:
    import argparse
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="orden", required=True)
    p = sub.add_parser("preparar-ir", help="B-format de OpenAIR → tools/ir/ (estéreo, 48 kHz)")
    p.add_argument("--origen", type=Path, default=IR_ORIGEN)
    p.add_argument("--destino", type=Path, default=IR_ESTEREO)
    args = ap.parse_args(argv)
    if args.orden == "preparar-ir":
        m = preparar_ir(args.origen, args.destino)
        m.pop("energia_acumulada_ms")
        print(f"== {args.destino}")
        for k, v in m.items():
            print(f"   {k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
