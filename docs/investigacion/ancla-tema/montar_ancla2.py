"""Ancla del tema, v2: emparejamiento en igualdad (docs/investigacion/ancla-tema.md, «Control y temas de cámara»).

    python docs/investigacion/ancla-tema/montar_ancla2.py ver <tema|corpus-id|ruta.ly> [--desde N --compases M]
    python docs/investigacion/ancla-tema/montar_ancla2.py montar <experimento.toml> <destino>

Cada tema (nuestro o real) se reduce, en los dos lados igual, a tres líneas:
- **Melodía**: la voz más aguda de los pentagramas de la melodía;
- **Bajo**: la nota más grave de los pentagramas del bajo, «con pedal» (analisis_musical.linea_bajo: el
  «pa» de un vals no cuenta como bajo);
- **Armonía**: las notas que suenan en cada pulso fuera de la melodía, sin octava, de grave a agudo.
Así desaparecen la instrumentación (violín y piano, cuarteto o piano solo) y la riqueza del acompañamiento.

Además, en los dos lados:
- el mismo número de compases (`compases`), y los tramos que se eligen (`tramos`) saltan las repeticiones
  literales que la tubería despliega;
- la misma tonalidad: el real se transporta a la del tema de prueba (por el camino más corto) y luego por
  octavas hasta que la mediana de su melodía quede a menos de 7 semitonos de la del tema de prueba;
- sin etiquetas: ni título, ni instrumentos, ni dinámicas, ni metrónomo; la misma cabecera (compás y número
  de compases) en las dos piezas.

El experimento (`experimento.toml`) define los temas ([[tema]]: `ly` o `corpus`, `melodia`, `bajo`,
`tonalidad`, `tramos`) y los grupos ([[grupo]]: `compas`, `pulso`, `pruebas`, `anclas`). Cada prueba se
compara con cada ancla de su grupo, en los dos órdenes. Los pares se numeran al azar (semilla fija); la clave
va a <destino>/clave.json, fuera de <destino>/kits/, que es lo único que ve el juez.
"""
from __future__ import annotations

import json
import random
import re
import statistics
import sys
import tomllib
from bisect import bisect_right
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from herramientas.analisis_musical import linea_bajo, linea_superior  # noqa: E402
from herramientas.analizar import construir_partes, leer_eventos  # noqa: E402
from herramientas.compilar import carpeta_salida, compilar  # noqa: E402
from herramientas.partitura_texto import negras  # noqa: E402

CACHE = RAIZ / "salida" / "_ancla-tema"
MANIFIESTOS = ["repertorio/corpus.toml", "repertorio/corpus-pedagogico.toml", "repertorio/corpus-anclas.toml"]
LETRAS = "CDEFGAB"
NAT = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACC = {"bb": -2, "b": -1, "": 0, "#": 1, "x": 2, "##": 2}
ACC_TXT = {-2: "bb", -1: "b", 0: "", 1: "#", 2: "x"}
NOTA = re.compile(r"^([A-G])(x|##|#|bb|b)?(-?\d)$")
TONICAS = {"do": "C", "re": "D", "mi": "E", "fa": "F", "sol": "G", "la": "A", "si": "B"}
PULSOS = {"8": 0.125, "4": 0.25, "4.": 0.375, "2": 0.5, "2.": 0.75, "1": 1.0}
EPS = 1e-6


# --------------------------------------------------------------------------- tonalidad y transporte

def tonica(ton: str) -> tuple[str, int, str]:
    """«fa sostenido menor» → ('F', 1, 'menor')."""
    p = ton.lower().split()
    alt = 1 if "sostenido" in p else -1 if "bemol" in p else 0
    return TONICAS[p[0]], alt, p[-1]


