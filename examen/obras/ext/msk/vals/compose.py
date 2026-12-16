"""The composition script of this piece.  It writes song.json beside it: python compose.py

Vals de la marioneta: Tempo di valse para violín y piano, la menor, 3/4, negra = 144.
Forma: A (c. 1-16, la menor, período con hemiolia en la cadencia), B (c. 17-32, do mayor: pedal y secuencia de
quintas, retransición con la escala del trineo), A' (c. 33-48: antecedente como A, consecuente nuevo con la cima, el
salto del pelícano a Fa6 sobre la napolitana, c. 44, y cierre con hemiolia).
Bars and beats count from 1; a beat is a quarter note; C4 is 60.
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
TITLE = 'Vals de la marioneta'

song = Song(TITLE, bars=48, tempo=144.0, meter=(3, 4), tail_seconds=3, performance={'version': 2}, characters='auto',
            style='orchestral/romantic', config=Path(__file__).resolve().parents[5] / Path('tools/externos/msrt-config/local-config.studio.json'),
            brief='Vals (Tempo di valse) para violín y piano, la menor, 3/4, negra = 144, 40-48 c.; A 16 c., '
                  'B 16 c. en do mayor, A\' 16 c. (o más corto con una coda breve).')

song.section('a', 16, intent='la marioneta baila: período en la menor, semicadencia c. 8, cadencia perfecta c. 16 '
                             'tras la hemiolia (el hombro) de c. 14-15')
song.section('b', 16, intent='el titiritero ronca: do mayor cantabile sobre pedal de do; secuencia de quintas (la '
                             'celosía) c. 25-30; retransición sobre Mi7 con la escala del trineo c. 31')
song.section('a2', 16, intent='la marioneta se suelta: el antecedente vuelve; el consecuente sube a la cima (Fa6, '
                              'c. 44) sobre la napolitana y cierra con hemiolia')

# ------------------------------------------------------------------ harmony, once (bar: symbol, or [(beat, symbol)])
CHORDS = {
    1: 'Am', 2: 'Am/C', 3: 'Dm', 4: 'E7', 5: 'F', 6: 'Dm', 7: 'B7/D#', 8: 'E',
    9: 'Am', 10: 'Am/C', 11: 'Dm', 12: 'G7', 13: 'C', 14: [(1, 'F'), (3, 'Dm/F')], 15: [(1, 'Dm/F'), (2, 'E7')],
    16: 'Am',
    17: 'C', 18: 'Dm7/C', 19: 'G7/B', 20: 'C', 21: 'Am', 22: 'D7', 23: 'G', 24: 'G7',
    25: 'Am7', 26: 'Dm7', 27: 'G7', 28: 'Cmaj7', 29: 'Fmaj7', 30: 'Bm7b5', 31: 'E7', 32: 'E7',
    33: 'Am', 34: 'Am/C', 35: 'Dm', 36: 'E7', 37: 'F', 38: 'Dm', 39: 'B7/D#', 40: 'E',
    41: 'Am', 42: 'A7/C#', 43: 'Dm', 44: 'Bb', 45: [(1, 'Am/E'), (3, 'E7')], 46: 'E7', 47: 'Am', 48: 'Am',
}
for bar, sym in CHORDS.items():
    if isinstance(sym, list):
        for beat, s in sym:
            song.harmony(bar, beat, s)
    else:
        song.harmony(bar, 1, sym)

# ------------------------------------------------------------------ the violin (bar: [(beat, pitch, beats)])
q, h, hd = 1, 2, 3
ANTECEDENT = {
    1: [(1, 'A4', q), (2, 'E5', h)],
    2: [(1, 'D#5', q), (2, 'E5', q), (3, 'C5', q)],
    3: [(1, 'A4', q), (2, 'F5', h)],
    4: [(1, 'E5', q), (2, 'D5', q), (3, 'B4', q)],
    5: [(1, 'A4', q), (2, 'C5', q), (3, 'F5', q)],
    6: [(1, 'E5', q), (2, 'D5', q), (3, 'A4', q)],
    7: [(1, 'A4', q), (2, 'B4', q), (3, 'D#5', q)],
    8: [(1, 'E5', h)],
}
MEL = dict(ANTECEDENT)
MEL.update({
    9: [(1, 'A4', q), (2, 'E5', h)],
    10: [(1, 'D#5', q), (2, 'E5', q), (3, 'A5', q)],
    11: [(1, 'A5', q), (2, 'G5', q), (3, 'F5', q)],
    12: [(1, 'F5', h), (3, 'D5', q)],
    13: [(1, 'G5', h), (3, 'E5', q)],
    14: [(1, 'F5', h), (3, 'D5', h)],          # the shoulder: three half notes across two bars
    15: [(2, 'B4', h)],
    16: [(1, 'A4', hd)],
    # B: the puppeteer snores, long notes in C major
    17: [(1, 'E5', hd)],
    18: [(1, 'F5', h), (3, 'D5', q)],
    19: [(1, 'G5', h), (3, 'F5', q)],
    20: [(1, 'E5', hd)],
    21: [(1, 'A5', h), (3, 'E5', q)],
    22: [(1, 'F#5', h), (3, 'A5', q)],
    23: [(1, 'G5', h), (3, 'D5', q)],
    24: [(1, 'F5', h), (3, 'B4', q)],
    # the lattice: a sequence of falling fifths, each chord's seventh reached and resolved
    25: [(1, 'A4', q), (2, 'C5', q), (3, 'G5', q)],
    26: [(1, 'F5', h), (3, 'C5', q)],
    27: [(1, 'G4', q), (2, 'B4', q), (3, 'F5', q)],
    28: [(1, 'E5', h), (3, 'B4', q)],
    29: [(1, 'F4', q), (2, 'A4', q), (3, 'E5', q)],
    30: [(1, 'D5', h), (3, 'F5', q)],
    # the sled: a run down the harmonic minor, then the taxi waits on E
    31: [(1, 'D6', .5), (1.5, 'C6', .5), (2, 'B5', .5), (2.5, 'A5', .5), (3, 'G#5', .5), (3.5, 'F5', .5)],
    32: [(1, 'E5', h), (3, 'B4', q)],
})
MEL.update({33 + k: v for k, v in enumerate(ANTECEDENT.values())})
MEL.update({
    38: [(1, 'E5', q), (2, 'D5', q), (3, 'F5', q)],
    39: [(1, 'D#5', q), (2, 'F#5', q), (3, 'A5', q)],
    40: [(1, 'G#5', h), (3, 'B4', q)],
    41: [(1, 'A4', q), (2, 'E5', q), (3, 'A5', q)],
    42: [(1, 'G5', h), (3, 'E5', q)],
    43: [(1, 'F5', h), (3, 'D5', q)],
    44: [(1, 'F6', h), (3, 'D6', q)],          # the pelican: a tenth up to the reserved top, over the Neapolitan
    45: [(1, 'C6', h), (3, 'B5', h)],          # the shoulder again, closing
    46: [(2, 'G#5', h)],
    47: [(1, 'A5', h), (3, 'E5', q)],
    48: [(1, 'A4', hd)],
})

violin = song.part('violin', 'melody', 'iowa_strings 0:40',
                   mix={'level_dbfs': -18, 'pan': -0.2, 'space': 'hall', 'reverb_db': -14, 'highpass': 150,
                        'depth_m': 1.5, 'eq': [{'type': 'high_shelf', 'hz': 2500, 'db': -3}]},
                   performance={'legato': {'mode': 'crossfade', 'crossfade_ms': 100, 'portamento_ms': 60},
                                'bow_change_s': 4})

PHRASES = ((1, 4), (5, 8), (9, 12), (13, 16), (17, 20), (21, 24), (25, 28), (29, 32), (33, 36), (37, 40),
           (41, 44), (45, 48))


def phrase_of(bar):
    for first, last in PHRASES:
        if first <= bar <= last:
            return f'p{first}'


for bar in sorted(MEL):
    for beat, pitch, beats in MEL[bar]:
        art = 'connected_line'
        violin.note(bar, beat, pitch, beats, velocity=72, phrase=phrase_of(bar), articulation=art)

# dynamic plan (beats from 0; bar b starts at 3*(b-1)): A mp, B p and cantabile, growing in the sequence,
# A' mf to the top at c. 44 (beat 129), the close mp
PLAN = phrasing.ramp([[0, 70], [21, 74], [24, 68], [45, 76], [48, 58], [69, 62], [72, 60], [90, 74], [93, 78],
                      [96, 72], [117, 80], [120, 82], [129, 104], [132, 94], [138, 80], [144, 64]])
groups = {}
for n in sorted(violin.track['notes'], key=lambda n: n['on']):
    groups.setdefault(n['phrase'], []).append(n)
for g in groups.values():
    for n, v in zip(g, phrasing.sing(g, PLAN, peak=8, apex=0.6)):
        violin.track['performance']['notes'][n['id']]['velocity'] = v
violin.track['performance']['dynamics'] = phrasing.dynamics(violin.track, swell=6, plan=PLAN)

# ------------------------------------------------------------------ the left hand: the waltz's bass
piano_izq = song.part('piano_izq', 'bass', 'vcsl 0:0',
                      mix={'level_dbfs': -24, 'pan': 0.15, 'space': 'hall', 'reverb_db': -14, 'highpass': 18,
                           'depth_m': 2.5})

BASS = {1: 'A1', 2: 'C2', 3: 'D2', 4: 'E2', 5: 'F2', 6: 'D2', 7: 'D#2', 8: 'E2',
        9: 'A1', 10: 'C2', 11: 'D2', 12: 'G1', 13: 'C2', 14: 'F1', 15: 'E1', 16: 'A1',
        17: 'C2', 18: 'C2', 19: 'B1', 20: 'C2', 21: 'A1', 22: 'D2', 23: 'G1', 24: 'G1',
        25: 'A1', 26: 'D2', 27: 'G1', 28: 'C2', 29: 'F1', 30: 'B1', 31: 'E1', 32: 'E1',
        33: 'A1', 34: 'C2', 35: 'D2', 36: 'E2', 37: 'F2', 38: 'D2', 39: 'D#2', 40: 'E2',
        41: 'A1', 42: 'C#2', 43: 'D2', 44: 'Bb1', 45: 'E1', 46: 'E1', 47: 'A1', 48: 'A1'}


def sym_at(bar, beat=1):
    return song.chord_at(bar, beat)


def bass_line(bar, vel):
    b = pitch_of(BASS[bar])
    if bar in (14, 45):              # hemiola: the bass in half notes across two bars
        piano_izq.note(bar, 1, b, 2, velocity=vel)
        piano_izq.note(bar, 3, b if bar == 45 else pitch_of('F1'), 2, velocity=vel - 4)
    elif bar in (15, 46):
        piano_izq.note(bar, 2, b, 2, velocity=vel - 4)
    elif 17 <= bar <= 20:            # the snore: a held pedal C, rocked on the third beat
        piano_izq.note(bar, 1, b, 3, velocity=vel)
    elif 21 <= bar <= 30:            # B: the bass held, an octave answer on beat 3
        piano_izq.note(bar, 1, b, 2, velocity=vel)
        piano_izq.note(bar, 3, b + 12, 1, velocity=vel - 10)
    elif bar in (31, 32):            # the taxi waits: E in octaves
        piano_izq.chord(bar, 1, [b, b + 12], 3, velocity=vel)
    elif bar == 44:                  # the high point: the bass doubled in octaves
        piano_izq.chord(bar, 1, [b - 12, b], 3, velocity=vel + 10)
    elif bar == 48:
        piano_izq.chord(bar, 1, [b - 12, b], 3, velocity=vel - 6)
    else:
        piano_izq.note(bar, 1, b, 1, velocity=vel)


for bar in range(1, 49):
    if bar <= 16:
        v = 64
    elif bar <= 24:
        v = 50
    elif bar <= 32:
        v = 52 + (bar - 25)
    else:
        v = 66 if bar < 41 else 70
    bass_line(bar, v)

# ------------------------------------------------------------------ the right hand (step 3, after review_a)
if STAGE >= 2:
    piano_der = song.part('piano_der', 'harmony', 'vcsl 0:0',
                          mix={'level_dbfs': -27, 'pan': 0.15, 'space': 'hall', 'reverb_db': -14, 'highpass': 100,
                               'depth_m': 2.5})

    def sounding(part_notes, bar, start, length):
        t0 = (bar - 1) * 3 + (start - 1)
        t1 = t0 + length
        return sorted({n['pitch'] for n in part_notes if n['on'] < t1 and n['on'] + n['duration'] > t0})

    # one voicing a bar (on the chord sounding at beat 2), under the violin
    bars = list(range(1, 49))
    symbols = [sym_at(b, 2) for b in bars]
    against = [sounding(violin.track['notes'], b, 1, 3) + sounding(piano_izq.track['notes'], b, 1, 3) for b in bars]
    ceilings = [min(sounding(violin.track['notes'], b, 1, 3) or [84]) - 3 for b in bars]
    notes_lowered = []
    voiced = voicing.voice_lead(symbols, voices=3, low=55, high=74, against=against, ceilings=ceilings,
                                avoid_parallels=True, playable=piano_der.playable, relax=True, notes=notes_lowered)

    def clean(chord, bar, beat, length):
        """Leave out a tone a semitone (or a ninth) from the violin's note sounding then."""
        now = sounding(violin.track['notes'], bar, beat, length)
        keep = [p for p in chord if not any((p - c) % 12 in (1, 11) and abs(p - c) < 24 for c in now)]
        keep = [p for p in keep if p not in now]
        return keep if len(keep) >= 2 else chord

    for bar, chord in zip(bars, voiced):
        if bar in (14, 45):          # hemiola: chords in half notes, on 1 and 3
            piano_der.chord(bar, 1, clean(chord, bar, 1, 2), 2, velocity=54 if bar == 14 else 64)
            piano_der.chord(bar, 3, clean(voicing.voice_lead([sym_at(bar, 3)], voices=3, low=55, high=72,
                                                             start=chord)[0], bar, 3, 2), 2,
                            velocity=52 if bar == 14 else 62)
        elif bar in (15, 46):
            piano_der.chord(bar, 2, clean(chord, bar, 2, 2), 2, velocity=52 if bar == 15 else 62)
        elif bar in (16, 48):        # cadence: one chord on the downbeat, held
            piano_der.chord(bar, 1, clean(chord, bar, 1, 3), 3, velocity=50)
        elif 17 <= bar <= 30:
            # B: broken chords in eighths on beats 2 and 3, rising and turning (the accompaniment moves)
            vel = 40 if bar <= 24 else 42 + (bar - 25)
            c = clean(chord, bar, 2, 2)
            figure = [c[0], c[1], c[-1], c[1]]
            for k, p in enumerate(figure):
                piano_der.note(bar, 2 + k * .5, p, .5, velocity=vel if k != 2 else vel + 3)
        elif bar in (31, 32):
            # the taxi: the dominant held under the sled's run, then struck on 2 and 3
            if bar == 31:
                piano_der.chord(bar, 1, clean(chord, bar, 1, 3), 3, velocity=56)
            else:
                for beat in (2, 3):
                    piano_der.chord(bar, beat, clean(chord, bar, beat, 1), 1, velocity=56, gate=.6)
        else:
            # A: the waltz's after-beats, short (the bamboo: dry and light).  A': the top voice holds a half
            # note over beats 2-3 (a common tone) while the lower two strike on 2 and 3
            vel = 58 if bar <= 16 else 60
            if bar == 44:
                vel = 74
            if bar <= 16 or bar in (40,):
                for beat in (2, 3):
                    piano_der.chord(bar, beat, clean(chord, bar, beat, 1), 1, velocity=vel - (4 if beat == 3 else 0),
                                    gate=.55)
            else:
                c = clean(chord, bar, 2, 2)
                piano_der.note(bar, 2, c[-1], 2, velocity=vel + 2)
                for beat in (2, 3):
                    piano_der.chord(bar, beat, c[:-1], 1, velocity=vel - (4 if beat == 3 else 0), gate=.55)

