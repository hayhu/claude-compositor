"""Reducción a dos voces para leer: melodía y bajo por pulso, con el intervalo y el movimiento.

    python -I -B docs/investigacion/bajo-como-linea/dos_voces.py <id del corpus> [a b]   # compases a..b

Cada compás: una línea con, por pulso, `melodía / bajo (intervalo simple) movimiento`, donde el
movimiento respecto al pulso anterior es `=` (quietos), `o` (oblicuo), `d` (directo), `p` (paralelo
en 3.ª/6.ª), `c` (contrario). El bajo es la nota más grave del pulso; la melodía, la que suena al empezar.
También escribe los ataques reales del bajo en el compás.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun_bajo as CB  # noqa: E402

S = CB.S
INTERVALO = {0: "8", 1: "2m", 2: "2", 3: "3m", 4: "3", 5: "4", 6: "tt", 7: "5", 8: "6m", 9: "6", 10: "7m", 11: "7"}


def nombre(m, orto):
    return S.nombre_nota(m, orto) if m is not None else "—"


def reduccion(f, a=None, b=None) -> str:
    orto = S.ortografia(f.tonica, f.mayor)
    ts = CB.pulsos(f)
    B = CB.bajo_por_pulso(f, ts)
    M = CB.mel_por_pulso(f, ts)
    lineas = []
    prev = (None, None)
    for i, c in enumerate(f.compases, 1):
        if (a and i < a) or (b and i > b):
            continue
        t0, t1 = f.inicio[c], f.inicio[c] + f.largo[c]
        celdas = []
        for k, t in enumerate(ts):
            if not t0 - CB.EPS <= t < t1 - CB.EPS:
                continue
            m, bb = M[k], B[k]
            iv = INTERVALO[(m - bb) % 12] if m is not None and bb is not None else "·"
            if m is not None and bb is not None and m - bb > 12 and iv in ("3m", "3"):
                iv = "10"
            mov = ""
            pm, pb = prev
            if None not in (m, bb, pm, pb):
                dm, db = m - pm, bb - pb
                if dm == 0 and db == 0:
                    mov = "="
                elif dm == 0 or db == 0:
                    mov = "o"
                elif (dm > 0) == (db > 0):
                    v0, v1 = (pm - pb) % 12, (m - bb) % 12
                    mov = "p" if ({v0, v1} <= {3, 4} or {v0, v1} <= {8, 9}) else "d"
                else:
                    mov = "c"
            prev = (m, bb)
            celdas.append(f"{nombre(m, orto)}/{nombre(bb, orto)} {iv}{mov}")
        at = [n for n in sorted(f.bajo, key=lambda x: x.t) if t0 - CB.EPS <= n.t < t1 - CB.EPS]
        ataques = " ".join(f"{(n.t - t0) / f.u + 1:g}:{nombre(n.midi, orto)}" for n in at)
        lineas.append(f"c. {i:2d} | " + " | ".join(celdas) + f"   [bajo: {ataques}]")
    return "\n".join(lineas)


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    pid = argv[0]
    cfgs = CB.PR.corpus_cfgs()
    if pid in cfgs:
        p = CB.PR.cargar_cfg(cfgs[pid])
    else:
        p = CB.bfs.cargar(pid)
    a = int(argv[1]) if len(argv) > 1 else None
    b = int(argv[2]) if len(argv) > 2 else None
    f = p.fragmento(p.compases[0], p.compases[-1])
    print(f"# {pid} — {cfgs.get(pid, {}).get('tonalidad', '')}, pulso {f.u}")
    print(reduccion(f, a, b))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
