"""Compilación de partituras LilyPond: PDF, PNG, MIDI, eventos y audio.

Cada obra se compila en su propia carpeta: salida/<nombre>/

Uso desde la línea de comandos (ver también build.py en la raíz):
    python herramientas/compilar.py partituras/x.ly [--png] [--eventos] [--sin-audio] [--wav]
                                    [--interpretar | --sin-interpretar] [--sin-sala] [--sala-db N] [--sin-sfz]

Audio: si existe la respuesta al impulso preparada (tools/ir/, ver herramientas/mezcla.py), cada
instrumento se renderiza en su pista y se mezcla en una sala por convolución, con escenario,
ecualización suave y limitador (por defecto). Si falta, o con --sin-sala, todo va en un FluidSynth
con su reverberación, como antes. En la sala, el violín y el violonchelo suenan con sfizz y Sonatina
4.0 en SFZ (herramientas/sfz.py) si están en tools/; si no, o con --sin-sfz, con FluidSynth. El
piano, siempre con FluidSynth y el Salamander.

Con --interpretar (activado por defecto en build.py), además del MP3 «crudo» (<nombre>.mp3, el
MIDI de LilyPond tal cual) se genera <nombre>.interpretado.mid y <nombre>.interpretado.mp3 con
herramientas/interpretar.py: rubato, dinámica de frase, articulación, microtiempo, pedal y
expresión de la cuerda. Usa los eventos de la partitura y, si existe, el plan.toml de la obra.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HERRAMIENTAS = RAIZ / "herramientas"
SALIDA = RAIZ / "salida"
TOOLS = RAIZ / "tools"
SOUNDFONT = TOOLS / "soundfonts" / "GeneralUser-GS.sf2"     # el banco de base; la pila, en soundfonts.py
EVENTOS_LY = HERRAMIENTAS / "eventos.ly"
LIB = HERRAMIENTAS / "lib"          # ruta de inclusión: \include "compositor.ly"

# Mensajes de LilyPond (se fuerza LANG=C para que salgan en inglés y sean analizables).
RE_MENSAJE = re.compile(
    r"^(?P<fichero>.*?):(?P<linea>\d+):(?P<col>\d+): (?P<nivel>warning|error|programming error|fatal error): (?P<texto>.*)$"
)
RE_MENSAJE_SIN_POS = re.compile(r"^(?P<nivel>warning|error|programming error|fatal error): (?P<texto>.*)$")


@dataclass
class Mensaje:
    nivel: str          # warning | error | programming error | fatal error
    texto: str
    linea: int | None = None
    columna: int | None = None


@dataclass
class Resultado:
    ly: Path
    carpeta: Path
    ok: bool
    mensajes: list[Mensaje] = field(default_factory=list)
    pdf: Path | None = None
    pngs: list[Path] = field(default_factory=list)
    midi: Path | None = None
    eventos: Path | None = None
    mp3: Path | None = None
    wav: Path | None = None
    midi_interpretado: Path | None = None
    mp3_interpretado: Path | None = None
    wav_interpretado: Path | None = None
    resumen_interpretacion: str = ""
    sonido: str = ""
    log: str = ""


def buscar_lilypond() -> str:
    exe = shutil.which("lilypond")
    if exe:
        return exe
    paquetes = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
    for candidato in sorted(paquetes.glob("LilyPond.LilyPond_*/lilypond-*/bin/lilypond.exe")):
        return str(candidato)
    sys.exit("No encuentro LilyPond. Instálalo con: winget install --id LilyPond.LilyPond -e")


def buscar_fluidsynth() -> str:
    for candidato in sorted(TOOLS.glob("fluidsynth/*/bin/fluidsynth.exe")):
        return str(candidato)
    exe = shutil.which("fluidsynth")
    if exe:
        return exe
    sys.exit("No encuentro FluidSynth (esperado en tools/fluidsynth/*/bin/).")


def _analizar_log(log: str) -> list[Mensaje]:
    mensajes = []
    for linea in log.splitlines():
        m = RE_MENSAJE.match(linea.strip())
        if m:
            mensajes.append(Mensaje(m["nivel"], m["texto"], int(m["linea"]), int(m["col"])))
            continue
        m = RE_MENSAJE_SIN_POS.match(linea.strip())
        if m:
            mensajes.append(Mensaje(m["nivel"], m["texto"]))
    return mensajes


def carpeta_salida(ly: Path) -> Path:
    """salida/<carpeta de la obra>/ para los .ly de obras/<obra>/ (la partitura y sus bocetos juntos);
    salida/<obra>__<subcarpetas>-<nombre>/ para los de sus subcarpetas (candidatos/, particellas/…), que si no
    chocaban entre obras con el mismo nombre de fichero (16-12-2026: `particella-a.ly`, `tema-b.ly`);
    salida/examen-<versión>-<encargo>[-<subcarpetas>-<nombre>]/ para el examen; salida/<nombre del .ly>/ para los
    demás (el corpus de repertorio/ y las pruebas, que las calibraciones leen por su nombre)."""
    ly = ly.resolve()
    obras = RAIZ / "obras"
    if ly.parent.parent == obras:
        return SALIDA / ly.parent.name
    if obras in ly.parents:          # obras/<obra>/<sub>/…/<x>.ly
        obra, *resto = ly.relative_to(obras).with_suffix("").parts
        return SALIDA / f"{obra}__{'-'.join(resto)}"
    examen = RAIZ / "examen" / "obras"
    if examen in ly.parents:          # examen/obras/<versión>/<encargo>/<encargo>.ly: una carpeta por versión
        partes = list(ly.relative_to(examen).with_suffix("").parts)
        if len(partes) >= 2 and partes[-1] == partes[-2]:
            partes.pop()
        return SALIDA / ("examen-" + "-".join(partes))
    return SALIDA / ly.stem


def plan_de(ly: Path) -> Path | None:
    """El plan.toml de la obra, si está junto a la partitura y es de esa partitura (no de los
    bocetos.ly de la misma carpeta). Una versión `<slug>-vN.ly` usa `plan-vN.toml` si existe."""
    import tomllib
    carpeta = ly.resolve().parent
    m = re.fullmatch(r"(.+)-(v\d+)", ly.stem)
    candidatos = []
    if m:
        candidatos.append((carpeta / f"plan-{m.group(2)}.toml", {None, ly.stem, m.group(1)}))
    candidatos.append((carpeta / "plan.toml", {None, ly.stem}))
    for plan, validos in candidatos:
        if not plan.exists():
            continue
        try:
            slug = tomllib.loads(plan.read_text(encoding="utf-8")).get("obra", {}).get("slug")
        except (OSError, ValueError):
            continue
        if slug in validos:
            return plan
    return None


OBJETIVO_LUFS = -18.0            # sonoridad integrada del MP3 (EBU R128)
PICO_MAX_DBTP = -1.5            # pico verdadero antes del MP3 (el codificador añade unas décimas)


def _medir_sonoridad(ffmpeg: str, audio: Path) -> tuple[float, float]:
    """(sonoridad integrada en LUFS, pico verdadero en dBTP) con el filtro ebur128 de ffmpeg."""
    r = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", str(audio), "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    resumen = r.stderr[r.stderr.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", resumen)
    tp = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", resumen)
    a = float(i[1]) if i and i[1] != "-inf" else -70.0
    b = float(tp[1]) if tp and tp[1] != "-inf" else -70.0
    return a, b


def _renderizar(midi: Path, base: Path, conservar_wav: bool, pila=None, *, sala: bool | None = None,
                sala_db: float = 0.0, carpeta_pistas: Path | None = None,
                cuerda_sfz: bool = True, plan: dict | None = None) -> tuple[Path | None, Path | None, str, str]:
    """MIDI → audio → MP3 normalizado. Devuelve (mp3, wav, log de error, resumen del sonido).
    `base` es la ruta sin extensión (puede llevar puntos: «obra.interpretado»).

    Por defecto (sala=None), si existe la respuesta al impulso preparada (tools/ir/, ver
    herramientas/mezcla.py), cada instrumento se renderiza en su pista y se mezcla en la sala
    (`_renderizar_sala`). Si falta, o si la mezcla falla, se cae con un aviso al render de
    siempre: todo en un FluidSynth con su reverberación (`_renderizar_fluidsynth`)."""
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from herramientas import mezcla
    aviso = ""
    if sala is None:
        sala = mezcla.datos_ir() is not None and shutil.which("ffmpeg") is not None
        if not sala:
            aviso = (f"aviso: sin la respuesta al impulso preparada ({mezcla.IR_ESTEREO.relative_to(RAIZ)}): "
                     "render de siempre, con la reverberación de FluidSynth")
    if sala:
        try:
            return _renderizar_sala(midi, base, conservar_wav, pila, sala_db=sala_db, carpeta_pistas=carpeta_pistas,
                                    cuerda_sfz=cuerda_sfz, plan=plan)
        except Exception as e:                       # noqa: BLE001 — el audio de siempre sigue valiendo
            aviso = f"aviso: la mezcla en sala ha fallado ({type(e).__name__}: {e}); render de siempre"
    mp3, wav, error, resumen = _renderizar_fluidsynth(midi, base, conservar_wav, pila)
    return mp3, wav, error, (resumen + "; " + aviso) if aviso and resumen else resumen


def _ejecutar_en_paralelo(cmds: list[list[str]]) -> list[tuple[int, str, float, float]]:
    """Lanza los procesos a la vez. Por cada uno: (código, salida, segundos, memoria máxima en MiB;
    0 si no está psutil)."""
    import time
    try:
        import psutil
    except ImportError:                              # pragma: no cover
        psutil = None
    t0 = time.perf_counter()
    procs = [subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) for c in cmds]
    vigilados = [psutil.Process(p.pid) if psutil else None for p in procs]
    mem = [0.0] * len(procs)
    fin = [0.0] * len(procs)
    salidas: list[bytes] = [b""] * len(procs)
    import threading

    def leer(i: int) -> None:
        salidas[i] = procs[i].stdout.read()

    hilos = [threading.Thread(target=leer, args=(i,), daemon=True) for i in range(len(procs))]
    for h in hilos:
        h.start()
    while any(p.poll() is None for p in procs):
        for i, p in enumerate(procs):
            if p.poll() is None and vigilados[i] is not None:
                try:
                    mi = vigilados[i].memory_info()
                    mem[i] = max(mem[i], getattr(mi, "peak_wset", mi.rss) / 2 ** 20)
                except Exception:                    # noqa: BLE001 — el proceso acaba de terminar
                    pass
            elif p.poll() is not None and not fin[i]:
                fin[i] = time.perf_counter() - t0
        time.sleep(0.05)
    for h in hilos:
        h.join()
    return [(p.returncode, salidas[i].decode("utf-8", "replace"), fin[i] or time.perf_counter() - t0, mem[i])
            for i, p in enumerate(procs)]


def _vlq(v: int) -> bytes:
    b = [v & 0x7F]
    v >>= 7
    while v:
        b.append((v & 0x7F) | 0x80)
        v >>= 7
    return bytes(reversed(b))


def aplanar_tempo(datos: bytes, division: int = 24000, us_negra: int = 500000) -> bytes:
    """El mismo MIDI con un solo tempo: cada evento, en su segundo exacto (con 24000 ticks por negra a 500000 µs,
    1 tick = 1/48000 s). FluidSynth acumula un redondeo en cada cambio de tempo: con los 400–1200 del MIDI
    interpretado, el piano se adelanta a la cuerda (sfizz, que no deriva) hasta ~10–20 ms al final de la obra
    (docs/investigacion/repos-externos/music-skill.md; la idea es de music-skill, `steady.py`). Sin cambios de
    tempo, o con división SMPTE, devuelve los mismos bytes."""
    if datos[:4] != b"MThd":
        return datos
    fmt, ntr, div = int.from_bytes(datos[8:10], "big"), int.from_bytes(datos[10:12], "big"), \
        int.from_bytes(datos[12:14], "big")
    if div & 0x8000:
        return datos

    def leer_vlq(i: int) -> tuple[int, int]:
        v = 0
        while True:
            b = datos[i]
            i += 1
            v = (v << 7) | (b & 0x7F)
            if not b & 0x80:
                return v, i

    pistas, i = [], 8 + int.from_bytes(datos[4:8], "big")
    for _ in range(ntr):
        largo = int.from_bytes(datos[i + 4:i + 8], "big")
        j, fin, t, estado, evs = i + 8, i + 8 + largo, 0, 0, []
        while j < fin:
            dt, j = leer_vlq(j)
            t += dt
            b = datos[j]
            if b == 0xFF:
                n, j2 = leer_vlq(j + 2)
                evs.append((t, datos[j:j2 + n]))
                j = j2 + n
            elif b in (0xF0, 0xF7):
                n, j2 = leer_vlq(j + 1)
                evs.append((t, datos[j:j2 + n]))
                j = j2 + n
            else:
                if b & 0x80:
                    estado = b
                    j += 1
                k = 1 if estado & 0xF0 in (0xC0, 0xD0) else 2
                evs.append((t, bytes([estado]) + datos[j:j + k]))
                j += k
        pistas.append(evs)
        i = fin
    tempos = sorted((t, int.from_bytes(e[3:6], "big")) for p in pistas for t, e in p if e[:2] == b"\xff\x51")
    if len({u for _, u in tempos}) <= 1 and (not tempos or tempos[0][0] == 0):
        return datos
    marcas, s, t0, us = [], 0.0, 0, 500000           # (tick, segundos en ese tick, µs por negra desde ahí)
    for tt, u in tempos:
        s += (tt - t0) * us / div / 1e6
        marcas.append((tt, s, u))
        t0, us = tt, u
    import bisect
    ticks_marca = [m[0] for m in marcas]

    def nuevo_tick(tick: int) -> int:
        k = bisect.bisect_right(ticks_marca, tick) - 1
        tt, s0, u = marcas[k] if k >= 0 else (0, 0.0, 500000)
        seg = s0 + (tick - tt) * u / div / 1e6
        return round(seg * 1e6 / us_negra * division)

    cuerpo = b""
    for n, evs in enumerate(pistas):
        nuevos = [(nuevo_tick(t), k, e) for k, (t, e) in enumerate(evs) if e[:2] not in (b"\xff\x51", b"\xff\x2f")]
        if n == 0:
            nuevos.insert(0, (0, -1, b"\xff\x51\x03" + us_negra.to_bytes(3, "big")))
        nuevos.sort(key=lambda x: (x[0], x[1]))
        pista, previo = b"", 0
        for t, _, e in nuevos:
            pista += _vlq(t - previo) + e
            previo = t
        pista += b"\x00\xff\x2f\x00"
        cuerpo += b"MTrk" + len(pista).to_bytes(4, "big") + pista
    return b"MThd" + (6).to_bytes(4, "big") + fmt.to_bytes(2, "big") + ntr.to_bytes(2, "big") + \
        division.to_bytes(2, "big") + cuerpo


def _cmd_fluidsynth(pila, midi: Path, wav: Path, ordenes: Path, frecuencia: int, sin_reverb: bool) -> list[str]:
    from herramientas.soundfonts import AJUSTES_FLUIDSYNTH, AJUSTES_SIN_REVERB, fichero_ordenes
    ordenes.write_text(fichero_ordenes(pila), encoding="utf-8")
    cmd = [buscar_fluidsynth(), "-ni", "-q", "-g", "0.6", "-r", str(frecuencia), "-f", str(ordenes)]
    ajustes = dict(AJUSTES_FLUIDSYNTH, **(AJUSTES_SIN_REVERB if sin_reverb else {}))
    for clave, valor in ajustes.items():
        cmd += ["-o", f"{clave}={valor}"]
    return cmd + ["-F", str(wav), str(pila.fuentes[0]), str(midi)]


def _renderizar_sala(midi: Path, base: Path, conservar_wav: bool, pila=None, *, sala_db: float = 0.0,
                     carpeta_pistas: Path | None = None, cuerda_sfz: bool = True,
                     plan: dict | None = None) -> tuple[Path | None, Path | None, str, str]:
    """Una pista por instrumento, a 48 kHz y en paralelo: el violín y el violonchelo con sfizz y
    Sonatina 4.0 en SFZ (herramientas/sfz.py) si están; el resto, y la cuerda si sfizz falla, con
    FluidSynth sin reverberación. Con un solo instrumento de cuerda y el piano, el solista se sube
    si hace falta para que su melodía quede +5 dB sobre el piano en seco (≈ +4 en la sala) (`mezcla.equilibrio_solista`, con
    el `plan` de la obra). Después, la mezcla en la sala por convolución, el limitador y −18 LUFS
    (herramientas/mezcla.py)."""
    import time
    from dataclasses import replace

    from herramientas import cuerda_swam, mezcla, sfz
    from herramientas.soundfonts import GENERALUSER, Pila, atribucion, pila_sonido, preparar_midi, texto_creditos
    pila = pila or pila_sonido()
    ffmpeg = shutil.which("ffmpeg")
    wav = base.with_name(base.name + ".wav")
    mp3 = base.with_name(base.name + ".mp3")
    t0 = time.perf_counter()
    grupos = mezcla.separar_pistas(midi.read_bytes())
    if not grupos:
        raise RuntimeError("el MIDI no tiene notas")
    puestos = mezcla.puestos_para(grupos)
    avisos: list[str] = []
    usadas = {GENERALUSER}                               # para los créditos: lo que de verdad suena
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        def cmd_fluidsynth(g) -> tuple[list[str], str]:
            prep = preparar_midi(g.datos, pila, sin_reverb=True)
            fuentes = {pila.mapa[x].sf2 for x in g.programas if x in pila.mapa}
            sub = Pila([GENERALUSER] + [f for f in pila.fuentes[1:] if f in fuentes], pila.mapa)
            usadas.update(sub.fuentes)
            (tmp / f"{g.clave}.mid").write_bytes(aplanar_tempo(prep.datos))   # FluidSynth: un solo tempo
            texto = prep.texto() if (prep.partidas or prep.adelantadas or prep.cc1_quitados) else ""
            return _cmd_fluidsynth(sub, tmp / f"{g.clave}.mid", tmp / f"{g.clave}.wav", tmp / f"{g.clave}.ordenes.txt",
                                   mezcla.FRECUENCIA, sin_reverb=True), texto

        cmds, motores, textos, perfiles = [], [], {}, {}
        voces: dict[str, list[Path]] = {}               # sfizz con portamento: una voz por render (sfz.partir_portamentos)
        extras: list[tuple[str, list[str]]] = []
        swam: dict[str, tuple[object, list[str]]] = {}    # cuerda con SWAM: se rinde a la vez; sfizz, de referencia
        for g in grupos:
            perfil = sfz.perfil_para(g.programas) if (cuerda_sfz and g.tipo == "cuerda") else None
            p_swam = cuerda_swam.perfil_para(g.programas) if perfil is not None else None
            if p_swam is not None:
                (tmp / f"{g.clave}.swam.mid").write_bytes(g.datos)
                swam[g.clave] = (p_swam, cuerda_swam.comando(p_swam, tmp / f"{g.clave}.swam.mid",
                                                             tmp / f"{g.clave}.swam.wav"))
            if perfil is not None:
                try:
                    partes = sfz.partir_portamentos(g.datos)
                except Exception as e:                   # noqa: BLE001 — sin partir: el bend, en la única voz
                    avisos.append(f"aviso: no se pudo partir el portamento de {g.clave} ({type(e).__name__}: {e})")
                    partes = [g.datos]
                if len(partes) > 1:
                    voces[g.clave] = [tmp / f"{g.clave}.voz{j}.wav" for j in range(len(partes))]
                textos_v = []
                for j, datos_v in enumerate(partes):
                    prep_s = sfz.preparar(datos_v, perfil)
                    nombre = f"{g.clave}.sfz{j}.mid" if len(partes) > 1 else f"{g.clave}.sfz.mid"
                    (tmp / nombre).write_bytes(prep_s.datos)
                    destino = voces[g.clave][j] if len(partes) > 1 else tmp / f"{g.clave}.wav"
                    cmd = sfz.comando(perfil, tmp / nombre, destino, mezcla.FRECUENCIA)
                    if j == 0:
                        cmds.append(cmd)
                    else:
                        extras.append((g.clave, cmd))
                    textos_v.append(prep_s.texto())
                motores.append("sfizz")
                textos[g.clave] = (textos_v[0] if len(textos_v) == 1 else
                                   f"{len(partes)} voces por el portamento; " + " | ".join(textos_v))
                perfiles[g.clave] = perfil
            else:
                c, texto = cmd_fluidsynth(g)
                cmds.append(c)
                motores.append("FluidSynth")
                if texto:
                    textos[g.clave] = texto
        todos = _ejecutar_en_paralelo(cmds + [c for _, c in extras] + [c for _, c in swam.values()])
        resultados, res_extras = todos[:len(cmds)], todos[len(cmds):len(cmds) + len(extras)]
        res_swam = dict(zip(swam, todos[len(cmds) + len(extras):]))
        for clave, rutas in voces.items():               # sumar las voces del portamento en la pista
            k = next(i for i, g in enumerate(grupos) if g.clave == clave)
            ok = all(p.exists() and p.stat().st_size > 1000 for p in rutas) and resultados[k][0] == 0 and all(
                r[0] == 0 for (c, _), r in zip(extras, res_extras) if c == clave)
            if ok:
                entradas = [x for p in rutas for x in ("-i", str(p))]
                r = subprocess.run([ffmpeg, "-y", "-loglevel", "error", *entradas, "-filter_complex",
                                    f"amix=inputs={len(rutas)}:normalize=0:duration=longest", "-c:a", "pcm_f32le",
                                    str(tmp / f"{clave}.wav")], capture_output=True)
                ok = r.returncode == 0
            if not ok:                                   # recurso: una sola voz, con el bend como antes
                avisos.append(f"aviso: las voces del portamento de {clave} han fallado; una sola voz")
                g = grupos[k]
                prep_s = sfz.preparar(g.datos, perfiles[clave])
                (tmp / f"{clave}.sfz.mid").write_bytes(prep_s.datos)
                resultados[k] = _ejecutar_en_paralelo([sfz.comando(perfiles[clave], tmp / f"{clave}.sfz.mid",
                                                                   tmp / f"{clave}.wav", mezcla.FRECUENCIA)])[0]
                textos[clave] = prep_s.texto()
        for k, (g, motor, (rc, salida, _, _)) in enumerate(zip(grupos, motores, resultados)):
            w = tmp / f"{g.clave}.wav"
            bien = rc == 0 and "Failed to execute" not in salida and w.exists() and w.stat().st_size > 1000
            if not bien and motor == "sfizz":           # recurso: la cuerda, con FluidSynth
                avisos.append(f"aviso: sfizz ha fallado en {g.clave} ({salida.strip()[-200:]}); suena con FluidSynth")
                w.unlink(missing_ok=True)
                c, texto = cmd_fluidsynth(g)
                resultados[k] = _ejecutar_en_paralelo([c])[0]
                motores[k] = "FluidSynth"
                perfiles.pop(g.clave, None)
                textos[g.clave] = texto
                rc, salida = resultados[k][0], resultados[k][1]
                bien = rc == 0 and "Failed to execute" not in salida and w.exists()
            if not bien:
                raise RuntimeError(f"{motores[k]} ({g.clave}): {salida.strip()[-400:]}")
        ajustes_swam = {}
        for clave, (p_swam, _) in swam.items():
            k = next(i for i, g in enumerate(grupos) if g.clave == clave)
            w = tmp / f"{clave}.swam.wav"
            if motores[k] != "sfizz" or res_swam[clave][0] != 0 or not w.exists():
                avisos.append(f"aviso: SWAM ha fallado en {clave} ({res_swam[clave][1].strip()[-200:]}); suena con sfizz")
                continue
            try:
                aj = cuerda_swam.ajustar(p_swam, tmp / f"{clave}.swam.mid", w, tmp / f"{clave}.wav",
                                         tmp / f"{clave}.swam.igualado.wav", ffmpeg)
            except Exception as e:                       # noqa: BLE001 — recurso: sfizz
                avisos.append(f"aviso: no se pudo ajustar SWAM en {clave} ({type(e).__name__}: {e}); suena con sfizz")
                continue
            ajustes_swam[clave] = aj
            motores[k] = "SWAM"
            resultados[k] = res_swam[clave]
            textos[clave] = aj.texto
        t_render = time.perf_counter() - t0
        pistas = []
        for g in grupos:
            pu = puestos[g.clave]
            perfil = perfiles.get(g.clave)
            if g.clave in ajustes_swam:                  # SWAM: la ganancia del SFZ, sin su color, con el adelanto
                aj = ajustes_swam[g.clave]
                pistas.append(mezcla.PistaMezcla(aj.wav, g.clave, cuerda_swam.puesto(pu, perfil, aj)))
                continue
            if perfil is not None:                       # nivel y color propios del SFZ
                pu = replace(pu, eq=",".join(x for x in (pu.eq, perfil.eq) if x),
                             ganancia_db=pu.ganancia_db + perfil.ganancia())
            elif motores[grupos.index(g)] == "FluidSynth" and any(
                    "salamander" in pila.mapa[x].sf2.name.lower() for x in g.programas if x in pila.mapa):
                pu = replace(pu, adelanto_ms=mezcla.LATENCIA_SALAMANDER_MS)   # su silencio previo
            pistas.append(mezcla.PistaMezcla(tmp / f"{g.clave}.wav", g.clave, pu))
        cuerdas = [k for k, g in enumerate(grupos) if g.tipo == "cuerda"]
        pianos = [k for k, g in enumerate(grupos) if g.tipo == "piano"]
        solista = ""
        if len(cuerdas) == 1 and len(pianos) == 1:
            c, pn = pistas[cuerdas[0]], pistas[pianos[0]]
            subida, antes = mezcla.equilibrio_solista(c.wav, pn.wav, c.puesto.ganancia_db - pn.puesto.ganancia_db,
                                                      midi, plan)
            if antes is not None:
                solista = f"solista: melodía − piano {antes:+.1f} dB" + (f" → +{subida:.1f} dB a la cuerda" if subida else "")
            if subida:
                pistas[cuerdas[0]] = replace(c, puesto=replace(c.puesto, ganancia_db=c.puesto.ganancia_db + subida))
        if carpeta_pistas:                               # para medir_sonido.py: las secas y sus puestos
            import json
            from dataclasses import asdict
            carpeta_pistas.mkdir(parents=True, exist_ok=True)
            for p in pistas:
                shutil.copy(p.wav, carpeta_pistas / p.wav.name)
            (carpeta_pistas / "puestos.json").write_text(json.dumps(
                {p.nombre: dict(asdict(p.puesto), motor=m) for p, m in zip(pistas, motores)}, ensure_ascii=False),
                encoding="utf-8")
        t1 = time.perf_counter()
        info = mezcla.mezclar(ffmpeg, pistas, tmp / "mezcla.wav", sala_db=sala_db)
        norma = mezcla.normalizar(ffmpeg, tmp / "mezcla.wav", tmp / "final.wav")
        t_mezcla = time.perf_counter() - t1
        con_sfz = any(m == "sfizz" for m in motores)
        extra = ([sfz.CREDITO_SFIZZ, sfz.CREDITO_SSO] if con_sfz else []) + ([cuerda_swam.CREDITO] if ajustes_swam else [])
        pila_cred = Pila([f for f in pila.fuentes if f in usadas], pila.mapa)
        creditos = texto_creditos(pila_cred, sala=True, extra=extra)
        motor_txt = ("FluidSynth" + (" + sfizz" if con_sfz else "") + (" + SWAM" if ajustes_swam else "")
                     + " + ffmpeg (sala por convolución)")
        etiquetas = ["-metadata", f"comment=Sonido: {atribucion(pila_cred, sala=True, extra=extra).replace(chr(10), ' ')}",
                     "-metadata", f"encoded_by={motor_txt}"]
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(tmp / "final.wav"), *etiquetas,
                        "-codec:a", "libmp3lame", "-q:a", "2", str(mp3)], check=True)
        (mp3.parent / "CREDITOS-SONIDO.txt").write_text(creditos, encoding="utf-8")
        if conservar_wav:
            subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(tmp / "final.wav"),
                            "-codec:a", "pcm_s24le", str(wav)], check=True)
    pistas_txt = ", ".join(
        f"{g.clave} ({m} {r[2]:.1f} s{f', {r[3]:.0f} MiB' if r[3] else ''}; "
        f"pan {i['pan']:+.2f}, sala {i['envio_db']:+.0f} dB, C80 {i['c80_db']:+.1f} dB)"
        for g, m, r, i in zip(grupos, motores, resultados, info))
    b, f = norma["bruto"], norma["final"]
    resumen = (f"{base.name}.mp3: sala por convolución (Jack Lyons, {mezcla.IR_ESTEREO.name}); pistas: {pistas_txt}; "
               f"render {t_render:.1f} s, mezcla {t_mezcla:.1f} s")
    if solista:
        resumen += "; " + solista
    if textos:
        resumen += "; " + "; ".join(f"{k}: {v}" for k, v in textos.items() if v)
    for a in pila.avisos + avisos:
        resumen += "; " + a
    resumen += (f"; mezcla {b['lufs']:.1f} LUFS, pico {b['pico_dbtp']:.1f} dBTP → ganancia {norma['ganancia_db']:+.1f} dB, "
                f"limitador hasta −{norma['reduccion_max_db']:.1f} dB → {f['lufs']:.1f} LUFS, LRA {f['lra']:.1f} LU, "
                f"pico {f['pico_dbtp']:.1f} dBTP")
    return mp3, (wav if conservar_wav else None), "", resumen


def _renderizar_fluidsynth(midi: Path, base: Path, conservar_wav: bool, pila=None) -> tuple[Path | None, Path | None, str, str]:
    """MIDI → WAV (FluidSynth, con la pila de SoundFonts de herramientas/soundfonts.py) → MP3
    normalizado (ffmpeg). Devuelve (mp3, wav, log de error, resumen del sonido).

    El MIDI se adapta antes a la pila (bancos y presets, curvas de velocidad, cambios de arco…);
    la normalización es una ganancia lineal: −18 LUFS, sin pasar de −1,5 dBTP. `pila`, por
    defecto la de `soundfonts.pila_sonido()` (con `pila_sonido({})`, solo GeneralUser)."""
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    from herramientas.soundfonts import (AJUSTES_FLUIDSYNTH, atribucion, fichero_ordenes, pila_sonido,
                                         preparar_midi, texto_creditos)
    pila = pila or pila_sonido()
    prep = preparar_midi(midi.read_bytes(), pila)
    wav = base.with_name(base.name + ".wav")
    mp3 = base.with_name(base.name + ".mp3")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "sonido.mid").write_bytes(aplanar_tempo(prep.datos))      # FluidSynth: un solo tempo
        (tmp / "ordenes.txt").write_text(fichero_ordenes(pila), encoding="utf-8")
        bruto = tmp / "bruto.wav"
        cmd = [buscar_fluidsynth(), "-ni", "-q", "-g", "0.6", "-r", str(pila.frecuencia),
               "-f", str(tmp / "ordenes.txt")]
        for clave, valor in AJUSTES_FLUIDSYNTH.items():
            cmd += ["-o", f"{clave}={valor}"]
        cmd += ["-F", str(bruto), str(pila.fuentes[0]), str(tmp / "sonido.mid")]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        salida = r.stdout + r.stderr
        if r.returncode != 0 or "Failed to execute" in salida or not bruto.exists():
            return None, None, salida, ""
        nombres = ", ".join(f.stem for f in pila.fuentes)
        resumen = f"{base.name}.mp3: {nombres}; {prep.texto()}"
        if pila.avisos:
            resumen += "; " + "; ".join(pila.avisos)
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            shutil.move(str(bruto), wav)
            return None, wav, "", resumen + "; sin ffmpeg: WAV sin normalizar"
        lufs, pico = _medir_sonoridad(ffmpeg, bruto)
        ganancia = min(OBJETIVO_LUFS - lufs, PICO_MAX_DBTP - pico)
        filtro = ["-af", f"volume={ganancia:.2f}dB"]
        creditos = atribucion(pila).replace("\n", " ")              # las licencias piden atribución
        etiquetas = ["-metadata", f"comment=Sonido: {creditos}", "-metadata", "encoded_by=FluidSynth + ffmpeg"]
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(bruto), *filtro, *etiquetas,
                        "-codec:a", "libmp3lame", "-q:a", "2", str(mp3)], check=True)
        (mp3.parent / "CREDITOS-SONIDO.txt").write_text(texto_creditos(pila), encoding="utf-8")
        if conservar_wav:
            subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(bruto), *filtro,
                            "-codec:a", "pcm_s24le", str(wav)], check=True)
        resumen += (f"; render {lufs:.1f} LUFS, pico {pico:.1f} dBTP → ganancia {ganancia:+.1f} dB "
                    f"({lufs + ganancia:.1f} LUFS, pico {pico + ganancia:.1f} dBTP)")
    return mp3, (wav if conservar_wav else None), "", resumen


def compilar(ly: Path, *, png: bool = False, eventos: bool = False, audio: bool = True,
             conservar_wav: bool = False, carpeta: Path | None = None,
             interpretar: bool = False, plan: Path | None = None, sala: bool | None = None,
             sala_db: float = 0.0, cuerda_sfz: bool = True) -> Resultado:
    """Con interpretar=True, además del audio crudo, el MIDI interpretado y su audio
    (<nombre>.interpretado.mid/.mp3). El plan, si no se da, es el plan.toml de la obra.
    `sala`: None (por defecto) mezcla en la sala por convolución si existe la respuesta al impulso;
    False, el render de siempre. `sala_db` sube o baja el envío a la sala de todos los instrumentos."""
    ly = ly.resolve()
    if interpretar:
        eventos = True                  # el intérprete lee dinámicas y articulaciones de aquí
    nombre = ly.stem
    carpeta = (carpeta or carpeta_salida(ly)).resolve()
    carpeta.mkdir(parents=True, exist_ok=True)
    base = carpeta / nombre

    # Limpiar restos de compilaciones anteriores (el extractor añade al final del fichero).
    # Los PNG solo se borran si se van a regenerar: analizar.py compila sin --png y no debe
    # dejar la carpeta sin las imágenes de la última compilación con --png.
    viejos = [base.with_suffix(".eventos.tsv")]
    if png:
        viejos += list(carpeta.glob(f"{nombre}*.png"))
    for viejo in viejos:
        viejo.unlink(missing_ok=True)

    cmd = [buscar_lilypond(), "-dno-point-and-click", "--pdf", f"--include={LIB.as_posix()}"]
    if png:
        cmd += ["--png", "-dresolution=110"]
    if eventos:
        cmd.append(f"-dinclude-settings={EVENTOS_LY.as_posix()}")
    cmd += ["-o", str(base), str(ly)]

    entorno = dict(os.environ, LANG="C", LC_ALL="C")
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", env=entorno)
    log = proc.stdout + proc.stderr
    res = Resultado(ly=ly, carpeta=carpeta, ok=proc.returncode == 0,
                    mensajes=_analizar_log(log), log=log)

    pdf = base.with_suffix(".pdf")
    res.pdf = pdf if pdf.exists() else None
    res.pngs = sorted(carpeta.glob(f"{nombre}*.png")) if png else []
    for ext in (".midi", ".mid"):
        if base.with_suffix(ext).exists():
            res.midi = base.with_suffix(ext)
            break
    tsv = base.with_suffix(".eventos.tsv")
    res.eventos = tsv if tsv.exists() else None

    if not res.ok or not audio or res.midi is None:
        return res
    if not SOUNDFONT.exists():
        aviso = (f"aviso: sin audio, no encuentro el SoundFont {SOUNDFONT.name} en tools/soundfonts/ "
                 "(ver docs/INSTALACION.md); usa --sin-audio para no verlo\n")
        print(aviso.strip(), file=sys.stderr)
        res.log += aviso
        return res

    plan = plan or plan_de(ly)
    plan_dict = None
    if plan:
        try:
            import tomllib
            plan_dict = tomllib.loads(Path(plan).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            plan_dict = None
    res.mp3, res.wav, error, res.sonido = _renderizar(res.midi, base, conservar_wav, sala=sala, sala_db=sala_db,
                                                      plan=plan_dict, cuerda_sfz=cuerda_sfz)
    if error:
        res.log += error
        res.ok = False
        return res

    if interpretar:
        if str(RAIZ) not in sys.path:                 # también como `python herramientas/compilar.py`
            sys.path.insert(0, str(RAIZ))
        from herramientas.interpretar import interpretar_fichero
        base_i = carpeta / f"{nombre}.interpretado"
        aviso_i = ""
        try:
            res.midi_interpretado, resumen = interpretar_fichero(
                res.midi, carpeta / f"{nombre}.interpretado.mid", eventos=res.eventos, plan=plan)
        except Exception as e:                       # noqa: BLE001 — recurso: el intérprete anterior
            aviso_i = (f"   aviso: el intérprete ha fallado ({type(e).__name__}: {e}); "
                       "se usa el anterior (herramientas/interpretar_anterior.py)")
            try:
                from herramientas.interpretar_anterior import interpretar_fichero as interpretar_anterior
                res.midi_interpretado, resumen = interpretar_anterior(
                    res.midi, carpeta / f"{nombre}.interpretado.mid", eventos=res.eventos, plan=plan)
            except Exception as e2:                  # el audio crudo sigue valiendo
                res.resumen_interpretacion = f"{aviso_i}\n   ERROR del intérprete anterior: {type(e2).__name__}: {e2}"
                return res
        res.resumen_interpretacion = resumen.texto() + (f"\n{aviso_i}" if aviso_i else "")
        res.mp3_interpretado, res.wav_interpretado, error, sonido_i = _renderizar(
            res.midi_interpretado, base_i, conservar_wav, sala=sala, sala_db=sala_db, plan=plan_dict,
            cuerda_sfz=cuerda_sfz)
        res.sonido += "\n" + sonido_i
        if error:
            res.log += error
            res.ok = False
    return res


def imprimir(res: Resultado) -> None:
    def rel(p: Path) -> str:
        try:
            return str(p.relative_to(RAIZ))
        except ValueError:
            return str(p)

    print(f"== {res.ly.name}")
    for m in res.mensajes:
        donde = f"línea {m.linea}: " if m.linea else ""
        print(f"   [{m.nivel}] {donde}{m.texto}")
    if not res.ok:
        print("   ERROR: la compilación ha fallado. Log completo:")
        print(res.log)
        return
    for etiqueta, ruta in (("partitura", res.pdf), ("midi", res.midi), ("eventos", res.eventos),
                           ("audio", res.mp3 or res.wav),
                           ("interpretado", res.mp3_interpretado or res.wav_interpretado)):
        if ruta:
            print(f"   {etiqueta + ':':<14}{rel(ruta)}")
    for p in res.pngs:
        print(f"   {'imagen:':<14}{rel(p)}")
    if res.sonido:
        print("   sonido:")
        print("\n".join("   " + linea for linea in res.sonido.splitlines()))
    if res.resumen_interpretacion:
        print("   interpretación:")
        print("\n".join("   " + linea for linea in res.resumen_interpretacion.splitlines()))
    if res.midi is None:
        print("   (sin MIDI: añade un \\score con bloque \\midi {})")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ficheros", nargs="*", type=Path, help="ficheros .ly (por defecto, partituras/*.ly)")
    parser.add_argument("--png", action="store_true", help="generar también imágenes PNG de las páginas")
    parser.add_argument("--eventos", action="store_true", help="exportar eventos para el análisis")
    parser.add_argument("--sin-audio", action="store_true", help="no renderizar audio")
    parser.add_argument("--wav", action="store_true", help="conservar el WAV además del MP3")
    parser.add_argument("--interpretar", action="store_true",
                        help="generar también el MIDI y el MP3 interpretados (<nombre>.interpretado.*)")
    parser.add_argument("--sin-interpretar", action="store_true",
                        help="solo el audio crudo (anula --interpretar, que build.py activa por defecto)")
    parser.add_argument("--plan", type=Path, help="plan.toml para el intérprete (por defecto, el de la obra)")
    parser.add_argument("--sin-sala", action="store_true",
                        help="render de siempre (FluidSynth con su reverberación), sin la mezcla en sala")
    parser.add_argument("--sala-db", type=float, default=0.0,
                        help="dB de más (o de menos) en el envío a la sala de todos los instrumentos")
    parser.add_argument("--sin-sfz", action="store_true",
                        help="la cuerda con FluidSynth y Sonatina SF2 también en la sala (sin sfizz)")
    parser.add_argument("--sin-swam", action="store_true",
                        help="la cuerda con sfizz aunque SWAM esté instalado (igual que MUSICA_SIN_SWAM=1)")
    args = parser.parse_args(argv)
    if args.sin_swam:
        os.environ["MUSICA_SIN_SWAM"] = "1"
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")      # consola cp1252 de Windows

    ficheros = args.ficheros or sorted((RAIZ / "partituras").glob("*.ly"))
    if not ficheros:
        print("No hay ficheros .ly que compilar.", file=sys.stderr)
        return 2
    fallos = 0
    for ly in ficheros:
        res = compilar(ly, png=args.png, eventos=args.eventos, audio=not args.sin_audio,
                       conservar_wav=args.wav, plan=args.plan,
                       interpretar=args.interpretar and not args.sin_interpretar,
                       sala=False if args.sin_sala else None, sala_db=args.sala_db,
                       cuerda_sfz=not args.sin_sfz)
        imprimir(res)
        fallos += not res.ok
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
