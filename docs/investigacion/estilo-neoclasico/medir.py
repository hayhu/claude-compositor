"""Rasgos medibles del estilo neoclásico frente a las danzas barrocas, clásicas y románticas del corpus.

    python docs/investigacion/estilo-neoclasico/medir.py

Lee `salida/<id>/<id>.eventos.tsv` (lo deja `partitura_texto.py` o `build.py`) y da, por pieza:

- disonancia sostenida en el tiempo fuerte: % de primeras partes de compás en que suena una 2.ª, 7.ª o 9.ª (clase
  de intervalo 1 o 2) entre dos notas que siguen sonando juntas al menos una negra con puntillo desde el tiempo fuerte (así no
  cuentan las notas de paso ni los adornos, que el barroco pone en todos los tiempos fuertes);
- sin resolver: de esas disonancias, % en que, al acabar la nota de arriba del par, ninguna nota del mismo
  pentagrama ataca un grado (1–2 semitonos) por debajo (la resolución de la 7.ª, la 9.ª y el retardo);
- pedal: % de compases cuya nota más grave en la primera parte tiene la misma clase de altura que la del compás
  anterior (bordón, pedal u oscilación detenida);
- ataques en el pulso: % de pulsos (negra; negra con puntillo en 6/8) con algún ataque en la voz más aguda: la
  continuidad del ritmo motor.

Son medidas de 6 piezas de lectura (la solidez es H): sirven para dar cifra a las reglas `arm.neo-*` del canon.
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from herramientas.analizar import construir_partes, leer_eventos  # noqa: E402

DURACION_MIN = 0.375   # negra con puntillo, en redondas: deja fuera las notas de paso en negras y corcheas

GRUPOS = {
    "neoclásico y antiguo (lecturas)": [
        "estilo-satie-gymnopedie-1", "estilo-satie-tyrolienne", "estilo-debussy-danseuses",
        "estilo-reger-op42-3-2", "estilo-reger-op42-3-3", "chaikovski-op39-16",
    ],
    "barroco (danzas)": ["bach-bwv814-gavotte", "bach-bwv817-gavotte", "bach-bwv814-menuet", "bach-bwv817-menuet"],
    "clásico (minuetos)": ["mozart-k331-menuetto", "beethoven-woo82", "haydn-op76-2-3"],
    "romántico (piezas breves)": ["grieg-op12-7", "chopin-op28-7", "schumann-op15-7", "mendelssohn-op19-6"],
}


def notas_de(id_: str):
    tsv = RAIZ / "salida" / id_ / f"{id_}.eventos.tsv"
    if not tsv.exists():
        return None, None
    eventos = leer_eventos(tsv)
    partes = construir_partes(eventos)
    notas = [n for p in partes for n in p.notas]
    # longitud del compás (en redondas) a partir de la posición de las notas
    inicio = {}
    for n in notas:
        inicio.setdefault(n.compas, n.t - n.pos)
        inicio[n.compas] = min(inicio[n.compas], n.t - n.pos)
    return notas, inicio


def medir(id_: str) -> dict | None:
    notas, inicio = notas_de(id_)
    if not notas:
        return None
    por_voz = defaultdict(list)
    for n in notas:
        por_voz[(n.pentagrama, n.voz)].append(n)
    for v in por_voz.values():
        v.sort(key=lambda n: n.t)

    def suenan(t: float):
        return [n for n in notas if n.t <= t + 1e-6 < n.fin - 1e-6]

    def resuelve(b) -> bool:
        """Alguna nota del mismo pentagrama ataca al acabar `b` (o hasta una negra después) un grado por debajo."""
        return any(m.pentagrama == b.pentagrama and b.fin - 1e-6 <= m.t <= b.fin + 0.25 + 1e-6
                   and 1 <= b.midi - m.midi <= 2 for m in notas)

    compases = sorted(inicio)
    dis = sin_res = 0
    pedal = 0
    graves = []
    for c in compases:
        s = suenan(inicio[c])
        if not s:
            graves.append(None)
            continue
        graves.append(min(s, key=lambda n: n.midi).midi % 12)
        pares = []
        for a in s:
            for b in s:
                if (a.midi < b.midi and (b.midi - a.midi) % 12 in (1, 2, 10, 11)
                        and min(a.fin, b.fin) - inicio[c] >= DURACION_MIN - 1e-6):
                    pares.append((a, b))
        if pares:
            dis += 1
            # la nota de arriba del par más agudo (la que «debería» resolver)
            a, b = max(pares, key=lambda p: p[1].midi)
            if not resuelve(b):
                sin_res += 1
    for g0, g1 in zip(graves, graves[1:]):
        if g0 is not None and g0 == g1:
            pedal += 1
    # ataques en el pulso de la voz más aguda (pentagrama del canto: el primero)
    alta = [n for n in notas if n.pentagrama == notas[0].pentagrama]
    ataques = {round(n.t, 4) for n in alta}
    fin = max(n.fin for n in notas)
    pulso = 0.375 if _es_compuesto(notas, inicio) else 0.25
    pulsos = [inicio[compases[0]] + k * pulso for k in range(int((fin - inicio[compases[0]]) / pulso))]
    con = sum(1 for t in pulsos if any(t - 1e-6 <= a < t + pulso - 1e-6 for a in ataques))
    return {"compases": len(compases), "dis": dis / len(compases), "sin_res": sin_res / dis if dis else 0.0,
            "pedal": pedal / max(1, len(compases) - 1), "motor": con / len(pulsos) if pulsos else 0.0}


def _es_compuesto(notas, inicio) -> bool:
    longitudes = sorted(b - a for a, b in zip(sorted(inicio.values()), sorted(inicio.values())[1:]))
    if not longitudes:
        return False
    lon = longitudes[len(longitudes) // 2]
    return abs(lon - 0.75) < 1e-6 and any(abs((n.dur * 8) - round(n.dur * 8)) < 1e-6 and n.dur == 0.375
                                          for n in notas)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(f"{'pieza':32s} {'c.':>4s} {'dis. fuerte':>11s} {'sin resolver':>12s} {'pedal':>6s} {'motor':>6s}")
    for grupo, ids in GRUPOS.items():
        print(f"-- {grupo}")
        filas = []
        for i in ids:
            r = medir(i)
            if r is None:
                print(f"{i:32s} (sin eventos: compilar antes)")
                continue
            filas.append(r)
            print(f"{i:32s} {r['compases']:4d} {r['dis']:10.0%} {r['sin_res']:12.0%} {r['pedal']:6.0%} {r['motor']:6.0%}")
        if filas:
            med = {k: sorted(f[k] for f in filas)[len(filas) // 2] for k in ("dis", "sin_res", "pedal", "motor")}
            print(f"{'  mediana':32s} {'':4s} {med['dis']:10.0%} {med['sin_res']:12.0%} {med['pedal']:6.0%} "
                  f"{med['motor']:6.0%}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
