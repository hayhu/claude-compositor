"""Datos de instrumentos: registros (altura MIDI) y afinación de las cuerdas.

Registros orientativos para música de cámara. «absoluto» = fuera es un error;
«cómodo» = fuera es un aviso (pasaje exigente: debe estar justificado).
El contrabajo se escribe a altura real (\\clef "bass_8"), así que sus valores son sonoros.
"""

from __future__ import annotations

from dataclasses import dataclass

NOMBRES = ["C", "D", "E", "F", "G", "A", "B"]
ALTERACIONES = {-2: "bb", -1: "b", 0: "", 1: "#", 2: "x"}


@dataclass(frozen=True)
class Instrumento:
    clave: str
    nombre: str
    absoluto: tuple[int, int]
    comodo: tuple[int, int]
    cuerdas: tuple[int, ...] | None = None   # cuerdas al aire, de grave a agudo
    # Dobles cuerdas con las dos notas pisadas: intervalo cómodo / máximo (semitonos).
    # Si una de las notas es cuerda al aire, no hay límite de abertura.
    doble_comodo: int = 0
    doble_maximo: int = 0

    @property
    def es_cuerda(self) -> bool:
        return self.cuerdas is not None


INSTRUMENTOS: dict[str, Instrumento] = {
    # Violín/viola: hasta la 8.ª cómoda, 10.ª con extensión.
    "violin": Instrumento("violin", "Violín", (55, 103), (55, 96), (55, 62, 69, 76), 12, 16),
    "viola": Instrumento("viola", "Viola", (48, 91), (48, 81), (48, 55, 62, 69), 12, 16),
    # Violonchelo: la mano abarca menos; hasta la 6.ª M cómoda, la 8.ª con extensión o pulgar.
    "cello": Instrumento("cello", "Violonchelo", (36, 84), (36, 76), (36, 43, 50, 57), 9, 12),
    "contrabajo": Instrumento("contrabajo", "Contrabajo", (28, 67), (28, 55), (28, 33, 38, 43), 7, 9),
    "piano": Instrumento("piano", "Piano", (21, 108), (21, 108)),
}

# Prefijos de nombre de pentagrama (\new Staff = "...") -> instrumento.
PREFIJOS_PENTAGRAMA = [
    ("violin", "violin"), ("viola", "viola"), ("violonchelo", "cello"), ("cello", "cello"),
    ("contrabajo", "contrabajo"), ("contrabass", "contrabajo"), ("piano", "piano"),
]

# midiInstrument -> instrumento (para partituras sin nombres de pentagrama).
MIDI_INSTRUMENTO = {
    "violin": "violin", "viola": "viola", "cello": "cello", "contrabass": "contrabajo",
    "acoustic grand": "piano", "bright acoustic": "piano", "electric grand": "piano",
}

# Límites de tocabilidad del piano (semitonos y notas por mano).
PIANO_ABERTURA_COMODA = 12      # octava
PIANO_ABERTURA_MAXIMA = 14      # novena mayor: solo manos grandes
PIANO_NOTAS_MANO = 5


def nombre_nota(midi: int, nombre: int | None = None, alteracion2: int | None = None,
                octava_ly: int | None = None) -> str:
    """Nombre en notación científica (C4 = do central). Usa la grafía de LilyPond si se da."""
    if nombre is not None and alteracion2 is not None and octava_ly is not None:
        return f"{NOMBRES[nombre]}{ALTERACIONES.get(alteracion2, '?')}{octava_ly + 4}"
    sostenidos = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    return f"{sostenidos[midi % 12]}{midi // 12 - 1}"


INTERVALOS = {0: "unísono", 1: "2.ª m", 2: "2.ª M", 3: "3.ª m", 4: "3.ª M", 5: "4.ª J", 6: "4.ª aum",
              7: "5.ª J", 8: "6.ª m", 9: "6.ª M", 10: "7.ª m", 11: "7.ª M", 12: "8.ª", 13: "9.ª m",
              14: "9.ª M", 15: "10.ª m", 16: "10.ª M", 17: "11.ª", 19: "12.ª", 24: "2 octavas"}


def nombre_intervalo(semitonos: int) -> str:
    return INTERVALOS.get(semitonos, f"{semitonos} semitonos")


def resolver_instrumento(pentagrama: str, midi_instrumentos: list[str]) -> str | None:
    p = pentagrama.lower()
    if not p.startswith("anon-"):
        for prefijo, clave in PREFIJOS_PENTAGRAMA:
            if p.startswith(prefijo):
                return clave
    for mi in midi_instrumentos:
        if mi in MIDI_INSTRUMENTO:
            return MIDI_INSTRUMENTO[mi]
    return None
