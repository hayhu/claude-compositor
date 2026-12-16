"""Revela el kit de potencial: notas de los dos jueces + medidas → datos/potencial.json y tabla."""
import base64, json, re, statistics, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
clave = json.loads(base64.b64decode((AQUI / "potencial/clave.b64").read_text()).decode())
med = json.loads((AQUI / "datos/potencial-medidas.json").read_text(encoding="utf-8"))
res = {t: {"grupo": med[t]["grupo"], "potencial": [], "interes": [], "recon": [], "puesto": []} for t in med}
for f in sorted((AQUI / "potencial/respuestas").glob("*.md")):
    txt = f.read_text(encoding="utf-8")
    for m in re.finditer(r"^\|\s*(T\d\d)\s*\|(.+)\|\s*$", txt, re.M):
        xs = [float(x) for x in re.findall(r"\d+(?:[.,]\d+)?", m.group(2).replace(",", "."))]
        if len(xs) != 7: continue
        t = clave[m.group(1)]
        res[t]["recon"] += xs[0:6:2]; res[t]["interes"] += xs[1:6:2]; res[t]["potencial"].append(xs[6])
    orden = re.search(r"## Orden\s*\n(.+)", txt).group(1)
    for i, e in enumerate(re.findall(r"T\d\d", orden), 1):
        res[clave[e]]["puesto"].append(i)
filas = []
for t, r in sorted(res.items(), key=lambda kv: statistics.mean(kv[1]["puesto"])):
    m = med[t]
    filas.append((t, r["grupo"], statistics.mean(r["potencial"]), statistics.mean(r["interes"]), statistics.mean(r["recon"]),
                  r["puesto"], m["cabeza_alturas"], m["cabeza_rep_nota"], m["cabeza_giros"], m["cabeza_ambito"], m["ic_cabeza"]))
print("| Tema | grupo | potencial | interés | reconocible | puestos | alturas cabeza | nota rep. cabeza | giros | ámbito cabeza | IC cabeza |")
print("|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|")
for f in filas:
    print(f"| {f[0]} | {f[1]} | {f[2]:.1f} | {f[3]:.2f} | {f[4]:.2f} | {f[5]} | {f[6]} | {f[7]:.2f} | {f[8]} | {f[9]} | {f[10]:.2f} |")
for g in ("maestro", "nuestra"):
    print(g, "potencial medio", round(statistics.mean(f[2] for f in filas if f[1] == g), 2))
# Spearman entre medidas y potencial
def rk(xs):
    s = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0]*len(xs)
    for k, i in enumerate(s): r[i] = k
    return r
def sp(a, b):
    ra, rb = rk(a), rk(b); n = len(a)
    return 1 - 6 * sum((x - y) ** 2 for x, y in zip(ra, rb)) / (n * (n * n - 1))
pot = [f[2] for f in filas]
for k, i in (("alturas cabeza", 6), ("nota repetida cabeza", 7), ("giros", 8), ("ámbito cabeza", 9), ("IC cabeza", 10)):
    print(f"Spearman potencial ~ {k}: {sp(pot, [f[i] for f in filas]):+.2f}")
(AQUI / "datos/potencial.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
