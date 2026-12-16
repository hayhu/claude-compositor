"""The composition script of this piece.  It writes song.json beside it: python compose.py

Rondó de la cosecha: Allegro brillante para violín y piano, la mayor, 2/4, negra = 132; la primera página de un rondó.
Forma: estribillo A (c. 1-16, la mayor, período), copla B (c. 17-32, fa# menor: canto en el registro grave, luego
cuerdas cruzadas del violín bajo el tema del piano y pedal de dominante), vuelta del estribillo A' (c. 33-48: el
antecedente como A; el consecuente sube a la cima, La6 sobre Fa mayor, c. 43, y cierra en la tónica).
Bars and beats count from 1; a beat is a quarter note (a 2/4 bar holds beats 1 to 2.75); C4 is 60.
The violin is two parts: `violin` (Iowa, sustained and slurred notes, legato) and `violin_spicc` (VSCO spiccato, the
detached eighths and the string crossings); they never sound together.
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
TITLE = 'Rondó de la cosecha'

song = Song(TITLE, bars=48, tempo=132.0, meter=(2, 4), tail_seconds=3, performance={'version': 2}, characters='auto',
            style='orchestral/romantic', config=Path(__file__).resolve().parents[5] / Path('tools/externos/msrt-config/local-config.studio.json'),
            brief='Allegro brillante para violín y piano, la mayor, 2/4, negra = 132, 40-48 c.; primera página de un '
                  'rondó: estribillo 16 c., copla 16 c. en mi mayor o fa# menor, vuelta del estribillo 16 c.')

song.section('a', 16, intent='el estribillo: la cosecha; tema cantable con el tirón (corchea con puntillo y '
                             'semicorchea), semicadencia c. 8, cadencia perfecta c. 15 con el rizo')
song.section('b', 16, intent='la copla: la comida tibia en fa# menor, el violín canta en su registro grave (c. 17-24); '
                             'después cruza cuerdas bajo el tema del piano (c. 25-28) y el pedal de mi, el nido, '
                             'prepara la vuelta con escalas (c. 29-32)')
section_a2 = song.section('a2', 16, intent='la vuelta del estribillo con capas (octavas en el piano); el '
                          'consecuente sube a La6 sobre Fa mayor, el tomate (c. 43), y cierra con arpegios')

# ------------------------------------------------------------------ harmony, once
CHORDS = {
    1: 'A', 2: 'E7', 3: 'E7', 4: 'A', 5: 'D', 6: 'A/C#', 7: [(1, 'Bm7'), (2, 'E7')], 8: 'E',
    9: 'A', 10: 'E7', 11: 'E7', 12: 'A', 13: 'D', 14: [(1, 'A/E'), (2, 'E7')], 15: 'A', 16: [(1, 'A'), (2, 'C#7')],
    17: 'F#m', 18: 'Bm/D', 19: 'C#7', 20: 'F#m', 21: 'D', 22: 'Bm', 23: 'C#7', 24: 'F#m',
    25: 'D', 26: 'E7/D', 27: 'A/C#', 28: 'B7/D#', 29: 'E', 30: 'E7', 31: 'E7', 32: 'E7',
    41: 'A', 42: 'E7', 43: 'F', 44: [(1, 'Dm/F'), (2, 'E7')], 45: [(1, 'A/E'), (2, 'E7')], 46: 'A', 47: 'A', 48: 'A',
}
for k in range(8):
    CHORDS[33 + k] = CHORDS[1 + k]
for bar in sorted(CHORDS):
    sym = CHORDS[bar]
    if isinstance(sym, list):
        for beat, s in sym:
            song.harmony(bar, beat, s)
    else:
        song.harmony(bar, 1, sym)

# ------------------------------------------------------------------ the violin's line (bar: [(beat, pitch, beats)])
S, E, DE, Q = .25, .5, .75, 1


def run(start, pitches, each=S):
    return [(start + i * each, p, each) for i, p in enumerate(pitches)]


ANTECEDENT = {
    1: [(1, 'E5', DE), (1.75, 'F#5', S), (2, 'E5', E), (2.5, 'A5', E)],          # the tug
    2: [(1, 'G#5', E), (1.5, 'F#5', S), (1.75, 'E5', S), (2, 'D5', E), (2.5, 'B4', E)],
    3: [(1, 'D5', DE), (1.75, 'E5', S), (2, 'D5', E), (2.5, 'G#5', E)],
    4: [(1, 'A5', E), (1.5, 'G#5', S), (1.75, 'F#5', S), (2, 'E5', E), (2.5, 'C#5', E)],
    5: run(1, ['D5', 'E5', 'F#5', 'G#5']) + [(2, 'A5', E), (2.5, 'F#5', E)],
    6: run(1, ['E5', 'F#5', 'G#5', 'A5']) + [(2, 'B5', E), (2.5, 'A5', E)],
    7: [(1, 'F#5', E), (1.5, 'D5', E)] + run(2, ['B4', 'C#5', 'D5', 'B4']),
    8: [(1, 'E5', Q)],
}
MEL = dict(ANTECEDENT)
MEL.update({
    9: ANTECEDENT[1], 10: ANTECEDENT[2], 11: ANTECEDENT[3],
    12: [(1, 'A5', S), (1.25, 'B5', S), (1.5, 'C#6', E), (2, 'A5', E), (2.5, 'E5', E)],
    13: run(1, ['F#5', 'A5']) + [(1.5, 'D6', E)] + run(2, ['C#6', 'B5', 'A5', 'F#5']),
    14: run(1, ['E5', 'A5', 'C#6', 'E6']) + [(2, 'D6', E)] + run(2.5, ['B5', 'G#5']),
    15: [(1, 'A5', E)] + run(1.5, ['B5', 'A5', 'G#5', 'A5']) + [(2.5, 'E5', E)],   # the curl: a turn round A5
    16: run(1, ['C#5', 'E5', 'A5', 'C#6']) + [(2, 'G#5', E)],
    # the couplet: lukewarm, low on the violin
    17: [(1, 'F#4', E), (1.5, 'A4', E), (2, 'C#5', Q)],
    18: [(1, 'D5', DE), (1.75, 'C#5', S), (2, 'B4', Q)],
    19: [(1, 'B4', E), (1.5, 'G#4', E), (2, 'E#4', E), (2.5, 'G#4', E)],
    20: [(1, 'A4', Q), (2, 'G#4', E), (2.5, 'F#4', E)],
    21: [(1, 'F#5', Q), (2, 'E5', E), (2.5, 'D5', E)],
    22: [(1, 'B4', E), (1.5, 'D5', E), (2, 'F#5', E), (2.5, 'B5', E)],
    23: [(1, 'B5', DE), (1.75, 'A5', S), (2, 'G#5', E), (2.5, 'E#5', E)],
    24: [(1, 'F#5', Q)],
    # the mesh: string crossings under the piano's tune
    25: run(1, ['A4', 'F#5', 'D5', 'F#5', 'A4', 'F#5', 'D5', 'F#5']),
    26: run(1, ['G#4', 'E5', 'B4', 'E5', 'G#4', 'E5', 'D5', 'E5']),
    27: run(1, ['A4', 'E5', 'C#5', 'E5', 'A4', 'E5', 'C#5', 'E5']),
    28: run(1, ['A4', 'F#5', 'D#5', 'F#5', 'B4', 'F#5', 'D#5', 'F#5']),
    # the nest: a dominant pedal, scales and arpeggios that lead back
    29: run(1, ['B4', 'C#5', 'D5', 'E5', 'F#5', 'G#5', 'A5', 'B5']),
    30: [(1, 'D6', E)] + run(1.5, ['B5', 'G#5', 'E5', 'G#5', 'B5', 'D6']),
    31: run(1, ['D6', 'C#6', 'B5', 'A5', 'G#5', 'F#5', 'E5', 'D5']),
    32: [(1, 'D5', E), (1.5, 'B4', E), (2, 'G#4', E)],
})
MEL.update({33 + k: ANTECEDENT[1 + k] for k in range(8)})
MEL.update({
    41: ANTECEDENT[1], 42: ANTECEDENT[2],
    43: run(1, ['A5', 'C6']) + [(1.5, 'F6', E), (2, 'A6', Q)],                    # chin up: the reserved top
    44: [(1, 'F6', E)] + run(1.5, ['D6', 'A5']) + [(2, 'G#5', E)] + run(2.5, ['B5', 'D6']),
    45: [(1, 'C#6', E), (1.5, 'A5', E), (2, 'B5', E), (2.5, 'G#5', E)],
    46: [(1, 'A5', E)] + run(1.5, ['E5', 'C#5', 'A4', 'C#5', 'E5', 'A5']),
    47: run(1, ['E6', 'C#6', 'A5', 'E5', 'C#6', 'A5', 'E5', 'C#5']),
    48: [(1, 'A5', E)],
})


def detached(bar, beat, beats):
    """Spiccato for the detached eighths and the string crossings; sustained, dotted and slurred notes on the legato
    violin.  The couplet's song (c. 17-24) is all legato."""
    if 17 <= bar <= 24:
        return False
    if 25 <= bar <= 28:
        return True
    return beats == E


