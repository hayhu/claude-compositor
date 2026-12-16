"""Expectativa melódica (el «oído interno»): cuánto sorprende cada nota, al estilo de IDyOM.

El compositor no oye. Este módulo le da una medida de la expectativa melódica: un modelo
estadístico de la melodía, inspirado en IDyOM (Pearce, 2005, «The construction and evaluation of
statistical models of melodic structure in music perception and composition»), que para cada nota
da su contenido de información (IC = −log2 P(nota), en bits: cuánto sorprende) y la entropía de la
predicción (H: cuán incierta era la expectativa antes de oírla).

    python -m herramientas.expectativa entrenar               # corpus → repertorio/perfiles/expectativa-modelo.json
    python -m herramientas.expectativa validar                # IC de cada pieza del corpus, dejándola fuera (LOO)
    python -m herramientas.expectativa medir <obra.ly|manifiesto.toml> [...]   # perfil de expectativa
    python -m herramientas.expectativa notas <obra.ly>        # nota a nota: compás, nota, IC, entropía

El modelo
---------
- Markov de orden variable (hasta ORDEN_MAX) con suavizado PPM-C interpolado: la probabilidad de
  orden k se mezcla con la de orden k−1 con el peso de escape del método C (tipos / (cuentas + tipos)),
  hasta la distribución uniforme (orden −1).
- Puntos de vista (*viewpoints*), cada uno con su propio modelo PPM sobre su alfabeto:
    cpint      intervalo melódico en semitonos;
    grado      clase de altura respecto a la tónica, con el modo («M7» = 5.ª en mayor);
    contorno   −1 / 0 / +1;
    ioi        cociente entre el IOI (tiempo entre ataques) y el anterior: log2 del cociente
               redondeado a 0,5 (pasos de √2), entre −3 y +3;
    cpint×ioi  enlazado: intervalo y cociente de IOI a la vez.
  Los que derivan de la altura (cpint, grado, contorno, cpint×ioi) predicen la nota siguiente: la
  distribución sobre su alfabeto se proyecta sobre las alturas candidatas (la última nota ± VENTANA
  semitonos). Si varias candidatas dan el mismo símbolo (el contorno +1 vale para doce alturas), se
  reparte entre ellas, como en IDyOM; las candidatas del enlazado usan el IOI real de la nota, así que
  equivale a predecir el intervalo sabiendo el ritmo. `ioi` no dice nada de la altura: se usa para
  el IC rítmico (la sorpresa del ritmo), que se da aparte.
- Las distribuciones se combinan con una media geométrica ponderada por la inversa de la entropía
  relativa (peso = (H / Hmax)^−sesgo), primero entre puntos de vista y luego entre los dos modelos:
  el de largo plazo (LTM, el corpus) y el de corto plazo (STM, que empieza vacío y aprende de la
  propia pieza nota a nota, así que capta sus repeticiones y motivos).
- La distribución final es propia sobre las 128 alturas MIDI: las candidatas de la ventana se quedan
  con 1 − P_FUERA y el resto de alturas se reparte P_FUERA a partes iguales. Una nota fuera de la
  ventana (salto de más de una 8.ª) se marca y **no entra en ninguna estadística** (medias, DE,
  percentil del IC alto, referencia): casi siempre es la línea que pasa de un instrumento a otro.
- Parámetros elegidos por validación cruzada (IC medio por nota en el corpus, dejando cada pieza
  fuera; menos es mejor; cifras de la primera versión, con las notas fuera dentro): orden 4 (2: 2,93;
  3: 2,85; 4: 2,77; 5: 2,77 bits con sesgos 0,5) y sesgos 0,5 / 0,5 (los de IDyOM, 2 / 7, dan 3,27
  bits y una entropía media de 1,67 bits, muy por debajo del IC: el modelo se fiaba demasiado del
  punto de vista más seguro; con 0,5 / 0,5 la entropía media, 2,70, casi iguala al IC, 2,77: está
  calibrado). Solo el LTM (sin STM): 3,75 bits; solo el STM (sin corpus): 2,93: con tan poco corpus,
  la pieza se predice sobre todo a sí misma. Sin el enlazado cpint×ioi: 2,93; sin el grado: 2,89; el
  contorno apenas cambia el IC, pero calibra la entropía.

Datos
-----
La melodía sale de `perfil_estilo.Medidor` (la nota más aguda de los pentagramas de la melodía,
ligaduras unidas). Corpus por defecto: las piezas de `repertorio/corpus.toml` más EXTRA (las dos
transcripciones de Fauré). Los envoltorios de `repertorio/escucha/` no se añaden: son las mismas
fuentes de Mutopia que ya están en el corpus (op. 75 n.º 1 y 4, RV 310). Para crecer, basta añadir
manifiestos con el mismo formato (`--manifiesto`, se puede repetir) o cualquier cargador que
devuelva objetos `Melodia`.

**Tramos.** Una pieza puede decir qué pentagrama lleva el tema en cada pasaje: el campo opcional
`tramos = [{compases = "3-10", melodia = ["violin1"]}, ...]` de su [[pieza]] (o TRAMOS, aquí, para
las piezas de corpus.toml que lo necesitan: el op. 96 y la 9.ª, leídos en la partitura). En nuestras
obras se toma de `secciones[].melodia` del plan («piano» = la voz superior de `piano-der`). Cada
cambio de pentagrama, o cada salto entre tramos no contiguos, es un **corte de contexto**: la nota
que empieza el tramo no se predice (no tiene nota previa en su línea) y los contextos se vacían; el
STM conserva lo aprendido. Los compases fuera de todo tramo no se miden.

**Validación cruzada.** Se deja fuera cada pieza **con su familia**: las piezas cuya melodía es casi
la misma (el RV 356 original y su arreglo de Nachéz), detectadas por n-gramas de intervalos
compartidos. De cada familia solo la primera pieza (su representante) entra en el LTM y en las
estadísticas de referencia (media, DE, percentil, IC nota a nota); las demás se predicen y se
muestran, pero no cuentan. En `validar`, el umbral de IC alto de cada pieza se calcula con las demás
(sin ella ni su familia).

`medir` compara cada obra con esa referencia de dos maneras: con el IC medio de las piezas enteras y
con el de las primeras n notas (n = las de la obra) de las piezas que tienen al menos n, porque el
STM predice mejor cuanto más ha oído y una obra corta tendría, solo por serlo, un IC más alto.
"""
from __future__ import annotations

import argparse
import bisect
import json
import math
import statistics
import sys
import tomllib
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from herramientas.cifrados import NOMBRE_CLASE  # noqa: E402

EPS = 1e-6
MODELO = RAIZ / "repertorio" / "perfiles" / "expectativa-modelo.json"
MANIFIESTO = RAIZ / "repertorio" / "corpus.toml"

