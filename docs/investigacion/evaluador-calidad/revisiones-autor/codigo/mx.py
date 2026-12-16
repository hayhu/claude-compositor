"""Minimal MusicXML reader (own code): notes per measure from a zip or xml file."""
import zipfile, io
import xml.etree.ElementTree as ET
from fractions import Fraction
STEP = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def tag(e): return e.tag.split('}')[-1]
def load_root(path):
    if path.lower().endswith('.zip'):
        zf = zipfile.ZipFile(path)
        for n in zf.namelist():
            if n.lower().endswith(('.xml','.musicxml')) and 'META-INF' not in n:
                return ET.fromstring(zf.read(n))
    return ET.parse(path).getroot()
def measures(path):
    """returns list of dicts: number, notes=[(onset_in_measure, midi, dur, tie_stop)] merged across parts, length"""
    root = load_root(path)
    parts = [p for p in root if tag(p)=='part']
    out = None
    for p in parts:
        div = 1; res = []
        for m in [x for x in p if tag(x)=='measure']:
            pos = Fraction(0); maxpos = Fraction(0); notes = []; last_onset = Fraction(0)
            for e in m:
                t = tag(e)
                if t == 'attributes':
                    d = e.find('{*}divisions')
                    if d is None: d = e.find('divisions')
                    if d is not None: div = int(d.text)
                elif t == 'backup':
                    pos -= Fraction(int(e.find('{*}duration').text if e.find('{*}duration') is not None else e.find('duration').text), div)
                elif t == 'forward':
                    dd = e.find('{*}duration') if e.find('{*}duration') is not None else e.find('duration')
                    pos += Fraction(int(dd.text), div); maxpos = max(maxpos,pos)
                elif t == 'note':
                    ch = any(tag(c)=='chord' for c in e)
                    gr = any(tag(c)=='grace' for c in e)
                    dd = [c for c in e if tag(c)=='duration']
                    dur = Fraction(int(dd[0].text), div) if dd else Fraction(0)
                    onset = last_onset if ch else pos
                    pitch = [c for c in e if tag(c)=='pitch']
                    ties = [c.get('type') for c in e if tag(c)=='tie']
                    if pitch and not gr:
                        pc = pitch[0]
                        st = [c.text for c in pc if tag(c)=='step'][0]
                        al = [c.text for c in pc if tag(c)=='alter']
                        oc = int([c.text for c in pc if tag(c)=='octave'][0])
                        midi = 12*(oc+1) + STEP[st] + (int(float(al[0])) if al else 0)
                        notes.append((onset, midi, dur, 'stop' in ties))
                    if not ch and not gr:
                        last_onset = pos
                        pos += dur; maxpos = max(maxpos,pos)
            res.append({'number': m.get('number'), 'notes': notes, 'len': maxpos})
        if out is None: out = res
        else:
            for a,b in zip(out,res): a['notes'] += b['notes']; a['len'] = max(a['len'], b['len'])
    return out
