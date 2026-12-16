# -*- coding: utf-8 -*-
"""Eventos de las piezas de la prueba 20: corpus pedagógico y piezas con popularidad → eventos-corpus.json."""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import eventos as ev  # noqa: E402
from herramientas import perfil_estilo as pe  # noqa: E402

R = ev.RAIZ
piezas = {}
for man in ("corpus.toml", "corpus-pedagogico.toml"):
    for q in pe.leer_manifiesto(R / "repertorio" / man):
        piezas.setdefault(q["id"], q)
ids = [q["id"] for q in pe.leer_manifiesto(R / "repertorio" / "corpus-pedagogico.toml")]
for f in ("lista.tsv", "lista-reserva.tsv"):
    ids += [l.split("\t")[0] for l in (AQUI.parent / "popularidad" / f).read_text(encoding="utf-8").splitlines() if l.strip()]
out, sin_tempo = {}, 0
for i in dict.fromkeys(ids):
    q = piezas.get(i)
    if not q:
        continue
    sin_tempo += not q.get("tempo_negra")
    try:
        out[i] = ev.de_pieza(q)
    except (SystemExit, Exception) as err:  # noqa: BLE001
        print("saltada", i, err)
(AQUI / "eventos-corpus.json").write_text(json.dumps(out), encoding="utf-8")
print(len(out), "piezas;", sin_tempo, "sin tempo_negra (80 por defecto)")
