import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C
from herramientas import esquemas as E
cfgs = {c["id"]: c for c in E.corpus()}
for pid, a, b in [("arioso-bach", 1, 8), ("mozart-k331-menuetto", 1, 10), ("chopin-op72-1", 1, 8), ("handel-hwv361-1", 1, 6)]:
    c = cfgs[pid]
    p = C.cargar(C.RAIZ / c["ly"], c["tonalidad"], c.get("pulso", "4"), c["melodia"], c["bajo"], pid)
    f = p.fragmento(a, b)
    orto = C.ortografia(p.tonica, p.mayor)
    acs = C.acordes(f)
    print(pid, p.L, p.u)
    for cc in f.compases:
        en = [x for x in acs if f.inicio[cc] - 1e-6 <= x.t < f.inicio[cc] + f.largo[cc] - 1e-6]
        print(" c.", cc, " | ".join(f"t{(x.t - f.inicio[cc]) / f.u + 1:g} {C.nombre_acorde(x, orto)}" for x in en))