violin = song.part('violin', 'melody', 'iowa_strings 0:40',
                   mix={'level_dbfs': -18, 'pan': -0.2, 'space': 'hall', 'reverb_db': -14, 'highpass': 150,
                        'depth_m': 1.5, 'eq': [{'type': 'high_shelf', 'hz': 2500, 'db': -3}]},
                   performance={'legato': {'mode': 'crossfade', 'crossfade_ms': 70, 'portamento_ms': 40},
                                'bow_change_s': 4})
spicc = song.part('violin_spicc', 'melody', 'vsco 1:40',
                  mix={'level_dbfs': -18, 'pan': -0.2, 'space': 'hall', 'reverb_db': -14, 'highpass': 150,
                       'depth_m': 1.5, 'eq': [{'type': 'high_shelf', 'hz': 2500, 'db': -3}]},
                  performance={'round_robin': True})

PHRASES = ((1, 4), (5, 8), (9, 12), (13, 16), (17, 20), (21, 24), (25, 28), (29, 32), (33, 36), (37, 40),
           (41, 44), (45, 48))


def phrase_of(bar):
    for first, last in PHRASES:
        if first <= bar <= last:
            return f'p{first}'


for bar in sorted(MEL):
    for beat, pitch, beats in MEL[bar]:
        part = spicc if detached(bar, beat, beats) else violin
        part.note(bar, beat, pitch, beats, velocity=80, phrase=phrase_of(bar),
                  articulation='detached' if part is spicc else 'connected_line',
                  gate=.55 if part is spicc else None)

