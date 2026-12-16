"""The composition script of this piece.  It writes song.json beside it: python compose.py

Romanza de la barcaza: Lento cantabile para violonchelo y piano, re menor, 6/8, negra con puntillo = 50 (negra = 75).
Forma: A (c. 1-16, re menor), B (c. 17-28, fa mayor, cima en c. 26), A' (c. 29-40, re menor, napolitana y cierre).
Bars and beats count from 1; a beat is a quarter note (a 6/8 bar holds beats 1 to 3.5); C4 is 60.
STAGE=1 in the environment writes only the melody, the bass and the chords (step 3: review before the other parts).
"""
import os
import sys

HERE = {os.path.normcase(os.path.realpath(d)) for d in (os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.realpath(__file__)))}
sys.path[:] = [p for p in sys.path if os.path.normcase(os.path.realpath(p or os.curdir)) not in HERE]
from pathlib import Path  # noqa: E402

SKILL = Path(__file__).resolve().parents[5] / Path('tools/externos/music-skill/skills/music-production/scripts')
sys.path.insert(0, str(SKILL))
from musiclib import blocks, expression, harmony, phrasing, voicing  # noqa: E402
from musiclib.builder import Song, pitch_of  # noqa: E402

FOLDER = Path(__file__).resolve().parent
STAGE = int(os.environ.get('STAGE', '2'))
TITLE = 'Romanza de la barcaza'

song = Song(TITLE, bars=40, tempo=75.0, meter=(6, 8), tail_seconds=3, performance={'version': 2}, characters='auto',
            style='orchestral/romantic', config=Path(__file__).resolve().parents[5] / Path('tools/externos/msrt-config/local-config.studio.json'),
            brief='Lento cantabile para violonchelo y piano, re menor, 6/8, negra con puntillo = 50, 36-44 c.; '
                  'A 16 c., B ~12 c. en la relativa, A\' variado que cierra en la tónica.')

song.section('a', 16, intent='la barcaza en el canal: tema del violonchelo sobre el balanceo del piano; '
                             'semicadencia c. 8, bajo de lamento c. 9-14, cadencia perfecta c. 15')
song.section('b', 12, intent='bajo el arco: fa mayor, acordes tenidos; el piano contesta; '
                             'cima (aullido) c. 26 sobre sexta aumentada; retransición sobre La7')
song.section('a2', 12, intent='la lluvia: tema variado sobre semicorcheas; napolitana c. 37 y cadencia perfecta c. 39')

# ------------------------------------------------------------------ harmony, once
CHORDS = {
    1: 'Dm', 2: 'Bb/D', 3: 'Gm', 4: 'A7', 5: 'Dm', 6: 'Bb', 7: 'Em7b5', 8: 'A',
    9: 'Dm', 10: 'A7/C#', 11: 'F/C', 12: 'G7/B', 13: 'Gm/Bb', 14: ['Dm/A', 'A7'], 15: 'Dm', 16: ['Dm', 'C7'],
    17: 'F', 18: 'Gm7', 19: 'C7', 20: 'F', 21: 'Gm', 22: 'C7', 23: 'F/A', 24: 'Dm7',
    25: 'Gm7', 26: 'Bb7', 27: ['Dm/A', 'A7'], 28: 'A7',
    29: 'Dm', 30: 'Bb/D', 31: 'Gm', 32: 'A7', 33: 'Dm', 34: 'Bb', 35: 'Gm7', 36: 'Em7b5',
    37: 'Eb/G', 38: ['Dm/A', 'A7'], 39: 'Dm', 40: 'Dm',
}
for bar, sym in CHORDS.items():
    if isinstance(sym, list):
        song.harmony(bar, 1, sym[0])
        song.harmony(bar, 2.5, sym[1])
    else:
        song.harmony(bar, 1, sym)

