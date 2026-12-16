"""Pruebas de la cuerda en SFZ (herramientas/sfz.py y su ruta en compilar.py).

    python -m herramientas.pruebas.test_sfz

Las de preparación del MIDI no necesitan nada descargado (los perfiles se usan aunque falten los SFZ).
La de render usa sfizz y Sonatina 4.0 (tools/sfizz, tools/sso); si faltan, se salta.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from herramientas import compilar, sfz
from herramientas.interpretar import ACENTO_BIT, CC_ARTICULACION, CODIGO_ARTICULACION, EventoMidi, Midi, leer_midi, midi_a_bytes

Q = 480                                    # negra = 60: 480 ticks = 1 s


def _midi(notas: list[tuple[float, float, int, str | None]], programa: int = 40, extra=()) -> bytes:
    """notas: (inicio en negras, duración en negras, tecla, articulación o None)."""
    tempo = [EventoMidi(0, b"\xff\x51" + (1000000).to_bytes(3, "big"))]
    pista = [EventoMidi(0, b"\xff\x03violin"), EventoMidi(0, bytes([0xC0, programa])),
             EventoMidi(0, bytes([0xB0, 91, 40])), EventoMidi(0, bytes([0xB0, 21, 60])), *extra]
    for ini, dur, tecla, art in notas:
        t = round(ini * Q)
        if art is not None:
            codigo = CODIGO_ARTICULACION[art.removesuffix("+")] | (ACENTO_BIT if art.endswith("+") else 0)
            pista.append(EventoMidi(t, bytes([0xB0, CC_ARTICULACION, codigo])))
        pista += [EventoMidi(t, bytes([0x90, tecla, 80])), EventoMidi(t + round(dur * Q), bytes([0x80, tecla, 0]))]
    pista.sort(key=lambda e: e.tick)
    return midi_a_bytes(Midi(1, Q, [tempo, pista]))


def _teclas_ks(datos: bytes, perfil: sfz.PerfilSfz) -> list[int]:
    ks = set(perfil.ks.values())
    return [e.datos[1] for p in leer_midi(datos).pistas for e in sorted(p, key=lambda e: e.tick)
            if e.es_nota_on and e.datos[1] in ks]


def prueba_articulaciones() -> list[str]:
    fallos = []
    v = sfz.VIOLIN
    datos = _midi([(0, 1, 69, "normal"), (1, 1.05, 71, "legato"), (2, 1, 72, "legato"),
                   (3, 0.2, 74, "staccato"), (3.25, 0.2, 76, "staccato"),      # rápida: spiccato; la 2.ª,
                   (4, 0.3, 74, "staccato"), (5, 1, 72, "normal+")])            # con aire detrás, staccato
    r = sfz.preparar(datos, v)
    esperado = [v.ks[a] for a in ("sustain", "legato", "spiccato", "staccato", "marcato")]
    if _teclas_ks(r.datos, v) != esperado:
        fallos.append(f"keyswitches {_teclas_ks(r.datos, v)}, se esperaba {esperado}")
    if r.articulaciones != {"sustain": 1, "legato": 2, "spiccato": 1, "staccato": 2, "marcato": 1}:
        fallos.append(f"articulaciones: {r.articulaciones}")
    m = leer_midi(r.datos)
    evs = [e for p in m.pistas for e in p if e.es_canal]
    ccs = {e.datos[1] for e in evs if e.tipo == 0xB0}
    if ccs & {91, CC_ARTICULACION} or any(e.tipo == 0xC0 for e in evs):
        fallos.append(f"quedan CC91, CC102 o cambios de programa: {sorted(ccs)}")
    if 21 not in ccs:
        fallos.append("el violín pierde el CC21 (vibrato)")
    if not any(e.tipo == 0xB0 and e.datos[1] == 1 and e.datos[2] == v.marcato_cc1 for e in evs):
        fallos.append("el marcato no lleva su CC1")
    # Cada keyswitch, antes de su nota y soltado antes de ella.
    for p in m.pistas:
        p = sorted(p, key=lambda e: e.tick)
        for k, e in enumerate(p):
            if e.es_nota_on and e.datos[1] in set(v.ks.values()):
                nota = next(x for x in p[k + 1:] if x.es_nota_on and x.datos[1] not in set(v.ks.values()))
                suelta = next(x for x in p[k + 1:] if x.es_nota_off and x.datos[1] == e.datos[1])
                if not (e.tick <= nota.tick and suelta.tick <= nota.tick and p.index(suelta) < p.index(nota)):
                    fallos.append(f"keyswitch {e.datos[1]} en {e.tick} no precede a su nota ({nota.tick})")
    # El violonchelo no tiene CC21 en su SFZ: se quita.
    rc = sfz.preparar(_midi([(0, 1, 48, "normal")], programa=42), sfz.CELLO)
    if any(e.tipo == 0xB0 and e.datos[1] == 21 for p in leer_midi(rc.datos).pistas for e in p if e.es_canal):
        fallos.append("el violonchelo conserva el CC21")
    return fallos


def prueba_pizz_y_acordes() -> list[str]:
    fallos = []
    v = sfz.VIOLIN
    pizz = [EventoMidi(round(2 * Q), bytes([0xC0, sfz.PROGRAMA_PIZZ])), EventoMidi(round(4 * Q), bytes([0xC0, 40]))]
    datos = _midi([(0, 1, 69, "legato"), (1, 1, 71, "legato"),
                   (2, 0.5, 67, None), (3, 0.5, 69, None),                    # pizz
                   (4, 1, 55, "normal"), (4, 1, 62, "normal")], extra=pizz)   # doble cuerda
    r = sfz.preparar(datos, v)
    if r.articulaciones.get("pizz") != 2:
        fallos.append(f"pizz: {r.articulaciones}")
    if r.articulaciones.get("sustain") != 2:
        fallos.append(f"la doble cuerda debería ir en sustain: {r.articulaciones}")
    # Sin marcas (el MIDI crudo de LilyPond): se deduce de las duraciones.
    cruda = sfz.preparar(_midi([(0, 1.05, 69, None), (1, 1, 71, None), (2, 0.15, 72, None), (2.25, 0.15, 74, None)]), v)
    if cruda.articulaciones != {"sustain": 1, "legato": 1, "spiccato": 1, "staccato": 1}:
        fallos.append(f"sin marcas: {cruda.articulaciones}")
    return fallos


def prueba_registro() -> list[str]:
    """La corrección por tecla, si hay calibración: un CC7 antes de cada nota, acotado."""
    fallos = []
    v = sfz.VIOLIN
    corr = v.correccion()
    if not corr:
        return []
    if any(abs(x) > sfz.CORRECCION_MAX_DB for x in corr.values()):
        fallos.append("corrección por tecla sin acotar")
    teclas = sorted(corr, key=lambda t: corr[t])
    baja, alta = teclas[0], teclas[-1]
    r = sfz.preparar(_midi([(0, 1, baja, "normal"), (1, 1, alta, "normal")]), v)
    cc7 = [e.datos[2] for p in leer_midi(r.datos).pistas for e in sorted(p, key=lambda e: e.tick)
           if e.es_canal and e.tipo == 0xB0 and e.datos[1] == 7]
    if len(cc7) != 2 or not cc7[0] < cc7[1]:
        fallos.append(f"CC7 por tecla: {cc7} para {baja} ({corr[baja]:+.1f} dB) y {alta} ({corr[alta]:+.1f} dB)")
    return fallos


def prueba_recurso() -> list[str]:
    """Si sfizz falla, esa pista se rehace con FluidSynth y se avisa; sin sfizz, ni se intenta."""
    fallos = []
    if sfz.perfil_para({40}) is not None and not sfz.SFIZZ.exists():
        fallos.append("perfil disponible sin sfizz")
    original = sfz.comando
    try:
        sfz.comando = lambda perfil, midi, wav, frecuencia=48000: [sys.executable, "-c", "import sys; sys.exit(3)"]
        if sfz.perfil_para({40}) is None:
            return fallos                              # sin sfizz o sin SFZ: la ruta es FluidSynth
        from herramientas import mezcla
        if mezcla.datos_ir() is None:
            return fallos
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            midi = tmp / "x.mid"
            midi.write_bytes(_midi([(0, 1, 69, "normal"), (1, 1, 71, "normal")]))
            mp3, _, error, resumen = compilar._renderizar(midi, tmp / "x", False)
            if not mp3 or "FluidSynth" not in resumen or "sfizz" not in resumen.lower():
                fallos.append(f"sin recurso a FluidSynth: «{error}» «{resumen[:300]}»")
    finally:
        sfz.comando = original
    return fallos


def _cc(datos: bytes, numero: int) -> list[tuple[int, int]]:
    return [(e.tick, e.datos[2]) for p in leer_midi(datos).pistas for e in sorted(p, key=lambda e: e.tick)
            if e.es_canal and e.tipo == 0xB0 and e.datos[1] == numero]


def prueba_valle_legato() -> list[str]:
    """La nota que entra ligada lleva el CC7 que rellena el valle; la que empieza la ligadura, no; y la
    ganancia de la pista devuelve lo que baja el CC7 de base."""
    import math
    fallos = []
    v = sfz.VIOLIN
    r = sfz.preparar(_midi([(0, 1.04, 69, "legato"), (1, 1, 71, "legato"), (3, 1, 72, "normal")]), v)
    cc7 = _cc(r.datos, 7)
    sube = [x for t, x in cc7 if Q <= t < Q + round(0.3 * Q)]
    base = [x for t, x in cc7 if t < Q - 4]
    if r.valles != 1 or not sube or not base or max(sube) <= base[-1] + 20:
        fallos.append(f"valle del legato: {r.valles} rellenos, CC7 {cc7[:8]}")
    if [x for t, x in cc7 if Q // 2 < t < Q - 4]:
        fallos.append("CC7 de valle en la primera nota de la ligadura")
    esperado = 40 * math.log10(sfz.CC7_BASE / v.cc7_base)
    sin_base = v.ganancia() - esperado
    if abs(sin_base - float(v._calibracion().get("ganancia_db", v.ganancia_db))) > 1e-6:
        fallos.append(f"ganancia: {v.ganancia():+.2f} dB no suma el CC7 de base ({esperado:+.2f})")
    # El violonchelo no se compensa.
    rc = sfz.preparar(_midi([(0, 1.04, 50, "legato"), (1, 1, 52, "legato")], programa=42), sfz.CELLO)
    if rc.valles:
        fallos.append("valle compensado en el violonchelo")
    return fallos


def prueba_portamento_por_voces() -> list[str]:
    """Con pitch bend de portamento, dos voces: la llegada y lo que sigue en la otra, con su bend y una
    nota muda que la deja entrar ligada; ninguna nota se pierde y el bend vuelve a 8192 en cada voz."""
    fallos = []
    bend = [EventoMidi(round(1.9 * Q), bytes([0xE0, 0, 48])), EventoMidi(round(1.95 * Q), bytes([0xE0, 0, 56])),
            EventoMidi(round(2.05 * Q), bytes([0xE0, 0, 64]))]
    datos = _midi([(0, 1.04, 69, "legato"), (1, 1.04, 71, "legato"), (1.95, 1.04, 79, "legato"), (3, 1, 77, "legato")],
                  extra=bend)
    partes = sfz.partir_portamentos(datos)
    if len(partes) != 2:
        return [f"portamento: {len(partes)} voces (se esperaban 2)"]
    notas = []
    for k, d in enumerate(partes):
        m = leer_midi(d)
        ons = [e for p in m.pistas for e in p if e.es_nota_on]
        notas.append(sorted(e.datos[1] for e in ons if e.datos[2] > 1))
        bends = [(e.datos[1] | e.datos[2] << 7) for p in m.pistas for e in sorted(p, key=lambda e: e.tick)
                 if e.es_canal and e.tipo == 0xE0]
        if bends and bends[-1] != 8192:
            fallos.append(f"voz {k}: el bend no vuelve a 8192")
        if k == 1 and (not bends or not [e for e in ons if e.datos[2] == 1]):
            fallos.append("la voz de la llegada no lleva el bend o la nota muda")
        if k == 0 and bends:
            fallos.append("la nota que se apaga sigue con el bend")
        marcas = [e for p in m.pistas for e in p if e.es_canal and e.tipo == 0xB0 and e.datos[1] == CC_ARTICULACION]
        if len(marcas) != len(ons):
            fallos.append(f"voz {k}: {len(marcas)} marcas para {len(ons)} notas")
    if notas != [[69, 71], [77, 79]]:
        fallos.append(f"reparto de notas: {notas}")
    simple = _midi([(0, 1, 69, "legato"), (1, 1, 71, "legato")])
    if sfz.partir_portamentos(simple) != [simple]:
        fallos.append("sin portamento, el MIDI no queda igual")
    return fallos


def main() -> int:
    fallos = 0
    for prueba in (prueba_articulaciones, prueba_pizz_y_acordes, prueba_registro, prueba_recurso,
                   prueba_valle_legato, prueba_portamento_por_voces):
        f = prueba()
        print(f"   {prueba.__name__}: {'ok' if not f else '; '.join(f)}")
        fallos += bool(f)
    print("OK: todas las pruebas de la cuerda en SFZ pasan" if not fallos else f"FALLAN {fallos} pruebas")
    return 1 if fallos else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