ORDEN_MAX = 4          # orden máximo del modelo de Markov (se eligió con `validar --orden`)
VENTANA = 12           # alturas candidatas: la última nota ± VENTANA semitonos
P_FUERA = 2 ** -10     # masa de probabilidad reservada para todas las alturas fuera de la ventana
N_ALTURAS = 128        # alturas MIDI sobre las que la distribución final es propia
SESGO_PUNTOS = 0.5     # sesgo de la combinación entre puntos de vista (IDyOM usa 2; ver el docstring)
SESGO_LTM_STM = 0.5    # sesgo de la combinación entre LTM y STM (IDyOM usa 7)
PERCENTIL_ALTO = 90    # «IC alto» = por encima de este percentil del IC nota a nota del corpus (LOO)
NGRAMA_FAMILIA = 8     # n-gramas de intervalos para detectar piezas con la misma melodía
UMBRAL_FAMILIA = 0.5   # fracción de n-gramas compartidos para considerarlas de la misma familia

# Piezas que no están en corpus.toml pero sirven (transcripciones propias de ediciones de dominio
# público; ver sus cabeceras). Mismo formato que las [[pieza]] del manifiesto.
EXTRA = [
    {"id": "berceuse-faure", "titulo": "Berceuse op. 16", "compositor": "G. Fauré",
     "ly": "repertorio/berceuse-faure.ly", "tonalidad": "re mayor", "pulso": "4.",
     "melodia": ["violin"], "bajo": ["piano-izq"]},
    {"id": "sicilienne-faure", "titulo": "Sicilienne op. 78", "compositor": "G. Fauré",
     "ly": "repertorio/sicilienne-faure.ly", "tonalidad": "sol menor", "pulso": "4.",
     "melodia": ["cello"], "bajo": ["piano-izq"]},
]

# Qué pentagrama lleva el tema en cada pasaje, leído en la partitura (fuentes de Mutopia de
# repertorio/corpus/fuentes-convertidas/). Se usa si la [[pieza]] no trae su propio campo `tramos`.
# Los compases sin tramo no se miden: introducciones y corales sin línea temática y el clímax
# contrapuntístico de la 9.ª (c. 90–100), donde los temas se superponen.
TRAMOS: dict[str, list[dict]] = {
    # Op. 96, II: c. 1–2 introducción (acompañamiento); el tema alterna entre violín 1 y violonchelo.
    "dvorak-op96-lento": [
        {"compases": "3-10", "melodia": ["violin1"]},
        {"compases": "11-18", "melodia": ["cello"]},
        {"compases": "19-30", "melodia": ["violin1"]},
        {"compases": "31-42", "melodia": ["cello"]},
        {"compases": "43-81", "melodia": ["violin1"]},
        {"compases": "82-97", "melodia": ["cello"]},
    ],
    # 9.ª, II: sin el coral de los c. 1–6 y 21–25, la transición 44–45, el clímax 90–100 y los
    # acordes finales 121–127. Los ecos de los clarinetes (19–20, 40, 114–115) son tramos propios.
    "dvorak-sinf9-largo": [
        {"compases": "7-18", "melodia": ["corno-ingles"]},
        {"compases": "19-20", "melodia": ["clarinetes"]},
        {"compases": "26-35", "melodia": ["violin1"]},
        {"compases": "36-39", "melodia": ["corno-ingles"]},
        {"compases": "40-40", "melodia": ["clarinetes"]},
        {"compases": "41-43", "melodia": ["violin1"]},
        {"compases": "46-53", "melodia": ["flautas"]},
        {"compases": "54-58", "melodia": ["clarinetes"]},
        {"compases": "59-63", "melodia": ["oboe"]},
        {"compases": "64-89", "melodia": ["violin1"]},
        {"compases": "101-104", "melodia": ["corno-ingles"]},
        {"compases": "105-113", "melodia": ["violin1"]},
        {"compases": "114-115", "melodia": ["clarinetes"]},
        {"compases": "116-120", "melodia": ["violin1"]},
    ],
}


# --------------------------------------------------------------------------- melodías

@dataclass
class Nota:
    t: float       # ataque, en redondas
    dur: float     # duración, en redondas
    midi: int

    @property
    def fin(self) -> float:
        return self.t + self.dur


@dataclass
class Melodia:
    """Una melodía monofónica con lo necesario para los puntos de vista y para situar las notas.

    `cortes`: índices de las notas que empiezan un tramo nuevo (otro pentagrama): no tienen nota
    previa en su línea y con ellas se vacía el contexto."""
    id: str
    notas: list[Nota]
    tonica: int                      # clase de altura de la tónica (0 = Do)
    mayor: bool
    u: float = 0.25                  # pulso, en redondas
    inicio: dict[int, float] = field(default_factory=dict)   # compás → tiempo de su comienzo
    cortes: set[int] = field(default_factory=set)

    def previa(self, i: int) -> bool:
        """¿La nota i tiene nota previa en su misma línea?"""
        return i >= 1 and i not in self.cortes

    def segmentos(self) -> list[tuple[int, int]]:
        """Tramos continuos [a, b) de la melodía, separados por los cortes."""
        bordes = [0, *sorted(c for c in self.cortes if 0 < c < len(self.notas)), len(self.notas)]
        return [(a, b) for a, b in zip(bordes, bordes[1:]) if b > a]

    def compas_y_pos(self, t: float) -> tuple[int, float]:
        """(compás, posición en pulsos desde su comienzo) del instante t."""
        if not self.inicio:
            return 0, t / self.u
        cs = sorted(self.inicio, key=lambda c: self.inicio[c])
        ts = [self.inicio[c] for c in cs]
        k = max(0, bisect.bisect_right(ts, t + EPS) - 1)
        return cs[k], (t - ts[k]) / self.u

    def metrica(self, t: float) -> str:
        """«fuerte» (1.ª parte del compás), «pulso» (otra parte) o «débil» (entre pulsos)."""
        _, pos = self.compas_y_pos(t)
        if abs(pos) < 1e-4:
            return "fuerte"
        return "pulso" if abs(pos - round(pos)) < 1e-4 else "débil"

    def frases(self) -> list[int]:
        """Índice de frase de cada nota: corte tras un silencio ≥ ½ pulso o una nota ≥ 3 pulsos
        (el mismo criterio que perfil_estilo) y en cada cambio de tramo."""
        res, f = [], 0
        for i, n in enumerate(self.notas):
            res.append(f)
            if i + 1 < len(self.notas):
                sig = self.notas[i + 1]
                if sig.t - n.fin >= self.u / 2 - EPS or n.dur >= 3 * self.u - EPS or (i + 1) in self.cortes:
                    f += 1
        return res


def _rango(texto: str) -> tuple[int, int]:
    a, b = str(texto).split("-")
    return int(a), int(b)