# dynamic plan (beats from 0; bar b starts at 2*(b-1)): refrain mf, couplet p and growing, return f, top at c. 43
PLAN = phrasing.ramp([[0, 80], [14, 84], [16, 78], [30, 86], [32, 56], [46, 62], [48, 64], [64, 88], [66, 84],
                      [82, 92], [84, 110], [86, 98], [96, 100]])
for part in (violin, spicc):
    groups = {}
    for n in sorted(part.track['notes'], key=lambda n: n['on']):
        groups.setdefault(n['phrase'], []).append(n)
    for g in groups.values():
        for n, v in zip(g, phrasing.sing(g, PLAN, peak=6, apex=0.6)):
            part.track['performance']['notes'][n['id']]['velocity'] = v
violin.track['performance']['dynamics'] = phrasing.dynamics(violin.track, swell=4, plan=PLAN)

# ------------------------------------------------------------------ the left hand
piano_izq = song.part('piano_izq', 'bass', 'vcsl 0:0',
                      mix={'level_dbfs': -24, 'pan': 0.15, 'space': 'hall', 'reverb_db': -14, 'highpass': 18,
                           'depth_m': 2.5})
ROOTS = {'A': 'A1', 'E7': 'E2', 'D': 'D2', 'A/C#': 'C#2', 'Bm7': 'B1', 'E': 'E2', 'A/E': 'E2', 'C#7': 'C#2',
         'F#m': 'F#1', 'Bm/D': 'D2', 'Bm': 'B1', 'E7/D': 'D2', 'B7/D#': 'D#2', 'F': 'F1', 'Dm/F': 'F1'}


