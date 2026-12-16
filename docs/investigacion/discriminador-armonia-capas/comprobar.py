"""Comprueba un pastiche de acompañamiento: que compila, que la melodía es la del original nota a nota,
que tiene los compases del plan y que el acompañamiento no está vacío ni pasa por encima de la melodía.

    python -I docs/investigacion/discriminador-armonia-capas/comprobar.py ACnn          # el pastiche
    python -I docs/investigacion/discriminador-armonia-capas/comprobar.py ACnn --plantilla

Es lo único que el compositor puede ejecutar: no dice qué obra es.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capas as K  # noqa: E402
import comun as C  # noqa: E402

EPS = C.EPS


def cargar_pastiche(cod: str, plantilla: bool = False) -> tuple[C.Pieza, dict]:
    clave = json.loads((K.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))
    info = clave[cod]
    ly = K.AQUI / "pastiches" / cod / (f"{cod}-plantilla.ly" if plantilla else f"{cod}.ly")
    carpeta = K.AQUI / "salida" / (cod + ("-plantilla" if plantilla else ""))
    p = K.cargar(ly, info["tonalidad"], info["pulso"], ["melodia"], cod, carpeta=carpeta)
    return p, info


def comprobar(cod: str, plantilla: bool = False, original: C.Pieza | None = None) -> list[str]:
    p, info = cargar_pastiche(cod, plantilla)
    problemas = []
    n = len(p.compases)
    if info["anacrusa"] and p.t0 >= p.inicio[p.compases[0]] - EPS:
        n -= 1          # el c. 0 es un compás propio
    if n != info["n_compases"]:
        problemas.append(f"tiene {n} compases y el plan pide {info['n_compases']}")
    if original is not None:
        t0o, t0p = original.mel[0].t, p.mel[0].t
        mo = [(round(x.t - t0o, 4), round(x.dur, 4), x.midi) for x in original.mel]
        mp = [(round(x.t - t0p, 4), round(x.dur, 4), x.midi) for x in p.mel]
        if mo != mp:
            dif = next((i for i, (a, b) in enumerate(zip(mo, mp)) if a != b), min(len(mo), len(mp)))
            problemas.append(f"la melodía difiere del original desde la nota {dif}: "
                             f"{mo[dif:dif + 2]} / {mp[dif:dif + 2]} ({len(mo)} / {len(mp)} notas)")
    if not plantilla:
        if len(p.armonia) < 2 * n:
            problemas.append(f"acompañamiento casi vacío ({len(p.armonia)} notas)")
        encima = sum(1 for m in p.mel if any(a.t <= m.t + EPS < a.fin and a.midi > m.midi for a in p.armonia))
        if encima > 0.05 * len(p.mel):
            problemas.append(f"el acompañamiento suena por encima de la melodía en {encima} de {len(p.mel)} notas")
    return problemas


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    cod = args[0]
    plantilla = "--plantilla" in args
    original = None
    if "--original" in args:        # solo para el investigador (lee la clave)
        import preparar as PR
        info = json.loads((K.AQUI / "datos" / "clave.json").read_text(encoding="utf-8"))[cod]
        c = PR.corpus_cfgs()[info["original"]]
        original = PR.cargar_cfg(c).fragmento(*info["compases"])
    pr = comprobar(cod, plantilla, original)
    if pr:
        print("PROBLEMAS:")
        for x in pr:
            print(" -", x)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