def ensamblar_tramos(notas: dict[str, list], inicio: dict[int, float],
                     tramos: list[tuple[int, int, list[str]]]) -> tuple[list[Nota], set[int]]:
    """Une los tramos (compás inicial, final, pentagramas) en una línea: en cada uno, la nota más
    aguda de sus pentagramas. Devuelve (notas, cortes). Corta al cambiar de pentagramas o al saltar
    compases entre un tramo y el siguiente. `notas`: pentagrama → objetos con t, dur y midi."""
    from herramientas import perfil_estilo as pe
    cs = sorted(inicio, key=lambda c: inicio[c])
    fin_total = max((n.t + n.dur for ns in notas.values() for n in ns), default=0.0)
    res: list[Nota] = []
    cortes: set[int] = set()
    previo: tuple[int, tuple[str, ...]] | None = None    # (compás final, pentagramas) del tramo anterior
    for a, b, pent in sorted(tramos):
        t0 = inicio.get(a)
        if t0 is None:
            continue
        sig = [c for c in cs if c > b]
        t1 = inicio[sig[0]] if sig else fin_total + EPS
        crudo = [pe.N(n.t, n.dur, n.midi, p) for p in pent for n in notas.get(p, [])
                 if t0 - EPS <= n.t < t1 - EPS]
        linea = [Nota(n.t, n.dur, n.midi) for n in pe._linea(crudo, alta=True)]
        if not linea:
            previo = None
            continue
        if res:
            if previo is None or previo[1] != tuple(pent) or previo[0] + 1 != a:
                cortes.add(len(res))
            ult = res[-1]
            if ult.fin > linea[0].t + EPS:
                ult.dur = linea[0].t - ult.t
        res += linea
        previo = (b, tuple(pent))
    return res, cortes


def _medidor(ly: Path, tonalidad_txt: str, pulso: str, melodia: list[str],
             compases: tuple[int, int] | None = None):
    from herramientas import perfil_estilo as pe
    return pe.Medidor(ly, tonalidad_txt, pulso, melodia, [], compases)


def melodia_de_ly(ly: Path, tonalidad_txt: str, pulso: str, melodia: list[str],
                  compases: tuple[int, int] | None = None, ident: str | None = None) -> Melodia:
    """Extrae la melodía de una partitura con perfil_estilo.Medidor (compila si hace falta)."""
    m = _medidor(ly, tonalidad_txt, pulso, melodia, compases)
    notas = [Nota(n.t, n.dur, n.midi) for n in m.mel]
    return Melodia(ident or ly.stem, notas, m.ton.tonica, m.ton.mayor, m.u, dict(m.inicio))


def melodia_de_tramos(ly: Path, tonalidad_txt: str, pulso: str, tramos: list[tuple[int, int, list[str]]],
                      ident: str | None = None) -> Melodia:
    m = _medidor(ly, tonalidad_txt, pulso, [], None)
    notas, cortes = ensamblar_tramos(m.notas, m.inicio, tramos)
    return Melodia(ident or ly.stem, notas, m.ton.tonica, m.ton.mayor, m.u, dict(m.inicio), cortes)


def melodia_de_pieza(p: dict) -> Melodia:
    """Una [[pieza]] del manifiesto (id, ly, tonalidad, pulso, melodia; compases y tramos opcionales)."""
    tramos = p.get("tramos") or TRAMOS.get(p["id"])
    pulso = str(p.get("pulso", "4"))
    if tramos:
        lista = [(*_rango(t["compases"]), list(t["melodia"])) for t in tramos]
        return melodia_de_tramos(RAIZ / p["ly"], p["tonalidad"], pulso, lista, p["id"])
    compases = _rango(p["compases"]) if p.get("compases") else None
    return melodia_de_ly(RAIZ / p["ly"], p["tonalidad"], pulso, list(p.get("melodia", [])), compases, p["id"])


def _pentagrama_de_seccion(nombre: str) -> list[str]:
    """«piano» = la voz superior de la mano derecha; si no, el pentagrama con ese nombre."""
    return ["piano-der"] if nombre == "piano" else [nombre]


def melodia_de_obra(ly: Path, tonalidad_txt: str | None = None, pulso: str | None = None,
                    melodia: list[str] | None = None) -> Melodia:
    """Una obra nuestra, con tonalidad y pulso de su plan.toml. La melodía:
    1. `--melodia`, si se da;
    2. si no, `secciones[].melodia` (con inicio y fin), por tramos, con un corte en cada cambio;
    3. si no, `[estilo] melodia`;
    4. si no, el pentagrama `violin`, `cello` o el primero."""
    ruta_plan = ly.parent / "plan.toml"
    plan = tomllib.loads(ruta_plan.read_text(encoding="utf-8")) if ruta_plan.exists() else {}
    obra = plan.get("obra", {})
    ton = tonalidad_txt or obra.get("tonalidad")
    if not ton:
        raise SystemExit(f"{ly}: falta la tonalidad (plan.toml o --tonalidad).")
    pul = pulso or str(obra.get("unidad_tempo", "4"))
    if melodia:
        return melodia_de_ly(ly, ton, pul, list(melodia))
    m = _medidor(ly, ton, pul, [], None)
    defecto = next((p for p in ("violin", "cello") if p in m.notas), next(iter(m.notas), None))
    estilo = plan.get("estilo", {}).get("melodia")
    secciones = [s for s in plan.get("secciones", []) if "inicio" in s and "fin" in s]
    if any(s.get("melodia") for s in secciones):
        base = list(estilo) if estilo else [defecto]
        tramos = [(int(s["inicio"]), int(s["fin"]),
                   _pentagrama_de_seccion(s["melodia"]) if s.get("melodia") else base) for s in secciones]
        notas, cortes = ensamblar_tramos(m.notas, m.inicio, tramos)
        return Melodia(ly.stem, notas, m.ton.tonica, m.ton.mayor, m.u, dict(m.inicio), cortes)
    return melodia_de_ly(ly, ton, pul, list(estilo) if estilo else [defecto])


def cargar_corpus(manifiestos: list[Path] | None = None, extra: bool = True,
                  avisar=print) -> tuple[list[Melodia], list[str]]:
    """Melodías del corpus. Devuelve (melodías, avisos de las piezas saltadas)."""
    from herramientas import perfil_estilo as pe
    piezas = []
    for ruta in manifiestos or [MANIFIESTO]:
        piezas += pe.leer_manifiesto(ruta)
    if extra:
        ids = {p["id"] for p in piezas}
        piezas += [p for p in EXTRA if p["id"] not in ids]
    mels, saltadas = [], []
    for p in piezas:
        try:
            m = melodia_de_pieza(p)
        except (SystemExit, Exception) as e:  # noqa: BLE001 — una pieza rota no para el corpus
            saltadas.append(f"{p['id']}: {e}")
            avisar(f"  saltada {p['id']}: {e}")
            continue
        if len(m.notas) < 8:
            saltadas.append(f"{p['id']}: solo {len(m.notas)} notas de melodía")
            continue
        mels.append(m)
    return mels, saltadas


# --------------------------------------------------------------------------- puntos de vista

