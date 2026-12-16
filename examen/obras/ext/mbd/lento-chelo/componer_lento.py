"""Encargo «lento-chelo» compuesto con music.build: Lento cantabile (romanza) para violonchelo y piano.

Re menor, 6/8, negra con puntillo = 50 (music.build cuenta el tempo a la negra: 75), 42 compases:
introducción (2) + A (16, re menor) + B (12, fa mayor, la relativa) + A′ (12, re menor, variado).

Flujo de music.build (su skill): score.set_metadata → harmony.set_key/set_bars por sección → voces con
voice.create/append → transformaciones (motif.save, voice.from_motif, transform.transpose, voice.slice,
voice.concat) → form.create_section por sección → form.build → instrumentos, dinámicas, curvas CC 11, rit. →
rules.check / rules.check_range → export.all.

Uso (servidor en marcha): python -I componer_lento.py
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from comun import Sesion, b  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
S = Sesion(AQUI)
ll = S.ll


def seccion(nombre: str, n: int, voces=("cello", "piano_der", "piano_izq")) -> None:
    for v in voces:
        m = S.compases(v)
        assert m == n, f"{nombre}: {v} tiene {m} compases, no {n}"
    ll("rules.check", exigir_ok=False)
    ll("form.create_section", {"name": nombre, "measures": n})
    for v in voces:
        ll("voice.delete", {"name": v})


ll("score.clear")
ll("score.set_metadata", {"title": "Romanza (music.build)", "tempo": 75, "time_signature": "6/8"})
ll("instrument.info", {"instrument": "cello"})
ll("instrument.info", {"instrument": "piano"})

# ======================= Introducción (2 c.), re menor =======================
ll("harmony.set_key", {"key": "D minor"})
ll("harmony.set_bars", {"bars": "1:Dm 2:Dm"})
ll("voice.create", {"name": "cello", "notes": b("r/dh", "r/dh")})
ll("voice.create", {"name": "piano_izq", "notes": b(
    "D2/e A2/e D3/e F3/e D3/e A2/e",
    "D2/e A2/e D3/e F3/e D3/e A2/e")})
ll("voice.create", {"name": "piano_der", "notes": b("r/dh", "r/q A4/e F5/q E5/e")})
seccion("Intro", 2)

# ======================= A (16 c.), re menor =======================
ll("harmony.set_key", {"key": "D minor"})
ll("harmony.set_bars", {"bars": "1:Dm 2:Gm 3:A7 4:Dm 5:Bb 6:Gm 7:A7 8:A "
                                "9:Dm 10:Gm 11:C7 12:F 13:Bb 14:Em7b5 15:A7 16:Dm"})
# Tema (cc. 1–4 de A): lo escribo yo; lo demás deriva de él con las transformaciones de music.build.
ll("voice.create", {"name": "tema", "notes": b(
    "A3/dq F4/q E4/e",
    "D4/q C4/e Bb3/q A3/e",
    "Bb3/q A3/e G3/e F3/e E3/e",
    "F3/q D3/e A3/dq")})
ll("motif.save", {"voice": "tema", "motif_name": "tema", "start_note": 0})
# Secuencia: los dos primeros compases del tema, una 4.ª justa arriba (re–si♭–la | sol–fa–mi♭–re).
ll("voice.from_motif", {"voice_name": "tema_4j", "motif_name": "tema", "transform": "transpose",
                        "interval": "P4", "direction": "up"})
ll("voice.slice", {"voice": "tema_4j", "start_measure": 1, "end_measure": 3, "target_voice": "secuencia"})
ll("query.voice", {"voice": "secuencia"})
ll("voice.concat", {"voice_names": "tema, secuencia", "target_voice": "cello"})
ll("voice.append", {"name": "cello", "notes": b(
    "C#4/q E4/e A4/q G4/e",          # 7  A7
    "F4/q D4/e E4/dq",               # 8  semicadencia
    "A3/dq F4/q E4/e",               # 9  el tema otra vez
    "D4/q C4/e Bb3/q D4/e",          # 10
    "E4/q G4/e Bb4/q G4/e",          # 11 C7
    "A4/dq F4/q C4/e",               # 12 F (tonicización de la relativa)
    "F4/q Bb4/e D5/q C5/e",          # 13 cima de A
    "Bb4/q G4/e E4/q C#4/e",         # 14 Em7b5 → A7
    "D4/q A4/e G4/q E4/e",           # 15 Dm/A → A7
    "D4/dq~tie D4/q r/e")})          # 16 cadencia perfecta
for v in ("tema", "tema_4j", "secuencia"):
    ll("voice.delete", {"name": v})
ll("voice.create", {"name": "piano_izq", "notes": b(
    "D2/e A2/e D3/e F3/e D3/e A2/e",      # 1 Dm
    "Bb1/e G2/e D3/e G3/e D3/e G2/e",     # 2 Gm/Bb
    "A1/e E2/e G2/e C#3/e G2/e E2/e",     # 3 A7
    "D2/e A2/e D3/e F3/e A3/e F3/e",      # 4 Dm
    "Bb1/e F2/e Bb2/e D3/e Bb2/e F2/e",   # 5 Bb
    "G1/e D2/e G2/e Bb2/e G2/e D2/e",     # 6 Gm
    "A1/e E2/e G2/e C#3/e G2/e E2/e",     # 7 A7
    "A1/e E2/e A2/e C#3/e A2/e E2/e",     # 8 A
    "D2/e A2/e D3/e F3/e D3/e A2/e",      # 9 Dm
    "Bb1/e G2/e D3/e G3/e D3/e G2/e",     # 10 Gm/Bb
    "C2/e G2/e Bb2/e E3/e Bb2/e G2/e",    # 11 C7
    "F2/e C3/e F3/e A3/e F3/e C3/e",      # 12 F
    "Bb1/e F2/e Bb2/e D3/e Bb2/e F2/e",   # 13 Bb
    "E2/e Bb2/e G3/e A2/e C#3/e G3/e",    # 14 Em7b5 → A7
    "A2/e D3/e F3/e A2/e C#3/e G3/e",     # 15 Dm/A → A7
    "D2/e A2/e F3/e D3/dq")})             # 16 Dm
ll("voice.create", {"name": "piano_der", "notes": b(
    "D5/dq r/dq",                 # 1 resuelve la anticipación de la introducción
    "r/dh", "r/dh",
    "r/dq F5/q E5/e",             # 4 eco del motivo
    "D5/dq r/dq",
    "r/dh", "r/dh",
    "r/dq E5/q G5/e",             # 8 respuesta (A7)
    "F5/dq <D5 F5>/dq",           # 9 entra el piano como halo
    "r/dq <Bb4 D5>/dq",
    "r/dq <C5 E5>/dq",
    "r/dq <A4 C5>/dq",
    "r/dq <F5 Bb5>/dq",
    "r/dq <E5 G5>/dq",
    "r/dq <C#5 G5>/dq",
    "r/q A4/e F5/q E5/e")})       # 16 eco que enlaza con B (mi → fa)
ll("harmony.suggest_harmony", {"voice": "cello"}, exigir_ok=False)
ll("harmony.set_bars", {"bars": "1:Dm 2:Gm 3:A7 4:Dm 5:Bb 6:Gm 7:A7 8:A "
                                "9:Dm 10:Gm 11:C7 12:F 13:Bb 14:Em7b5 15:A7 16:Dm"})
seccion("A", 16)

# ======================= B (12 c.), fa mayor =======================
ll("harmony.set_key", {"key": "F major"})
ll("harmony.set_bars", {"bars": "1:F 2:C7 3:Dm 4:C 5:F 6:Gm 7:C7 8:F 9:Bb 10:Em7b5 11:A7 12:A7"})
ll("voice.create", {"name": "cello", "notes": b(
    "C4/e F4/e A4/e C5/dq",          # 1 figura nueva: arpegio en corcheas
    "Bb4/q A4/e G4/dq",
    "F4/e A4/e D5/e C5/q A4/e",
    "G4/dq~tie G4/q r/e",            # 4 semicadencia; responde el piano
    "C4/e F4/e A4/e C5/q Bb4/e",     # 5 repetición variada
    "Bb4/q A4/e G4/q D4/e",
    "E4/q G4/e Bb4/q A4/e",
    "A4/dq~tie A4/q r/e",            # 8 cadencia en fa; responde el piano
    "D4/e F4/e Bb4/e D5/q C5/e",     # 9 retransición
    "Bb4/q G4/e E4/dq",
    "C#4/q E4/e G4/q Bb4/e",         # 11 A7(b9)
    "A4/q E4/e C#4/q A3/e")})        # 12 dominante de re menor
ll("voice.create", {"name": "piano_izq", "notes": b(
    "F2/e C3/e A3/e C4/e A3/e C3/e",
    "E2/e C3/e G3/e Bb3/e G3/e C3/e",
    "D2/e A2/e F3/e A3/e F3/e A2/e",
    "C2/e G2/e E3/e G3/e E3/e G2/e",
    "A2/e C3/e F3/e C4/e F3/e C3/e",
    "G2/e D3/e Bb3/e D4/e Bb3/e D3/e",
    "C2/e G2/e E3/e Bb3/e E3/e G2/e",
    "F2/e C3/e A3/e F3/e C3/e A2/e",
    "Bb1/e F2/e D3/e F3/e D3/e F2/e",
    "E2/e Bb2/e D3/e G3/e D3/e Bb2/e",
    "A1/e E2/e G2/e C#3/e G2/e E2/e",
    "A1/e E2/e A2/e C#3/e E3/e G3/e")})
ll("voice.create", {"name": "piano_der", "notes": b(
    "F5/dq r/dq",
    "r/dh", "r/dh",
    "r/dq C5/e E5/e G5/e",           # 4 diálogo: el piano contesta con la figura de B
    "A5/dq r/dq",
    "r/dq <D5 G5>/dq",
    "r/dq <C5 E5>/dq",
    "r/dq F5/e G5/e A5/e",           # 8 diálogo
    "Bb5/dq r/dq",
    "r/dq <Bb4 D5>/dq",
    "r/dq <E5 G5 Bb5>/dq",
    "r/dh")})
ll("harmony.suggest_harmony", {"voice": "cello"}, exigir_ok=False)
ll("harmony.set_key", {"key": "F major"})
ll("harmony.set_bars", {"bars": "1:F 2:C7 3:Dm 4:C 5:F 6:Gm 7:C7 8:F 9:Bb 10:Em7b5 11:A7 12:A7"})
seccion("B", 12)

# ======================= A′ (12 c.), re menor, variado =======================
ll("harmony.set_key", {"key": "D minor"})
ll("harmony.set_bars", {"bars": "1:Dm 2:Gm 3:A7 4:Dm 5:Bb 6:Gm 7:Em7b5 8:Bb 9:Gm 10:Dm 11:Dm 12:Dm"})
# El tema pasa al piano una octava arriba (transformación del motivo guardado); el violonchelo contrapuntea.
ll("voice.from_motif", {"voice_name": "piano_der", "motif_name": "tema", "transform": "transpose",
                        "interval": "P8", "direction": "up"})
ll("query.voice", {"voice": "piano_der"})
ll("voice.append", {"name": "piano_der", "notes": b(
    "r/e <D4 F4>/e <D4 F4>/e r/e <D4 F4>/e <D4 F4>/e",              # 5 balanceo de barcarola
    "r/e <Bb3 D4 G4>/e <Bb3 D4 G4>/e r/e <Bb3 D4 G4>/e <Bb3 D4 G4>/e",
    "r/e <G3 Bb3 D4>/e <G3 Bb3 D4>/e r/e <G3 C#4 E4>/e <G3 C#4 E4>/e",
    "r/e <F4 Bb4>/e <F4 Bb4>/e r/e <F4 Bb4>/e <F4 Bb4>/e",          # 8 cadencia rota
    "r/e <D4 G4>/e <D4 G4>/e r/e <C#4 E4>/e <C#4 G4>/e",
    "r/dq F5/q E5/e",                                               # 10 eco del motivo
    "D5/dq r/dq",
    "<D4 F4 A4>/dh")})
ll("voice.create", {"name": "cello", "notes": b(
    "F3/dq D4/q C4/e",               # 1 contracanto en décimas con el tema del piano
    "Bb3/q A3/e G3/dq",
    "E3/q C#3/e A2/dq",
    "D3/q F3/e A3/e D4/e F4/e",      # 4 el violonchelo recupera el canto
    "F4/q Bb4/e D5/q C5/e",          # 5
    "Bb4/q D5/e F5/q E5/e",          # 6 cima de la obra (fa5)
    "D5/q Bb4/e G4/e E4/e C#4/e",
    "D4/dq~tie D4/q F4/e",           # 8 cadencia rota (si♭)
    "Bb4/q A4/e G4/q E4/e",
    "D4/dq~tie D4/q r/e",            # 10 cadencia perfecta
    "A3/dq F3/q E3/e",               # 11 el motivo, en voz baja
    "D3/dq~tie D3/dq")})
ll("voice.create", {"name": "piano_izq", "notes": b(
    "D2/e A2/e D3/e F3/e D3/e A2/e",
    "Bb1/e G2/e D3/e G3/e D3/e G2/e",
    "A1/dq E2/dq",
    "D2/dh",
    "Bb1/dq F2/dq",
    "G1/dq D2/dq",
    "E2/dq A1/dq",
    "Bb1/dq F2/dq",
    "G1/dq A1/dq",
    "D2/e A2/e D3/e F3/e D3/e A2/e",
    "D2/e A2/e F3/e A2/e F3/e A2/e",
    "<D1 D2>/dh")})
ll("harmony.suggest_harmony", {"voice": "cello"}, exigir_ok=False)
ll("harmony.set_key", {"key": "D minor"})
ll("harmony.set_bars", {"bars": "1:Dm 2:Gm 3:A7 4:Dm 5:Bb 6:Gm 7:Em7b5 8:Bb 9:Gm 10:Dm 11:Dm 12:Dm"})
seccion("A2", 12)

ll("form.describe")
ll("form.build")

# ======================= instrumentos, dinámica, agógica =======================
ll("score.assign_instrument", {"voice": "cello", "instrument": "cello"})
ll("score.assign_instrument", {"voice": "piano_der", "instrument": "piano"})
ll("score.assign_instrument", {"voice": "piano_izq", "instrument": "piano"})
ll("voice.set_dynamics", {"voice": "cello", "dynamics": "mp"})
ll("voice.set_dynamics", {"voice": "piano_der", "dynamics": "p"})
ll("voice.set_dynamics", {"voice": "piano_izq", "dynamics": "p"})
# Arcos de expresión (CC 11): A crece hasta su cima (c. 15), B ondea, A′ sube a la cima (c. 36) y se apaga.
ll("voice.add_expression_curve", {"voice": "cello", "start_bar": 3, "end_bar": 15,
                                  "from_value": 70, "to_value": 105, "curve": "exponential"})
ll("voice.add_expression_curve", {"voice": "cello", "start_bar": 16, "end_bar": 18,
                                  "from_value": 100, "to_value": 75, "curve": "linear"})
ll("voice.add_expression_curve", {"voice": "cello", "start_bar": 19, "end_bar": 30,
                                  "from_value": 80, "to_value": 100, "curve": "linear"})
ll("voice.add_expression_curve", {"voice": "cello", "start_bar": 34, "end_bar": 36,
                                  "from_value": 85, "to_value": 125, "curve": "exponential"})
ll("voice.add_expression_curve", {"voice": "cello", "start_bar": 37, "end_bar": 42,
                                  "from_value": 110, "to_value": 55, "curve": "linear"})
ll("score.set_tempo_change", {"start_bar": 40, "end_bar": 42, "to_bpm": 60, "curve": "exponential"})

# ======================= comprobaciones =======================
ll("voice.list")
ll("rules.check", exigir_ok=False)
ll("rules.check_range", {"voice": "cello", "instrument": "cello"}, exigir_ok=False)
ll("rules.check_range", {"voice": "piano_der", "instrument": "piano"}, exigir_ok=False)
ll("rules.check_range", {"voice": "piano_izq", "instrument": "piano"}, exigir_ok=False)
ll("harmony.set_key", {"key": "D minor"})
ll("score.describe")
ll("form.describe")

# ======================= exportación =======================
S.exportar("mbd_lento_chelo")
ll("export.musicxml", {"filename": "mbd_lento_chelo.musicxml"})
S.cerrar()
