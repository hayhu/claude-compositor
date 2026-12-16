"""Esqueleto (H8): comprueba el contrapunto del esqueleto y que la obra lo respete.

El compositor escribe primero `esqueleto.ly`: dos pentagramas, `esqueleto` (la línea estructural de
la melodía) y `bajo`, con una nota por pulso estructural (p. ej. una blanca por medio compás en un
Adagio 4/4). Puede añadir un pentagrama `cifrado` con \\markup o nada más.

    python herramientas/esqueleto.py comprobar obras/<c>/esqueleto.ly --pulso 2 --tonalidad "re mayor"
    python herramientas/esqueleto.py fidelidad obras/<c>/esqueleto.ly obras/<c>/<obra>.ly \\
        --pulso 2 --melodia cello --bajo piano-izq

`comprobar` revisa, pulso a pulso, el dúo esqueleto–bajo como contrapunto a dos voces:
5.as y 8.as paralelas (y directas por salto en ambas voces), disonancias sin preparar o sin
resolver (se admite la 7.ª que baja por grado y el retardo preparado), sensible sin resolver,
saltos de más de una 8.ª y saltos de 7.ª o tritono, unísonos y cruces.

`fidelidad` dice, para cada pulso estructural, si la nota del esqueleto aparece en la melodía de la
obra (en el pulso, o como resolución de una apoyatura/retardo dentro de la primera mitad del pulso,
o en otra octava si se permite) y si el bajo de la obra cae en la misma clase de altura. Una
disminución fiel conserva ≥ 85 % del esqueleto y ≥ 90 % del bajo.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas.analizar import construir_partes  # noqa: E402
from herramientas.cifrados import tonalidad  # noqa: E402
from herramientas.perfil_estilo import EPS, N, _eventos, _linea, _notas_con_ligaduras, unidad_pulso  # noqa: E402

NOMBRES = ["do", "do♯", "re", "mi♭", "mi", "fa", "fa♯", "sol", "la♭", "la", "si♭", "si"]
CONSONANTES = {0, 3, 4, 7, 8, 9}          # intervalos simples (8.ª/unísono, 3.as, 5.ª, 6.as)
PERFECTAS = {0, 7}


def nombre(m: int) -> str:
    return f"{NOMBRES[m % 12]}{m // 12 - 1}"


def _lineas(ly: Path, mel: list[str], baj: list[str]) -> tuple[list[N], list[N], dict]:
    eventos = _eventos(ly)
    partes = construir_partes(eventos)
    notas = _notas_con_ligaduras(eventos, partes)
    inicio = {}
    for e in eventos:
        inicio.setdefault(e.compas, e.t - e.pos)
    m = _linea([n for p in mel if p in notas for n in notas[p]], alta=True)
    b = _linea([n for p in baj if p in notas for n in notas[p]], alta=False)
    if not m or not b:
        sys.exit(f"No encuentro los pentagramas {mel} / {baj} en {ly.name} (hay: {', '.join(notas)}).")
    return m, b, inicio


def _sonando(linea: list[N], t: float) -> N | None:
    return next((n for n in linea if n.t <= t + EPS and n.fin > t + EPS), None)


def _compas(inicio: dict, t: float) -> str:
    c = max((c for c in inicio if inicio[c] <= t + EPS), key=lambda c: inicio[c], default=1)
    pos = (t - inicio[c]) * 4 + 1
    return f"c. {c}" + (f" (t. {pos:g})" if abs(pos - 1) > EPS else "")


# --------------------------------------------------------------------------- comprobar

def comprobar(ly: Path, pulso: float, ton_txt: str | None) -> list[str]:
    sk, bj, inicio = _lineas(ly, ["esqueleto"], ["bajo"])
    ton = tonalidad(ton_txt) if ton_txt else None
    fin = max(n.fin for n in sk + bj)
    tiempos, t = [], min(sk[0].t, bj[0].t)
    while t < fin - EPS:
        tiempos.append(t)
        t += pulso
    pares = []
    for t in tiempos:
        a, b = _sonando(sk, t), _sonando(bj, t)
        if a and b:
            pares.append((t, a, b))
    avisos = []
    for i, (t, a, b) in enumerate(pares):
        iv = (a.midi - b.midi) % 12
        donde = _compas(inicio, t)
        if a.midi < b.midi:
            avisos.append(f"{donde}: cruce — el esqueleto ({nombre(a.midi)}) bajo el bajo ({nombre(b.midi)})")
        if a.midi == b.midi:
            avisos.append(f"{donde}: unísono entre esqueleto y bajo ({nombre(a.midi)})")
        prev = pares[i - 1] if i else None
        sig = pares[i + 1] if i + 1 < len(pares) else None
        if prev:
            _, pa, pb = prev
            piv = (pa.midi - pb.midi) % 12
            ma, mb = a.midi - pa.midi, b.midi - pb.midi
            if iv in PERFECTAS and piv == iv and (ma != 0 or mb != 0) and not (ma == 0 and mb == 0):
                if ma != 0 and mb != 0:
                    avisos.append(f"{donde}: {'8.as' if iv == 0 else '5.as'} paralelas "
                                  f"({nombre(pa.midi)}/{nombre(pb.midi)} → {nombre(a.midi)}/{nombre(b.midi)})")
            elif iv in PERFECTAS and ma * mb > 0 and abs(ma) > 2:
                avisos.append(f"{donde}: {'8.ª' if iv == 0 else '5.ª'} directa con salto en el esqueleto "
                              f"({nombre(pa.midi)} → {nombre(a.midi)} sobre {nombre(pb.midi)} → {nombre(b.midi)})")
            salto = abs(ma)
            if salto > 12:
                avisos.append(f"{donde}: salto de más de una 8.ª en el esqueleto ({nombre(pa.midi)} → {nombre(a.midi)})")
            elif salto in (6, 10, 11):
                avisos.append(f"{donde}: salto de {'tritono' if salto == 6 else '7.ª'} en el esqueleto "
                              f"({nombre(pa.midi)} → {nombre(a.midi)})")
        if iv not in CONSONANTES:
            # disonancia: retardo (preparada y baja por grado) o 7.ª de paso que baja por grado
            preparada = prev is not None and prev[1].midi == a.midi
            por_grado = prev is not None and 1 <= abs(prev[1].midi - a.midi) <= 2
            resuelve = sig is not None and -2 <= sig[1].midi - a.midi <= -1
            # tritono que se abre a 6.ª: la voz sube medio tono y el bajo baja (V4/2 → I6, etc.)
            se_abre = sig is not None and iv == 6 and sig[1].midi - a.midi == 1 and sig[2].midi < b.midi
            if not (resuelve or se_abre):
                avisos.append(f"{donde}: disonancia {nombre(a.midi)} sobre {nombre(b.midi)} que no resuelve "
                              f"bajando por grado")
            elif iv == 5 and not preparada:
                avisos.append(f"{donde}: 4.ª {nombre(a.midi)} sobre el bajo sin preparar (apoyatura de 4.ª: "
                              f"valida solo en la cadencia, 6/4 cadencial)")
            elif iv in (1, 2) and not (preparada or por_grado):
                # 2.as y 9.as: retardo o nota de paso; la 7.ª y el tritono (de dominante) admiten salto
                avisos.append(f"{donde}: disonancia fuerte ({nombre(a.midi)} sobre {nombre(b.midi)}) sin preparar")
        if ton is not None and sig is not None:
            sensible = (ton.tonica + 11) % 12
            if a.midi % 12 == sensible and (b.midi - ton.tonica) % 12 in (7, 11, 2) and \
                    sig[2].midi % 12 == ton.tonica and sig[1].midi - a.midi != 1:
                avisos.append(f"{donde}: la sensible {nombre(a.midi)} no sube a la tónica en la cadencia")
    return avisos


# --------------------------------------------------------------------------- fidelidad

def fidelidad(esq: Path, obra: Path, pulso: float, mel: list[str], baj: list[str],
              octava_libre: bool = True) -> tuple[float, float, list[str]]:
    sk, bj, inicio = _lineas(esq, ["esqueleto"], ["bajo"])
    om, ob, inicio_o = _lineas(obra, mel, baj)
    faltan, ok_s, ok_b, total = [], 0, 0, 0
    for n in sk:
        t = n.t
        while t < n.fin - EPS:
            total += 1
            ventana = [x for x in om if t - EPS <= x.t < t + pulso / 2 - EPS] + \
                      ([_sonando(om, t)] if _sonando(om, t) else [])
            hit = any((x.midi == n.midi) or (octava_libre and x.midi % 12 == n.midi % 12) for x in ventana)
            # retardo/apoyatura: la nota llega dentro de la 1.ª mitad del pulso, por grado desde arriba o abajo
            ok_s += hit
            if not hit:
                faltan.append(f"{_compas(inicio, t)}: falta {nombre(n.midi)} en la melodía")
            b = _sonando(bj, t)
            xb = _sonando(ob, t)
            if b and xb and xb.midi % 12 == b.midi % 12:
                ok_b += 1
            elif b:
                faltan.append(f"{_compas(inicio, t)}: el bajo de la obra es "
                              f"{nombre(xb.midi) if xb else 'silencio'}, el esqueleto pide {nombre(b.midi)}")
            t += pulso
    return 100 * ok_s / max(1, total), 100 * ok_b / max(1, total), faltan


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="orden", required=True)
    c = sub.add_parser("comprobar")
    c.add_argument("esqueleto", type=Path)
    c.add_argument("--pulso", default="2", help="pulso estructural como duración LilyPond (2 = blanca)")
    c.add_argument("--tonalidad")
    f = sub.add_parser("fidelidad")
    f.add_argument("esqueleto", type=Path)
    f.add_argument("obra", type=Path)
    f.add_argument("--pulso", default="2")
    f.add_argument("--melodia", default="cello")
    f.add_argument("--bajo", default="piano-izq")
    f.add_argument("--octava-estricta", action="store_true")
    a = ap.parse_args(argv)
    pulso = unidad_pulso(a.pulso)
    if a.orden == "comprobar":
        avisos = comprobar(a.esqueleto, pulso, a.tonalidad)
        print(f"Esqueleto {a.esqueleto.name}: {len(avisos)} aviso(s)")
        for x in avisos:
            print(" -", x)
        return 1 if avisos else 0
    s, b, faltan = fidelidad(a.esqueleto, a.obra, pulso, a.melodia.split(","), a.bajo.split(","),
                             not a.octava_estricta)
    print(f"Fidelidad al esqueleto: melodía {s:.0f} %, bajo {b:.0f} %")
    for x in faltan:
        print(" -", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
