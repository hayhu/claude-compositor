# -*- coding: utf-8 -*-
"""Prueba 15: revisiones «aparentes» de 30 maestros nuevos (lista en revisiones2-lista.txt).

    python -I -X utf8 revisiones2.py hacer [--n 4]

Texto con herramientas/partitura_texto.py, neutralizado con examen.texto_neutro (sin nombre ni título). Un Opus
aislado (sin herramientas ni ajustes) hace una revisión con el prompt de juez-claude/revisar.py. Resultado en
revisiones2/<id>/ (original.md, revisada.md, info.json).
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
sys.path.insert(0, str(RAIZ)); sys.path.insert(0, str(RAIZ / "docs" / "investigacion" / "juez-claude"))
from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas.examen import texto_neutro  # noqa: E402
from juez_claude import CLI  # noqa: E402
from revisar import PROMPT, bloques  # noqa: E402

SALIDA = AQUI / "revisiones2"
CAR = {"lento": "movimiento lento", "rapido": "movimiento rápido", "moderado": "movimiento moderado"}


def piezas() -> dict[str, dict]:
    out = {}
    for man in ("corpus.toml", "corpus-pedagogico.toml"):
        for q in pe.leer_manifiesto(RAIZ / "repertorio" / man):
            out.setdefault(q["id"], q)
    return out


def una(q: dict) -> str:
    dest = SALIDA / q["id"]
    if (dest / "revisada.md").exists():
        return f"{q['id']}: ya estaba"
    p = subprocess.run([sys.executable, "-X", "utf8", str(RAIZ / "herramientas" / "partitura_texto.py"), str(RAIZ / q["ly"])],
                       capture_output=True, text=True, encoding="utf-8", cwd=RAIZ)
    ruta = Path(p.stdout.strip().splitlines()[-1])
    orig = texto_neutro(ruta.read_text(encoding="utf-8"), None, None, None)
    car = f"pieza breve para {q.get('instrumentacion', 'piano')}, {CAR.get(q.get('caracter', ''), 'de carácter')}"
    pr = PROMPT.format(caracter=car, texto=orig)
    for intento in range(2):
        with tempfile.TemporaryDirectory(prefix="rev-") as vacio:
            r = subprocess.run([CLI, "-p", "--model", "opus", "--setting-sources", "", "--system-prompt",
                                "Responde en español.", "--tools", "", "--strict-mcp-config",
                                "--disable-slash-commands", "--no-session-persistence"],
                               input=pr, capture_output=True, text=True, encoding="utf-8", cwd=vacio, timeout=1500)
        m = re.search(r"^=== INICIO ===\s*\n(.*?)\n=== FIN ===", r.stdout, re.S | re.M)
        if not m:
            continue
        rev = m.group(1).strip()
        bo, br = bloques(orig), bloques(rev)
        if set(bo) != set(br):
            continue
        cambiados = [c for c in bo if bo[c] != br[c]]
        if 2 <= len(cambiados) <= 8:
            dest.mkdir(parents=True, exist_ok=True)
            (dest / "original.md").write_text(orig, encoding="utf-8")
            (dest / "revisada.md").write_text(rev, encoding="utf-8")
            cm = re.search(r"^Cambios:.*$", r.stdout, re.M)
            (dest / "info.json").write_text(json.dumps({"id": q["id"], "caracter": car, "compases_cambiados": cambiados,
                                                        "cambios": cm.group(0) if cm else "", "intento": intento + 1},
                                                       ensure_ascii=False, indent=1), encoding="utf-8")
            return f"{q['id']}: {len(cambiados)} compases"
    return f"{q['id']}: FALLO"


if __name__ == "__main__":
    n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 4
    ps = piezas()
    ids = [l.strip() for l in (AQUI / "revisiones2-lista.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    with cf.ThreadPoolExecutor(n) as ex:
        for res in ex.map(lambda i: una(ps[i]), ids):
            print(res, flush=True)
