"""Pruebas de herramientas/idiolecto.py: reproduce la calibración y se comporta en los casos límite.

    python -m herramientas.pruebas.test_idiolecto
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from herramientas import expectativa as e, idiolecto as I, perfil_estilo as pe  # noqa: E402


def _ltm_sin(mels, comp):
    return e.Modelo(e.ORDEN_MAX).entrenar([m for m in mels if m.id.split("-")[0] != comp])


def main() -> int:
    fallos = []
    mels, _ = e.cargar_corpus(avisar=lambda *a: None)
    cal = {c["id"]: c for c in I.calibracion()}
    ps = {p["id"]: p for p in pe.leer_manifiesto(RAIZ / "repertorio" / "corpus-pedagogico.toml")}
    # 1. Reproduce la calibración (prueba 8 del oyente), melodía, con el LTM sin el compositor.
    for i in ("clementi-op36-2", "burgmuller-op100-1"):
        v = I.idiolecto(e.melodia_de_pieza(ps[i]), _ltm_sin(mels, i.split("-")[0]))
        if abs(v - cal[i]["mel"]) > 1e-3:
            fallos.append(f"calibración {i}: {v:.4f} ≠ {cal[i]['mel']}")
    # 2. Un bucle literal no gana idiolecto: sin sus copias, la memoria de la obra queda casi vacía (sale ≤ 0).
    base = [60, 62, 64, 65, 67, 65, 64, 62]
    bucle = e.Melodia("bucle", [e.Nota(k * 0.25, 0.25, base[k % 8]) for k in range(96)], 0, True)
    ltm = _ltm_sin(mels, "")
    if I.idiolecto(bucle, ltm) > 0:
        fallos.append(f"bucle literal: {I.idiolecto(bucle, ltm):.3f} (esperado ≤ 0)")
    # 3. La misma obra frente a sí misma: sin aviso; situar() ordena como la suma.
    a, b = I.situar({"mel": 0.9, "bajo": 0.9}), I.situar({"mel": 0.1, "bajo": 0.1})
    if not (a["suma"] > b["suma"] and a["pct_maestro"] >= b["pct_maestro"]):
        fallos.append("situar() no es monótono")
    txt = I.informe({"obra": "x.ly", "mel": 0.5, "bajo": 0.5, "notas_mel": 99, "notas_bajo": 99},
                    I.situar({"mel": 0.5, "bajo": 0.5}),
                    ({"obra": "y.ly", "mel": 0.5, "bajo": 0.5, "notas_mel": 99, "notas_bajo": 99}, I.situar({"mel": 0.5, "bajo": 0.5})))
    if "Aviso" in txt:
        fallos.append("aviso con dos versiones iguales")
    print("\n".join(fallos) or "test_idiolecto: todo bien (3 comprobaciones)")
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