# ------------------------------------------------------------------ the plan, the words, the mix
song.project['plan'] = {
    'identity': 'Vals en la menor de una marioneta: tema de violín con la apoyatura cromática (Re#-Mi) y '
                'hemiolia en las cadencias; B en do mayor sobre pedal, con secuencia de quintas; la cima, un salto '
                'de décima a Fa6 sobre la napolitana',
    'high_point': {'section': 'a2', 'means': 'el violín salta una décima a Fa6 (c. 44), su nota más aguda y reservada, '
                   'sobre la napolitana (Si bemol), bajo en octavas, f; la hemiolia de c. 45-46 la asienta'},
    'sections': [
        {'section': 'a', 'sounds': ['violin', 'piano_der', 'piano_izq'], 'leads': 'violin', 'intensity': 0.45},
        {'section': 'b', 'leads': 'violin', 'dynamics': 'softer', 'intensity': 0.35,
         'differs': 'do mayor; notas largas en el violín; pedal de do y acordes quebrados en corcheas en el piano'},
        {'section': 'a2', 'leads': 'violin', 'dynamics': 'louder',
         'intensity': 0.8, 'differs': 'el consecuente es nuevo y sube a la cima; la voz superior del piano se mueve'},
    ],
}
song.project['association'] = {
    'source': 'draw', 'seed': 2425151843,
    'words': ['sled', 'puppet', 'snore', 'glue', 'taxi', 'slither', 'maple', 'suitcase', 'pelican', 'shoulder',
              'bamboo', 'lattice'],
    'whole': 'Un titiritero ronca (snore) en un taxi (taxi) camino de un baile de invierno, con la maleta (suitcase) '
             'llena de marionetas de varillas de bambú (bamboo) pegadas con cola (glue). En la plaza, junto a un arce '
             '(maple) nevado, los niños bajan en trineo (sled); en el salón, tras la celosía (lattice), un pelícano '
             '(pelican) de madera mira cómo una marioneta (puppet), colgada del hombro (shoulder) del titiritero '
             'dormido, se desliza (slither) sola por el suelo encerado y baila el vals.',
    'gives': [
        {'level': 'form', 'what': 'A la marioneta baila; B el sueño del titiritero (do mayor, el arce cálido); '
                                  'A\' la marioneta se suelta y sube a la cima', 'where': 'all sections'},
        {'level': 'melody', 'what': 'se desliza: la apoyatura cromática Re#-Mi del tema; el pelícano: salto de '
                                    'décima a Fa6; el trineo: la escala que baja de Re6', 'where': 'c. 2, 10, 34; 44; 31'},
        {'level': 'rhythm', 'what': 'el hombro: hemiolia (tres blancas en dos compases) en las cadencias; el ronquido: '
                                    'notas largas y pedal de do', 'where': 'c. 14-15, 45-46; 17-20'},
        {'level': 'harmony', 'what': 'la celosía: secuencia de quintas Lam7-Rem7-Sol7-Domaj7-Famaj7-Si semidisminuido-Mi7; '
                                     'el taxi espera: pedal de dominante; la cola: Do mayor ligado a la menor por las '
                                     'notas comunes', 'where': 'c. 25-32'},
        {'level': 'sounds', 'what': 'el bambú: los acordes del vals cortos y secos (gate 0,55) en A y A\'',
         'where': 'a, a2'},
    ],
}
song.project['mix'].update({'chain': 'bus', 'rules': 2, 'dynamics': 'wide', 'target_lufs': -18, 'c80_db': 3})

if (FOLDER / 'decisions.md').is_file():
    song.decisions_from('decisions.md')

expression.apply(song.project, seed=blocks.seed(TITLE), drift='time',
                 keep=str(FOLDER / 'song.json') if (FOLDER / 'song.json').is_file() else None)
print(song.save(FOLDER / 'song.json'))
