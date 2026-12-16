"""Encargo «rapido-brillante» compuesto con music.build: Allegro brillante (primera página de un rondó).

La mayor, 2/4, negra = 132, 48 compases: estribillo (16, la mayor) + copla (16, mi mayor) + estribillo (16,
la mayor; los 12 primeros, recuperados del motivo guardado; los 4 últimos, cadencia nueva con la cima).

Herramientas de music.build: harmony.set_key/set_bars por sección; el estribillo se guarda con motif.save y vuelve
con voice.from_motif + voice.trim; en la copla, la segunda mitad (bariolaje del violín) la acompañan sus
generadores (harmony.walking_bass, aproximación diatónica, y harmony.comp «eighth_pump») y la primera mitad la
reemplazo con voice.replace_range por un acompañamiento a contratiempo; form.create_section / form.build;
articulaciones (~stac, ~acc), dinámicas, curvas CC 11 y rit.; rules.check y rules.check_range.

Uso (servidor en marcha): python -I componer_rondo.py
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
ll("score.set_metadata", {"title": "Rondó (music.build)", "tempo": 132, "time_signature": "2/4"})
ll("instrument.info", {"instrument": "violin"})

# ======================= Estribillo (16 c.), la mayor =======================
ll("harmony.set_key", {"key": "A major"})
ll("harmony.set_bars", {"bars": "1:A 2:A 3:E7 4:E7 5:A 6:D 7:E7 8:E "
                                "9:A 10:A 11:E7 12:E7 13:D 14:A 15:E7 16:A"})
frase = b(
    "A4/e~stac C#5/e~stac E5/e~stac A5/e~stac",     # 1 arpegio que cruza las cuerdas
    "C#6/q~acc B5/s A5/s G#5/s A5/s",               # 2 nota larga y grupeto
    "B4/e~stac E5/e~stac G#5/e~stac B5/e~stac",     # 3 lo mismo sobre E7
    "D6/q~acc C#6/s B5/s A5/s B5/s")                # 4
ll("voice.create", {"name": "violin", "notes": b(
    frase,
    "C#6/e~stac A5/e~stac E5/e~stac C#5/e~stac",    # 5 el arpegio al revés
    "D5/s E5/s F#5/s G#5/s A5/s B5/s C#6/s D6/s",   # 6 escala
    "E6/q~acc D6/s C#6/s B5/s A5/s",                # 7
    "B5/e~stac G#5/e~stac E5/q",                    # 8 semicadencia
    frase,                                          # 9–12 el tema otra vez
    "D6/e~stac A5/e~stac F#5/e~stac D5/e~stac",     # 13
    "C#5/s D5/s E5/s F#5/s G#5/s A5/s B5/s C#6/s",  # 14
    "E6/e~stac D6/e~stac B5/q~trill",               # 15 trino cadencial
    "A5/e~stac E5/e~stac A4/e~stac r/e")})          # 16 cadencia perfecta
ll("motif.save", {"voice": "violin", "motif_name": "estribillo_violin", "start_note": 0})
ll("voice.create", {"name": "piano_izq", "notes": b(
    "A2/e E3/e C#3/e E3/e",
    "C#3/e A3/e E3/e A3/e",
    "B2/e G#3/e D3/e G#3/e",
    "G#2/e E3/e D3/e E3/e",
    "A2/e E3/e C#3/e E3/e",
    "F#2/e D3/e A2/e D3/e",
    "E2/e D3/e B2/e D3/e",
    "E2/e~stac r/e r/q",
    "A2/e E3/e C#3/e E3/e",
    "C#3/e A3/e E3/e A3/e",
    "B2/e G#3/e D3/e G#3/e",
    "G#2/e E3/e D3/e E3/e",
    "D3/e A3/e F#3/e A3/e",
    "E2/e C#3/e A2/e C#3/e",
    "E2/e D3/e B2/e D3/e",
    "A2/e~stac E2/e~stac A1/e~stac r/e")})
ll("motif.save", {"voice": "piano_izq", "motif_name": "estribillo_izq", "start_note": 0})
A = "<C#4 E4 A4>/e~stac r/e <C#4 E4 A4>/e~stac r/e"
E7 = "<D4 E4 G#4>/e~stac r/e <D4 E4 G#4>/e~stac r/e"
ll("voice.create", {"name": "piano_der", "notes": b(
    A, "<E4 A4>/e~stac r/e <E4 A4>/e~stac r/e", E7, E7,
    A, "<D4 F#4 A4>/e~stac r/e <D4 F#4 A4>/e~stac r/e", E7,
    "<B3 E4 G#4>/e~stac r/e G#4/s A4/s B4/s C#5/s",       # 8 el piano enlaza con la vuelta del tema
    A, "<E4 A4>/e~stac r/e <E4 A4>/e~stac r/e", E7, E7,
    "<D4 F#4 A4>/e~stac r/e <D4 F#4 A4>/e~stac r/e", A,
    "<D4 E4 G#4 B4>/e~stac r/e <D4 E4 G#4 B4>/e~stac r/e",
    "<C#4 E4 A4>/e~stac r/e r/q")})
ll("motif.save", {"voice": "piano_der", "motif_name": "estribillo_der", "start_note": 0})
ll("harmony.suggest_harmony", {"voice": "violin"}, exigir_ok=False)
ll("harmony.set_bars", {"bars": "1:A 2:A 3:E7 4:E7 5:A 6:D 7:E7 8:E "
                                "9:A 10:A 11:E7 12:E7 13:D 14:A 15:E7 16:A"})
seccion("Estribillo", 16)

# ======================= Copla (16 c.), mi mayor =======================
ll("harmony.set_key", {"key": "E major"})
ll("harmony.set_bars", {"bars": "1:E 2:E 3:B7 4:E 5:C#m 6:F#m 7:B7 8:E "
                                "9:E 10:B7 11:E 12:A 13:F#7 14:B7 15:E7 16:E7"})
ll("voice.create", {"name": "violin", "notes": b(
    "B4/q~ten E5/q~ten",                             # 1 canto en la cuerda de la
    "G#5/de F#5/s E5/q",
    "F#5/q A5/q",
    "G#5/h",
    "C#6/q B5/q",
    "A5/de G#5/s F#5/q",
    "B4/e D#5/e F#5/e A5/e",
    "G#5/q r/q",
    "B4/s G#5/s E5/s G#5/s B4/s G#5/s E5/s G#5/s",   # 9 bariolaje
    "B4/s A5/s F#5/s A5/s B4/s A5/s F#5/s A5/s",
    "B4/s G#5/s E5/s G#5/s B4/s B5/s G#5/s B5/s",
    "C#5/s A5/s E5/s A5/s C#5/s A5/s E5/s A5/s",
    "C#5/s A#5/s F#5/s A#5/s E5/s A#5/s F#5/s A#5/s",
    "D#5/s B5/s F#5/s B5/s A5/s B5/s F#5/s B5/s",
    "E5/s F#5/s G#5/s A5/s B5/s C#6/s D6/s E6/s",    # 15 escala: el re natural vuelve a la mayor
    "D6/s B5/s G#5/s E5/s D5/s B4/s G#4/s E4/s")})   # 16 E7 hacia el estribillo
# Acompañamiento de la segunda mitad con sus generadores (16 compases; los 8 primeros se reemplazan).
ll("harmony.walking_bass", {"target_voice": "piano_izq", "octave": 2, "approach": "diatonic"})
ll("query.voice", {"voice": "piano_izq"})
ll("harmony.comp", {"target_voice": "piano_der", "octave": 3, "style": "eighth_pump"})
ll("query.voice", {"voice": "piano_der"})
ll("voice.replace_range", {"voice": "piano_izq", "from_bar": 1, "to_bar": 8, "notes": b(
    "E2/h", "G#2/h", "A2/h", "G#2/h", "C#3/h", "F#2/h", "B2/h", "E2/q r/q")})
ll("voice.replace_range", {"voice": "piano_der", "from_bar": 1, "to_bar": 8, "notes": b(
    "r/e <G#3 B3 E4>/e r/e <G#3 B3 E4>/e",
    "r/e <B3 E4>/e r/e <B3 E4>/e",
    "r/e <B3 D#4 F#4>/e r/e <B3 D#4 F#4>/e",
    "r/e <B3 E4>/e r/e <B3 E4>/e",
    "r/e <C#4 E4 G#4>/e r/e <C#4 E4 G#4>/e",
    "r/e <C#4 F#4 A4>/e r/e <C#4 F#4 A4>/e",
    "r/e <D#4 F#4 A4>/e r/e <D#4 F#4 A4>/e",
    "r/e <E4 G#4 B4>/e r/q")})
# El generador pone re♯ en el c. 15 (E7, cuando el violín sube con re natural) y repite mi–mi en el 16:
# los cambio por un bajo que lleva a la del estribillo.
ll("voice.set_bar", {"voice": "piano_izq", "bar": 15, "notes": "E2/q G#2/q"})
ll("voice.set_bar", {"voice": "piano_izq", "bar": 16, "notes": "B2/q G#2/q"})
ll("query.voice", {"voice": "piano_izq"})
ll("query.voice", {"voice": "piano_der"})
ll("harmony.suggest_harmony", {"voice": "violin"}, exigir_ok=False)
ll("harmony.set_key", {"key": "E major"})
ll("harmony.set_bars", {"bars": "1:E 2:E 3:B7 4:E 5:C#m 6:F#m 7:B7 8:E "
                                "9:E 10:B7 11:E 12:A 13:F#7 14:B7 15:E7 16:E7"})
seccion("Copla", 16)

# ======================= Estribillo (16 c.), la mayor, con final nuevo =======================
ll("harmony.set_key", {"key": "A major"})
ll("harmony.set_bars", {"bars": "1:A 2:A 3:E7 4:E7 5:A 6:D 7:E7 8:E "
                                "9:A 10:A 11:E7 12:E7 13:D 14:A 15:E7 16:A"})
for voz, motivo in (("violin", "estribillo_violin"), ("piano_izq", "estribillo_izq"),
                    ("piano_der", "estribillo_der")):
    ll("voice.from_motif", {"voice_name": voz, "motif_name": motivo})
    ll("voice.trim", {"voice": voz, "bars": 12})
ll("voice.append", {"name": "violin", "notes": b(
    "D5/s F#5/s A5/s D6/s F#6/e~stac D6/e~stac",     # 13
    "E6/s C#6/s A5/s E5/s C#5/s E5/s A5/s C#6/s",    # 14 cascada
    "G#5/s A5/s B5/s C#6/s D6/s E6/s F#6/s G#6/s",   # 15 escala a la cima
    "A6/e~acc r/e <E4 C#5 A5>/e~acc r/e")})          # 16 la6 y acorde triple final
ll("voice.append", {"name": "piano_izq", "notes": b(
    "D3/e A3/e F#3/e A3/e",
    "E2/e C#3/e A2/e C#3/e",
    "E2/e D3/e B2/e D3/e",
    "<A1 A2>/e~acc r/e <A1 A2>/e~acc r/e")})
ll("voice.append", {"name": "piano_der", "notes": b(
    "<D4 F#4 A4>/e~stac r/e <D4 F#4 A4>/e~stac r/e",
    "<C#4 E4 A4>/e~stac r/e <C#4 E4 A4>/e~stac r/e",
    "<D4 E4 G#4 B4>/e~stac r/e <D4 E4 G#4 B4>/e~stac r/e",
    "<C#4 E4 A4>/e~acc r/e <E4 A4 C#5>/e~acc r/e")})
ll("harmony.suggest_harmony", {"voice": "violin"}, exigir_ok=False)
ll("harmony.set_key", {"key": "A major"})
ll("harmony.set_bars", {"bars": "1:A 2:A 3:E7 4:E7 5:A 6:D 7:E7 8:E "
                                "9:A 10:A 11:E7 12:E7 13:D 14:A 15:E7 16:A"})
seccion("Estribillo2", 16)

ll("form.describe")
ll("form.build")

# ======================= instrumentos, dinámica, agógica =======================
ll("score.assign_instrument", {"voice": "violin", "instrument": "violin"})
ll("score.assign_instrument", {"voice": "piano_der", "instrument": "piano"})
ll("score.assign_instrument", {"voice": "piano_izq", "instrument": "piano"})
ll("voice.set_dynamics", {"voice": "violin", "dynamics": "f"})
ll("voice.set_dynamics", {"voice": "piano_der", "dynamics": "mp"})
ll("voice.set_dynamics", {"voice": "piano_izq", "dynamics": "mp"})
ll("voice.add_expression_curve", {"voice": "violin", "start_bar": 17, "end_bar": 24,
                                  "from_value": 70, "to_value": 85, "curve": "linear"})
ll("voice.add_expression_curve", {"voice": "violin", "start_bar": 25, "end_bar": 32,
                                  "from_value": 80, "to_value": 115, "curve": "exponential"})
ll("voice.add_expression_curve", {"voice": "violin", "start_bar": 44, "end_bar": 47,
                                  "from_value": 100, "to_value": 127, "curve": "exponential"})
ll("score.set_tempo_change", {"start_bar": 47, "end_bar": 48, "to_bpm": 120, "curve": "linear"})

# ======================= comprobaciones =======================
ll("voice.list")
ll("rules.check", exigir_ok=False)
ll("rules.check_range", {"voice": "violin", "instrument": "violin"}, exigir_ok=False)
ll("harmony.set_key", {"key": "A major"})
ll("score.describe")
ll("form.describe")

# ======================= exportación =======================
S.exportar("mbd_rapido_brillante")
ll("export.musicxml", {"filename": "mbd_rapido_brillante.musicxml"})
S.cerrar()