def _ioi(mel: Melodia, i: int) -> str | None:
    """Cociente de IOI cuantizado: log2(IOI_i / IOI_{i−1}) redondeado a 0,5, entre −3 y 3."""
    if not (mel.previa(i) and mel.previa(i - 1)):
        return None
    a = mel.notas[i - 1].t - mel.notas[i - 2].t
    b = mel.notas[i].t - mel.notas[i - 1].t
    if a <= EPS or b <= EPS:
        return None
    q = max(-3.0, min(3.0, round(2 * math.log2(b / a)) / 2))
    return f"{q:g}"


def _cpint(mel, i, c):
    return str(c - mel.notas[i - 1].midi) if mel.previa(i) else None


def _grado(mel, i, c):
    return ("M" if mel.mayor else "m") + str((c - mel.tonica) % 12)


def _contorno(mel, i, c):
    if not mel.previa(i):
        return None
    d = c - mel.notas[i - 1].midi
    return str((d > 0) - (d < 0))


def _cpint_ioi(mel, i, c):
    r = _ioi(mel, i)
    return None if r is None else f"{c - mel.notas[i - 1].midi}|{r}"


# nombre → función (melodía, índice, altura candidata) → símbolo o None si no está definido
PUNTOS_ALTURA = {"cpint": _cpint, "grado": _grado, "contorno": _contorno, "cpint×ioi": _cpint_ioi}
PUNTOS = [*PUNTOS_ALTURA, "ioi"]
ALFABETO_IOI = [f"{x / 2:g}" for x in range(-6, 7)]


def simbolos(mel: Melodia) -> dict[str, list[str | None]]:
    """Secuencia de símbolos reales de cada punto de vista (None donde no está definido)."""
    res = {v: [f(mel, i, n.midi) for i, n in enumerate(mel.notas)] for v, f in PUNTOS_ALTURA.items()}
    res["ioi"] = [_ioi(mel, i) for i in range(len(mel.notas))]
    return res


# --------------------------------------------------------------------------- PPM

class PPM:
    """Modelo de Markov de orden variable con suavizado PPM-C interpolado.

    p_k(s) = (c_k(s) + t_k · p_{k−1}(s)) / (n_k + t_k), con c_k las cuentas tras el contexto de
    orden k, n_k su suma y t_k el número de símbolos distintos; p_{−1} es uniforme sobre el alfabeto.
    Si un contexto no se ha visto, tampoco se han visto los más largos: se queda en el orden anterior.
    """

    def __init__(self, orden: int = ORDEN_MAX):
        self.orden = orden
        self.cuentas: dict[tuple[str, ...], dict[str, int]] = {}
        self.totales: dict[tuple[str, ...], int] = {}
        self.alfabeto: set[str] = set()

    def actualizar(self, historia: list[str], s: str) -> None:
        self.alfabeto.add(s)
        for k in range(0, min(self.orden, len(historia)) + 1):
            ctx = tuple(historia[len(historia) - k:]) if k else ()
            c = self.cuentas.setdefault(ctx, {})
            c[s] = c.get(s, 0) + 1
            self.totales[ctx] = self.totales.get(ctx, 0) + 1

    def entrenar(self, secuencia: list[str | None]) -> None:
        hist: list[str] = []
        for s in secuencia:
            if s is None:
                continue
            self.actualizar(hist[-self.orden:] if self.orden else [], s)
            hist.append(s)

    def distribucion(self, historia: list[str], simbolos_: set[str], tam_alfabeto: int) -> dict[str, float]:
        """P(s | historia) para los símbolos pedidos (no se normaliza sobre ellos)."""
        p = {s: 1.0 / max(1, tam_alfabeto) for s in simbolos_}
        for k in range(0, min(self.orden, len(historia)) + 1):
            ctx = tuple(historia[len(historia) - k:]) if k else ()
            c = self.cuentas.get(ctx)
            if not c:
                break
            n, t = self.totales[ctx], len(c)
            for s in p:
                p[s] = (c.get(s, 0) + t * p[s]) / (n + t)
        return p

    # --- serialización (el contexto, con sus símbolos separados por tabuladores)
    def a_dict(self) -> dict:
        return {"orden": self.orden, "cuentas": {"\t".join(k): v for k, v in self.cuentas.items()}}

    @classmethod
    def de_dict(cls, d: dict) -> "PPM":
        m = cls(d["orden"])
        for k, v in d["cuentas"].items():
            ctx = tuple(k.split("\t")) if k else ()
            m.cuentas[ctx] = dict(v)
            m.totales[ctx] = sum(v.values())
            if not ctx:
                m.alfabeto.update(v)
        return m


class Modelo:
    """Un PPM por punto de vista (el LTM, o un STM vacío)."""

    def __init__(self, orden: int = ORDEN_MAX):
        self.orden = orden
        self.ppm = {v: PPM(orden) for v in PUNTOS}

    def entrenar(self, mels: list[Melodia]) -> "Modelo":
        """Cuenta cada tramo por separado: el contexto no cruza los cortes."""
        for mel in mels:
            sims = simbolos(mel)
            for a, b in mel.segmentos():
                for v, seq in sims.items():
                    self.ppm[v].entrenar(seq[a:b])
        return self

    def a_dict(self) -> dict:
        return {"orden": self.orden, "puntos": {v: m.a_dict() for v, m in self.ppm.items()}}

    @classmethod
    def de_dict(cls, d: dict) -> "Modelo":
        m = cls(d["orden"])
        m.ppm = {v: PPM.de_dict(x) for v, x in d["puntos"].items()}
        return m


# --------------------------------------------------------------------------- predicción

def _entropia(p: dict) -> float:
    return -sum(x * math.log2(x) for x in p.values() if x > 0)


def combinar(dists: list[dict], sesgo: float) -> dict:
    """Media geométrica ponderada por la inversa de la entropía relativa (Pearce 2005)."""
    dists = [d for d in dists if d]
    if not dists:
        return {}
    if len(dists) == 1:
        return dists[0]
    hmax = math.log2(len(dists[0])) or 1.0
    pesos = [max(_entropia(d) / hmax, 1e-3) ** -sesgo for d in dists]
    tot = sum(pesos)
    log = {c: sum(w * math.log(max(d[c], 1e-300)) for w, d in zip(pesos, dists)) / tot for c in dists[0]}
    mx = max(log.values())
    q = {c: math.exp(v - mx) for c, v in log.items()}
    z = sum(q.values())
    return {c: v / z for c, v in q.items()}


def _proyectar(modelo: Modelo, v: str, hist: list[str], sim_cand: dict[int, str]) -> dict[int, float]:
    """Distribución del punto de vista v proyectada sobre las alturas candidatas."""
    ppm = modelo.ppm[v]
    pedidos = set(sim_cand.values())
    p = ppm.distribucion(hist, pedidos, len(ppm.alfabeto | pedidos))
    veces: dict[str, int] = defaultdict(int)
    for s in sim_cand.values():
        veces[s] += 1
    q = {c: p[s] / veces[s] for c, s in sim_cand.items()}
    z = sum(q.values())
    return {c: x / z for c, x in q.items()} if z > 0 else {}


