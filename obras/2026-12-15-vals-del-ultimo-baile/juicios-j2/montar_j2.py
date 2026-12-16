"""Monta un par a ciegas para J2: montar_j2.py <dest> <A.texto.md> <B.texto.md> [--hasta N]
Quita el título (nombre de fichero) y, con --hasta, recorta tras el compás N.
Crea <dest>/orden1 (A=primero, B=segundo) y <dest>/orden2 (invertido)."""
import re, sys
from pathlib import Path

def limpiar(p, hasta=None, desde=None):
    t = Path(p).read_text(encoding="utf-8").splitlines()
    out = []
    for l in t:
        if l.startswith("# Partitura en texto"):
            out.append("# Partitura en texto")
            continue
        out.append(l)
    texto = "\n".join(out)
    # bloques por compás
    partes = re.split(r"(?m)^(?=\*\*c\. \d+\*\*)", texto)
    cab, bloques = partes[0], partes[1:]
    sel = []
    for b in bloques:
        n = int(re.match(r"\*\*c\. (\d+)\*\*", b).group(1))
        if hasta and n > hasta: continue
        if desde and n < desde: continue
        sel.append(b)
    # renumerar desde 1 si hay desde
    if desde:
        nuevos = []
        for b in sel:
            n = int(re.match(r"\*\*c\. (\d+)\*\*", b).group(1))
            nuevos.append(re.sub(r"^\*\*c\. \d+\*\*", f"**c. {n-desde+1}**", b))
        sel = nuevos
    texto = cab + "".join(sel)
    # quitar nombres de tempo y títulos
    texto = re.sub(r"(Allegro vivace|Allegro|Vivace|Scherzo|Trio|Trío)", "", texto)
    return texto

args = sys.argv[1:]
hasta = desde = desde2 = hasta2 = None
if "--hasta" in args:
    i = args.index("--hasta"); hasta = int(args[i+1]); del args[i:i+2]
if "--desde" in args:
    i = args.index("--desde"); desde = int(args[i+1]); del args[i:i+2]
if "--hasta2" in args:
    i = args.index("--hasta2"); hasta2 = int(args[i+1]); del args[i:i+2]
if "--desde2" in args:
    i = args.index("--desde2"); desde2 = int(args[i+1]); del args[i:i+2]
dest, a, b = args
ta = limpiar(a, hasta, desde)
tb = limpiar(b, hasta2 or hasta, desde2 or desde)
for sub, (x, y) in {"orden1": (ta, tb), "orden2": (tb, ta)}.items():
    d = Path(dest) / sub
    d.mkdir(parents=True, exist_ok=True)
    (d / "A-completa.md").write_text(x, encoding="utf-8")
    (d / "B-completa.md").write_text(y, encoding="utf-8")
print("montado en", dest)
