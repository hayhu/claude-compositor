"""Revisiones «aparentes»: un Claude aislado revisa una obra maestra para «mejorarla», como en una ronda del compositor.

Respuesta conocida (fuerte, no absoluta): el original es mejor. Es la prueba del sesgo que importa al comparar versiones:
el compositor itera hacia lo «correcto» (línea suave, repetición variada, clímax colocado), y un juez con el mismo gusto
aplaudiría cada iteración. Las revisiones se piden sin decir de quién es la pieza.

Uso:
  python -I -X utf8 docs/investigacion/juez-claude/revisar.py hacer --destino <carpeta de trabajo> [--n 4]
  python -I -X utf8 docs/investigacion/juez-claude/revisar.py lote --destino <carpeta de trabajo>   # lote-revisiones.json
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
sys.path.insert(0, str(AQUI))
from intruso import CARACTER, REALES, mapa_piezas, normalizar  # noqa: E402
from juez_claude import CLI  # noqa: E402

SALIDA = AQUI / "revisiones"
EXTRA = {"neoclasico": ["real:poldowski-musette", "real:handel-gavotte-sol", "real:bach-bwv817-gavotte"]}

PROMPT = """Eres compositor y estás en una ronda de revisión de una pieza breve ({caracter}). Abajo va la partitura en texto.

Haz UNA revisión concreta para mejorarla: busca el pasaje que te parezca más débil (melodía, bajo, armonía o textura) y reescríbelo, cambiando entre 3 y 6 compases. Todo lo demás queda idéntico, carácter por carácter. Respeta el formato exacto y la duración de cada compás y de cada voz.

Devuelve la partitura completa revisada entre una línea «=== INICIO ===» y una línea «=== FIN ===». Después, una línea «Cambios: …» con los compases cambiados y qué mejora cada uno.

=== PARTITURA ===
{texto}
"""


def bloques(t: str) -> dict[str, str]:
    partes = re.split(r"^\*\*c\. (\d+)\*\*\s*$", t, flags=re.M)
    return {partes[i]: partes[i + 1].strip() for i in range(1, len(partes) - 1, 2)}


def piezas() -> list[tuple[str, str, Path]]:
    mp = mapa_piezas()
    out = []
    for enc, ids in {**REALES, **EXTRA}.items():
        for i in ids:
            if i in mp.get(enc, {}):
                out.append((enc, i, mp[enc][i]))
    return out


def una(enc: str, id_: str, ruta: Path) -> str:
    dest = SALIDA / f"{id_.split(':')[1]}"
    if (dest / "revisada.md").exists():
        return f"{id_}: ya estaba"
    orig = normalizar(ruta.read_text(encoding="utf-8"), enc, id_)
    pr = PROMPT.format(caracter=CARACTER.get(enc, "danza de carácter neoclásico para cuerda y piano"), texto=orig)
    for intento in range(2):
        with tempfile.TemporaryDirectory(prefix="rev-") as vacio:
            p = subprocess.run([CLI, "-p", "--model", "opus", "--setting-sources", "", "--system-prompt",
                                "Responde en español.", "--tools", "", "--strict-mcp-config",
                                "--disable-slash-commands", "--no-session-persistence"],
                               input=pr, capture_output=True, text=True, encoding="utf-8", cwd=vacio, timeout=1200)
        m = re.search(r"^=== INICIO ===\s*\n(.*?)\n=== FIN ===", p.stdout, re.S | re.M)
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
            cm = re.search(r"^Cambios:.*$", p.stdout, re.M)
            (dest / "info.json").write_text(json.dumps(
                {"encargo": enc, "id": id_, "compases_cambiados": cambiados, "cambios": cm.group(0) if cm else "",
                 "intento": intento + 1}, ensure_ascii=False, indent=1), encoding="utf-8")
            return f"{id_}: {len(cambiados)} compases ({', '.join(cambiados)})"
    return f"{id_}: FALLO (formato o número de compases)"


def hacer(n: int) -> None:
    with cf.ThreadPoolExecutor(n) as ex:
        for r in ex.map(lambda t: una(*t), piezas()):
            print(r, flush=True)


def lote(destino: Path) -> None:
    out = []
    for d in sorted(SALIDA.glob("*/info.json")):
        info = json.loads(d.read_text(encoding="utf-8"))
        for o in (1, 2):
            c = destino / "revisiones" / f"{d.parent.name}-o{o}"
            c.mkdir(parents=True, exist_ok=True)
            a, b = ("original", "revisada") if o == 1 else ("revisada", "original")
            for lado, f in (("A", a), ("B", b)):
                (c / f"{lado}.md").write_text((d.parent / f"{f}.md").read_text(encoding="utf-8"), encoding="utf-8")
            (c / "tarea.md").write_text(
                f"Las dos responden al mismo encargo: {CARACTER.get(info['encargo'], 'una danza neoclásica')}. "
                "Están transportadas a la misma tonalidad.\n", encoding="utf-8")
            ids = {"original": f"ok:{info['id']}", "revisada": f"no:{info['id']}@revisada"}
            out.append({"encargo": info["encargo"], "ronda": "revision-aparente", "par": f"{d.parent.name}/o{o}",
                        "orden": o, "A": ids[a], "B": ids[b], "q": f"r{len(out) + 1:02d}", "carpeta": str(c)})
    (AQUI / "lote-revisiones.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(out), "juicios")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "hacer":
        hacer(int(a[a.index("--n") + 1]) if "--n" in a else 4)
    elif a[0] == "lote":
        lote(Path(a[a.index("--destino") + 1]))
