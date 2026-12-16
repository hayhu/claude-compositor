# -*- coding: utf-8 -*-
"""Copia la armonía de cada sección de armonias-final.tsv (lo escribe gen_final.py) a ../plan.toml."""
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
plan = AQUI.parent / "plan.toml"
t = plan.read_text(encoding="utf-8-sig")
for linea in (AQUI / "armonias-final.tsv").read_text(encoding="utf-8").splitlines():
    sid, ini, fin, arm = linea.split("\t")
    pat = re.compile(r'(\[\[secciones\]\]\nid = "' + re.escape(sid) + r'"\n(?:(?!\[\[secciones\]\]).)*?\narmonia = ")[^"]*(")', re.S)
    t, n = pat.subn(lambda m: m.group(1) + arm + m.group(2), t)
    t = re.sub(r'(id = "' + re.escape(sid) + r'"\n(?:[^\[]*?\n)?inicio = )\d+', lambda m: m.group(1) + ini, t, count=1)
    t = re.sub(r'(id = "' + re.escape(sid) + r'"\n(?:[^\[]*?\n)?fin = )\d+', lambda m: m.group(1) + fin, t, count=1)
    if n != 1:
        print("sin armonía para", sid)
plan.write_text(t, encoding="utf-8")
print("plan sincronizado")
