"""Melodías para poner a prueba las teorías: maestros, pastiches (PS, SA, PV, PI) y nuestras obras.

    python -I docs/investigacion/teoria-melodia/cargar.py      # → datos/melodias.json (~1–3 min)

Reutiliza, solo leyendo, la carga del discriminador de superficie (`comun.py`, `preparar.py`, `rasgos.py`)
para medir exactamente los mismos fragmentos. No modifica nada del discriminador: si a un pastiche le
falta el .eventos.tsv compilado, se compila en `salida-teoria/` de esta carpeta (fuera de git).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DISC = AQUI.parent / "discriminador-superficie"
sys.path.insert(0, str(DISC))
import comun as C  # noqa: E402
import preparar as PR  # noqa: E402
import rasgos as R  # noqa: E402

EPS = C.EPS
CACHE = AQUI / "salida-teoria"


def volcar(f: C.Pieza) -> dict:
    return {"notas": [[round(n.t, 6), round(n.dur, 6), n.midi] for n in f.mel],
            "bajo": [[round(n.t, 6), round(n.dur, 6), n.midi] for n in f.bajo],
            "compases": {str(c): [round(f.inicio[c], 6), round(f.largo[c], 6)] for c in f.compases},
            "u": f.u, "tonica": f.tonica, "mayor": f.mayor}


def carpeta_pastiche(cod: str, ly: Path) -> Path:
    suya = DISC / "salida" / cod
    tsv = suya / f"{ly.stem}.eventos.tsv"
    if tsv.exists() and tsv.stat().st_mtime >= ly.stat().st_mtime:
        return suya                       # se lee, no se escribe
    return CACHE / cod


def main() -> int:
    cfgs = PR.corpus_cfgs()
    clave = json.loads((DISC / "datos" / "clave.json").read_text(encoding="utf-8"))
    val_path = DISC / "datos" / "clave-validacion.json"
    clave_val = json.loads(val_path.read_text(encoding="utf-8")) if val_path.exists() else {}
    pares = {}                                   # original → [(código, compases)]
    for k, v in list(clave.items()) + list(clave_val.items()):
        pares.setdefault(v["original"], []).append((k, tuple(v["compases"])))
    for cod, ly, m, b, orig, comp in R.SA:
        pares.setdefault(orig, []).append((cod, comp))
    filas = []
    piezas = {}
    # ---- maestros: el fragmento de cada par (puede haber dos: entrenamiento y validación) o el comienzo
    for pid, c in cfgs.items():
        try:
            p = PR.cargar_cfg(c)
        except SystemExit as e:
            print("falla", pid, e)
            continue
        if not p.armonia or set(c["melodia"]) & set(c["bajo"]):
            continue
        piezas[pid] = p
        comps = sorted({comp for _, comp in pares.get(pid, [])}) or [None]
        for comp in comps:
            f = R.fragmento_maestro(p, comp)
            codigos = [k for k, cc in pares.get(pid, []) if cc == comp]
            filas.append({"id": pid if comp is None or len(comps) == 1 else f"{pid}@{comp[0]}-{comp[1]}",
                          "grupo": "maestro", "obra": pid, "pares": codigos, "caracter": c.get("caracter"),
                          "compositor": c.get("compositor"), "rango": list(f.meta["compases"]), **volcar(f)})
        print("maestro", pid)
    # ---- pastiches
    lista = []
    for k, v in sorted(clave.items()):
        lista.append((k, DISC / "pastiches" / k / f"{k}.ly", ["melodia"], ["bajo"], v["original"],
                      tuple(v["compases"]), v["tonalidad"], v["pulso"], "PS"))
    for k, v in sorted(clave_val.items()):
        ly = DISC / "pastiches" / k / f"{k}.ly"
        if ly.exists():
            lista.append((k, ly, ["melodia"], ["bajo"], v["original"], tuple(v["compases"]), v["tonalidad"],
                          v["pulso"], "PI" if v.get("informado") else "PV"))
    for cod, ly, m, b, orig, comp in R.SA:
        lista.append((cod, C.RAIZ / ly, m, b, orig, comp, cfgs[orig]["tonalidad"], str(cfgs[orig].get("pulso", "4")), "SA"))
    for cod, ly, m, b, orig, comp, ton, pulso, tipo in lista:
        carpeta = carpeta_pastiche(cod, ly) if tipo != "SA" else None
        try:
            p = C.cargar(ly, ton, pulso, m, b, cod, carpeta=carpeta)
        except SystemExit as e:
            print("falla", cod, str(e)[:200])
            continue
        fp = p.fragmento(p.compases[0], p.compases[-1], cod) if tipo != "SA" else p.fragmento(comp[0], comp[1], cod)
        filas.append({"id": cod, "grupo": "pastiche", "tipo": tipo, "obra": orig, "rango": list(comp),
                      "caracter": cfgs[orig].get("caracter"), "compositor": cfgs[orig].get("compositor"), **volcar(fp)})
        print("pastiche", cod, orig)
    # ---- nuestras: los mismos tramos que el discriminador
    for carpeta, slug, ton, pulso in R.NUESTRAS:
        ly = DISC / "nuestras" / slug / f"{slug}.ly"
        if not ly.exists():
            continue
        sal = DISC / "salida" / f"nuestra-{slug}"
        tsv = sal / f"{slug}.eventos.tsv"
        if not (tsv.exists() and tsv.stat().st_mtime >= ly.stat().st_mtime):
            sal = CACHE / f"nuestra-{slug}"
        p = C.cargar(ly, ton, pulso, R.SOLISTAS, ["piano-izq"], slug, carpeta=sal)
        n = C.compases_fragmento(p.L)
        cs = p.compases
        i = cs.index(C.primer_compas_con_melodia(p))
        k = 0
        while i + n - 1 < len(cs):
            a, b = cs[i], cs[i + n - 1]
            f = p.fragmento(a, b, f"{slug}@{a}-{b}", con_anacrusa=(i == 0))
            if len({f.compas_de(x.t) for x in f.mel}) >= 0.7 * n and len(f.mel) >= 2 * n:
                filas.append({"id": f.id, "grupo": "nuestra", "obra": slug, "rango": [a, b], **volcar(f)})
                k += 1
            i += n
        print("nuestra", slug, k)
    (AQUI / "datos").mkdir(exist_ok=True)
    (AQUI / "datos" / "melodias.json").write_text(json.dumps(filas, ensure_ascii=False), encoding="utf-8")
    print(len(filas), "fragmentos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