def chords_in(bar):
    sym = CHORDS[bar]
    if isinstance(sym, list):
        return [(beat, s, (sym[i + 1][0] if i + 1 < len(sym) else 3) - beat) for i, (beat, s) in enumerate(sym)]
    return [(1, sym, 2)]


for bar in range(1, 49):
    for beat, sym, length in chords_in(bar):
        b = pitch_of(ROOTS[sym])
        if bar <= 16 or 33 <= bar <= 42:
            # the refrain: the bass on each beat, detached (the pickle); in the return, in octaves (the onion's layers)
            octave = [b, b + 12] if bar >= 33 else [b + 12]
            for k in range(int(length)):
                v = 70 if bar < 33 else 78
                piano_izq.chord(bar, beat + k, octave if k == 0 else [octave[-1]], E, velocity=v - 4 * k, gate=.6)
        elif 17 <= bar <= 24:
            # the couplet's song: a broken chord in eighths, low and warm
            t = sorted({b + 12 + (pc - b) % 12 for pc in harmony.parse(sym)['pcs']})
            fig = [b + 12, t[-1], t[1] if len(t) > 1 else b + 19, t[-1]]   # against the violin's rising arpeggios
            for k in range(int(length * 2)):
                piano_izq.note(bar, beat + k * .5, fig[k % 4], E, velocity=48 if k % 2 == 0 else 42)   # r2: -8
        elif 25 <= bar <= 28:
            piano_izq.note(bar, beat, b + 12, length, velocity=62 + (bar - 25) * 3)
        elif 29 <= bar <= 32:
            # the nest: the dominant pedal in repeated eighths, growing
            for k in range(4):
                piano_izq.chord(bar, 1 + k * .5, [pitch_of('E1'), pitch_of('E2')] if k % 2 == 0 else [pitch_of('E2')],
                                E, velocity=66 + (bar - 29) * 4 + (4 if k % 2 == 0 else 0), gate=.6)
        elif bar == 43:
            piano_izq.chord(43, 1, ['F1', 'F2'], 2, velocity=90)
        elif bar in (44, 45):
            piano_izq.chord(bar, beat, [b, b + 12], length, velocity=84)
        elif bar in (46, 47):
            piano_izq.chord(bar, 1, ['A1', 'A2'], E, velocity=86, gate=.6)
            piano_izq.chord(bar, 2, ['E2'] if bar == 46 else ['A2'], E, velocity=78, gate=.6)
        elif bar == 48:
            piano_izq.chord(48, 1, ['A0', 'A1'], E, velocity=92)

