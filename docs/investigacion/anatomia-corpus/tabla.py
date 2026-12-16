import json, statistics, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
S = Path(__file__).parent
m = {r["id"]: r for r in json.load(open(S / "medidas.json", encoding="utf-8"))}
ex = json.load(open(S / "extra.json", encoding="utf-8"))
te = json.load(open(S / "tema.json", encoding="utf-8"))
for k in m:
    m[k].update(ex.get(k, {}))
    m[k].update({a: b for a, b in te.get(k, {}).items() if "compases" not in a})
    regs = []
    for x in m[k]["tonal_regiones"]:
        key, rng = x.split(":")
        a, b = map(int, rng.split("-"))
        regs.append((key, a, b))
    n = m[k]["compases"]
    # casa: la tonalidad con más compases entre los 12 primeros
    from collections import Counter
    cnt = Counter()
    for key, a, b in regs:
        for c in range(a, b + 1):
            if c <= 12: cnt[key] += 1
    casa = cnt.most_common(1)[0][0]
    m[k]["casa"] = casa
    m[k]["ton_pct_casa"] = round(100 * sum(b - a + 1 for key, a, b in regs if key == casa) / n, 1)
    est = {key for key, a, b in regs if b - a + 1 >= 8}
    tot = Counter()
    for key, a, b in regs: tot[key] += b - a + 1
    m[k]["ton_establecidas"] = sum(1 for key, v in tot.items() if v >= max(8, 0.08 * n))
    # vuelta: la última región larga en casa empieza en…
    ult = [a for key, a, b in regs if key == casa and b - a + 1 >= 4]
    m[k]["ton_vuelta_pct"] = round(100 * ult[-1] / n) if ult else None
    m[k]["ton_ultimo_cuarto_casa"] = round(100 * sum(1 for key, a, b in regs for c in range(a, b + 1) if c > 0.75 * n and key == casa) / (n - int(0.75 * n)))
SEC = {  # unidades formales (mismo grano que los planes: tema, transición, episodio, retransición, coda; repeticiones no cuentan)
 "dvorak-op75-1": 4, "dvorak-op75-2": 6, "dvorak-op75-3": 4, "dvorak-op75-4": 3, "faure-berceuse": 5, "faure-sicilienne": 5,
 "arioso-bach": 3, "vivaldi-rv356-nachez": 1, "mozart-alla-turca": 6, "beethoven-op79-vivace": 6, "beethoven-op30-2-finale": 7,
 "beethoven-op69-scherzo": 3, "mendelssohn-scherzo-op16-2": 4, "beethoven-patetica-rondo": 10, "dvorak-op96-lento": 5,
 "rieding-op35-allegro": 7, "beethoven-op10-2-presto": 4, "beethoven-kreutzer-presto": 5, "schubert-ungarische": 5, "handel-cara-sposa": 4, "bach-air": 2,
 "rondo-brillante": 10, "tarantela-en-mi": 11, "humoresque-en-fa": 7, "csardas": 8, "romanza-en-sol": 5, "arioso-en-re": 3, "largo-en-do": 5}
SEC_PLAN = {"rondo-brillante": 11, "tarantela-en-mi": 13, "humoresque-en-fa": 11, "csardas": 10, "romanza-en-sol": 6, "arioso-en-re": 5, "largo-en-do": 6}
for k, v in SEC.items():
    m[k]["secciones"] = v
    m[k]["secciones_min"] = round(v / m[k]["minutos"], 2)
    m[k]["seg_por_seccion"] = round(60 * m[k]["minutos"] / v)
C15 = ["dvorak-op75-1", "dvorak-op75-2", "dvorak-op75-3", "dvorak-op75-4", "faure-berceuse", "faure-sicilienne", "arioso-bach",
       "vivaldi-rv356-nachez", "dvorak-op96-lento", "mozart-alla-turca", "beethoven-op79-vivace", "beethoven-op30-2-finale", "beethoven-op69-scherzo",
       "mendelssohn-scherzo-op16-2", "beethoven-patetica-rondo"]