def intervalo(desde: str, hasta: str) -> tuple[int, int]:
    """(pasos de letra, semitonos) del camino más corto entre dos tónicas del mismo modo."""
    (l1, a1, m1), (l2, a2, m2) = tonica(desde), tonica(hasta)
    if m1 != m2:
        raise ValueError(f"modos distintos: {desde} / {hasta}")
    pasos = (LETRAS.index(l2) - LETRAS.index(l1)) % 7
    semis = (NAT[l2] + a2 - NAT[l1] - a1) % 12
    if semis > 6:
        pasos, semis = pasos - 7, semis - 12
    return pasos, semis


def transportar(nombre: str, pasos: int, semis: int) -> str:
    m = NOTA.match(nombre)
    letra, acc, octava = m.group(1), m.group(2) or "", int(m.group(3))
    midi = 12 * (octava + 1) + NAT[letra] + ACC[acc] + semis
    i = LETRAS.index(letra) + pasos
    octava2, letra2 = octava + i // 7, LETRAS[i % 7]
    alter = midi - (12 * (octava2 + 1) + NAT[letra2])
    if alter not in ACC_TXT:                        # sin triples alteraciones: el enarmónico
        from herramientas.instrumentos import nombre_nota
        return nombre_nota(midi)
    return f"{letra2}{ACC_TXT[alter]}{octava2}"


def sin_octava(nombre: str) -> str:
    return NOTA.match(nombre).group(1) + (NOTA.match(nombre).group(2) or "")


# --------------------------------------------------------------------------- temas

def corpus() -> dict[str, dict]:
    res = {}
    for m in MANIFIESTOS:
        f = RAIZ / m
        if f.exists():
            for p in tomllib.loads(f.read_text(encoding="utf-8"))["pieza"]:
                res[p["id"]] = p
    return res


def resolver(t: dict, cps: dict) -> dict:
    """Un [[tema]] con `corpus = id` toma ly, melodía, bajo y tonalidad del manifiesto."""
    if "corpus" in t:
        p = cps[t["corpus"]]
        t = {"ly": p["ly"], "melodia": p["melodia"], "bajo": p["bajo"], "tonalidad": p["tonalidad"]} | t
    return t


def carpeta_cache(ly: Path) -> Path:
    """salida/_ancla-tema/<nombre>: el nombre de la carpeta de salida de la partitura (`compilar.carpeta_salida`),
    que incluye la obra (`examen-m29-vals-candidatos-tema-b`, `<obra>__candidatos-tema-b`). Con solo el nombre del
    .ly, los candidatos `tema-b.ly` de dos obras compartían la caché y se leía la obra equivocada (16-12-2026)."""
    return CACHE / carpeta_salida(ly).name


def eventos(ly: Path):
    carpeta = carpeta_cache(ly.resolve())
    tsv = carpeta / f"{ly.stem}.eventos.tsv"
    if not tsv.exists() or tsv.stat().st_mtime < ly.stat().st_mtime:
        carpeta.mkdir(parents=True, exist_ok=True)
        r = compilar(ly, eventos=True, audio=False, carpeta=carpeta)
        if not r.ok:
            raise RuntimeError(f"no compila: {ly}")
    # La anacrusa, como la da LilyPond (dentro del primer compás, posición negativa): `Reduccion` la mide aparte.
    return leer_eventos(tsv, anacrusa=False)


