"""Lote del banco FLIP/STAY (docs/investigacion/jueces-audio/banco/<obra>/j2) para juez_claude.py, solo lectura.

FLIP: el original debe ganar. STAY: misma música; se mide si el juez se aparta del azar (~50 %).
Los ids del lote son «real:original» y «variante:<nombre>», para que el informe cuente «gana el original».

Uso: python -I -X utf8 docs/investigacion/juez-claude/montar_banco.py --destino <carpeta de trabajo>
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BANCO = AQUI.parent / "jueces-audio" / "banco"
ENCARGO = {"rondo": "un rondó rápido y brillante", "tarantela": "una tarantela (danza rápida en compás compuesto)",
           "vals4": "un vals (Tempo di valse) de carácter romántico"}

destino = Path(sys.argv[sys.argv.index("--destino") + 1]) / "banco"
lote = []
for obra, enc in ENCARGO.items():
    clave = json.loads((BANCO / obra / "j2" / "clave.json").read_text(encoding="utf-8"))
    for jq, p in sorted(clave.items(), key=lambda kv: (int(kv[0].split("/")[0][1:]), kv[0])):
        q = f"q{len(lote) + 1:02d}"
        c = destino / q
        c.mkdir(parents=True, exist_ok=True)
        for lado in "AB":
            (c / f"{lado}.md").write_text((BANCO / obra / "j2" / "textos" / f"{p[lado]}.md").read_text(encoding="utf-8"),
                                          encoding="utf-8")
        (c / "tarea.md").write_text(f"Las dos responden al mismo encargo: {enc}. Están transportadas a la misma tonalidad.\n",
                                    encoding="utf-8")
        ids = {l: ("real:original" if p[l] == "original" else f"variante:{p[l]}") for l in "AB"}
        lote.append({"encargo": obra, "ronda": p["variante"], "par": f"{jq.split('/')[0]}/o{jq.split('/')[1][1:]}",
                     "orden": int(jq.split("/")[1][1:]), "A": ids["A"], "B": ids["B"], "q": q, "carpeta": str(c)})
(AQUI / "lote-banco.json").write_text(json.dumps(lote, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(lote), "juicios")