OTROS = ["rieding-op35-allegro", "beethoven-op10-2-presto", "beethoven-kreutzer-presto", "schubert-ungarische", "handel-cara-sposa", "bach-air"]
H9 = ["rondo-brillante", "tarantela-en-mi", "humoresque-en-fa", "csardas"]
ANT = ["arioso-en-re", "largo-en-do", "romanza-en-sol"]
RAP = ["mozart-alla-turca", "beethoven-op79-vivace", "beethoven-op30-2-finale", "beethoven-op69-scherzo", "mendelssohn-scherzo-op16-2", "beethoven-patetica-rondo"]
LEN = [x for x in C15 if x not in RAP]
CORTO = ["arioso-bach", "vivaldi-rv356-nachez", "arioso-en-re", "largo-en-do"]
COLS = [("minutos", "min"), ("compases", "c."), ("secciones", "secc."), ("secciones_min", "secc./min"), ("seg_por_seccion", "s/secc."),
        ("pct_literal", "% lit."), ("pct_repet_variada", "% var."), ("pct_nueva_total", "% nuevo"),
        ("pct_retorno_literal_4c", "% ret. lit. ≥4c"), ("pct_retorno_variado_4c", "% ret. var. ≥4c"), ("pct_retorno_material_4c", "% ret. cualq. voz"),
        ("tema_pct_tex", "% tema"), ("tema_literal_frac_mel", "% tema lit."), ("pct_pulsos_celula_repetida", "% pulsos célula rep."),
        ("ton_establecidas", "ton."), ("ton_pct_casa", "% casa"), ("ton_ultimo_cuarto_casa", "% casa últ. ¼"),
        ("ambito", "ámbito"), ("cima", "cima"), ("cima_ataques", "ataq. cima"), ("cima_primera_pct", "cima 1.ª %"), ("climax_intensidad_pct", "clímax %"),
        ("grado_salto", "grados/saltos"), ("figuras", "figuras"), ("ritmo_compas_top1", "% ritmo top"), ("ritmos_distintos_100c", "ritmos/100c"),
        ("acomp_onsets_compases_por_cambio", "c./cambio acomp."), ("acomp_figuras_80", "fig. acomp. 80 %")]
def fmt(v):
    if v is None: return "—"
    if isinstance(v, float): return f"{v:.1f}".replace(".", ",") if abs(v) < 100 else f"{v:.0f}"
    return str(v)
modo = sys.argv[1] if len(sys.argv) > 1 else "tabla"
if modo == "tabla":
    print("| Obra | " + " | ".join(c for _, c in COLS) + " |")
    print("|---|" + "---:|" * len(COLS))
    for grupo in (C15, OTROS, H9, ANT):
        for k in grupo:
            print(f"| {k} | " + " | ".join(fmt(m[k].get(c)) for c, _ in COLS) + " |")
else:
    def res(ids, c):
        xs = [m[k][c] for k in ids if isinstance(m[k].get(c), (int, float)) and not isinstance(m[k].get(c), bool)]
        if not xs: return "—"
        return f"{fmt(float(statistics.median(xs)))} ({fmt(float(min(xs)))}–{fmt(float(max(xs)))})"
    sinc = lambda g: [x for x in g if x not in CORTO]
    print("| Medida | Corpus, 15 (sin Arioso ni Vivaldi: 13) | Corpus rápido (6) | Corpus lento (7, sin cortos) | Nuestras H9 (4) | Nuestras anteriores (3) |")
    print("|---|---|---|---|---|---|")
    for c, n in COLS:
        if c == "cima": continue
        print(f"| {n} | {res(sinc(C15), c)} | {res(RAP, c)} | {res(sinc(LEN), c)} | {res(H9, c)} | {res(ANT, c)} |")