class Reduccion:
    """Melodía, bajo y armonía de un tema, con su rejilla de compases."""

    def __init__(self, t: dict, pulso: float):
        ly = Path(t["ly"])
        ly = ly if ly.is_absolute() else RAIZ / ly
        evs = eventos(ly)
        partes = construir_partes(evs)
        self.inicio: dict[int, float] = {}
        self.largo: dict[int, float] = {}
        for e in evs:
            if e.tipo in ("nota", "silencio", "multi") and not e.gracia and e.long_compas > 0:
                ini = e.t - e.pos if e.pos >= 0 else e.t - e.pos - e.long_compas * 0  # anacrusa: pos < 0
                if e.pos >= 0:
                    self.inicio[e.compas] = min(self.inicio.get(e.compas, 1e9), round(ini, 6))
                self.largo.setdefault(e.compas, e.long_compas)
        self.cs = sorted(self.inicio)
        self.limites = [self.inicio[c] for c in self.cs]
        notas = {p.pentagrama: p.notas for p in partes}
        orden = [p.pentagrama for p in partes]
        # «#1», «#2»…: el pentagrama por su orden (para fuentes con pentagramas anónimos, como la línea base).
        t = dict(t, melodia=[orden[int(s[1:]) - 1] if s.startswith("#") else s for s in t["melodia"]],
                 bajo=[orden[int(s[1:]) - 1] if s.startswith("#") else s for s in t["bajo"]])
        falta = [s for s in t["melodia"] + t["bajo"] if s not in notas]
        if falta:
            raise ValueError(f"{ly.name}: no hay pentagramas {falta} (hay {sorted(notas)})")
        mel = [n for s in t["melodia"] for n in notas[s]]
        baj = [n for s in t["bajo"] for n in notas[s]]
        self.melodia = linea_superior(mel, "melodía").tramos
        usadas = {id(x.nota) for x in self.melodia}
        self.resto = [n for ns in notas.values() for n in ns if id(n) not in usadas]
        self.pulso = pulso

        def fin_compas_de(x: float) -> float:
            i = bisect_right(self.limites, x + EPS) - 1
            c = self.cs[max(i, 0)]
            return self.inicio[c] + self.largo[c]

        def en_pulso(x: float) -> bool:
            i = bisect_right(self.limites, x + EPS) - 1
            r = (x - self.limites[max(i, 0)]) / pulso
            return abs(r - round(r)) < 1e-4

        self.bajo = linea_bajo(baj, self.limites, fin_compas_de, en_pulso, pulso).tramos

    # ------------------------------------------------------------------ texto

    def tramos_de(self, tramos: list[tuple[int, int]]) -> list[int]:
        res = []
        for a, b in tramos:
            res += [c for c in self.cs if a <= c <= b]
        return res

    def anacrusa(self, c: int) -> float:
        """Duración (redondas) de lo que suena antes del primer compás completo, si `c` es el primero."""
        if c != self.cs[0] or self.inicio[c] <= EPS:
            return 0.0
        return self.inicio[c]

    def mediana_melodia(self, compases: list[int], linea: str = "melodia") -> float:
        ms = [x.midi for x in getattr(self, linea) if any(self.inicio[c] - EPS <= x.t < self.inicio[c] + self.largo[c] - EPS
                                                    for c in compases)]
        return statistics.median(ms) if ms else 60

    @staticmethod
    def _linea(segs, ini: float, fin: float, tr) -> str:
        """segs: [(t, fin, nombre)] → «G4 1½ · — ½ · A4~ 1» entre ini y fin."""
        trozos, cursor = [], ini
        for t, f, nom in segs:
            if f <= ini + EPS or t >= fin - EPS:
                continue
            a, b = max(t, ini), min(f, fin)
            if a > cursor + EPS:
                trozos.append(f"— {negras(a - cursor)}")
            liga = "~" if f > fin + EPS else ""
            trozos.append(f"{transportar(nom, *tr)}{liga} {negras(b - a)}")
            cursor = b
        if cursor < fin - EPS:
            trozos.append(f"— {negras(fin - cursor)}")
        return " · ".join(trozos)

    def _armonia(self, ini: float, fin: float, tr) -> str:
        trozos: list[list] = []
        x = ini
        while x < fin - EPS:
            y = min(x + self.pulso, fin)
            suenan = sorted((n for n in self.resto if n.t < y - EPS and n.fin > x + EPS), key=lambda n: n.midi)
            vistos, clases = set(), []
            for n in suenan:
                k = sin_octava(transportar(n.nombre, *tr))
                if k not in vistos:
                    vistos.add(k)
                    clases.append(k)
            txt = "[" + " ".join(clases) + "]" if clases else "—"
            if trozos and trozos[-1][0] == txt:
                trozos[-1][1] += y - x
            else:
                trozos.append([txt, y - x])
            x = y
        return " · ".join(f"{a} {negras(d)}" for a, d in trozos)

    def texto(self, compases: list[int], trs, compas_txt: str, letra: str, con_armonia: bool = True) -> str:
        """`trs`: (pasos, semitonos) para todo, o {"mel": …, "baj": …}: la melodía y el bajo se llevan cada uno a
        su registro (por octavas); la armonía, sin octava, va con la melodía."""
        tr, trb = (trs["mel"], trs["baj"]) if isinstance(trs, dict) else (trs, trs)
        mel = [(x.t, x.fin, x.nota.nombre) for x in self.melodia]
        baj = [(x.t, x.fin, x.nota.nombre) for x in self.bajo]
        lin = [f"# Pieza {letra}", "",
               "> Reducción a tres líneas, igual en las dos piezas: **Melodía** (la voz más aguda de la parte principal),",
               "> **Bajo** (la nota más grave, sostenida hasta que entra otra) y **Armonía** (las notas que suenan en cada",
               "> pulso fuera de la melodía, sin octava, de grave a agudo). Alturas absolutas (C4 = do central);",
               "> duraciones en negras; `—` silencio; `~` nota que sigue en el compás siguiente.",
               f"> Compás {compas_txt}; {len(compases)} compases.", ""]
        ana = self.anacrusa(compases[0])
        if ana:
            ini = self.inicio[compases[0]]
            a0 = ini - ana
            # Solo la anacrusa de verdad: lo que suena en el último pulso o dos antes del compás 1.
            a0 = max(a0, ini - 2 * self.pulso)
            lin += ["**Anacrusa**", f"- Melodía: {self._linea(mel, a0, ini, tr)}"]
            lin += [f"- Bajo: {self._linea(baj, a0, ini, trb)}"]
            if con_armonia:
                lin.append(f"- Armonía: {self._armonia(a0, ini, tr)}")
            lin.append("")
        for k, c in enumerate(compases, 1):
            ini, fin = self.inicio[c], self.inicio[c] + self.largo[c]
            lin += [f"**c. {k}**", f"- Melodía: {self._linea(mel, ini, fin, tr)}",
                    f"- Bajo: {self._linea(baj, ini, fin, trb)}"]
            if con_armonia:
                lin.append(f"- Armonía: {self._armonia(ini, fin, tr)}")
            lin.append("")
        return "\n".join(lin)


