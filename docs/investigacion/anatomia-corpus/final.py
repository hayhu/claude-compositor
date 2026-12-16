import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import anatomia as an
from collections import Counter
ids = sys.argv[1:] or (list(an.PIEZAS) + list(an.OBRAS))
for pid in ids:
    p = an.Pieza(pid)
    cat, _ = p.clasificar()
    cs = p.compases
    n = len(cs)
    def nuevo(cc):
        cc = [c for c in cc if cat[c] != "silencio"]
        return round(100 * sum(cat[c] in ("nueva", "ritmo") for c in cc) / max(1, len(cc)))
    q = [cs[int(i * n / 5):int((i + 1) * n / 5)] for i in range(5)]
    print(pid, "nuevo por quintos:", [nuevo(x) for x in q])