# ------------------------------------------------------------------ the cello's line (bar: [(beat, pitch, beats)])
MEL = {
    1: [(1, 'A3', 1.5), (2.5, 'D4', 1), (3.5, 'E4', .5)],
    2: [(1, 'F4', 1), (2, 'E4', .5), (2.5, 'D4', 1.5)],
    3: [(1, 'Bb3', 1.5), (2.5, 'G4', 1), (3.5, 'F4', .5)],
    4: [(1, 'E4', 1), (2, 'D4', .5), (2.5, 'C#4', 1.5)],
    5: [(1, 'A4', 1), (2, 'G4', .5), (2.5, 'F4', 1), (3.5, 'E4', .5)],
    6: [(1, 'D4', 1), (2, 'F4', .5), (2.5, 'Bb4', 1.5)],
    7: [(1, 'G4', 1), (2, 'F4', .5), (2.5, 'E4', 1), (3.5, 'D4', .5)],
    8: [(1, 'E4', 1.5), (2.5, 'A3', 1.5)],
    9: [(1, 'A3', 1.5), (2.5, 'F4', 1.5)],
    10: [(1, 'G4', 1), (2, 'F4', .5), (2.5, 'E4', 1.5)],
    11: [(1, 'A4', 1.5), (2.5, 'G4', 1), (3.5, 'F4', .5)],
    12: [(1, 'G4', 1), (2, 'F4', .5), (2.5, 'D4', 1), (3.5, 'B3', .5)],
    13: [(1, 'D4', 1.5), (2.5, 'G4', 1), (3.5, 'Bb4', .5)],
    14: [(1, 'A4', 1), (2, 'F4', .5), (2.5, 'E4', 2.5)],      # E4 held over the bar: the 9-8 grip
    15: [(2, 'D4', 2)],
    16: [(1, 'A3', 1.5)],
    17: [(1, 'C4', 1), (2, 'F4', .5), (2.5, 'A4', 1.5)],
    18: [(1, 'Bb4', 1), (2, 'A4', .5), (2.5, 'G4', 1.5)],
    19: [(1, 'E4', 1), (2, 'F4', .5), (2.5, 'G4', 1), (3.5, 'Bb4', .5)],
    20: [(1, 'A4', 2)],
    21: [(1, 'D4', 1), (2, 'G4', .5), (2.5, 'Bb4', 1.5)],
    22: [(1, 'C5', 1), (2, 'Bb4', .5), (2.5, 'G4', 1), (3.5, 'E4', .5)],
    23: [(1, 'F4', 1), (2, 'A4', .5), (2.5, 'C5', 1), (3.5, 'Bb4', .5)],
    24: [(1, 'A4', 2)],
    25: [(1, 'D4', 1), (2, 'G4', .5), (2.5, 'Bb4', 1), (3.5, 'F4', .5)],
    26: [(1, 'D5', 1.5), (2.5, 'Bb4', 1), (3.5, 'G#4', .5)],  # the howl: a sixth up to the reserved top
    27: [(1, 'A4', 1), (2, 'F4', .5), (2.5, 'E4', 1), (3.5, 'D4', .5)],
    28: [(1, 'C#4', 1), (2, 'E4', .5), (2.5, 'A3', 1.5)],
    29: [(1, 'A3', 1.5), (2.5, 'D4', .5), (3, 'E4', .5), (3.5, 'F4', .5)],
    30: [(1, 'G4', 1), (2, 'F4', .5), (2.5, 'D4', 1.5)],
    31: [(1, 'Bb3', 1), (2, 'D4', .5), (2.5, 'G4', 1), (3.5, 'A4', .5)],
    32: [(1, 'G4', 1), (2, 'E4', .5), (2.5, 'C#4', 1.5)],
    33: [(1, 'A4', 1), (2, 'G4', .5), (2.5, 'F4', 1), (3.5, 'E4', .5)],
    34: [(1, 'D4', 1), (2, 'F4', .5), (2.5, 'Bb4', 1.5)],
    35: [(1, 'A4', 1), (2, 'G4', .5), (2.5, 'F4', 1.5)],
    36: [(1, 'E4', 1), (2, 'G4', .5), (2.5, 'Bb4', 1), (3.5, 'G4', .5)],
    37: [(1, 'G4', 1), (2, 'F4', .5), (2.5, 'Eb4', 1.5)],      # ra (the Neapolitan's E-flat) ...
    38: [(1, 'D4', 1.5), (2.5, 'C#4', 1.5)],                  # ... to ti through the 4-3 grip
    39: [(1, 'D4', 1.5), (2.5, 'A3', 1.5)],
    40: [(1, 'D3', 3)],
}