# --------------------------------------------------------------------------- órdenes

def ver(args: list[str]) -> None:
    """Melodía por compás (sin transportar), para elegir los tramos y ver las repeticiones."""
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("tema")
    ap.add_argument("--desde", type=int, default=1)
    ap.add_argument("--compases", type=int, default=40)
    ap.add_argument("--pulso", default="4")
    ap.add_argument("--experimento", type=Path)
    a = ap.parse_args(args)
    cps = corpus()
    t = None
    if a.experimento:
        exp = tomllib.loads(a.experimento.read_text(encoding="utf-8"))
        t = next((x for x in exp["tema"] if x["id"] == a.tema), None)
    if t is None:
        t = {"corpus": a.tema} if a.tema in cps else None
    if t is None:
        sys.exit(f"no conozco el tema {a.tema}")
    t = resolver(t, cps)
    r = Reduccion(t, PULSOS[a.pulso])
    print(f"{t['ly']} | {t['tonalidad']} | compases {r.cs[0]}–{r.cs[-1]} | largo c.{r.cs[0]}: {r.largo[r.cs[0]]} | "
          f"anacrusa {r.anacrusa(r.cs[0])}")
    mel = [(x.t, x.fin, x.nota.nombre) for x in r.melodia]
    baj = [(x.t, x.fin, x.nota.nombre) for x in r.bajo]
    for c in [c for c in r.cs if a.desde <= c < a.desde + a.compases]:
        ini, fin = r.inicio[c], r.inicio[c] + r.largo[c]
        print(f"c.{c:3}: {r._linea(mel, ini, fin, (0, 0))}   || {r._linea(baj, ini, fin, (0, 0))}")


