"""Inventario del corpus: qué piezas tienen melodía y acompañamiento separados (python -I)."""
import sys, time
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
from herramientas import esquemas as E
t0 = time.time()
for cfg in E.corpus():
    try:
        p = E.pieza_de(cfg)
    except SystemExit as e:
        print("FALLA", cfg["id"], e); continue
    acomp_sin_bajo = [n for n in p.acomp if n.pent not in cfg.get("bajo", [])]
    print(f'{cfg["id"]:35s} {cfg.get("caracter","?"):9s} comp={len(p.compases):4d} L={p.L:.3f} u={p.u:.3f} mel={len(p.mel):5d} bajo={len(p.bajo):5d} acomp={len(p.acomp):5d} pents={sorted({n.pent for n in p.acomp})} mel={cfg.get("melodia")}')
print(time.time()-t0)