def _fuera_de_ventana(cands: list[int]) -> int:
    """Número de alturas MIDI que quedan fuera de la ventana (se reparten P_FUERA)."""
    return max(1, N_ALTURAS - sum(0 <= c < N_ALTURAS for c in cands))


def ic_propio(d: dict[int, float], x: int, n_fuera: int) -> float:
    """IC de la altura x con la distribución propia: la ventana tiene 1 − P_FUERA y cada una de las
    n_fuera alturas restantes, P_FUERA / n_fuera."""
    if x in d:
        return -math.log2((1 - P_FUERA) * d[x])
    return -math.log2(P_FUERA / n_fuera)


def entropia_propia(d: dict[int, float], n_fuera: int) -> float:
    dentro = -sum((1 - P_FUERA) * p * math.log2((1 - P_FUERA) * p) for p in d.values() if p > 0)
    return dentro - P_FUERA * math.log2(P_FUERA / n_fuera)


@dataclass
class Prediccion:
    """Lo que el modelo dice de una nota."""
    i: int
    ic: float              # contenido de información de la altura (bits)
    h: float               # entropía de la predicción (bits)
    ic_ltm: float
    ic_stm: float
    fuera: bool            # la nota estaba fuera de la ventana de candidatas (no entra en las medias)
    ic_ritmo: float | None  # IC del cociente de IOI (bits), si está definido


def predecir(mel: Melodia, ltm: Modelo | None, orden: int = ORDEN_MAX, ventana: int = VENTANA,
             usar_stm: bool = True, sesgos: tuple[float, float] | None = None) -> list[Prediccion]:
    """IC y entropía de cada nota que tiene nota previa en su línea (ni la primera ni las que
    empiezan un tramo). sesgos = (entre puntos de vista, entre LTM y STM); por defecto, los del módulo."""
    s_puntos, s_ltm_stm = sesgos or (SESGO_PUNTOS, SESGO_LTM_STM)
    stm = Modelo(orden)
    sims = simbolos(mel)
    hist: dict[str, list[str]] = {v: [] for v in sims}
    modelos = ([ltm] if ltm else []) + ([stm] if usar_stm else [])
    res = []
    for i, n in enumerate(mel.notas):
        if i in mel.cortes:
            hist = {v: [] for v in sims}       # corte de contexto: el STM conserva sus cuentas
        if mel.previa(i):
            ult = mel.notas[i - 1].midi
            cands = list(range(ult - ventana, ult + ventana + 1))
            n_fuera = _fuera_de_ventana(cands)
            por_modelo = []
            for m in modelos:
                dists = []
                for v, f in PUNTOS_ALTURA.items():
                    if sims[v][i] is None:
                        continue
                    d = _proyectar(m, v, hist[v][-orden:], {c: f(mel, i, c) for c in cands})
                    if d:
                        dists.append(d)
                por_modelo.append(combinar(dists, s_puntos))
            final = combinar(por_modelo, s_ltm_stm)
            ic_ritmo = None
            if sims["ioi"][i] is not None:
                pr = []
                for m in modelos:
                    d = m.ppm["ioi"].distribucion(hist["ioi"][-orden:], set(ALFABETO_IOI), len(ALFABETO_IOI))
                    z = sum(d.values())
                    pr.append({s: x / z for s, x in d.items()})
                ic_ritmo = -math.log2(combinar(pr, s_ltm_stm)[sims["ioi"][i]])
            ic_l = ic_propio(por_modelo[0], n.midi, n_fuera) if ltm else float("nan")
            ic_s = ic_propio(por_modelo[-1], n.midi, n_fuera) if usar_stm else float("nan")
            res.append(Prediccion(i, ic_propio(final, n.midi, n_fuera), entropia_propia(final, n_fuera),
                                  ic_l, ic_s, n.midi not in final, ic_ritmo))
        # el STM aprende la nota real (después de predecirla)
        for v in sims:
            s = sims[v][i]
            if s is not None:
                if usar_stm:
                    stm.ppm[v].actualizar(hist[v][-orden:], s)
                hist[v].append(s)
    return res


def validas(preds: list[Prediccion]) -> list[Prediccion]:
    """Las predicciones que cuentan en las estadísticas: sin las notas fuera de la ventana."""
    return [p for p in preds if not p.fuera]


# --------------------------------------------------------------------------- familias y LOO

def _ngramas(mel: Melodia, n: int = NGRAMA_FAMILIA) -> set[tuple[int, ...]]:
    res = set()
    for a, b in mel.segmentos():
        iv = [y.midi - x.midi for x, y in zip(mel.notas[a:b], mel.notas[a + 1:b])]
        res |= {tuple(iv[k:k + n]) for k in range(len(iv) - n + 1)}
    return res


def familias(mels: list[Melodia]) -> dict[str, set[str]]:
    """id → ids de las piezas con casi la misma melodía (ella incluida)."""
    ng = {m.id: _ngramas(m) for m in mels}
    fam = {m.id: {m.id} for m in mels}
    for a in mels:
        for b in mels:
            if a.id < b.id and ng[a.id] and ng[b.id]:
                comun = len(ng[a.id] & ng[b.id]) / min(len(ng[a.id]), len(ng[b.id]))
                if comun >= UMBRAL_FAMILIA:
                    fam[a.id].add(b.id)
                    fam[b.id].add(a.id)
    return fam


def representantes(mels: list[Melodia], fam: dict[str, set[str]]) -> list[Melodia]:
    """Una pieza por familia (la primera del corpus): las que entran en el LTM y en la referencia."""
    vistos: set[str] = set()
    res = []
    for m in mels:
        if not fam[m.id] & vistos:
            res.append(m)
        vistos.add(m.id)
    return res


def validacion_cruzada(mels: list[Melodia], orden: int = ORDEN_MAX, ventana: int = VENTANA,
                       sesgos: tuple[float, float] | None = None) -> dict[str, list[Prediccion]]:
    """Predicciones de cada pieza con un LTM entrenado sin ella ni su familia (y con un solo
    representante de cada una de las demás familias)."""
    fam = familias(mels)
    reps = representantes(mels, fam)
    res = {}
    for m in mels:
        ltm = Modelo(orden).entrenar([x for x in reps if x.id not in fam[m.id]])
        res[m.id] = predecir(m, ltm, orden, ventana, sesgos=sesgos)
    return res


def percentil(xs: list[float], q: float) -> float:
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * q / 100
    a, b = math.floor(k), math.ceil(k)
    return xs[a] + (xs[b] - xs[a]) * (k - a)


def umbrales_por_pieza(loo: dict[str, list[Prediccion]], mels: list[Melodia]) -> dict[str, float]:
    """Umbral de IC alto de cada pieza: el percentil con las notas de los representantes de las
    demás familias (sin ella ni su familia)."""
    fam = familias(mels)
    reps = representantes(mels, fam)
    return {m.id: percentil([p.ic for r in reps if r.id not in fam[m.id] for p in validas(loo[r.id])],
                            PERCENTIL_ALTO) for m in mels}