def montar(args: list[str]) -> None:
    exp_f, destino = Path(args[0]), Path(args[1])
    exp = tomllib.loads(exp_f.read_text(encoding="utf-8"))
    cps = corpus()
    temas = {t["id"]: resolver(t, cps) for t in exp["tema"]}
    semilla = exp.get("semilla", 20261217)
    pares = []                                       # (grupo, prueba, ancla)
    for g in exp["grupo"]:
        for p in g["pruebas"]:
            for a in g["anclas"]:
                pares.append((g["id"], p, a))
    random.Random(semilla).shuffle(pares)
    grupos = {g["id"]: g for g in exp["grupo"]}
    reducciones: dict[tuple[str, str], Reduccion] = {}

    def red(tid: str, g: dict) -> Reduccion:
        k = (tid, g["pulso"])
        if k not in reducciones:
            reducciones[k] = Reduccion(temas[tid], PULSOS[g["pulso"]])
        return reducciones[k]

    clave = {}
    for i, (gid, p, a) in enumerate(pares, 1):
        g = grupos[gid]
        n = g["compases"]
        rp, ra = red(p, g), red(a, g)
        cp = rp.tramos_de(temas[p]["tramos"])[:n]
        ca = ra.tramos_de(temas[a]["tramos"])[:n]
        if len(cp) != n or len(ca) != n:
            raise ValueError(f"{gid}: {p} da {len(cp)} compases y {a} {len(ca)}; hacen falta {n}")
        largos = {round(rp.largo[c], 6) for c in cp} | {round(ra.largo[c], 6) for c in ca}
        if len(largos) != 1:
            raise ValueError(f"{gid}: compases de distinta duración en {p} / {a}: {largos}")
        # El real (el ancla) va a la tonalidad del tema de prueba; su melodía y su bajo, cada uno por octavas al
        # registro de la línea correspondiente del tema de prueba.
        base = intervalo(temas[a]["tonalidad"], temas[p]["tonalidad"])
        trs = {}
        for linea, k in (("melodia", "mel"), ("bajo", "baj")):
            pasos, semis = base
            dif = ra.mediana_melodia(ca, linea) + semis - rp.mediana_melodia(cp, linea)
            while abs(dif) > 6:
                s = -1 if dif > 0 else 1
                pasos, semis, dif = pasos + 7 * s, semis + 12 * s, dif + 12 * s
            trs[k] = (pasos, semis)
        textos = {p: (rp, cp, (0, 0)), a: (ra, ca, trs)}
        for orden, (x, y) in {"o1": (p, a), "o2": (a, p)}.items():
            d = destino / "kits" / f"p{i:02d}" / orden
            d.mkdir(parents=True, exist_ok=True)
            for letra, tid in (("A", x), ("B", y)):
                r, cs, tr = textos[tid]
                completa = r.texto(cs, tr, g["compas"], letra)
                assert not re.search(r"(?i)violin|violín|cello|piano|plan:|♩|mutopia|title", completa), tid
                (d / f"{letra}-completa.md").write_text(completa, encoding="utf-8")
                (d / f"{letra}.md").write_text(r.texto(cs, tr, g["compas"], letra, con_armonia=False), encoding="utf-8")
            clave[f"p{i:02d}/{orden}"] = {"grupo": gid, "A": x, "B": y,
                                         "transporte_ancla": trs, "tonalidad": temas[p]["tonalidad"]}
    (destino / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    encargos = {gid: g["encargo"] for gid, g in grupos.items()}
    (destino / "encargos.json").write_text(json.dumps(
        {k: encargos[v["grupo"]] for k, v in clave.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(clave)} kits en {destino}")


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not argv or argv[0] not in ("ver", "montar"):
        print(__doc__)
        return 1
    (ver if argv[0] == "ver" else montar)(argv[1:])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