cello = song.part('cello', 'melody', 'cello_bigcat 0:42',
                  mix={'level_dbfs': -19, 'pan': -0.2, 'space': 'hall', 'reverb_db': -14, 'highpass': 50,
                       'depth_m': 1.5, 'eq': [{'type': 'high_shelf', 'hz': 5000, 'db': -2}]},
                  performance={'legato': {'mode': 'crossfade', 'crossfade_ms': 130, 'portamento_ms': 80},
                               'bow_change_s': 4})


def phrase_of(bar):
    # phrases of the plan: 1-8, 9-16, 17-20, 21-24, 25-28, 29-34, 35-40
    for first, last in ((1, 8), (9, 16), (17, 20), (21, 24), (25, 28), (29, 34), (35, 40)):
        if first <= bar <= last:
            return f'p{first}'


for bar, notes in MEL.items():
    for beat, pitch, beats in notes:
        cello.note(bar, beat, pitch, beats, velocity=64, phrase=phrase_of(bar), articulation='connected_line')

# dynamic plan (beats from 0): A p, B grows to f at the howl (c. 26 = beat 75), A' p, the close pp
PLAN = phrasing.ramp([[0, 56], [18, 64], [22, 58], [36, 66], [45, 58], [48, 62], [63, 70], [72, 88], [75, 104],
                      [78, 90], [83, 64], [84, 56], [99, 64], [108, 68], [114, 56], [120, 42]])
groups = {}
for n in sorted(cello.track['notes'], key=lambda n: n['on']):
    groups.setdefault(n['phrase'], []).append(n)
for g in groups.values():
    for n, v in zip(g, phrasing.sing(g, PLAN, peak=8, apex=0.6)):
        cello.track['performance']['notes'][n['id']]['velocity'] = v
cello.track['performance']['dynamics'] = phrasing.dynamics(cello.track, swell=8, plan=PLAN)

# ------------------------------------------------------------------ the left hand
piano_izq = song.part('piano_izq', 'bass', 'vcsl 0:0',
                      mix={'level_dbfs': -24, 'pan': 0.15, 'space': 'hall', 'reverb_db': -14, 'highpass': 18,
                           'depth_m': 2.5})

BASS = {1: 'D2', 2: 'D2', 3: 'G2', 4: 'A2', 5: 'D2', 6: 'Bb1', 7: 'E2', 8: 'A1',
        9: 'D2', 10: 'C#2', 11: 'C2', 12: 'B1', 13: 'Bb1', 14: ['A1', 'A1'], 15: 'D2', 16: ['D2', 'C2'],
        17: 'F2', 18: 'G2', 19: 'C2', 20: 'F2', 21: 'G2', 22: 'C2', 23: 'A1', 24: 'D2',
        25: 'G1', 26: 'Bb1', 27: ['A1', 'A1'], 28: 'A1',
        29: 'D2', 30: 'D2', 31: 'G2', 32: 'A1', 33: 'D2', 34: 'Bb1', 35: 'G1', 36: 'E2',
        37: 'G2', 38: ['A1', 'A1'], 39: 'D2', 40: 'D1'}


