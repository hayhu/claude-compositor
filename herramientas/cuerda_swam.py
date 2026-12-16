# -*- coding: utf-8 -*-
"""Cuerda con SWAM 3 (Audio Modeling): violín y violonchelo modelados, en lugar de las muestras de Sonatina.

En la escucha a ciegas del usuario (15-12-2026), SWAM ganó 5 de 5 pares decididos a Sonatina en SFZ con el mismo
MIDI interpretado, piano, sala y nivel (docs/investigacion/sonido-opciones-compra.md, §7). Este módulo deja que
`compilar._renderizar_sala` cambie la pista de cuerda de sfizz por la de SWAM sin tocar nada más:

1. `perfil_para(grupo)`: SWAM del instrumento del grupo, si el plugin y el entorno virtual de pedalboard están
   (`tools/vst/venv`); si no, None, y la cuerda sigue con sfizz.
2. `comando(perfil, midi, wav)`: la orden del render (`vst_render.py --swam`), para lanzarla en paralelo con el
   piano. Traduce la velocidad y el CC11 del intérprete a la expresión de SWAM (curva medida,
   `swam_curva.json`), el CC21 a su vibrato (CC1), y quita la reverberación propia del plugin: la sala la pone
   la mezcla.
3. `ajustar(perfil, midi, wav_swam, wav_sfz, destino)`: deja la pista de SWAM como la de sfizz en sonoridad
   integrada y en rango dinámico (si el rango se aparta más de `TOLERANCIA_RANGO_DB`, una segunda pasada con el
   factor corregido) y mide, nota a nota, cuánto tarda su arco en oírse para adelantarlo en la mezcla. Así el equilibrio con el
   piano y la sala, calibrados con sfizz, no cambian.
4. `puesto(pu, perfil_sfz, ajuste)`: el puesto de mezcla: la ganancia del SFZ (el nivel se igualó a su pista),
   sin su ecualización (es del color de las muestras) y con el adelanto.

Licencia: SWAM es software comercial; sin licencia funciona 15 días de prueba. El crédito, en `CREDITO`.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from dataclasses import dataclass, replace
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VENV_PY = RAIZ / "tools" / "vst" / "venv" / "Scripts" / "python.exe"
VST_RENDER = Path(__file__).with_name("vst_render.py")
CURVA = Path(__file__).with_name("swam_curva.json")
CARPETA_VST3 = Path(os.environ.get("COMMONPROGRAMFILES", r"C:\Program Files\Common Files")) / "VST3" / "SWAM" / "Strings"
# transpose=0: el programa de fábrica del violonchelo trae Transpose = −12 y sonaba una octava más grave de lo
# escrito (medido en el espectro, 15-12-2026); el del violín ya trae 0.
PARAMETROS = ("reverb_mix=OFF", "ambiente_room_simulator=false", "transpose=0")
COLA_S = 3.0
TOLERANCIA_RANGO_DB = 2.0
CREDITO = "Violín y violonchelo: SWAM Violin 3 y SWAM Cello 3 (Audio Modeling), instrumentos modelados."


@dataclass(frozen=True)
class PerfilSwam:
    clave: str             # violin | cello
    instrumento: str       # Violin | Cello (nombre en la curva y en el plugin)
    rango: float           # factor de partida del rango de la expresión (calibrado con tres obras)
    parametros: tuple[str, ...] = ()   # timbre propio del instrumento (nombre=valor), después de los fijos

    @property
    def plugin(self) -> Path:
        return CARPETA_VST3 / f"SWAM {self.instrumento} 3.vst3"

    def disponible(self) -> bool:
        return VENV_PY.exists() and self.plugin.exists() and CURVA.exists() and VST_RENDER.exists()


# Programas GM de arco → SWAM. Factores de partida: los calibrados en la prueba A/B (Nocturno 1,12;
# Vals 1,30 y Rondó 1,05 en el violín).
# El violonchelo, con el timbre del programa de fábrica «Saint-Saëns» sin su sala (cuerpo Firenze V3, arco hacia el
# diapasón, menos ruido de arco, +2 dB graves y −2 dB agudos): ganó el kit a ciegas «cello» del usuario sin perder un
# par, por delante de «Bach», «Shostakovich» y el de fábrica (sonido-opciones-compra.md, §7.8). Su rango: ×1,14 en
# el Nocturno.
VIOLONCHELO_SAINT_SAENS = ("instrument_body=FIRENZE V3", "bow_pizz_position=0.08", "bow_noise=0.3", "eq_enabled=true",
                           "eq_low_gain_db=2", "eq_high_gain_db=-2")
PERFILES = {40: PerfilSwam("violin", "Violin", 1.15),
            42: PerfilSwam("cello", "Cello", 1.14, VIOLONCHELO_SAINT_SAENS)}


@dataclass
class Ajuste:
    wav: Path              # la pista de SWAM ya igualada
    adelanto_ms: int
    rango: float           # factor usado
    rango_db: tuple[float, float]   # (sfizz, SWAM) p95 − p10 de la sonoridad momentánea
    pasadas: int
    texto: str


def desactivado() -> bool:
    """MUSICA_SIN_SWAM=1 lo apaga (para comparar con la cadena anterior)."""
    return os.environ.get("MUSICA_SIN_SWAM", "") not in ("", "0")


def perfil_para(programas: set[int]) -> PerfilSwam | None:
    if desactivado():
        return None
    for prog in sorted(programas):
        p = PERFILES.get(prog)
        if p is not None:
            return p if p.disponible() else None
    return None


def comando(perfil: PerfilSwam, midi: Path, wav: Path, rango: float | None = None) -> list[str]:
    cmd = [str(VENV_PY), "-I", str(VST_RENDER), str(perfil.plugin), str(midi), str(wav),
           "--swam", f"{CURVA}:{perfil.instrumento}:{rango if rango is not None else perfil.rango:.3f}",
           "--cola", str(COLA_S)]
    for p in PARAMETROS + perfil.parametros:
        cmd += ["--parametro", p]
    return cmd


def rango_sonoridad(wav: Path) -> float:
    """p95 − p10 de la sonoridad momentánea (dB) donde la pista suena: el rango dinámico de la frase. La puerta es
    relativa (40 dB bajo el máximo), para que la medida no dependa del nivel de la pista."""
    import numpy as np

    from herramientas.medir_sonido import decodificar, momentanea
    v = momentanea(decodificar(wav))
    v = v[np.isfinite(v)]
    v = v[v > v.max() - 40] if len(v) else v
    return float(np.percentile(v, 95) - np.percentile(v, 10)) if len(v) else 0.0


def medir_notas(midi: Path, wav_ref: Path, wav_swam: Path) -> dict | None:
    """Medidas nota a nota de `medir_ataques.py` (en el entorno de pedalboard): ataques, altura, notas mudas y
    deriva. None si no se pudo medir."""
    r = subprocess.run([str(VENV_PY), "-I", str(Path(__file__).with_name("medir_ataques.py")), str(midi),
                        str(wav_ref), str(wav_swam)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)


def adelanto_ms(midi: Path, wav_ref: Path, wav_swam: Path) -> tuple[int, str]:
    """Cuánto adelantar la pista de SWAM: la mediana, nota a nota, de cuánto tarda en oírse (−10 dB del pico)
    respecto a sfizz, entre 0 y 30 ms. No es un retraso fijo del plugin: es el ataque del arco, más lento en las
    notas suaves."""
    d = medir_notas(midi, wav_ref, wav_swam)
    if d is None:
        return 0, "sin medir los ataques"
    a10 = d.get("a_10db") or {}
    return int(d["adelanto_ms"]), f"ataque a −10 dB {a10.get('mediana_ms', '?')} ms tras sfizz"


# Control de calidad: si falla, la cuerda vuelve a sfizz (con un aviso). Umbrales medidos con tres obras buenas
# (correlación 0,44–0,68; SWAM en los silencios de sfizz, p90 ≤ −63 dB bajo su pico). Nota a nota (§7.9): en las 7
# pistas buenas (sfizz y SWAM, violín y violonchelo), ≥ 99,4 % de las notas en su octava y ninguna muda; con el
# Transpose −12 del violonchelo, 0,6 % en su octava y 4 mudas (2,4 %).
PICO_MIN = 1e-3
CORRELACION_MIN = 0.2
SILENCIOS_MAX_DB = -40.0
OCTAVA_MIN = 0.8
MUDAS_MAX = 0.02
MUDAS_MIN_NOTAS = 3


def comprobar_notas(medidas: dict | None) -> str | None:
    """None si cada nota suena en su octava y ninguna se pierde (según `medir_notas`); si no, el motivo."""
    if not medidas:
        return None                       # sin medir: no se bloquea (lo avisa el adelanto)
    alt = medidas.get("altura") or {}
    if (alt.get("medidas") or 0) >= 8 and alt["en_su_octava"] < OCTAVA_MIN:
        lado = "abajo" if alt["octava_abajo"] >= alt["octava_arriba"] else "arriba"
        return (f"la pista de SWAM no suena en la octava escrita (solo el {100 * alt['en_su_octava']:.0f} % de "
                f"{alt['medidas']} notas; la mayoría, una octava {lado}: ¿transposición del programa?)")
    mu = medidas.get("mudas") or {}
    if (mu.get("mudas") or 0) >= MUDAS_MIN_NOTAS and (mu.get("fraccion") or 0) > MUDAS_MAX:
        return (f"SWAM se come {mu['mudas']} de {mu['notas']} notas (desde {mu['primeras_s'][0]} s)")
    return None


def comprobar(wav_ref: Path, wav_swam: Path) -> str | None:
    """None si la pista de SWAM es utilizable; si no, el motivo. Detecta la pista muda (prueba caducada, plugin sin
    autorizar), la que no sigue a la referencia (otra música, ruido) y la que suena donde la referencia calla (una
    marca de prueba o un pitido entre frases; en una obra sin silencios esto último no se puede ver)."""
    import numpy as np

    from herramientas.medir_sonido import decodificar
    xb = decodificar(wav_swam)
    if xb.size == 0 or float(np.max(np.abs(xb))) < PICO_MIN:
        return "la pista de SWAM está muda (¿prueba caducada o plugin sin autorizar?)"

    def env(x, w=4800):
        m = x.mean(axis=1) if x.ndim > 1 else x
        k = len(m) // w
        e = 20 * np.log10(np.sqrt((m[:k * w].reshape(k, w) ** 2).mean(axis=1)) + 1e-9)
        return e - e.max()
    a, b = env(decodificar(wav_ref)), env(xb)
    n = min(len(a), len(b))
    a, b = a[:n], b[:n]
    suena = (a > -40) | (b > -40)
    if suena.sum() > 5:
        corr = float(np.corrcoef(np.maximum(a[suena], -60), np.maximum(b[suena], -60))[0, 1])
        if not np.isfinite(corr) or corr < CORRELACION_MIN:
            return f"la pista de SWAM no sigue a la de sfizz (correlación {corr:.2f})"
    calla = a < -60
    if calla.sum() > 5:
        p90 = float(np.percentile(b[calla], 90))
        if p90 > SILENCIOS_MAX_DB:
            return f"SWAM suena donde la música calla ({p90:.0f} dB bajo su pico: ¿marca de prueba?)"
    return None


def _render(perfil: PerfilSwam, midi: Path, wav: Path, rango: float) -> None:
    r = subprocess.run(comando(perfil, midi, wav, rango), capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"SWAM ({perfil.clave}): {r.stderr.strip()[-400:]}")


def ajustar(perfil: PerfilSwam, midi: Path, wav_swam: Path, wav_sfz: Path, destino: Path, ffmpeg: str,
            rango_usado: float | None = None) -> Ajuste:
    """Iguala la pista de SWAM (`wav_swam`, ya renderizada con `rango_usado`) a la de sfizz, y la deja en `destino`."""
    from herramientas import mezcla
    motivo = comprobar(wav_sfz, wav_swam) or comprobar_notas(medir_notas(midi, wav_sfz, wav_swam))
    if motivo:
        raise RuntimeError(motivo)
    k = perfil.rango if rango_usado is None else rango_usado
    ra, rb = rango_sonoridad(wav_sfz), rango_sonoridad(wav_swam)
    pasadas = 1
    if abs(rb - ra) > TOLERANCIA_RANGO_DB and rb > 1.0:
        k = max(0.5, min(3.0, k * ra / rb))
        _render(perfil, midi, wav_swam, k)
        rb = rango_sonoridad(wav_swam)
        pasadas = 2
        motivo = comprobar(wav_sfz, wav_swam)
        if motivo:
            raise RuntimeError(motivo)
    la, lb = mezcla.medir(ffmpeg, wav_sfz)["lufs"], mezcla.medir(ffmpeg, wav_swam)["lufs"]
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(wav_swam), "-af", f"volume={la - lb:.2f}dB",
                    "-c:a", "pcm_f32le", str(destino)], check=True)
    adelanto, nota = adelanto_ms(midi, wav_sfz, destino)
    texto = (f"SWAM {perfil.instrumento} 3 ({pasadas} pasada{'s' if pasadas > 1 else ''}, rango ×{k:.2f}: "
             f"{rb:.1f} dB frente a {ra:.1f} de sfizz; {nota}, adelanto {adelanto} ms)")
    return Ajuste(destino, adelanto, k, (round(ra, 1), round(rb, 1)), pasadas, texto)


def puesto(pu, perfil_sfz, ajuste: Ajuste):
    """El puesto de la pista de SWAM: la ganancia del SFZ (su nivel se igualó al de sfizz), sin la ecualización
    del SFZ y con el adelanto del arco."""
    ganancia = pu.ganancia_db + (perfil_sfz.ganancia() if perfil_sfz is not None else 0.0)
    return replace(pu, ganancia_db=ganancia, adelanto_ms=pu.adelanto_ms + ajuste.adelanto_ms)


def main(argv: list[str] | None = None) -> int:
    """`python herramientas/cuerda_swam.py`: qué cuerda sonaría con SWAM."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("entorno de pedalboard:", "sí" if VENV_PY.exists() else f"no ({VENV_PY})")
    print("curva:", "sí" if CURVA.exists() else "no")
    for prog, p in PERFILES.items():
        print(f"programa {prog} ({p.clave}): {'SWAM' if p.disponible() else 'sfizz (falta ' + str(p.plugin) + ')'}"
              + (" — desactivado con MUSICA_SIN_SWAM" if desactivado() else ""))
    return 0


if __name__ == "__main__":
    if __package__ in (None, ""):
        sys.path.insert(0, str(RAIZ))
    sys.exit(main())