# ------------------------------------------------------------------ the right hand (step 3, after review_a)
if STAGE >= 2:
    piano_der = song.part('piano_der', 'harmony', 'vcsl 0:0',
                          mix={'level_dbfs': -26, 'pan': 0.15, 'space': 'hall', 'reverb_db': -14, 'highpass': 100,
                               'depth_m': 2.5})

    def sounding(part_notes, bar, start, length):
        t0 = (bar - 1) * 2 + (start - 1)
        t1 = t0 + length
        return sorted({n['pitch'] for n in part_notes if n['on'] < t1 and n['on'] + n['duration'] > t0})

    def lead_notes(bar, start, length):
        return sounding(violin.track['notes'], bar, start, length) + sounding(spicc.track['notes'], bar, start, length)

    spans = [(bar, beat, sym, length) for bar in range(1, 49) for beat, sym, length in chords_in(bar)]
    against = [lead_notes(b, s, l) + sounding(piano_izq.track['notes'], b, s, l) for b, s, _, l in spans]
    ceilings = [min(lead_notes(b, s, l) or [84]) - 3 for b, s, _, l in spans]
    voiced = voicing.voice_lead([sym for _, _, sym, _ in spans], voices=3, low=55, high=76, against=against,
                                ceilings=ceilings, avoid_parallels=True, playable=piano_der.playable, relax=True)

    def clean(chord, bar, beat, length):
        now = lead_notes(bar, beat, length)
        keep = [p for p in chord if p not in now and not any((p - c) % 12 in (1, 11) and abs(p - c) < 24 for c in now)]
        return keep if len(keep) >= 2 else chord

    # the piano's tune under the violin's string crossings (c. 25-28): antiphony, the tune handed to the piano
    TUNE = {25: [(1, 'A4', Q), (2, 'D5', Q)], 26: [(1, 'B4', Q), (2, 'G#4', Q)], 27: [(1, 'A4', Q), (2, 'C#5', Q)],
            28: [(1, 'B4', Q), (2, 'D#5', Q)]}
    # the piano's answers where the violin rests (c. 8, 24)
    FILLS = {8: run(2, ['G#4', 'B4', 'D5', 'B4']), 24: run(2, ['C#5', 'B4', 'A4', 'G#4'])}

    for (bar, beat, sym, length), chord in zip(spans, voiced):
        if bar <= 16 or 33 <= bar <= 42:
            # after-beat chords on the off-eighths, detached; none where the piano fills
            v = 56 if bar < 33 else 64
            for k in range(int(length)):
                at = beat + k + .5
                if bar in FILLS and at >= 2:
                    continue
                piano_der.chord(bar, at, clean(chord, bar, at, E), E, velocity=v, gate=.5)
        elif 17 <= bar <= 24:
            # the couplet's song: a held chord a bar, two voices, under the violin
            # the couplet's song: the lower voice held through the bar, the upper one moving to another chord tone
            # on the second beat (a common tone held, an inner voice moving)
            c = clean(chord, bar, beat, length)
            low, top = c[-2], c[-1]
            held = length if bar not in FILLS else 1
            piano_der.note(bar, beat, low, held, velocity=44)
            piano_der.note(bar, beat, top, 1, velocity=46)
            if held == 2:
                pcs = harmony.parse(sym)['pcs']
                other = next((top - d for d in (1, 2, 3, 4, 5) if (top - d) % 12 in pcs and top - d > low), None)
                now = lead_notes(bar, beat + 1, 1)
                if other is not None and not any((other - x) % 12 in (0, 1, 11) and abs(other - x) < 24 for x in now):
                    piano_der.note(bar, beat + 1, other, 1, velocity=44)
        elif 25 <= bar <= 28:
            for b2, pitch, beats in TUNE[bar]:
                piano_der.note(bar, b2, pitch, beats, velocity=64 + (bar - 25) * 3)
        elif 29 <= bar <= 32:
            # the nest: the dominant seventh struck on the beats, growing toward the return
            for k in range(2):
                piano_der.chord(bar, 1 + k, clean(chord, bar, 1 + k, Q), Q if bar < 32 else E,
                                velocity=58 + (bar - 29) * 4, gate=.7)
        elif bar == 43:
            # the tomato: F major, full, both after-beats and the downbeat
            piano_der.chord(43, 1, ['F4', 'A4', 'C5', 'F5'], E, velocity=88)
            piano_der.chord(43, 1.5, ['A4', 'C5', 'F5'], E, velocity=80, gate=.6)
            piano_der.chord(43, 2, ['A4', 'C5', 'F5'], Q, velocity=84)
        elif bar in (44, 45):
            piano_der.chord(bar, beat, clean(chord, bar, beat, length), length, velocity=80)
        elif bar in (46, 47):
            for at in (1.5, 2.5):
                piano_der.chord(bar, at, ['A4', 'C#5', 'E5'], E, velocity=78, gate=.5)
        elif bar == 48:
            piano_der.chord(48, 1, ['A4', 'C#5', 'E5', 'A5'], E, velocity=94)
    for bar, notes in FILLS.items():
        for b2, pitch, beats in notes:
            piano_der.note(bar, b2, pitch, beats, velocity=62)