def tones_above(sym, bass, count, first_gap=7, gap=3):
    """Chord tones above the bass: the first at least a fifth up (open low), the next at least a minor third apart."""
    pcs = harmony.parse(sym)['pcs']
    out, p = [], bass + first_gap
    while len(out) < count:
        if p % 12 in pcs:
            out.append(p)
            p += gap
        else:
            p += 1
    return out


def spans(bar):
    sym, bass = CHORDS[bar], BASS[bar]
    if isinstance(sym, list):
        return [(1, 1.5, sym[0], pitch_of(bass[0])), (2.5, 1.5, sym[1], pitch_of(bass[1]))]
    return [(1, 3, sym, pitch_of(bass))]


def lh_barcarolle(bar, vel):
    """A: the barge's rocking, six eighths a bar: bass, fifth, tenth, and back."""
    for start, length, sym, b in spans(bar):
        t = tones_above(sym, b, 3)
        figure = [b, t[0], t[1], t[2], t[1], t[0]]
        for i in range(int(length * 2)):
            piano_izq.note(bar, start + i * .5, figure[i % 6], .5, velocity=vel if i % 3 == 0 else vel - 10)


def lh_rocking(bar, vel):
    """B: a held bass and an open fifth-octave answer on the second dotted beat."""
    for start, length, sym, b in spans(bar):
        if length == 3:
            piano_izq.note(bar, 1, b, 1.5, velocity=vel)
            t = tones_above(sym, b + 12, 1, first_gap=0)
            piano_izq.chord(bar, 2.5, [b + 12, t[0] if t[0] != b + 12 else t[0] + 7], 1.5, velocity=vel - 12)
        else:
            piano_izq.note(bar, start, b, length, velocity=vel)


def lh_rain(bar, vel):
    """A': the rain pours, twelve sixteenths a bar up and down the chord."""
    for start, length, sym, b in spans(bar):
        t = tones_above(sym, b, 4)
        figure = [b, t[0], t[1], t[2], t[3], t[2], t[1], t[0]]
        steps = int(length * 4)
        seq = [b, t[0], t[1], t[2], t[1], t[0]]
        for i in range(steps):
            piano_izq.note(bar, start + i * .25, seq[i % 6], .25, velocity=vel if i % 6 == 0 else vel - 12)


for bar in range(1, 17):
    lh_barcarolle(bar, 54 if bar < 9 else 56)
for bar in range(17, 29):
    if bar == 26:   # the howl: bass drops to its octave, full and loud
        piano_izq.chord(26, 1, ['Bb0', 'Bb1'], 3, velocity=84)
    elif bar == 28:  # the dominant pedal thins out before A'
        piano_izq.note(28, 1, 'A1', 1.5, velocity=60)
        piano_izq.chord(28, 2.5, ['A2', 'E3'], 1.5, velocity=50)
    else:
        lh_rocking(bar, 58 + (bar - 17) * 2 if bar < 26 else 66)
for bar in range(29, 40):
    lh_rain(bar, 50 if bar < 37 else 54)
piano_izq.chord(40, 1, ['D1', 'D2'], 3, velocity=50)    # the moose: the lowest D at the close