# --------------------------------------------------------------------------- perfil

def _rangos(xs: list[float]) -> list[float]:
    orden = sorted(range(len(xs)), key=lambda k: xs[k])
    r = [0.0] * len(xs)
    k = 0
    while k < len(orden):
        j = k
        while j + 1 < len(orden) and xs[orden[j + 1]] == xs[orden[k]]:
            j += 1
        for q in range(k, j + 1):
            r[orden[q]] = (k + j) / 2
        k = j + 1
    return r


def spearman(xs: list[float], ys: list[float]) -> float:
    if len(xs) < 3:
        return float("nan")
    a, b = _rangos(xs), _rangos(ys)
    ma, mb = statistics.mean(a), statistics.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den if den else float("nan")


def perfil(mel: Melodia, preds: list[Prediccion], umbral: float) -> dict:
    """Resumen de expectativa de una pieza. `umbral` = IC a partir del cual una nota es «alta».
    Las notas fuera de la ventana solo se cuentan (`fuera`)."""
    fuera = sum(p.fuera for p in preds)
    preds = validas(preds)
    ics = [p.ic for p in preds]
    frase = mel.frases()
    largo: dict[int, int] = defaultdict(int)
    primera: dict[int, int] = {}
    for k, f in enumerate(frase):
        largo[f] += 1
        primera.setdefault(f, k)
    pos_fr = [(k - primera[f]) / max(1, largo[f] - 1) for k, f in enumerate(frase)]

    def lugar(i: int) -> str:
        f = frase[i]
        if largo[f] > 1 and i == primera[f]:
            return "inicio"
        if largo[f] > 1 and i == primera[f] + largo[f] - 1:
            return "final"
        return "interior"

    def media(xs):
        xs = list(xs)
        return statistics.mean(xs) if xs else float("nan")

    altos = [p for p in preds if p.ic >= umbral]
    r: dict = {"notas": len(preds), "ic_medio": media(ics),
               "ic_de": statistics.pstdev(ics) if len(ics) > 1 else 0.0,
               "h_media": media(p.h for p in preds),
               "pct_alto": 100 * len(altos) / len(preds) if preds else 0.0,
               "fuera": fuera, "tramos": len(mel.segmentos())}
    r["ic_ltm"] = media(p.ic_ltm for p in preds)
    r["ic_stm"] = media(p.ic_stm for p in preds)
    r["ic_ritmo"] = media(p.ic_ritmo for p in preds if p.ic_ritmo is not None)
    r["rho_ic_dur"] = spearman(ics, [mel.notas[p.i].dur / mel.u for p in preds])
    for nombre, grupo in (("picos", altos), ("todas", preds)):
        n = max(1, len(grupo))
        met = [mel.metrica(mel.notas[p.i].t) for p in grupo]
        lug = [lugar(p.i) for p in grupo]
        r[nombre] = {"fuerte": 100 * met.count("fuerte") / n, "pulso": 100 * met.count("pulso") / n,
                     "debil": 100 * met.count("débil") / n,
                     "inicio": 100 * lug.count("inicio") / n, "final": 100 * lug.count("final") / n,
                     "pos_frase": media(pos_fr[p.i] for p in grupo)}
    return r


# --------------------------------------------------------------------------- modelo guardado

CLAVES_REFERENCIA = ("notas", "ic_medio", "ic_de", "h_media", "pct_alto", "fuera", "tramos", "ic_ltm",
                     "ic_stm", "ic_ritmo", "rho_ic_dur")


def entrenar_y_guardar(mels: list[Melodia], saltadas: list[str], orden: int, ventana: int,
                       ruta: Path = MODELO, sesgos: tuple[float, float] | None = None) -> dict:
    sesgos = sesgos or (SESGO_PUNTOS, SESGO_LTM_STM)
    fam = familias(mels)
    reps = representantes(mels, fam)
    ids_reps = {m.id for m in reps}
    ltm = Modelo(orden).entrenar(reps)
    loo = validacion_cruzada(mels, orden, ventana, sesgos)
    umbral = percentil([p.ic for m in reps for p in validas(loo[m.id])], PERCENTIL_ALTO)
    umbrales = umbrales_por_pieza(loo, mels)
    piezas = {m.id: perfil(m, loo[m.id], umbrales[m.id]) for m in mels}
    medias = [piezas[m.id]["ic_medio"] for m in reps]
    datos = {
        "descripcion": "Modelo de expectativa melódica (herramientas/expectativa.py): PPM-C interpolado "
                       "por punto de vista; referencia = validación cruzada dejando fuera cada pieza y su "
                       "familia, con un representante por familia y sin las notas fuera de la ventana.",
        "parametros": {"orden": orden, "ventana": ventana, "p_fuera": P_FUERA, "sesgo_puntos": sesgos[0],
                       "sesgo_ltm_stm": sesgos[1], "puntos_altura": list(PUNTOS_ALTURA),
                       "percentil_alto": PERCENTIL_ALTO},
        "corpus": [{"id": m.id, "notas": len(m.notas), "tramos": len(m.segmentos()),
                    "en_ltm": m.id in ids_reps} for m in mels],
        "saltadas": saltadas,
        "familias": sorted({tuple(sorted(f)) for f in fam.values() if len(f) > 1}),
        "referencia": {"umbral_ic_alto": umbral,
                       "piezas_referencia": len(reps),
                       "ic_medio": {"media": statistics.mean(medias), "de": statistics.pstdev(medias),
                                    "min": min(medias), "max": max(medias)},
                       "piezas": {k: {**{x: v[x] for x in CLAVES_REFERENCIA}, "cuenta": k in ids_reps,
                                      "umbral": umbrales[k]} for k, v in piezas.items()},
                       # IC nota a nota (LOO, sin las notas fuera), de los representantes, para comparar
                       # con obras más cortas a igual longitud
                       "notas": {m.id: {"ic": [round(p.ic, 3) for p in validas(loo[m.id])],
                                        "ic_stm": [round(p.ic_stm, 3) for p in validas(loo[m.id])]}
                                 for m in reps}},
        "ltm": ltm.a_dict(),
    }
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return datos


def cargar_modelo(ruta: Path = MODELO) -> tuple[Modelo, dict]:
    if not ruta.exists():
        raise SystemExit(f"No hay modelo en {ruta}: python -m herramientas.expectativa entrenar")
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    return Modelo.de_dict(datos["ltm"]), datos


# --------------------------------------------------------------------------- informes

def _f(x: float | None, d: int = 2) -> str:
    return "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"


def nombre_nota(midi: int) -> str:
    return f"{NOMBRE_CLASE[midi % 12]}{midi // 12 - 1}"