# ------------------------------------------------------------------ the plan, the words, the mix
song.project['plan'] = {
    'identity': 'Primera página de un rondó en la mayor: estribillo cantable con el tirón (corchea con puntillo y '
                'semicorchea) y el rizo; copla en fa# menor que canta grave y luego cruza cuerdas bajo el tema del '
                'piano; vuelta con capas y la cima en La6 sobre Fa mayor (VI bemol)',
    'high_point': {'section': 'a2', 'means': 'el violín sube en arpegio a La6 (c. 43), su nota más aguda sostenida, '
                   'reservada, sobre Fa mayor (VI bemol, mixtura), con el bajo en octavas y el acorde más lleno; f'},
    'sections': [
        {'section': 'a', 'sounds': ['violin', 'violin_spicc', 'piano_der', 'piano_izq'], 'leads': 'violin',
         'intensity': 0.55},
        {'section': 'b', 'leads': 'violin', 'answers': ['piano_der'], 'intensity': 0.5,
         'differs': 'fa# menor; el violín canta en su registro grave sobre acordes quebrados; luego el piano toma el '
                    'tema y el violín cruza cuerdas; pedal de dominante'},
        {'section': 'a2', 'leads': 'violin', 'dynamics': 'louder', 'intensity': 0.85,
         'differs': 'el bajo en octavas; el consecuente es nuevo y sube a la cima'},
    ],
}
song.project['association'] = {
    'source': 'draw', 'seed': 2175204000,
    'words': ['chin', 'pickle', 'curl', 'tomato', 'mesh', 'nest', 'gravel', 'harvest', 'dumpling', 'lukewarm',
              'onion', 'tug'],
    'whole': 'Día de cosecha (harvest) en el huerto: los niños tiran (tug) de las cebollas (onion) y llenan redes de '
             'malla (mesh) con tomates (tomato) y pepinillos (pickle); bajo el seto aparece un nido (nest). A '
             'mediodía todos comen empanadillas (dumpling) de una olla ya tibia (lukewarm) sentados en el camino de '
             'grava (gravel), el humo se riza (curl) sobre la mesa y la abuela, con la barbilla (chin) en alto, '
             'empieza otra vez la canción de la cosecha.',
    'gives': [
        {'level': 'form', 'what': 'estribillo la cosecha; copla la comida tibia (fa# menor, grave); vuelta: la '
                                  'canción otra vez, con capas', 'where': 'all sections'},
        {'level': 'melody', 'what': 'el tirón: corchea con puntillo y semicorchea en la cabeza del tema; el rizo: el '
                                    'grupeto en la cadencia; la barbilla en alto: el arpegio a La6',
         'where': 'c. 1, 3, 9, 11, 33, 35, 41; c. 15; c. 43'},
        {'level': 'rhythm', 'what': 'la grava y la malla: semicorcheas en spiccato que cruzan cuerdas; el pepinillo: '
                                    'el bajo y los acordes del piano cortos', 'where': 'c. 25-28; a, a2'},
        {'level': 'harmony', 'what': 'el nido: pedal de dominante; el tomate: Fa mayor (VI bemol) en la cima; '
                                     'la cebolla: el bajo en octavas en la vuelta', 'where': 'c. 29-32; 43; 33-48'},
        {'level': 'sounds', 'what': 'lo tibio: la copla en el registro grave del violín (cuerdas Sol y Re)',
         'where': 'c. 17-20'},
    ],
}
song.project['mix'].update({'chain': 'bus', 'rules': 2, 'dynamics': 'wide', 'target_lufs': -18, 'c80_db': 5})

if (FOLDER / 'decisions.md').is_file():
    song.decisions_from('decisions.md')

expression.apply(song.project, seed=blocks.seed(TITLE), drift='time',
                 keep=str(FOLDER / 'song.json') if (FOLDER / 'song.json').is_file() else None)
print(song.save(FOLDER / 'song.json'))
