import sys, os, difflib, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mx import measures
def seg(ms, a, b):
    # a,b are measure 'number' strings inclusive; None = all
    if a is None: return ms
    idx = [i for i,m in enumerate(ms) if m['number'] in (a,b)]
    i0 = [i for i,m in enumerate(ms) if m['number']==a][0]
    i1 = [i for i,m in enumerate(ms) if m['number']==b][-1]
    return ms[i0:i1+1]
def fp(m, shift=0, pcs=False):
    return tuple(sorted((float(o), (p+shift)%12 if pcs else p+shift) for o,p,d,ts in m['notes'] if not ts))
def compare(early, final):
    best=None
    for sh in range(-6,7):
        A=[fp(m,sh) for m in early]; B=[fp(m) for m in final]
        sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
        same=sum(bl.size for bl in sm.get_matching_blocks())
        if best is None or same>best[0]: best=(same,sh,sm)
    same,sh,sm=best
    # note-level: multiset of (pitch) overall and onset-pitch per aligned measures via opcodes
    nA=sum(len([n for n in m['notes'] if not n[3]]) for m in early); nB=sum(len([n for n in m['notes'] if not n[3]]) for m in final)
    ops=[(tag,i1,i2,j1,j2) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!='equal']
    return {'bars_early':len(early),'bars_final':len(final),'identical_bars':same,'transpose_semitones':sh,
            'notes_early':nA,'notes_final':nB,'opcodes':ops}
if __name__=='__main__':
    e,ea,eb,f,fa,fb = sys.argv[1:7]
    E=seg(measures(e), None if ea=='-' else ea, None if eb=='-' else eb)
    F=seg(measures(f), None if fa=='-' else fa, None if fb=='-' else fb)
    r=compare(E,F)
    r['early_numbers']=(E[0]['number'],E[-1]['number']); r['final_numbers']=(F[0]['number'],F[-1]['number'])
    print(json.dumps(r))