def tabla_validacion(mels: list[Melodia], loo: dict, completo: dict, umbrales: dict[str, float]) -> str:
    fam = familias(mels)
    reps = {m.id for m in representantes(mels, fam)}
    lin = ["| Pieza | Notas | IC medio (LOO) | DE IC | H media | umbral IC alto | % IC alto | IC LTM | IC STM | "
           "IC rítmico | ρ IC–dur | fuera | tramos | IC con el modelo completo |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    medias = []
    for m in mels:
        r = perfil(m, loo[m.id], umbrales[m.id])
        nombre = m.id
        if m.id in reps:
            medias.append(r["ic_medio"])
        else:
            otro = next(x for x in fam[m.id] if x in reps)
            nombre = f"{m.id} *(familia de {otro}: no cuenta)*"
        ic_c = statistics.mean(p.ic for p in validas(completo[m.id]))
        lin.append(f"| {nombre} | {r['notas']} | {_f(r['ic_medio'])} | {_f(r['ic_de'])} | {_f(r['h_media'])} | "
                   f"{_f(umbrales[m.id])} | {_f(r['pct_alto'], 1)} | {_f(r['ic_ltm'])} | {_f(r['ic_stm'])} | "
                   f"{_f(r['ic_ritmo'])} | {_f(r['rho_ic_dur'])} | {r['fuera']} | {r['tramos']} | {_f(ic_c)} |")
    lin.append(f"| **media (DE) de {len(medias)} piezas** | | **{_f(statistics.mean(medias))}** "
               f"({_f(statistics.pstdev(medias))}) |" + " |" * 11)
    return "\n".join(lin)


def referencia_misma_longitud(ref: dict, n: int, clave: str = "ic") -> tuple[float, float, int]:
    """Media y DE, entre las piezas de referencia con al menos n notas, del IC medio de sus n
    primeras notas (LOO). Devuelve también cuántas piezas entran."""
    medias = [statistics.mean(v[clave][:n]) for v in ref.get("notas", {}).values() if len(v[clave]) >= n]
    if len(medias) < 2:
        return float("nan"), float("nan"), len(medias)
    return statistics.mean(medias), statistics.pstdev(medias), len(medias)


def tabla_medir(perfiles: list[tuple[str, dict]], ref: dict) -> str:
    rm = ref["ic_medio"]
    k_ref = ref.get("piezas_referencia", len(ref.get("notas", {})))
    lin = [f"Referencia ({k_ref} piezas del corpus, validación cruzada, sin notas fuera de la ventana): IC medio "
           f"{_f(rm['media'])} ± {_f(rm['de'])} bits (de {_f(rm['min'])} a {_f(rm['max'])}); «IC alto» = IC ≥ "
           f"{_f(ref['umbral_ic_alto'])} bits (percentil {PERCENTIL_ALTO} del corpus, ~{100 - PERCENTIL_ALTO} % "
           f"de sus notas). «Igual longitud»: las n primeras notas de las piezas con al menos n (k = cuántas).", "",
           "| Obra | Notas | IC medio | z (corpus) | corpus a igual longitud: IC (z, k) | IC STM | corpus a igual "
           "longitud: IC STM (z) | DE IC | H media | % IC alto | IC LTM | IC rítmico | ρ IC–dur | fuera | tramos |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for nombre, r in perfiles:
        z = (r["ic_medio"] - rm["media"]) / rm["de"] if rm["de"] else float("nan")
        mn, dn, k = referencia_misma_longitud(ref, r["notas"])
        ms, ds, _ = referencia_misma_longitud(ref, r["notas"], "ic_stm")
        zn = (r["ic_medio"] - mn) / dn if dn else float("nan")
        zs = (r["ic_stm"] - ms) / ds if ds else float("nan")
        lin.append(f"| {nombre} | {r['notas']} | {_f(r['ic_medio'])} | {z:+.2f} | {_f(mn)} ({zn:+.2f}, {k}) | "
                   f"{_f(r['ic_stm'])} | {_f(ms)} ({zs:+.2f}) | {_f(r['ic_de'])} | {_f(r['h_media'])} | "
                   f"{_f(r['pct_alto'], 1)} | {_f(r['ic_ltm'])} | {_f(r['ic_ritmo'])} | {_f(r['rho_ic_dur'])} | "
                   f"{r['fuera']} | {r['tramos']} |")
    piezas = [p for p in ref.get("piezas", {}).values() if p.get("cuenta", True)]
    if piezas:
        def med(k):
            vs = [p[k] for p in piezas if k in p and not math.isnan(p[k])]
            return statistics.mean(vs) if vs else float("nan")
        lin.append(f"| *corpus (media de {len(piezas)} piezas, LOO)* | {med('notas'):.0f} | {_f(med('ic_medio'))} | "
                   f"0 | | {_f(med('ic_stm'))} | | {_f(med('ic_de'))} | {_f(med('h_media'))} | "
                   f"{_f(med('pct_alto'), 1)} | {_f(med('ic_ltm'))} | {_f(med('ic_ritmo'))} | "
                   f"{_f(med('rho_ic_dur'))} | {med('fuera'):.1f} | {med('tramos'):.1f} |")
    lin += ["", "Dónde caen los picos (notas de IC alto), frente a todas las notas de la pieza:", "",
            "| Obra | picos | en 1.ª parte (todas) | en otra parte (todas) | entre pulsos (todas) | "
            "1.ª de frase (todas) | última de frase (todas) | posición media en la frase 0–1 (todas) |",
            "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for nombre, r in perfiles:
        p, t = r["picos"], r["todas"]
        n_picos = round(r["pct_alto"] * r["notas"] / 100)
        lin.append(f"| {nombre} | {n_picos} | {_f(p['fuerte'], 0)} % ({_f(t['fuerte'], 0)}) | "
                   f"{_f(p['pulso'], 0)} % ({_f(t['pulso'], 0)}) | {_f(p['debil'], 0)} % ({_f(t['debil'], 0)}) | "
                   f"{_f(p['inicio'], 0)} % ({_f(t['inicio'], 0)}) | {_f(p['final'], 0)} % ({_f(t['final'], 0)}) | "
                   f"{_f(p['pos_frase'])} ({_f(t['pos_frase'])}) |")
    return "\n".join(lin)


# --------------------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="orden_cli", required=True)

    def opciones_corpus(p):
        p.add_argument("--manifiesto", type=Path, action="append",
                       help="manifiesto TOML con [[pieza]] (por defecto repertorio/corpus.toml); se puede repetir")
        p.add_argument("--sin-extra", action="store_true", help="no añadir las piezas EXTRA (Fauré)")
        p.add_argument("--orden", type=int, default=ORDEN_MAX, help=f"orden máximo (por defecto {ORDEN_MAX})")
        p.add_argument("--ventana", type=int, default=VENTANA, help=f"semitonos de la ventana (por defecto {VENTANA})")
        p.add_argument("--sesgo-puntos", type=float, default=SESGO_PUNTOS,
                       help=f"sesgo de la combinación entre puntos de vista (por defecto {SESGO_PUNTOS})")
        p.add_argument("--sesgo-ltm-stm", type=float, default=SESGO_LTM_STM,
                       help=f"sesgo de la combinación entre LTM y STM (por defecto {SESGO_LTM_STM})")

    def opciones_obra(p):
        p.add_argument("--modelo", type=Path, default=MODELO)
        p.add_argument("--tonalidad", help="si la obra no tiene plan.toml")
        p.add_argument("--pulso", help="unidad del pulso, p. ej. 4 o 4.")
        p.add_argument("--melodia", help="pentagramas de la melodía, separados por comas (anula el plan)")

    e = sub.add_parser("entrenar", help="entrena con el corpus y guarda el modelo")
    opciones_corpus(e)
    e.add_argument("--modelo", type=Path, default=MODELO)
    v = sub.add_parser("validar", help="validación cruzada dejando una pieza fuera")
    opciones_corpus(v)
    m = sub.add_parser("medir", help="perfil de expectativa de obras (.ly) o de las piezas de un manifiesto (.toml)")
    m.add_argument("ly", type=Path, nargs="+")
    opciones_obra(m)
    n = sub.add_parser("notas", help="nota a nota: compás, nota, IC y entropía")
    n.add_argument("ly", type=Path)
    opciones_obra(n)
    a = ap.parse_args(argv)

    if a.orden_cli in ("entrenar", "validar"):
        print("cargando el corpus…", flush=True)
        mels, saltadas = cargar_corpus(a.manifiesto, not a.sin_extra)
        print(f"{len(mels)} piezas, {sum(len(x.notas) for x in mels)} notas de melodía"
              + (f"; saltadas: {len(saltadas)}" if saltadas else ""), flush=True)
        por_tramos = [x.id for x in mels if x.cortes]
        if por_tramos:
            print("melodía por tramos: " + ", ".join(f"{x.id} ({len(x.segmentos())})" for x in mels if x.cortes))
        fam = [sorted(f) for f in {tuple(sorted(f)) for f in familias(mels).values()} if len(f) > 1]
        if fam:
            print("familias (se dejan fuera juntas; solo la primera entra en el LTM y en la referencia): "
                  + "; ".join(" = ".join(f) for f in fam))
        sesgos = (a.sesgo_puntos, a.sesgo_ltm_stm)
        if a.orden_cli == "entrenar":
            datos = entrenar_y_guardar(mels, saltadas, a.orden, a.ventana, a.modelo, sesgos)
            ref = datos["referencia"]
            print(f"modelo → {a.modelo.relative_to(RAIZ) if a.modelo.is_relative_to(RAIZ) else a.modelo}")
            print(f"referencia LOO ({ref['piezas_referencia']} piezas): IC medio {ref['ic_medio']['media']:.2f} ± "
                  f"{ref['ic_medio']['de']:.2f} bits; umbral de IC alto {ref['umbral_ic_alto']:.2f} bits")
            return 0
        loo = validacion_cruzada(mels, a.orden, a.ventana, sesgos)
        umbrales = umbrales_por_pieza(loo, mels)
        reps = representantes(mels, familias(mels))
        ltm = Modelo(a.orden).entrenar(reps)
        completo = {x.id: predecir(x, ltm, a.orden, a.ventana, sesgos=sesgos) for x in mels}
        notas = [p for x in reps for p in validas(loo[x.id])]
        fuera = sum(p.fuera for x in reps for p in loo[x.id])
        print(f"\nValidación cruzada (orden {a.orden}, ventana ±{a.ventana}, sesgos {sesgos[0]:g} / {sesgos[1]:g}), "
              f"{len(reps)} piezas de referencia: IC medio por nota {statistics.mean(p.ic for p in notas):.3f} bits, "
              f"entropía media {statistics.mean(p.h for p in notas):.3f} bits ({len(notas)} notas; {fuera} fuera de "
              f"la ventana, excluidas).")
        print(f"Umbral global de IC alto (percentil {PERCENTIL_ALTO}): "
              f"{percentil([p.ic for p in notas], PERCENTIL_ALTO):.2f} bits; en la tabla, el de cada pieza sin ella "
              f"ni su familia.\n")
        print(tabla_validacion(mels, loo, completo, umbrales))
        return 0

    ltm, datos = cargar_modelo(a.modelo)
    par = datos["parametros"]
    sesgos = (par["sesgo_puntos"], par["sesgo_ltm_stm"])
    mel_pent = a.melodia.split(",") if a.melodia else None
    umbral = datos["referencia"]["umbral_ic_alto"]
    if a.orden_cli == "medir":
        perfiles = []
        for ruta in a.ly:
            if ruta.suffix == ".toml":
                if not ruta.exists():
                    print(f"(no existe {ruta}: se salta)")
                    continue
                mels, saltadas = cargar_corpus([ruta], extra=False)
                for x in saltadas:
                    print(f"(saltada {x})")
            else:
                mels = [melodia_de_obra(ruta, a.tonalidad, a.pulso, mel_pent)]
            for mel in mels:
                preds = predecir(mel, ltm, par["orden"], par["ventana"], sesgos=sesgos)
                perfiles.append((mel.id, perfil(mel, preds, umbral)))
        print(tabla_medir(perfiles, datos["referencia"]))
        return 0

    mel = melodia_de_obra(a.ly, a.tonalidad, a.pulso, mel_pent)
    preds = {p.i: p for p in predecir(mel, ltm, par["orden"], par["ventana"], sesgos=sesgos)}
    print(f"{mel.id}: {len(mel.notas)} notas, {len(mel.segmentos())} tramos; «*» = IC ≥ {umbral:.2f} bits (alto); "
          f"«!» = fuera de la ventana (no cuenta)\n")
    print(f"{'compás':>6} {'pulso':>6}  {'nota':6} {'int':>4} {'IC':>6} {'H':>6} {'IC-LTM':>7} {'IC-STM':>7} {'IC-ritmo':>8}")
    frase = mel.frases()
    for i, nota in enumerate(mel.notas):
        c, pos = mel.compas_y_pos(nota.t)
        if i in mel.cortes:
            print(f"{'':>6} {'— cambio de tramo (corte de contexto) —':>40}")
        elif i and frase[i] != frase[i - 1]:
            print(f"{'':>6} {'— frase —':>14}")
        p = preds.get(i)
        if p is None:
            print(f"{c:>6} {pos + 1:>6.2f}  {nombre_nota(nota.midi):6} {'':>4} {'(sin contexto)':>14}")
            continue
        iv = nota.midi - mel.notas[i - 1].midi
        marca = ("*" if p.ic >= umbral and not p.fuera else " ") + ("!" if p.fuera else "")
        print(f"{c:>6} {pos + 1:>6.2f}  {nombre_nota(nota.midi):6} {iv:>+4d} {p.ic:>6.2f} {p.h:>6.2f} "
              f"{p.ic_ltm:>7.2f} {p.ic_stm:>7.2f} {_f(p.ic_ritmo):>8} {marca}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