# ------------------------------------------------------------------ the right hand (step 3, after review_a)
if STAGE >= 2:
    piano_der = song.part('piano_der', 'harmony', 'vcsl 0:0',
                          mix={'level_dbfs': -26, 'pan': 0.15, 'space': 'hall', 'reverb_db': -14, 'highpass': 80,
                               'depth_m': 2.5})
    # chord tones per span, voiced against the cello and the left hand, above the cello in A and A' (a halo),
    # held chords in B
    span_list = []
    for bar in range(1, 41):
        for start, length, sym, b in spans(bar):
            span_list.append((bar, start, length, sym, b))

    def sounding(part_notes, bar, start, length):
        t0 = (bar - 1) * 3 + (start - 1)
        t1 = t0 + length
        return sorted({n['pitch'] for n in part_notes if n['on'] < t1 and n['on'] + n['duration'] > t0})

    against = [sounding(cello.track['notes'], b, s, l) + sounding(piano_izq.track['notes'], b, s, l)
               for b, s, l, _, _ in span_list]
    symbols = [sym for _, _, _, sym, _ in span_list]
    voiced = voicing.voice_lead(symbols, voices=3, low=65, high=81, against=against, avoid_parallels=True,
                                playable=piano_der.playable, relax=True)
    ANSWERS = {
        8: [(2.5, 'E5', .5), (3, 'D5', .5), (3.5, 'C#5', .5)],
        16: [(2.5, 'G5', 1), (3.5, 'E5', .5)],
        20: [(3, 'C5', .5), (3.5, 'F5', .5)],
        24: [(3, 'C5', .5), (3.5, 'D5', .5)],
        28: [(2.5, 'A4', .5), (3, 'C#5', .5), (3.5, 'E5', .5)],
    }
    answer_from = {bar: notes[0][0] for bar, notes in ANSWERS.items()}
    for (bar, start, length, sym, b), chord in zip(span_list, voiced):
        # no unison with the cello's own notes in the span: a doubled melody note rubs against its neighbours
        mel = set(sounding(cello.track['notes'], bar, start, length))
        chord = [p for p in chord if p not in mel] if len([p for p in chord if p not in mel]) >= 2 else chord
        if bar <= 16 or 29 <= bar <= 39:
            # A and A': soft after-beat chords, an eighth each, on the 2nd and 5th eighths (a barcarolle's right
            # hand), none where the piano answers the cello
            vel = 40 if bar <= 16 else 42
            for k in range(int(length / 1.5)):
                at = start + k * 1.5 + .5
                if at >= answer_from.get(bar, 99):
                    continue
                # leave out a tone a semitone (or a ninth) from the cello's note at that moment
                now = sounding(cello.track['notes'], bar, at, .5)
                keep = [p for p in chord if not any((p - c) % 12 in (1, 11) and abs(p - c) < 24 for c in now)]
                piano_der.chord(bar, at, keep if len(keep) >= 2 else chord, .5, velocity=vel)
        elif 17 <= bar <= 25 or bar == 27:
            # B: the two lower voices held, the top voice moving to another chord tone on the second dotted beat
            vel = 42 + (bar - 17) * 2 if bar < 26 else 56   # r2: 6 under r1, the cello's line in B in front
            low_two, top = chord[:-1], chord[-1]
            piano_der.chord(bar, start, low_two, length, velocity=vel - 4)
            if length == 3 and bar not in answer_from:
                pcs = harmony.parse(sym)['pcs']
                other = next((top + d for d in (1, 2, 3, 4, 5) if (top + d) % 12 in pcs), None)
                if other is None or other > 81:
                    other = next(top - d for d in (1, 2, 3, 4, 5) if (top - d) % 12 in pcs)
                piano_der.note(bar, 1, top, 1.5, velocity=vel)
                piano_der.note(bar, 2.5, other, 1.5, velocity=vel - 2)
            else:
                piano_der.note(bar, start, top, min(length, 2 if bar in answer_from else length), velocity=vel)
        elif bar == 26:
            # the howl: the fullest chord, German sixth (B-flat, D, F, G-sharp), widened upward
            piano_der.chord(26, 1, ['D4', 'F4', 'G#4', 'D5', 'F5'], 1.5, velocity=82)
            piano_der.chord(26, 2.5, ['D4', 'F4', 'G#4', 'D5'], 1.5, velocity=72)
        elif bar == 28:
            piano_der.chord(28, 1, ['G4', 'C#5', 'E5'], 1.5, velocity=48)
    piano_der.chord(40, 1, ['F4', 'A4', 'D5'], 3, velocity=40)

    # the dialogue: the piano answers where the cello rests or holds (c. 8, 16, 20, 24, 28)
    for bar, notes in ANSWERS.items():
        for beat, pitch, beats in notes:
            piano_der.note(bar, beat, pitch, beats, velocity=58)

