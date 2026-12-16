"""Añade a `datos/rasgos.json` y `datos/sondas.json` las cinco medidas del bajo de `bajo-como-linea`
(`medir.BAJO_LINEA`, prefijo bl_) sin volver a medir todo: rehace cada fragmento y llama a `medidas_bajo.medir`.

    python -I docs/investigacion/evaluador-banda/anadir_bajo.py
"""
from __future__ import annotations

import json
import math
import pickle
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import medir as M  # noqa: E402
import evaluar as EV  # noqa: E402

S, K = M.S, M.K


def limpio(d):
    return {k: (None if isinstance(v, float) and math.isnan(v) else v) for k, v in d.items()}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ruta = M.DATOS / "rasgos.json"
    d = json.loads(ruta.read_text(encoding="utf-8"))
    piezas = pickle.loads((M.CACHE / "piezas.pkl").read_bytes())
    obras = {}
    for f in d["filas"]:
        if f["grupo"] == "nuestra":
            if f["obra"] not in obras:
                carpeta, slug, ton, pulso = next(x for x in M.NUESTRAS if x[1] == f["obra"])
                ly = M.git_ly(carpeta, slug)
                carp = M.SALIDA / f"nuestra-{slug}"
                ps = S.cargar(ly, ton, pulso, M.SOLISTAS, ["piano-izq"], slug, carpeta=carp)
                pk = K.cargar(ly, ton, pulso, M.SOLISTAS, slug, carpeta=carp)
                obras[f["obra"]] = {fs.id: fs for fs, _, _ in M.ventanas_obra(ps, pk, slug)}
            fs = obras[f["obra"]][f["id"]]
        else:
            fs, _, _ = M.fragmentos(*piezas[f["id"]], f["id"])
        f["rasgos"].update(limpio(M.bajo_linea(fs)))
    d["familias"]["bajo"] = [k for k in d["familias"]["bajo"] if not k.startswith("bl_")] + \
        [f"bl_{k}" for k in M.BAJO_LINEA]
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=0), encoding="utf-8")
    print("rasgos.json:", len(d["filas"]), "filas")
    rs = M.DATOS / "sondas.json"
    if rs.exists():
        sd = json.loads(rs.read_text(encoding="utf-8"))
        g = {f["id"]: f for f in d["filas"]}
        for s in sd:
            ps, pk = piezas[s["id"]]
            f = g[s["id"]]
            a = f["compases"][0] if f["compases"][0] in ps.compases else ps.compases[0]
            j = ps.compases.index(a)
            n = S.compases_fragmento(ps.L)
            cs = [ps.compases[j], ps.compases[j + 1]] * (n // 2)
            fs, fk = EV.repetida(ps, pk, cs, f"{s['id']}-rep")
            if s["tipo"] == "bucle plegado":
                fs, fk, _ = M.fragmentos(fs, fk, f"{s['id']}-rep-pleg")
            s["rasgos"].update(limpio(M.bajo_linea(fs)))
        rs.write_text(json.dumps(sd, ensure_ascii=False), encoding="utf-8")
        print("sondas.json:", len(sd))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
