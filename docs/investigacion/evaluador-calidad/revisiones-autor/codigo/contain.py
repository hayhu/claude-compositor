import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mx import measures
from compare import seg
def S(m, sh=0, pc=False):
    return set((float(o), ((p+sh)%12) if pc else p+sh) for o,p,d,ts in m['notes'] if not ts)
def contain(E, F, sh, pc=False):
    tot=0; kept=0; rows=[]
    for i,m in enumerate(E):
        e=S(m,sh,pc)
        if not e: continue
        best=0; bj=None
        for j,f in enumerate(F):
            c=len(e & S(f,0,pc))/len(e)
            if c>best: best=c; bj=j
        tot+=1; kept+=best; rows.append(round(best,2))
    return kept/max(tot,1), rows
if __name__=='__main__':
    e,ea,eb,f,fa,fb = sys.argv[1:7]
    E=seg(measures(e), None if ea=='-' else ea, None if eb=='-' else eb)
    F=seg(measures(f), None if fa=='-' else fa, None if fb=='-' else fb)
    best=max(((contain(E,F,sh)[0],sh) for sh in range(-6,7)))
    c,rows=contain(E,F,best[1]); cpc,_=contain(E,F,best[1],True)
    print(json.dumps({'shift':best[1],'early_in_final':round(c,3),'early_in_final_pc':round(cpc,3),'per_bar':rows}))
