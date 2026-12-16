# -*- coding: utf-8 -*-
"""Pruebas de la cuerda con SWAM (herramientas/cuerda_swam.py).

    python -m herramientas.pruebas.test_cuerda_swam

Las de render se saltan si falta SWAM o el entorno de pedalboard (tools/vst/venv).
"""
from __future__ import annotations

import os
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from herramientas import cuerda_swam as cs  # noqa: E402

FALLOS: list[str] = []


def ok(cond: bool, texto: str) -> None:
    print(("  bien  " if cond else "  FALLO ") + texto)
    if not cond:
        FALLOS.append(texto)


def _vlq(n: int) -> bytes:
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append(0x80 | (n & 0x7F))
        n >>= 7
    return bytes(reversed(out))


def midi_corto(programa: int, notas: list[tuple[int, int, int]], tpq: int = 480, legato: bool = True) -> bytes:
    """MIDI de una pista a negra = 60: programa, CC11 = 110 y notas (altura, velocidad, negras), ligadas o con
    un silencio de una corchea entre ellas."""
    ev = [(0, b"\xFF\x51\x03\x0F\x42\x40"), (0, bytes([0xC0, programa])), (0, bytes([0xB0, 11, 110]))]
    t = 0
    for alt, vel, neg in notas:
        ev.append((t, bytes([0x90, alt, vel])))
        t += neg * tpq
        ev.append((t + 20 if legato else t - tpq // 2, bytes([0x80, alt, 0])))   # solapadas: legato
    ev.sort(key=lambda e: e[0])
    datos, ant = b"", 0
    for t, m in ev:
        datos += _vlq(t - ant) + m
        ant = t
    datos += _vlq(0) + b"\xFF\x2F\x00"
    return (b"MThd" + struct.pack(">IHHH", 6, 0, 1, tpq) + b"MTrk" + struct.pack(">I", len(datos)) + datos)


def test_perfiles() -> None:
    print("perfiles")
    ok(set(cs.PERFILES) == {40, 42}, "violín (40) y violonchelo (42); la viola no está instalada")
    ok(cs.PERFILES[42].plugin.name == "SWAM Cello 3.vst3", "ruta del plugin del violonchelo")
    viejo = os.environ.get("MUSICA_SIN_SWAM")
    os.environ["MUSICA_SIN_SWAM"] = "1"
    ok(cs.perfil_para({42}) is None, "MUSICA_SIN_SWAM=1 lo apaga")
    if viejo is None:
        del os.environ["MUSICA_SIN_SWAM"]
    else:
        os.environ["MUSICA_SIN_SWAM"] = viejo
    ok(cs.perfil_para({0}) is None, "el piano no es SWAM")
    cmd = cs.comando(cs.PERFILES[40], Path("a.mid"), Path("a.wav"), 1.3)
    i = cmd.index("--swam")
    ok(cmd[i + 1].endswith(":Violin:1.300"), f"la opción --swam lleva instrumento y rango ({cmd[i + 1][-20:]})")
    ok("reverb_mix=OFF" in cmd and "-I" in cmd, "sin la reverberación del plugin, y con python -I")
    ok("transpose=0" in cs.comando(cs.PERFILES[42], Path("a.mid"), Path("a.wav")),
       "el violonchelo sin la transposición de fábrica (−12 sonaba una octava grave)")
    cmd = cs.comando(cs.PERFILES[42], Path("a.mid"), Path("a.wav"))
    ok("instrument_body=FIRENZE V3" in cmd and cmd.index("instrument_body=FIRENZE V3") > cmd.index("transpose=0"),
       "el violonchelo con el timbre «Saint-Saëns», después de los parámetros fijos")
    ok(not any("instrument_body" in x for x in cs.comando(cs.PERFILES[40], Path("a.mid"), Path("a.wav"))),
       "el violín, con su timbre de fábrica")


def test_puesto() -> None:
    print("puesto")
    from herramientas import mezcla

    class SfzFalso:
        def ganancia(self):
            return 2.5
    base = mezcla.puesto_de("cello", "cuerda", "cello")
    aj = cs.Ajuste(Path("x.wav"), 15, 1.1, (10.0, 9.5), 1, "")
    pu = cs.puesto(base, SfzFalso(), aj)
    ok(abs(pu.ganancia_db - (base.ganancia_db + 2.5)) < 1e-9, "la ganancia del SFZ se conserva")
    ok(pu.eq == base.eq, "sin la ecualización del SFZ")
    ok(pu.adelanto_ms == base.adelanto_ms + 15, "con el adelanto del arco")


def test_render() -> None:
    print("render (SWAM de verdad)")
    p = cs.perfil_para({42})
    ffmpeg = shutil.which("ffmpeg")
    if p is None or ffmpeg is None:
        print("  (se salta: falta SWAM, el entorno de pedalboard o ffmpeg)")
        return
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        mid = d / "c.mid"
        mid.write_bytes(midi_corto(42, [(50, 60, 2), (55, 90, 2), (57, 110, 2), (53, 70, 2)], legato=False))
        swam = d / "c.swam.wav"
        r = subprocess.run(cs.comando(p, mid, swam), capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
        ok(r.returncode == 0 and swam.exists(), f"render ({r.stderr.strip()[-200:]})")
        if not swam.exists():
            return
        # referencia: la misma pista, 6 dB más baja y 20 ms antes (como si sfizz sonase antes)
        ref = d / "ref.wav"
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(swam), "-af",
                        "atrim=start=0.02,asetpts=PTS-STARTPTS,volume=-6dB", "-c:a", "pcm_f32le", str(ref)], check=True)
        aj = cs.ajustar(p, mid, swam, ref, d / "igualado.wav", ffmpeg)
        from herramientas import mezcla
        l_ref, l_ig = mezcla.medir(ffmpeg, ref)["lufs"], mezcla.medir(ffmpeg, aj.wav)["lufs"]
        ok(abs(l_ref - l_ig) < 0.6, f"sonoridad igualada ({l_ig:.1f} frente a {l_ref:.1f} LUFS)")
        ok(aj.adelanto_ms in range(0, 31), f"adelanto entre 0 y 30 ms ({aj.adelanto_ms})")
        a_ms, _ = cs.adelanto_ms(mid, ref, swam)
        ok(15 <= a_ms <= 25, f"20 ms de retraso puro medidos nota a nota ({a_ms})")
        ok(aj.pasadas == 1, "una pasada si el rango ya coincide")
        print("  ", aj.texto)
        # control de calidad: la buena pasa; muda, con pitidos en los silencios o ruido, no
        ok(cs.comprobar(ref, swam) is None, "la pista buena pasa el control")
        mudo, pitidos, ruido = d / "mudo.wav", d / "pitidos.wav", d / "ruido.wav"
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(swam), "-af", "volume=0", "-c:a", "pcm_f32le",
                        str(mudo)], check=True)
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(swam), "-f", "lavfi", "-i",
                        "sine=f=1000:d=12,volume='if(lt(mod(t,0.5),0.25),0.2,0)':eval=frame", "-filter_complex",
                        "amix=inputs=2:normalize=0:duration=first", "-c:a", "pcm_f32le", str(pitidos)], check=True)
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anoisesrc=d=11:c=pink:a=0.1",
                        "-af", "volume='0.2+0.8*abs(sin(0.9*t))':eval=frame", "-ac", "2", "-c:a", "pcm_f32le",
                        str(ruido)], check=True)
        for nombre, w in (("muda", mudo), ("con pitidos en los silencios", pitidos), ("de ruido", ruido)):
            motivo = cs.comprobar(ref, w)
            ok(motivo is not None, f"la pista {nombre} no pasa ({motivo})")
        try:
            cs.ajustar(p, mid, mudo, ref, d / "x.wav", ffmpeg, rango_usado=p.rango)
            ok(False, "ajustar con la pista muda tiene que fallar")
        except RuntimeError as e:
            ok("muda" in str(e), f"ajustar falla con la pista muda ({e})")
        # octava (§7.9): la misma línea con el Transpose −12 de fábrica del violonchelo no pasa
        mid10 = d / "c10.mid"
        mid10.write_bytes(midi_corto(42, [(n, 90, 1) for n in (48, 50, 52, 53, 55, 57, 59, 60, 62, 64)], legato=False))
        bien, grave = d / "bien.wav", d / "grave.wav"
        for w, extra in ((bien, []), (grave, ["--parametro", "transpose=-12"])):
            subprocess.run(cs.comando(p, mid10, w) + extra, capture_output=True, check=True)
        med = cs.medir_notas(mid10, bien, bien)
        ok(med is not None and med["altura"]["en_su_octava"] == 1.0, f"la línea afinada, en su octava ({med and med['altura']})")
        ok(cs.comprobar_notas(med) is None, "la línea afinada pasa el control de notas")
        med = cs.medir_notas(mid10, bien, grave)
        ok(med is not None and med["altura"]["octava_abajo"] >= 0.8, f"la de −12, una octava abajo ({med and med['altura']})")
        try:
            cs.ajustar(p, mid10, grave, bien, d / "x.wav", ffmpeg, rango_usado=p.rango)
            ok(False, "ajustar con la octava mal tiene que fallar")
        except RuntimeError as e:
            ok("octava" in str(e), f"ajustar falla con la octava mal ({e})")