# ------------------------------------------------------------------ the plan, the words, the mix
song.project['plan'] = {
    'identity': 'Barcarola en re menor: el violonchelo canta sobre el balanceo del piano; bajo de lamento '
                'cromático (el patinazo) en la 2.ª frase; la cima con una sexta aumentada; napolitana antes del cierre',
    'high_point': {'section': 'b', 'means': 'el violonchelo salta una sexta a Re5 (c. 26), su nota más aguda, '
                   'reservada, sobre una sexta aumentada alemana; el bajo baja a Si bemol 0-1; el acorde más lleno; f'},
    'sections': [
        {'section': 'a', 'sounds': ['cello', 'piano_izq', 'piano_der'], 'leads': 'cello', 'intensity': 0.3},
        {'section': 'b', 'leads': 'cello', 'answers': ['piano_der'], 'register': {'cello': 'higher'},
         'dynamics': 'louder', 'intensity': 0.75,
         'differs': 'fa mayor; el piano deja el arpegio por acordes tenidos y bajo mecido, y contesta en c. 20 y 24'},
        {'section': 'a2', 'leads': 'cello', 'dynamics': 'softer', 'intensity': 0.35,
         'differs': 'la mano izquierda en semicorcheas (la lluvia); tema variado; napolitana en c. 37'},
    ],
}
song.project['association'] = {
    'source': 'draw', 'seed': 1491237758,
    'words': ['archway', 'pour', 'wasabi', 'slouch', 'skid', 'salt', 'mango', 'moose', 'pounce', 'barge', 'howl',
              'grip'],
    'whole': 'Al anochecer, una barcaza (barge) cargada de mangos (mango) y de raíz de wasabi (wasabi) baja despacio '
             'por un canal de agua salada (salt); el barquero, encorvado (slouch) sobre el timón, no suelta el agarre '
             '(grip) mientras el casco patina (skid) contra el muro al pasar bajo un arco de piedra (archway). Bajo el '
             'arco un alce (moose) en la orilla lanza un aullido (howl) que retumba, y un gato salta (pounce) a la '
             'cuerda de amarre; al salir, empieza a llover a cántaros (pour).',
    'gives': [
        {'level': 'form', 'what': 'A el canal (barcarola), B bajo el arco (fa mayor, el dulzor del mango), '
                                  'A\' la lluvia', 'where': 'all sections'},
        {'level': 'harmony', 'what': 'la sal: pedal de re (c. 1-2); el patinazo: bajo de lamento Re-Do#-Do-Si-Sib-La '
                                     '(c. 9-14); el aullido: sexta aumentada alemana (c. 26); el wasabi: napolitana '
                                     '(c. 37)', 'where': 'c. 1-2, 9-14, 26, 37'},
        {'level': 'melody', 'what': 'el aullido: salto de sexta a Re5; encorvado: finales que caen a La3; '
                                    'el agarre: retardos 9-8 y 4-3', 'where': 'c. 8, 14-15, 16, 26, 28, 38'},
        {'level': 'rhythm', 'what': 'la barcaza: 6/8 mecido en corcheas; la lluvia: semicorcheas; el gato: la '
                                    'respuesta breve del piano', 'where': 'a, a2; c. 8, 16, 20, 24, 28'},
        {'level': 'sounds', 'what': 'el alce: Re0-Re1 del piano, el registro más grave, solo en el último acorde',
         'where': 'c. 40'},
    ],
}
song.project['mix'].update({'chain': 'bus', 'rules': 2, 'dynamics': 'wide', 'target_lufs': -18, 'c80_db': 1})

if (FOLDER / 'decisions.md').is_file():
    song.decisions_from('decisions.md')

expression.apply(song.project, seed=blocks.seed(TITLE), drift='time',
                 keep=str(FOLDER / 'song.json') if (FOLDER / 'song.json').is_file() else None)
print(song.save(FOLDER / 'song.json'))
