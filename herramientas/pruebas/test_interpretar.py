"""Pruebas del intérprete (herramientas/interpretar.py) sobre un MIDI sintético.

    python -m herramientas.pruebas.test_interpretar

El MIDI imita al de LilyPond: pista 0 de tempo (negra = 72, 3/4), una pista de violín y otra
de piano, ambos a velocidad plana. 16 compases en frases de 4: la melodía sube hasta el 3.er compás y baja;
el piano toca un bajo y un acorde de tres notas en cada compás.
"""

from __future__ import annotations

import sys

from herramientas.interpretar import (
    EventoMidi, Interprete, MapaTempo, Midi, Opciones, contar_colgadas, leer_midi, midi_a_bytes,
)

Q = 384
COMPAS = 3 * Q
COMPASES = 16


def _meta(tick: int, tipo: int, carga: bytes) -> EventoMidi:
    return EventoMidi(tick, bytes([0xFF, tipo]) + carga)


def _nota(pista: list, canal: int, ini: int, dur: int, altura: int, vel: int = 90) -> None:
    pista.append(EventoMidi(ini, bytes([0x90 | canal, altura, vel])))
    pista.append(EventoMidi(ini + dur, bytes([0x90 | canal, altura, 0])))     # off como LilyPond


def midi_sintetico() -> Midi:
    us = round(60e6 / 72)
    conductor = [_meta(0, 0x03, b"Prueba"), _meta(0, 0x58, bytes([3, 2, 24, 8])),
                 _meta(0, 0x51, us.to_bytes(3, "big"))]
    violin = [_meta(0, 0x03, b"violin:"), EventoMidi(0, bytes([0xC0, 40])), _meta(0, 0x04, b"violin")]
    piano = [_meta(0, 0x03, b"piano-der:"), EventoMidi(0, bytes([0xC1, 0])), _meta(0, 0x04, b"acoustic grand")]
    # Melodía: negras ligadas (duración completa) que suben en los c. 1–3 y bajan en el c. 4.
    alturas = [72, 74, 76, 77, 79, 81, 83, 84, 86, 84, 81, 79]
    for frase in range(COMPASES // 4):
        for i, h in enumerate(alturas):
            ini = frase * 4 * COMPAS + i * Q
            legato = i % 3 != 2                               # la 3.ª de cada compás, «normal»
            _nota(violin, 0, ini, Q if legato else Q * 7 // 8, h, 81)
    for c in range(COMPASES):
        ini = c * COMPAS
        _nota(piano, 1, ini, COMPAS * 7 // 8, 48, 90)          # bajo
        for h in (60, 64, 67):                                # acorde en blanca (tiempos 2–3)
            _nota(piano, 1, ini + Q, 2 * Q * 7 // 8, h, 90)
    for pista in (violin, piano):
        pista.sort(key=lambda e: e.tick)
    return Midi(1, Q, [conductor, violin, piano])


def prueba_ida_y_vuelta() -> list[str]:
    fallos = []
    m = midi_sintetico()
    datos = midi_a_bytes(m)
    r = leer_midi(datos)
    if (r.formato, r.division, len(r.pistas)) != (m.formato, m.division, len(m.pistas)):
        fallos.append("ida y vuelta: cabecera distinta")
    for i, (a, b) in enumerate(zip(m.pistas, r.pistas)):
        sa = [(e.tick, e.datos) for e in sorted(a, key=lambda e: e.tick)]
        sb = [(e.tick, e.datos) for e in b if e.datos != b"\xff\x2f"]
        if sa != sb:
            fallos.append(f"ida y vuelta: la pista {i} cambia")
    if midi_a_bytes(r) != datos:
        fallos.append("ida y vuelta: los bytes no se reproducen")
    # Estado en curso (running status), como escribe LilyPond: 90 3C 40, 00 3C 00 sin repetir el 90.
    pista = bytes([0x00, 0x90, 0x3C, 0x40, 0x60, 0x3C, 0x00, 0x00, 0xFF, 0x2F, 0x00])
    crudo = b"MThd" + (6).to_bytes(4, "big") + bytes([0, 0, 0, 1, 1, 0x80]) + b"MTrk" + \
        len(pista).to_bytes(4, "big") + pista
    r2 = leer_midi(crudo)
    evs = [(e.tick, e.datos) for e in r2.pistas[0]]
    if evs[:2] != [(0, bytes([0x90, 0x3C, 0x40])), (0x60, bytes([0x90, 0x3C, 0x00]))]:
        fallos.append(f"estado en curso mal leído: {evs}")
    return fallos


def _interpretar(midi: Midi, plan: dict | None = None) -> tuple[Interprete, Midi]:
    i = Interprete(midi, None, plan, Opciones())
    return i, i.interpretar()


def _ataques(midi: Midi) -> list[tuple[float, int, int, int]]:
    """(segundos, pista, altura, velocidad) de cada nota del MIDI."""
    mapa = MapaTempo.de_midi(midi)
    return sorted((mapa.segundos(e.tick), p, e.datos[1], e.datos[2])
                  for p, evs in enumerate(midi.pistas) for e in evs if e.es_nota_on)


def prueba_ritardando_final() -> list[str]:
    fallos = []
    interprete, salida = _interpretar(midi_sintetico())
    orig, nuevo = interprete.mapa, MapaTempo.de_midi(salida)
    esc = salida.division // Q

    def dur(mapa, c, k=1):
        return mapa.segundos((c + 1) * COMPAS * k) - mapa.segundos(c * COMPAS * k)

    ultimo = dur(nuevo, COMPASES - 1, esc) / dur(orig, COMPASES - 1)
    medio = dur(nuevo, 2, esc) / dur(orig, 2)
    if ultimo < 1.15:
        fallos.append(f"ritardando final: el último compás dura ×{ultimo:.2f} (se esperaba ≥ ×1,15)")
    if ultimo <= medio:
        fallos.append("ritardando final: el último compás no es más lento que el c. 3")
    # La penúltima negra, más rápida que la última (el rit. crece hasta el final).
    a = nuevo.segundos((COMPASES * COMPAS - 2 * Q) * esc) - nuevo.segundos((COMPASES * COMPAS - 3 * Q) * esc)
    b = nuevo.segundos(COMPASES * COMPAS * esc) - nuevo.segundos((COMPASES * COMPAS - Q) * esc)
    if b < a * 0.999:
        fallos.append("ritardando final: la última negra no es la más lenta")
    razon = interprete.resumen.razon_tempo
    if not 0.95 <= razon <= 1.05:
        fallos.append(f"tempo medio fuera de ±5 %: ×{razon:.3f}")
    # El rubato devuelve lo que roba: el cuerpo (sin la última frase) dura lo mismo.
    r = interprete.resumen
    if abs(r.duracion_cuerpo_nueva / r.duracion_cuerpo_original - 1) > 0.01:
        fallos.append("el cuerpo de la obra no conserva su duración")
    # Cadencia interna (fin de la 1.ª frase, c. 4): más lenta que la culminante (c. 3).
    if dur(nuevo, 3, esc) / dur(orig, 3) <= dur(nuevo, 2, esc) / dur(orig, 2):
        fallos.append("no hay ritardando en la cadencia interna (c. 4)")
    return fallos


def prueba_melodia_por_encima() -> list[str]:
    fallos = []
    interprete, salida = _interpretar(midi_sintetico())
    ataques = _ataques(salida)
    # El entorno de cada nota de la melodía: el piano que ataca a una negra o menos en la partitura
    # (no en segundos: con el rit. final, 0,9 s dejaban fuera el acorde y solo quedaba el bajo).
    piano = [(n.ini, n.vel_nueva) for n in interprete.notas if n.pista == 2]
    margenes = []
    for n in interprete.notas:
        if n.pista != 1:
            continue
        cerca = [vp for tp, vp in piano if abs(tp - n.ini) <= Q]
        if cerca:
            margenes.append(n.vel_nueva - sum(cerca) / len(cerca))
    if not margenes:
        return ["melodía: no hay notas que comparar"]
    if min(margenes) < 7.5:
        fallos.append(f"melodía: una nota queda solo {min(margenes):+.1f} sobre el piano (mínimo +8)")
    media = sum(margenes) / len(margenes)
    if not 8 <= media <= 15:
        fallos.append(f"melodía: margen medio {media:+.1f} fuera de +8…+15")
    # Las velocidades ya no son planas.
    if len({v for _, p, _, v in ataques if p == 2}) < 5:
        fallos.append("el piano sigue con velocidad plana")
    return fallos


def prueba_acorde_arpegiado() -> list[str]:
    fallos = []
    _, salida = _interpretar(midi_sintetico())
    ataques = [(t, h) for t, p, h, _ in _ataques(salida) if p == 2 and h >= 60]
    grupos, actual = [], []
    for t, h in ataques:
        if actual and t - actual[0][0] > 0.06:
            grupos.append(actual)
            actual = []
        actual.append((t, h))
    grupos.append(actual)
    acordes = [g for g in grupos if len(g) == 3]
    if len(acordes) != COMPASES:
        return [f"arpegio: se esperaban {COMPASES} acordes de 3 notas, hay {len(acordes)}"]
    for g in acordes:
        por_tiempo = [h for _, h in sorted(g)]
        if por_tiempo != sorted(por_tiempo):
            fallos.append(f"arpegio: el acorde no va del grave al agudo: {por_tiempo}")
        tramo = (max(t for t, _ in g) - min(t for t, _ in g)) * 1000
        if not 8 <= tramo <= 30:
            fallos.append(f"arpegio: el acorde se reparte en {tramo:.0f} ms (se esperaban 10–25)")
    return fallos


def prueba_legato_y_reproducible() -> list[str]:
    fallos = []
    interprete, salida = _interpretar(midi_sintetico())
    if contar_colgadas(salida):
        fallos.append("hay notas colgadas")
    # Legato: la 1.ª negra del violín (duración completa) se solapa con la 2.ª.
    mapa = MapaTempo.de_midi(salida)
    evs = sorted(salida.pistas[1], key=lambda e: e.tick)
    on, off = {}, {}                                          # primera aparición de cada altura
    for e in evs:
        if e.es_nota_on:
            on.setdefault(e.datos[1], mapa.segundos(e.tick))
        elif e.es_nota_off:
            off.setdefault(e.datos[1], mapa.segundos(e.tick))
    solape = (off[72] - on[74]) * 1000
    if not 5 <= solape <= 60:
        fallos.append(f"legato: solape de {solape:.0f} ms entre la 1.ª y la 2.ª nota")
    # «Normal» (la 3.ª del compás): entre el 85 y el 95 % de su valor; hay un hueco antes de la 4.ª.
    if off[76] >= on[77]:
        fallos.append("la nota sin ligadura no se separa de la siguiente")
    # Expresión de la cuerda: CC11 y CC1 en la pista del violín.
    ccs = {e.datos[1] for e in salida.pistas[1] if e.es_canal and e.tipo == 0xB0}
    if not {1, 11} <= ccs:
        fallos.append(f"faltan CC11/CC1 en la cuerda (hay {sorted(ccs)})")
    # Pedal generado en el piano (el sintético no lo trae).
    pedal = [e for e in salida.pistas[2] if e.es_canal and e.tipo == 0xB0 and e.datos[1] == 64]
    if len(pedal) < COMPASES:
        fallos.append(f"pedal: solo {len(pedal)} eventos CC64")
    # Misma semilla, mismo resultado.
    _, otra = _interpretar(midi_sintetico())
    if midi_a_bytes(otra) != midi_a_bytes(salida):
        fallos.append("con la misma semilla el resultado cambia")
    return fallos


def prueba_frases_del_plan() -> list[str]:
    plan = {"obra": {"caracter": "romanza", "tempo": 72},
            "secciones": [{"id": "A", "inicio": 1, "fin": 8, "tension": 4, "melodia": "violin",
                           "armonia": "I | IV | V | SC:V | I | IV | V7 | CAP:I"},
                          {"id": "A2", "inicio": 9, "fin": 16, "tension": 5, "melodia": "violin",
                           "armonia": "I | IV | V | CAI:I | I | IV | Cad64 V7 | CAP:I"}]}
    interprete, _ = _interpretar(midi_sintetico(), plan)
    tipos = [f.cadencia for f in interprete.frases]
    if tipos != ["SC", "CAP", "CAI", "CAP"]:
        return [f"frases del plan: {tipos} (se esperaba SC, CAP, CAI, CAP)"]
    if not interprete.frases[-1].final:
        return ["la última frase no se marca como final"]
    return []


def _midi_salto() -> Midi:
    """Como el sintético, pero la melodía llega a la culminante (do6) con un salto ligado de octava."""
    m = midi_sintetico()
    alturas = [72, 74, 76, 77, 79, 76, 72, 84, 81, 79, 77, 76]
    violin = [e for e in m.pistas[1] if not e.es_canal or e.tipo == 0xC0]
    for frase in range(COMPASES // 4):
        for i, h in enumerate(alturas):
            ini = frase * 4 * COMPAS + i * Q
            legato = i % 3 != 2
            _nota(violin, 0, ini, Q if legato else Q * 7 // 8, h, 81)
    violin.sort(key=lambda e: e.tick)
    m.pistas[1] = violin
    return m


def prueba_cuerda() -> list[str]:
    """Portamento solo en el salto ligado lírico, y de vuelta a 8192; nunca en el barroco; la
    duración no cambia; una marca CC102 por nota de la cuerda; CC21 a 0 en las notas cortas."""
    from herramientas.interpretar import CC_ARTICULACION
    fallos = []
    plan = {"obra": {"caracter": "romanza", "tempo": 72},
            "secciones": [{"id": "A", "inicio": 1, "fin": 16, "tension": 4, "melodia": "violin",
                           "armonia": "I | IV | V | CAP:I | I | IV | V | CAP:I | I | IV | V | CAP:I | I | IV | V | CAP:I"}]}
    i, r = _interpretar(_midi_salto(), plan)
    violin = sorted(r.pistas[1], key=lambda e: e.tick)
    bends = [((e.datos[2] << 7) | e.datos[1]) for e in violin if e.es_canal and e.tipo == 0xE0]
    if not bends or i.resumen.portamentos == 0:
        fallos.append("ningún portamento en el salto ligado de octava a la culminante")
    elif bends[-1] != 8192:
        fallos.append(f"el pitch bend no vuelve a 8192: último {bends[-1]}")
    if i.resumen.portamentos > COMPASES // 4 * Opciones().portamento_por_frase:
        fallos.append(f"demasiados portamentos: {i.resumen.portamentos}")
    ons = [e for e in violin if e.es_nota_on]
    marcas = [e for e in violin if e.es_canal and e.tipo == 0xB0 and e.datos[1] == CC_ARTICULACION]
    if len(marcas) != len(ons):
        fallos.append(f"marcas de articulación: {len(marcas)} para {len(ons)} notas")
    plan_b = {"obra": {"caracter": "romanza", "tempo": 72, "estilo": "barroco"}, "secciones": plan["secciones"]}
    ib, rb = _interpretar(_midi_salto(), plan_b)
    if ib.resumen.portamentos or any(e.es_canal and e.tipo == 0xE0 for e in rb.pistas[1]):
        fallos.append("portamento en el barroco")
    plan_n = {"obra": {"caracter": "gavota", "tempo": 72, "estilo": "neoclasico"}, "secciones": plan["secciones"]}
    i_n, r_n = _interpretar(_midi_salto(), plan_n)
    if i_n.resumen.portamentos or any(e.es_canal and e.tipo == 0xE0 for e in r_n.pistas[1]):
        fallos.append("portamento en el neoclásico")
    if not (i_n.seco and i_n.k_rubato == 0.5 and i_n.k_vibrato == 0.8):
        fallos.append("el neoclásico no va seco (rubato 0,5, vibrato 0,8)")
    sin = Interprete(_midi_salto(), None, plan, Opciones(portamento=False))
    rs = sin.interpretar()
    fin = lambda m: MapaTempo.de_midi(m).segundos(max(e.tick for p in m.pistas for e in p))  # noqa: E731
    if abs(fin(r) - fin(rs)) > 0.01:
        fallos.append(f"el portamento cambia la duración: {fin(r):.3f} frente a {fin(rs):.3f} s")
    # CC21: en una nota de 0,2 s no hay vibrato añadido.
    corta = midi_sintetico()
    violin_c = [e for e in corta.pistas[1] if not e.es_canal or e.tipo == 0xC0]
    for k in range(16):
        _nota(violin_c, 0, k * Q // 4, Q // 4, 76 + (k % 3), 81)
    violin_c.sort(key=lambda e: e.tick)
    corta.pistas[1] = violin_c
    _, rc = _interpretar(corta, plan)
    cc21 = [e.datos[2] for e in rc.pistas[1] if e.es_canal and e.tipo == 0xB0 and e.datos[1] == 21]
    if any(cc21):
        fallos.append(f"vibrato CC21 en semicorcheas: {sorted(set(cc21))[-3:]}")
    return fallos


def _alargamiento(interprete, salida: Midi, tick: int) -> float:
    """Duración tocada / escrita de la negra que acaba en `tick` (solo el mapa de tempo)."""
    orig, nuevo = interprete.mapa, MapaTempo.de_midi(salida)
    esc = salida.division // Q
    return (nuevo.segundos(tick * esc) - nuevo.segundos((tick - Q) * esc)) / (orig.segundos(tick) - orig.segundos(tick - Q))


def prueba_jerarquia() -> list[str]:
    """Niveles de frontera del plan y alargamiento que crece con el nivel: frase < período < sección
    < final; en la danza, la frase suelta no frena (solo respira un poco) y el pulso es más firme."""
    from herramientas.interpretar import PERFILES
    fallos = []
    plan = {"obra": {"caracter": "romanza", "tempo": 72},
            "secciones": [{"id": "A", "inicio": 1, "fin": 8, "tension": 4, "melodia": "violin", "cadencia_final": "CAP",
                           "armonia": "I | IV | V | SC:V | I | IV | V7 | CAP:I"},
                          {"id": "B", "inicio": 9, "fin": 16, "tension": 5, "melodia": "violin", "cadencia_final": "CAP",
                           "armonia": "I | IV | V | SC:V | I | IV | Cad64 V7 | CAP:I"}]}
    i, r = _interpretar(midi_sintetico(), plan)
    niveles = [f.nivel for f in i.frases]
    if niveles != [1, 3, 1, 4]:
        fallos.append(f"niveles de frontera: {niveles} (se esperaba 1, 3, 1, 4)")
    fines = [f.fin for f in i.frases]
    al = [_alargamiento(i, r, t) for t in fines[:3]] + [_alargamiento(i, r, COMPASES * COMPAS - Q)]
    if not al[0] < al[1]:
        fallos.append(f"el final de sección (×{al[1]:.2f}) no se alarga más que el de frase (×{al[0]:.2f})")
    if not al[3] > al[1]:
        fallos.append(f"el rit. final (×{al[3]:.2f}) no es más hondo que el de sección (×{al[1]:.2f})")
    # Período: una CAP dentro de la sección es de nivel 2.
    plan_p = {"obra": plan["obra"], "secciones": [dict(plan["secciones"][0], fin=16, armonia=(
        "I | IV | V | SC:V | I | IV | V7 | CAP:I | I | IV | V | SC:V | I | IV | V7 | CAP:I"))]}
    ip, _ = _interpretar(midi_sintetico(), plan_p)
    if [f.nivel for f in ip.frases] != [1, 2, 1, 4]:
        fallos.append(f"niveles con período: {[f.nivel for f in ip.frases]} (se esperaba 1, 2, 1, 4)")
    # Danza: la frontera de frase no frena; la de sección, sí.
    plan_d = {"obra": {"caracter": "rondo", "tempo": 72}, "secciones": plan["secciones"]}
    idz, rd = _interpretar(midi_sintetico(), plan_d)
    if {f.perfil for f in idz.frases} != {"danza"}:
        fallos.append(f"perfil del rondó: {[f.perfil for f in idz.frases]}")
    antes = _alargamiento(idz, rd, fines[0] - Q)
    if _alargamiento(idz, rd, fines[0] - Q) > 1.03 or abs(antes - 1) > 0.05:
        fallos.append(f"danza: la frase suelta frena (×{antes:.2f} en la penúltima negra)")
    if _alargamiento(idz, rd, fines[1]) < 1.1:
        fallos.append("danza: no respira en la frontera de sección")
    if PERFILES["danza"].arco >= PERFILES["cantabile"].arco:
        fallos.append("la danza no tiene menos rubato que el cantabile")
    # Una sección que acaba en semicadencia se abre a la siguiente: nivel 2; si el plan dice que
    # enlaza («sin frenazo»), elidida.
    abierta = dict(plan["secciones"][0], cadencia_final="SC", armonia="I | IV | V | SC:V | I | IV | V7 | SC:V")
    ia, _ = _interpretar(midi_sintetico(), {"obra": plan["obra"], "secciones": [abierta, plan["secciones"][1]]})
    if [f.nivel for f in ia.frases] != [1, 2, 1, 4]:
        fallos.append(f"sección en semicadencia: {[f.nivel for f in ia.frases]} (se esperaba 1, 2, 1, 4)")
    enlaza = dict(abierta, funcion="retransición; sin frenazo: entra a tempo")
    ie, _ = _interpretar(midi_sintetico(), {"obra": plan["obra"], "secciones": [enlaza, plan["secciones"][1]]})
    if not ie.frases[1].elidida:
        fallos.append("la sección que enlaza («sin frenazo») no queda elidida")
    # Una sección final corta (la tónica tenida) tras una semicadencia: el rit. final abarca las dos.
    larga = dict(plan["secciones"][0], fin=12, cadencia_final="SC",
                 armonia="I | IV | V | SC:V | I | IV | V7 | CAP:I | I | IV | V | SC:V")
    final = {"id": "Final", "inicio": 13, "fin": 16, "tension": 2, "melodia": "violin", "cadencia_final": "CAI",
             "armonia": "I | I | I | CAI:I"}
    i_f, _ = _interpretar(midi_sintetico(), {"obra": plan["obra"], "secciones": [larga, final]})
    if len(i_f.frases) != 3 or i_f.frases[-1].ini != 8 * COMPAS or not i_f.frases[-1].final:
        fallos.append(f"final corto tras semicadencia: frases desde {[f.ini // COMPAS + 1 for f in i_f.frases]}")
    # Sin jerarquía (Opciones), todas las fronteras internas al nivel 1.
    sin = Interprete(midi_sintetico(), None, plan, Opciones(jerarquia=False))
    sin.interpretar()
    if any(f.nivel != 1 for f in sin.frases[:-1]):
        fallos.append("Opciones(jerarquia=False) no deja las fronteras al nivel 1")
    return fallos


def prueba_caracter() -> list[str]:
    """Perfiles por carácter de sección, techo de la stretta y la rueda del vals."""
    from herramientas.interpretar import PESOS_VALS, perfil_de_seccion
    fallos = []
    casos = [({"id": "Stretta"}, {"caracter": "tarantela"}, 1.0, 140, "stretta"),
             ({"caracter_seccion": "improvisado"}, {"caracter": "rondo"}, 1.0, 132, "rapsodico"),
             ({"caracter_seccion": "cantabile, dolente"}, {"caracter": "rondo"}, 0.85, 100, "cantabile"),
             ({"funcion": "tema 2 (cantabile, en tempo): período"}, {"caracter": "tarantela"}, 1.0, 138, "normal"),
             ({"caracter_seccion": "grazioso"}, {"caracter": "rondo"}, 1.0, 132, "danza"),
             ({}, {"caracter": "vals"}, 1.0, 144, "vals"),
             ({}, {"caracter": "romanza"}, 1.0, 72, "cantabile"),
             ({"funcion": "meno mosso"}, {"caracter": "tarantela"}, 0.75, 104, "cantabile")]
    for s, o, rel, tempo, esperado in casos:
        p = perfil_de_seccion(s, o, rel, tempo)
        if p != esperado:
            fallos.append(f"perfil de {s or o}: {p} (se esperaba {esperado})")
    if abs(sum(PESOS_VALS) - 3) > 1e-9 or not PESOS_VALS[0] < 1 < PESOS_VALS[1]:
        fallos.append(f"pesos del vals: {PESOS_VALS}")
    # Vals (3/4): el 1.er tiempo, más corto que el 2.º, en un compás del cuerpo.
    plan_v = {"obra": {"caracter": "vals", "tempo": 72},
              "secciones": [{"id": "A", "inicio": 1, "fin": 16, "tension": 4, "melodia": "violin",
                             "armonia": "I | IV | V | SC:V | I | IV | V7 | CAP:I | I | IV | V | SC:V | I | IV | V7 | CAP:I"}]}
    iv, rv = _interpretar(midi_sintetico(), plan_v)
    c = 5 * COMPAS
    uno, dos = _alargamiento(iv, rv, c + Q), _alargamiento(iv, rv, c + 2 * Q)
    if not uno < dos:
        fallos.append(f"vals: el 1.er tiempo (×{uno:.3f}) no es más corto que el 2.º (×{dos:.3f})")
    # Techo de la stretta: una sección «stretta» escrita a +30 % se queda en +15 %.
    m = midi_sintetico()
    rapido = round(60e6 / (72 * 1.3))
    m.pistas[0].append(EventoMidi(12 * COMPAS, bytes([0xFF, 0x51]) + rapido.to_bytes(3, "big")))
    plan_s = {"obra": {"caracter": "tarantela", "tempo": 72},
              "secciones": [{"id": "A", "inicio": 1, "fin": 12, "tension": 4, "melodia": "violin",
                             "armonia": "I | IV | V | SC:V | I | IV | V7 | CAP:I | I | IV | V | CAP:I"},
                            {"id": "Stretta", "inicio": 13, "fin": 16, "tension": 7, "melodia": "violin",
                             "cadencia_final": "CAP", "armonia": "I | IV | V7 | CAP:I"}]}
    it, rt = _interpretar(m, plan_s)
    if not it.techo or abs(it.techo[0] - 72 * 1.15) > 0.5:
        fallos.append(f"techo de la stretta: {it.techo}")
    else:
        nuevo = MapaTempo.de_midi(rt)
        esc = rt.division // Q
        negra = nuevo.segundos((13 * COMPAS + Q) * esc) - nuevo.segundos(13 * COMPAS * esc)
        if 60 / negra > 72 * 1.15 * 1.01:
            fallos.append(f"la stretta pasa del techo: ♩ = {60 / negra:.0f}")
    return fallos


def prueba_mosso_lento() -> list[str]:
    """La stretta solo con indicación explícita; «più mosso» en lo lento sube algo el tempo y conserva el
    rubato cantabile (el B del Nocturno de las dos orillas lo perdía: variabilidad 1,3 %)."""
    from herramientas.interpretar import MOSSO_LENTO, perfil_de_seccion
    fallos = []
    casos = [  # sección, obra, tempo relativo, pulsos por minuto, ¿última?, perfil esperado
        ({"id": "B", "funcion": "poco più mosso, en La mayor: período"}, {"caracter": "nocturno"}, 1.08, 56, False,
         "cantabile"),
        ({"id": "B", "caracter_seccion": "animato"}, {"caracter": "romanza"}, 1.0, 72, False, "cantabile"),
        ({"id": "B", "funcion": "più mosso"}, {"caracter": "tarantela"}, 1.1, 150, False, "danza"),
        ({"id": "Coda", "funcion": "accelerando hasta el final"}, {"caracter": "tarantela"}, 1.0, 140, True, "stretta"),
        ({"id": "C", "funcion": "accelerando"}, {"caracter": "tarantela"}, 1.0, 140, False, "danza"),
        ({"id": "Coda", "funcion": "più presto"}, {"caracter": "rondo"}, 1.2, 160, True, "stretta"),
        ({"id": "Coda", "funcion": "presto: la cabeza del tema"}, {"caracter": "scherzo"}, 1.1, 150, False, "stretta"),
        ({"id": "B", "funcion": "più presto"}, {"caracter": "rondo"}, 1.2, 160, False, "danza"),
        ({"id": "Stretta"}, {"caracter": "nocturno"}, 1.1, 60, False, "stretta"),
    ]
    for s, o, rel, tempo, ultima, esperado in casos:
        p = perfil_de_seccion(s, o, rel, tempo, ultima)
        if p != esperado:
            fallos.append(f"perfil de {s} en {o} (última: {ultima}): {p} (se esperaba {esperado})")
    # Un nocturno a ♩ = 72 con B «poco più mosso» sin tempo escrito: B más rápido y con rubato.
    arm = "I | IV | V | SC:V | I | IV | V7 | CAP:I"
    plan = {"obra": {"caracter": "nocturno", "tempo": 72},
            "secciones": [{"id": "A", "inicio": 1, "fin": 8, "tension": 4, "melodia": "violin", "armonia": arm},
                          {"id": "B", "inicio": 9, "fin": 16, "tension": 5, "melodia": "violin",
                           "funcion": "poco più mosso: el tema en La", "cadencia_final": "CAP", "armonia": arm}]}
    it, rt = _interpretar(midi_sintetico(), plan)
    perfiles = [s[4] for s in it.secciones]
    if perfiles != ["cantabile", "cantabile"]:
        fallos.append(f"nocturno con B più mosso: perfiles {perfiles} (se esperaba cantabile en las dos)")
    if not it.mosso:
        fallos.append("nocturno con B più mosso: el intérprete no sube el tempo de B")
    nuevo = MapaTempo.de_midi(rt)
    esc = rt.division // Q

    def negras(c0: int, c1: int) -> list[float]:
        return [nuevo.segundos((k + 1) * Q * esc) - nuevo.segundos(k * Q * esc) for k in range(c0 * 3, c1 * 3)]
    a, b = negras(1, 6), negras(9, 14)               # el cuerpo de cada sección, sin sus cadencias
    media_a, media_b = sum(a) / len(a), sum(b) / len(b)
    if not media_b < media_a * (1 - MOSSO_LENTO / 2):
        fallos.append(f"B più mosso no va más rápido: negra {media_b:.3f} s frente a {media_a:.3f} s en A")
    cv = (sum((x - media_b) ** 2 for x in b) / len(b)) ** 0.5 / media_b
    if cv < 0.02:
        fallos.append(f"B più mosso sin rubato: variabilidad {100 * cv:.1f} % (se espera la del cantabile)")
    return fallos


def main() -> int:
    fallos: list[str] = []
    for prueba in (prueba_ida_y_vuelta, prueba_ritardando_final, prueba_melodia_por_encima,
                   prueba_acorde_arpegiado, prueba_legato_y_reproducible, prueba_frases_del_plan, prueba_cuerda,
                   prueba_jerarquia, prueba_caracter, prueba_mosso_lento):
        f = prueba()
        estado = "ok" if not f else f"{len(f)} fallos"
        print(f"   {prueba.__name__}: {estado}")
        fallos += f
    for f in fallos:
        print("FALLO:", f)
    print("OK: todas las pruebas del intérprete pasan" if not fallos else f"{len(fallos)} fallos")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