def test_comprobar_notas() -> None:
    print("control nota a nota")
    alt = lambda e, ab, ar, n=100: {"medidas": n, "en_su_octava": e, "octava_abajo": ab, "octava_arriba": ar}  # noqa: E731
    mu = lambda m, n=100: {"notas": n, "mudas": m, "fraccion": m / n, "primeras_s": [1.0] * min(m, 8)}  # noqa: E731
    ok(cs.comprobar_notas(None) is None, "sin medidas no se bloquea")
    ok(cs.comprobar_notas({"altura": alt(0.99, 0.01, 0), "mudas": mu(0)}) is None, "la buena pasa")
    ok("abajo" in (cs.comprobar_notas({"altura": alt(0.01, 0.98, 0.01), "mudas": mu(0)}) or ""), "octava abajo")
    ok("arriba" in (cs.comprobar_notas({"altura": alt(0.1, 0.0, 0.9), "mudas": mu(0)}) or ""), "octava arriba")
    ok(cs.comprobar_notas({"altura": alt(0.0, 1.0, 0.0, n=5), "mudas": mu(0)}) is None, "con menos de 8 notas medidas no se decide")
    ok("notas" in (cs.comprobar_notas({"altura": alt(1.0, 0, 0), "mudas": mu(4)}) or ""), "4 de 100 notas mudas no pasa")
    ok(cs.comprobar_notas({"altura": alt(1.0, 0, 0), "mudas": mu(2)}) is None, "2 notas mudas sueltas, sí")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    test_perfiles()
    test_puesto()
    test_comprobar_notas()
    test_render()
    print(f"\n{len(FALLOS)} fallo(s)")
    sys.exit(1 if FALLOS else 0)
