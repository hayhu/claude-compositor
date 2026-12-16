"""Encargo «vals» compuesto con music.build: Tempo di valse para violín y piano.

La menor, 3/4, negra = 144, 48 compases: A (16, la menor) + B (16, do mayor) + A′ (16, la menor: reexposición
a dos octavas —violín arriba, piano abajo—, cadencia rota y coda).

Herramientas de music.build: harmony.set_key/set_bars por sección; el acompañamiento de A sale de sus generadores
(harmony.comp «quarter_stabs» para los acordes en 2 y 3, harmony.harmonize para el bajo) y lo retoco con
voice.set_bar / voice.replace_range (enlaces de voces e inversiones del bajo); el tema se guarda con motif.save y
reaparece con voice.from_motif (igual y una 8.ª arriba); la vuelta de B va en terceras del piano con
harmony.diatonic_transpose; form.create_section / form.build; dinámicas, curvas CC 11 y rit.; rules.check.

Uso (servidor en marcha): python -I componer_vals_examen.py
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from comun import Sesion, b  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
S = Sesion(AQUI)
ll = S.ll


def seccion(nombre: str, n: int, voces=("violin", "piano_der", "piano_izq")) -> None:
    for v in voces:
        m = S.compases(v)
        assert m == n, f"{nombre}: {v} tiene {m} compases, no {n}"
    ll("rules.check", exigir_ok=False)
    ll("form.create_section", {"name": nombre, "measures": n})
    for v in voces:
        ll("voice.delete", {"name": v})


ll("score.clear")
ll("score.set_metadata", {"title": "Vals (music.build)", "tempo": 144, "time_signature": "3/4"})
ll("instrument.info", {"instrument": "violin"})

# ======================= A (16 c.), la menor =======================
ll("harmony.set_key", {"key": "A minor"})
ll("harmony.set_bars", {"bars": "1:Am 2:E7 3:G7 4:C 5:F 6:Dm 7:E7 8:E7 "
                                "9:Am 10:E7 11:G7 12:C 13:Dm 14:Am 15:E7 16:Am"})
ll("harmony.chord_progression", {"progression": "i V7 VII7 III VI iv V7 V7 i V7 VII7 III iv i V7 i"})
ll("voice.create", {"name": "tema", "notes": b(
    "E5/h A5/q",          # 1  Am
    "G#5/h F5/q",         # 2  E7 (fa: 9.ª menor)
    "D5/h G5/q",          # 3  G7 — secuencia un tono abajo
    "F5/h E5/q")})        # 4  C
ll("motif.save", {"voice": "tema", "motif_name": "tema", "start_note": 0})
ll("voice.create", {"name": "continuacion", "notes": b(
    "C6/dq B5/e A5/q",    # 5  F
    "F5/h D5/q",          # 6  Dm
    "C5/h B4/q",          # 7  E7 (apoyatura do–si)
    "E5/h r/q")})         # 8  semicadencia
ll("voice.create", {"name": "cadencia", "notes": b(
    "F5/q A5/q D6/q",     # 13 Dm: la cima de A
    "C6/q B5/q A5/q",     # 14 Am/E (6/4 cadencial)
    "G#5/q B5/q E5/q",    # 15 E7
    "A5/h r/q")})         # 16 Am
ll("voice.concat", {"voice_names": "tema, continuacion, tema, cadencia", "target_voice": "violin"})
for v in ("tema", "continuacion", "cadencia"):
    ll("voice.delete", {"name": v})
# Acompañamiento con sus generadores: acordes en 2 y 3 y fundamentales en el bajo...
ll("harmony.comp", {"target_voice": "piano_der", "octave": 3, "style": "quarter_stabs"})
ll("query.voice", {"voice": "piano_der"})
ll("harmony.harmonize", {"voice": "violin", "target_voice": "piano_izq", "octave": 2})
ll("query.voice", {"voice": "piano_izq"})
# ...y retoques: enlace de voces por grado conjunto (el generador pone todo en estado fundamental)...
E7 = "r/q <G#3 B3 D4 E4>/q <G#3 B3 D4 E4>/q"
for compas, notas in [(2, "r/q <G#3 B3 D4 E4>/q <G#3 B3 D4 E4>/q"),
                      (4, "r/q <G3 C4 E4>/q <G3 C4 E4>/q"),
                      (5, "r/q <A3 C4 F4>/q <A3 C4 F4>/q"),
                      (6, "r/q <A3 D4 F4>/q <A3 D4 F4>/q"),
                      (7, E7), (8, E7), (10, E7),
                      (12, "r/q <G3 C4 E4>/q <G3 C4 E4>/q"),
                      (13, "r/q <A3 D4 F4>/q <A3 D4 F4>/q"),
                      (15, E7),
                      (16, "r/q <A3 C4 E4>/q r/q")]:
    ll("voice.set_bar", {"voice": "piano_der", "bar": compas, "notes": notas})
# ...y un bajo con línea: inversiones (bajada cromática la–sol♯–sol), notas de paso en el 3.er tiempo y el 6/4
# cadencial; los demás compases se quedan con la fundamental que dio harmony.harmonize.
for compas, notas in [(2, "G#2/dh"), (4, "C3/h A2/q"), (8, "E2/h G#2/q"), (10, "G#2/dh"),
                      (12, "C3/h C#3/q"), (13, "D3/dh"), (14, "E2/dh"), (16, "A1/q r/q r/q")]:
    ll("voice.set_bar", {"voice": "piano_izq", "bar": compas, "notes": notas})
ll("query.voice", {"voice": "piano_izq"})
ll("harmony.suggest_harmony", {"voice": "violin"}, exigir_ok=False)
ll("harmony.set_bars", {"bars": "1:Am 2:E7 3:G7 4:C 5:F 6:Dm 7:E7 8:E7 "
                                "9:Am 10:E7 11:G7 12:C 13:Dm 14:Am 15:E7 16:Am"})
seccion("A", 16)

# ======================= B (16 c.), do mayor =======================
ll("harmony.set_key", {"key": "C major"})
ll("harmony.set_bars", {"bars": "1:C 2:Am 3:Dm7 4:G7 5:Em 6:A7 7:D7 8:G "
                                "9:C 10:Am 11:Dm7 12:G7 13:F 14:Fm 15:G7 16:C"})
# Ritmo nuevo (breve–larga: acento en el 2.º tiempo) y el violín más grave, dolce.
ll("voice.create", {"name": "frase_b", "notes": b(
    "G4/q E5/h", "D5/q C5/h", "A4/q F5/h", "E5/q D5/h")})
ll("motif.save", {"voice": "frase_b", "motif_name": "frase_b", "start_note": 0})
ll("voice.create", {"name": "b_medio", "notes": b(
    "B4/q G5/h",              # 5 Em
    "G5/q F5/q E5/q",         # 6 A7
    "F#5/q A5/q C6/q",        # 7 D7
    "B5/h r/q")})             # 8 G (semicadencia)
ll("voice.create", {"name": "b_final", "notes": b(
    "A5/h G5/q~tie",          # 13 F   hemiolia: la–sol–fa de dos tiempos
    "G5/q F5/h",              # 14 Fm
    "E5/q D5/q B4/q",         # 15 G7
    "C5/h E5/q")})            # 16 C (mi: arranque hacia A′)
ll("voice.concat", {"voice_names": "frase_b, b_medio, frase_b, b_final", "target_voice": "violin"})
# La vuelta de la frase (cc. 9–12) la dobla el piano una 3.ª abajo, en la escala (transporte diatónico).
ll("harmony.diatonic_transpose", {"voice": "frase_b", "steps": -2, "target_voice": "terceras"})
ll("query.voice", {"voice": "terceras"})
ll("voice.create", {"name": "der_b1", "notes": b(*["r/dh"] * 8)})
ll("voice.create", {"name": "der_b3", "notes": b("r/h <C5 F5>/q", "r/h <Ab4 C5>/q",
                                                  "r/h <F4 G4 B4>/q", "r/dh")})
ll("voice.concat", {"voice_names": "der_b1, terceras, der_b3", "target_voice": "piano_der"})
for v in ("frase_b", "b_medio", "b_final", "terceras", "der_b1", "der_b3"):
    ll("voice.delete", {"name": v})
# La mano izquierda lleva ahora el vals entero (bajo y acordes): textura distinta de A.
ll("voice.create", {"name": "piano_izq", "notes": b(
    "C3/q <G3 C4 E4>/q <G3 C4 E4>/q",
    "A2/q <A3 C4 E4>/q <A3 C4 E4>/q",
    "D3/q <A3 C4 F4>/q <A3 C4 F4>/q",
    "G2/q <G3 B3 F4>/q <G3 B3 F4>/q",
    "E2/q <G3 B3 E4>/q <G3 B3 E4>/q",
    "A2/q <G3 C#4 E4>/q <G3 C#4 E4>/q",
    "D3/q <F#3 A3 C4>/q <F#3 A3 C4>/q",
    "G2/q <G3 B3 D4>/q B2/q",
    "C3/q <G3 C4 E4>/q <G3 C4 E4>/q",
    "A2/q <A3 C4 E4>/q <A3 C4 E4>/q",
    "D3/q <A3 C4 F4>/q <A3 C4 F4>/q",
    "G2/q <G3 B3 F4>/q <G3 B3 F4>/q",
    "F2/q <A3 C4 F4>/q <A3 C4 F4>/q",
    "F2/q <Ab3 C4 F4>/q <Ab3 C4 F4>/q",
    "G2/q <G3 B3 D4 F4>/q <G3 B3 D4 F4>/q",
    "C3/q <G3 C4 E4>/q <G#3 B3 E4>/q")})
ll("harmony.suggest_harmony", {"voice": "violin"}, exigir_ok=False)
ll("harmony.set_key", {"key": "C major"})
ll("harmony.set_bars", {"bars": "1:C 2:Am 3:Dm7 4:G7 5:Em 6:A7 7:D7 8:G "
                                "9:C 10:Am 11:Dm7 12:G7 13:F 14:Fm 15:G7 16:C"})
seccion("B", 16)

# ======================= A′ (16 c.), la menor =======================
ll("harmony.set_key", {"key": "A minor"})
ll("harmony.set_bars", {"bars": "1:Am 2:E7 3:G7 4:C 5:F 6:Dm 7:E7 8:F "
                                "9:Dm 10:Am 11:E7 12:Am 13:Am 14:E7 15:Am 16:Am"})
# Reexposición a dos octavas: el tema una 8.ª arriba en el violín y en su altura en el piano.
ll("voice.from_motif", {"voice_name": "violin", "motif_name": "tema", "transform": "transpose",
                        "interval": "P8", "direction": "up"})
ll("voice.append", {"name": "violin", "notes": b(
    "C6/dq B5/e A5/q",        # 5  F
    "F5/h D5/q",              # 6  Dm
    "E5/q G#5/q B5/q",        # 7  E7
    "C6/h A5/q",              # 8  F: cadencia rota
    "F5/q A5/q D6/q",         # 9  Dm
    "C6/q B5/q A5/q",         # 10 Am/E
    "G#5/q B5/q E5/q",        # 11 E7
    "A5/dh",                  # 12 Am: cadencia perfecta
    "E5/dh",                  # 13 coda: el violín sostiene, el piano recuerda el tema
    "D5/h B4/q",              # 14
    "C5/h B4/q",              # 15
    "A4/q r/q r/q")})         # 16
ll("voice.from_motif", {"voice_name": "piano_der", "motif_name": "tema"})
ll("voice.create", {"name": "violin_5_8", "notes": b("C6/dq B5/e A5/q", "F5/h D5/q",
                                                     "E5/q G#5/q B5/q", "C6/h A5/q")})
ll("transform.transpose", {"voice": "violin_5_8", "interval": "P8", "direction": "down",
                           "target_voice": "der_5_8"})
ll("voice.create", {"name": "der_9_16", "notes": b(
    "r/q <A4 D5>/q <A4 D5>/q",
    "r/q <A4 C5>/q <A4 C5>/q",
    "r/q <G#4 B4 D5>/q <G#4 B4 D5>/q",
    "<A4 C5 E5>/q r/q r/q",
    "E4/h A4/q",              # 13 el tema, piano solo, en voz baja
    "G#4/h F4/q",
    "<C4 E4>/dh",
    "<A3 C4 E4>/q r/q r/q")})
ll("voice.concat", {"voice_names": "piano_der, der_5_8, der_9_16", "target_voice": "der_total"})
for v in ("piano_der", "violin_5_8", "der_5_8", "der_9_16"):
    ll("voice.delete", {"name": v})
ll("voice.concat", {"voice_names": "der_total", "target_voice": "piano_der"})
ll("voice.delete", {"name": "der_total"})
ll("voice.create", {"name": "piano_izq", "notes": b(
    "A2/q <A3 C4 E4>/q <A3 C4 E4>/q",
    "G#2/q <B3 D4 E4>/q <B3 D4 E4>/q",
    "G2/q <B3 D4 F4>/q <B3 D4 F4>/q",
    "C3/q <G3 C4 E4>/q <G3 C4 E4>/q",
    "F2/q <A3 C4>/q <A3 C4>/q",
    "D2/q <A3 D4>/q <A3 D4>/q",
    "E2/q <G#3 D4>/q <G#3 D4>/q",
    "F2/q <A3 C4>/q <A3 C4>/q",
    "D3/q <A3 F4>/q <A3 F4>/q",
    "E2/q <A3 C4>/q <A3 C4>/q",
    "E2/q <G#3 D4>/q <G#3 D4>/q",
    "A2/q <A3 C4 E4>/q r/q",
    "A2/dh", "E2/dh", "A2/dh",
    "<A1 A2>/q r/q r/q")})
ll("harmony.suggest_harmony", {"voice": "violin"}, exigir_ok=False)
ll("harmony.set_key", {"key": "A minor"})
ll("harmony.set_bars", {"bars": "1:Am 2:E7 3:G7 4:C 5:F 6:Dm 7:E7 8:F "
                                "9:Dm 10:Am 11:E7 12:Am 13:Am 14:E7 15:Am 16:Am"})
seccion("A2", 16)

ll("form.describe")
ll("form.build")

# ======================= instrumentos, dinámica, agógica =======================
ll("score.assign_instrument", {"voice": "violin", "instrument": "violin"})
ll("score.assign_instrument", {"voice": "piano_der", "instrument": "piano"})
ll("score.assign_instrument", {"voice": "piano_izq", "instrument": "piano"})
ll("voice.set_dynamics", {"voice": "violin", "dynamics": "mf"})
ll("voice.set_dynamics", {"voice": "piano_der", "dynamics": "p"})
ll("voice.set_dynamics", {"voice": "piano_izq", "dynamics": "mp"})
ll("voice.add_expression_curve", {"voice": "violin", "start_bar": 9, "end_bar": 13,
                                  "from_value": 80, "to_value": 110, "curve": "exponential"})
ll("voice.add_expression_curve", {"voice": "violin", "start_bar": 17, "end_bar": 28,
                                  "from_value": 65, "to_value": 90, "curve": "linear"})
ll("voice.add_expression_curve", {"voice": "violin", "start_bar": 29, "end_bar": 33,
                                  "from_value": 80, "to_value": 120, "curve": "exponential"})
ll("voice.add_expression_curve", {"voice": "violin", "start_bar": 41, "end_bar": 48,
                                  "from_value": 100, "to_value": 50, "curve": "linear"})
ll("score.set_tempo_change", {"start_bar": 45, "end_bar": 48, "to_bpm": 112, "curve": "exponential"})

# ======================= comprobaciones =======================
ll("voice.list")
ll("rules.check", exigir_ok=False)
ll("rules.check_range", {"voice": "violin", "instrument": "violin"}, exigir_ok=False)
ll("harmony.set_key", {"key": "A minor"})
ll("score.describe")
ll("form.describe")

# ======================= exportación =======================
S.exportar("mbd_vals")
ll("export.musicxml", {"filename": "mbd_vals.musicxml"})
S.cerrar()
