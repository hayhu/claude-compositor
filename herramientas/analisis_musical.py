"""Comprobaciones musicales del analizador (H5).

Todas son **avisos**: en F8 se corrigen o se justifican en `[[licencias]]` del plan. Un aviso
cuyos compases están todos cubiertos por una licencia no se cuenta (el informe lo dice). La licencia
nombra la comprobación que licencia (`aviso = "sensible duplicada"`, o `[sensible]` en la regla) y solo
tapa esa; sin nombre tapa todo su compás, y el informe lo anota (`comprobaciones_licencia`).

- Paralelas de 5.ª y 8.ª (y unísonos) entre las voces reales: la línea superior de cada
  instrumento melódico, la voz superior del piano y el bajo; nota a nota y de pulso a pulso, con
  una nota de paso entre medias (`paralelas_por_pulso`).
- Armonía real frente al plan, en el primer tiempo de cada acorde planificado: el bajo, la 3.ª
  del acorde y las notas ajenas.
- Sensible duplicada en los acordes de dominante.
- Resolución en las voces externas: la sensible sube y la 7.ª baja.
- Curva de tensión medida (dinámica, densidad, registro) frente a la del plan, y el punto más
  tenso frente al clímax planificado.
- Melodía: culminante único y variedad rítmica (la repetición literal ya no se avisa: es de maestro).
- Variedad: cada sección cambia al menos una vez de dinámica.
- De oficio (H9, `analisis_oficio.py`): plantilla de acompañamiento, bajo en rejilla, regreso
  que calca el bajo, 7.ª o sensible duplicadas, acorde incompleto, piano que tapa al solista,
  melodía de arpegio, células que no vuelven y clímax; y, desde ahí, los de banda del bajo
  (`analisis_bajo.py`: bajo inquieto, clavado o saltarín, plantilla de bajo y repetición rearmonizada)
  y los de gramática local (`analisis_gramatica.py`: cadencia de fórmula, sin apoyaturas, diatonismo
  plano o cromatismo de catálogo, piano cambiante y salto de manual).

El bajo se modela como lo oye el pedal: la nota más grave de la mano izquierda (o de la
parte más grave) dentro de cada compás o de cada acorde del plan, que suena hasta que entra
otra más grave o empieza el compás o acorde siguiente. Así un arpegio no se confunde con un
bajo que se mueve.
"""
from __future__ import annotations

import re
import statistics
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from fractions import Fraction

from herramientas.cifrados import NOMBRE_CLASE, Acorde, Tonalidad, acorde, tonalidad
from herramientas.validar_plan import segmentos_armonia

EPS = 1e-6
DINAMICAS = {"pppp": 0, "ppp": 1, "pp": 2, "p": 3, "mp": 4, "mf": 5, "f": 6, "ff": 7, "fff": 8,
             "ffff": 9, "fp": 5, "sf": 6, "sfz": 6, "sfp": 5, "rfz": 6}
ES = {"C": "Do", "D": "Re", "E": "Mi", "F": "Fa", "G": "Sol", "A": "La", "B": "Si"}
ALT = {"#": "♯", "b": "♭", "x": "𝄪", "bb": "𝄫", "": ""}
UMBRAL_CORRELACION = 0.6
# Variedad rítmica de la melodía (umbrales iniciales, calibrados con la línea base y la obra 1):
# el ritmo de compás más frecuente no debe cubrir más del 35 % de los compases con melodía, ni
# los tres más frecuentes más del 65 %.
UMBRAL_RITMO_UNO = 0.35
UMBRAL_RITMO_TRES = 0.65
# Paralelas de pulso a pulso: notas entre medias que se toleran en cada voz (una nota de paso; con más, la
# figuración ya no deja oír las 5.as u 8.as de los pulsos). Calibrado: docs/investigacion/fricciones-analizador.md.
MAX_ENTRE_PULSOS = 1


def es(nombre: str) -> str:
    """«C#4» → «Do♯4»."""
    letra, resto = nombre[0], nombre[1:]
    i = len(resto) - len(resto.lstrip("#bx"))
    return f"{ES.get(letra, letra)}{ALT.get(resto[:i], resto[:i])}{resto[i:]}"


@dataclass
class Tramo:
    t: float
    fin: float
    midi: int
    nota: object          # analizar.Nota
    i: int = 0


@dataclass
class Voz:
    nombre: str
    tramos: list[Tramo]
    externa: bool = True
    ts: list[float] = field(default_factory=list)

    def __post_init__(self):
        self.tramos.sort(key=lambda x: x.t)
        for i, x in enumerate(self.tramos):
            x.i = i
        self.ts = [x.t for x in self.tramos]

    def en(self, t: float) -> Tramo | None:
        i = bisect_right(self.ts, t + EPS) - 1
        if i >= 0 and self.tramos[i].fin > t + EPS:
            return self.tramos[i]
        return None

    def antes_de(self, t: float) -> Tramo | None:
        """El tramo que suena justo antes de t (o que acaba de terminar en t)."""
        i = bisect_right(self.ts, t - EPS) - 1
        if i >= 0 and self.tramos[i].fin > t - 0.25 * 0.5:
            return self.tramos[i]
        return None

    def siguiente(self, x: Tramo) -> Tramo | None:
        return self.tramos[x.i + 1] if x.i + 1 < len(self.tramos) else None


@dataclass
class Segmento:
    compas: int
    t: float
    fin: float
    cifrado: str
    acorde: Acorde
    ton: Tonalidad


# --------------------------------------------------------------------------- voces

def linea_superior(notas, nombre: str) -> Voz:
    grupos: dict[float, list] = defaultdict(list)
    for n in notas:
        grupos[round(n.t, 6)].append(n)
    ts = sorted(grupos)
    tramos = []
    for k, t in enumerate(ts):
        n = max(grupos[t], key=lambda x: x.midi)
        fin = n.fin if k + 1 == len(ts) else min(n.fin, ts[k + 1])
        tramos.append(Tramo(n.t, fin, n.midi, n))
    return Voz(nombre, tramos)


def linea_bajo(notas, limites: list[float], fin_compas_de, en_pulso=None, pulso: float = 0.0) -> Voz:
    """Bajo «con pedal»: la nota más grave de cada compás o acorde, hasta otra más grave.

    Excepción: si la nota grave duró al menos un pulso, ya ha terminado y otra nueva entra en
    un pulso, sola o en octava (p. ej. raíz → 5.ª en negras con puntillo), el bajo se mueve de
    verdad: no es un arpegio sobre un bajo tenido ni el acorde de un vals, y cuenta para las paralelas.
    """
    grupos: dict[float, list] = defaultdict(list)
    for n in notas:
        grupos[round(n.t, 6)].append(n)
    tramos: list[Tramo] = []
    for t in sorted(grupos):
        n = min(grupos[t], key=lambda x: x.midi)
        actual = tramos[-1] if tramos else None
        cruza = actual is not None and bisect_right(limites, t + EPS) > bisect_right(limites, actual.t + EPS)
        se_mueve = (actual is not None and en_pulso is not None and pulso > 0 and en_pulso(t)
                    and actual.nota.fin <= t + EPS and actual.nota.fin - actual.nota.t >= pulso - EPS
                    and n.midi != actual.midi
                    and len({x.midi % 12 for x in grupos[t]}) == 1)   # nota sola u octava, no el «pa» de un vals
        if actual is None or cruza or se_mueve or n.midi < actual.midi or actual.fin < t - EPS:
            tramos.append(Tramo(n.t, max(n.fin, fin_compas_de(n.t)), n.midi, n))
    for a, b in zip(tramos, tramos[1:]):
        a.fin = min(a.fin, b.t)
    return Voz("el bajo del piano", tramos)


# --------------------------------------------------------------------------- utilidades

def _reparto(pulsos: int, n: int) -> list[float]:
    if n <= pulsos and pulsos % n:
        base = pulsos // n
        return [pulsos - base * (n - 1)] + [base] * (n - 1)
    return [pulsos / n] * n


def _unidad(plan: dict | None) -> float:
    u = str((plan or {}).get("obra", {}).get("unidad_tempo", "4"))
    base = 1 / int(u.rstrip("."))
    return base * (1.5 if u.endswith(".") else 1)


def _sonando(partes, t0: float, t1: float):
    return [n for p in partes for n in p.notas if n.t < t1 - EPS and n.fin > t0 + EPS]


def _rango(compases: list[int]) -> str:
    cs = sorted(set(compases))
    return f"{cs[0]}" if len(cs) == 1 else f"{cs[0]}–{cs[-1]}"


def _negras(d: float) -> str:
    """Duración en negras, legible: 2, 1½, ⅓…"""
    f = Fraction(d * 4).limit_denominator(24)
    entero, resto = divmod(f, 1)
    if resto == 0:
        return str(entero)
    texto = {Fraction(1, 2): "½", Fraction(1, 3): "⅓", Fraction(2, 3): "⅔", Fraction(1, 4): "¼",
             Fraction(3, 4): "¾"}.get(resto, f"{resto.numerator}/{resto.denominator}")
    return f"{entero}{texto}" if entero else texto


RE_TORCIDA = re.compile(r"^(?:(?:CAP|CAI|SC|CR|PL|CF):)?bII7$")


def cadencia_torcida(plan: dict | None, s, sig, d: int, destino: int) -> bool:
    """`cad.neo-torcida` (references/reglas.toml): en estilo neoclásico (`[obra].estilo = "neoclasico"`), la 7.ª
    del ♭II7 que sube por semitono a la tónica del acorde de llegada (♭II7 → I) es la cadencia torcida del estilo,
    no una 7.ª mal resuelta: en ♭II7 de re, el Re♭ (= Do♯) sube a Re. Solo con ese cifrado en el plan y con la
    fundamental de la tónica como destino; cualquier otra 7.ª sigue avisando."""
    estilo = str((plan or {}).get("obra", {}).get("estilo", "")).lower().replace("á", "a")
    if estilo != "neoclasico" or not RE_TORCIDA.match(str(s.cifrado).strip()):
        return False
    tonica = s.ton.tonica
    return d == 1 and destino % 12 == tonica and sig.acorde.fundamental == tonica


# --------------------------------------------------------------------------- principal

class Analisis:
    def __init__(self, partes, eventos, plan: dict | None, Hallazgo):
        self.partes = partes
        self.eventos = eventos
        self.plan = plan or {}
        self.H = Hallazgo
        self.hallazgos: list = []
        self.tablas: list[str] = []
        self.unidad = _unidad(plan)
        self.inicio: dict[int, float] = {}
        self.largo: dict[int, float] = {}
        from herramientas.analizar import normalizar_anacrusa   # la anacrusa, c. 0 (ya lo hace leer_eventos)
        normalizar_anacrusa(eventos)
        for e in eventos:
            self.inicio.setdefault(e.compas, e.t - e.pos)
            self.largo.setdefault(e.compas, e.long_compas)
        self.compases = sorted(self.inicio)
        self.t_min = min((e.t for e in eventos), default=0.0)
        self.secciones = [s for s in self.plan.get("secciones", []) if "inicio" in s and "fin" in s]
        self.segmentos = self._segmentos()
        self.voces = self._voces()

    # ----- datos

    def compas_de(self, t: float) -> int:
        i = bisect_right([self.inicio[c] for c in self.compases], t + EPS) - 1
        return self.compases[max(i, 0)]

    def en_pulso(self, t: float) -> bool:
        pos = (t - self.inicio[self.compas_de(t)]) / self.unidad
        return abs(pos - round(pos)) < 1e-4

    def fin_compas(self, t: float) -> float:
        c = self.compas_de(t)
        return self.inicio[c] + self.largo[c]

    def _segmentos(self) -> list[Segmento]:
        res: list[Segmento] = []
        ton_obra = self.plan.get("obra", {}).get("tonalidad", "")
        previo = None
        for s in self.secciones:
            if not s.get("armonia"):
                continue
            try:
                ton = tonalidad(s.get("tonalidad") or ton_obra)
            except ValueError:
                try:
                    ton = tonalidad(ton_obra)
                except ValueError:
                    continue
            for i, tokens in enumerate(segmentos_armonia(s["armonia"])):
                c = int(s["inicio"]) + i
                tokens = [t for t in tokens if t != "-"]
                if c > int(s["fin"]) or c not in self.inicio or not tokens:
                    continue
                # La anacrusa (c. 0) empieza antes que la música: su cifrado se reparte en lo que suena.
                t = max(self.inicio[c], self.t_min)
                fin_c = self.inicio[c] + self.largo[c]
                pulsos = max(1, round((fin_c - t) / self.unidad))
                for tok, nb in zip(tokens, _reparto(pulsos, len(tokens))):
                    a = previo if tok == "%" else acorde(tok, ton)
                    if a is not None:
                        # sin pasar de la barra: una anacrusa de negra en 6/8 dura menos que su pulso (♩.)
                        res.append(Segmento(c, t, min(t + nb * self.unidad, fin_c), tok, a, ton))
                        previo = a
                    t += nb * self.unidad
        return res

    def _voces(self) -> list[Voz]:
        voces: list[Voz] = []
        pianos = [p for p in self.partes if p.instrumento == "piano"]
        otras = [p for p in self.partes if p.instrumento != "piano" and p.notas]
        for p in otras:
            voces.append(linea_superior(p.notas, f"{p.etiqueta}"))
        if pianos:
            der = next((p for p in pianos if "m.d." in p.etiqueta), pianos[0])
            izq = next((p for p in pianos if "m.i." in p.etiqueta), pianos[-1])
            if der.notas:
                voces.append(linea_superior(der.notas, "la voz superior del piano"))
            graves = izq.notas
        elif otras:
            graves = min(otras, key=lambda p: statistics.mean(n.midi for n in p.notas)).notas
        else:
            graves = []
        self.bajo = None
        if graves:
            limites = sorted({self.inicio[c] for c in self.compases} | {s.t for s in self.segmentos})
            bajo = linea_bajo(graves, limites, self.fin_compas, self.en_pulso, self.unidad)
            if not pianos:
                # Sin piano, el bajo es la propia parte más grave: sustituye a su línea superior.
                parte = next(p for p in otras if p.notas is graves)
                voces = [v for v in voces if v.nombre != parte.etiqueta]
                bajo.nombre = parte.etiqueta
            voces.append(bajo)
            self.bajo = bajo
        return voces

    def aviso(self, comprobacion: str, mensaje: str, compases: list[int], notas=()):
        if any(h.comprobacion == comprobacion and h.mensaje == mensaje for h in self.hallazgos):
            return                     # p. ej. el mismo fallo en las dos mitades de un acorde con «%»
        self.hallazgos.append(self.H("aviso", comprobacion, mensaje, compases=sorted(set(compases)),
                                     lineas=sorted({n.linea for n in notas if getattr(n, "linea", 0)})))

    # ----- comprobaciones

    def paralelas(self):
        externas = [v for v in self.voces if v.externa]
        for i, a in enumerate(externas):
            for b in externas[i + 1:]:
                casos = []
                tiempos = sorted(set(a.ts) | set(b.ts))
                for t1, t2 in zip(tiempos, tiempos[1:]):
                    x1, y1, x2, y2 = a.en(t1), b.en(t1), a.en(t2), b.en(t2)
                    if None in (x1, y1, x2, y2) or x1 is x2 or y1 is y2:
                        continue
                    if a.siguiente(x1) is not x2 or b.siguiente(y1) is not y2:
                        continue                       # hay silencio o salto de nota entre medias
                    dx, dy = x2.midi - x1.midi, y2.midi - y1.midi
                    if dx == 0 or dy == 0 or (dx > 0) != (dy > 0):
                        continue
                    if dx % 12 == 0 and dy % 12 == 0:
                        continue                       # cambio de octava de las dos: no es movimiento
                    i1, i2 = abs(x1.midi - y1.midi) % 12, abs(x2.midi - y2.midi) % 12
                    if i1 == i2 and i1 in (0, 7):
                        casos.append((x1, y1, x2, y2, i1))
                self._informar_paralelas(a, b, casos)
                self._informar_paralelas(a, b, self.paralelas_por_pulso(a, b), por_pulso=True)

    def pulsos(self) -> list[float]:
        """Los inicios de pulso (la `unidad_tempo` del plan) de toda la obra."""
        res = []
        for c in self.compases:
            n = max(1, round(self.largo[c] / self.unidad))
            res += [self.inicio[c] + j * self.unidad for j in range(n)]
        return res

    def paralelas_por_pulso(self, a: Voz, b: Voz, paso: bool = True, max_entre: int = MAX_ENTRE_PULSOS) -> list:
        """5.as y 8.as de pulso a pulso que una nota de paso esconde a `paralelas` (16-12-2026, lento-chelo m27
        c. 34: Si3/Si2 → (La3) → Si♭3/Si♭2). Las dos voces atacan en los dos pulsos seguidos, en el mismo
        sentido, y forman la misma 5.ª u 8.ª; entre medias, a lo sumo `max_entre` notas en cada voz (al menos
        una en alguna: si no, ya lo ve `paralelas`), sin silencios y, con `paso`, cada una por grado (1–2
        semitonos) desde la nota del pulso o hacia la siguiente: nota de paso, bordadura o escapada, no un
        arpegio. Calibrado con el corpus: `docs/investigacion/fricciones-analizador.md`."""
        casos = []
        pulsos = self.pulsos()
        for t1, t2 in zip(pulsos, pulsos[1:]):
            x1, y1, x2, y2 = a.en(t1), b.en(t1), a.en(t2), b.en(t2)
            if None in (x1, y1, x2, y2) or x1 is x2 or y1 is y2:
                continue
            if any(abs(z.t - t) > EPS for z, t in ((x1, t1), (y1, t1), (x2, t2), (y2, t2))):
                continue                               # los cuatro, atacados en el pulso
            entre_a, entre_b = a.tramos[x1.i + 1:x2.i], b.tramos[y1.i + 1:y2.i]
            if not (entre_a or entre_b) or len(entre_a) > max_entre or len(entre_b) > max_entre:
                continue
            seguidas = True
            for v, ini, entre, fin in ((a, x1, entre_a, x2), (b, y1, entre_b, y2)):
                cadena = [ini] + entre + [fin]
                if any(p.fin < q.t - EPS for p, q in zip(cadena, cadena[1:])):
                    seguidas = False                   # hay un silencio entre medias
                if paso and any(not (1 <= abs(z.midi - p.midi) <= 2 or 1 <= abs(q.midi - z.midi) <= 2)
                                for p, z, q in zip(cadena, cadena[1:], cadena[2:])):
                    seguidas = False                   # salto entre medias: arpegio, no nota de paso
            if not seguidas:
                continue
            dx, dy = x2.midi - x1.midi, y2.midi - y1.midi
            if dx == 0 or dy == 0 or (dx > 0) != (dy > 0) or (dx % 12 == 0 and dy % 12 == 0):
                continue
            i1, i2 = abs(x1.midi - y1.midi) % 12, abs(x2.midi - y2.midi) % 12
            if i1 != i2 or i1 not in (0, 7):
                continue
            # Si entre medias las dos voces siguen a la misma 5.ª u 8.ª, es una duplicación que se mueve junta
            # (la ve ya `paralelas`, nota a nota) o una reiteración: no hay una paralela escondida.
            if any(p is not None and q is not None and abs(p.midi - q.midi) % 12 == i1
                   for p, q in ((a.en(z.t), b.en(z.t)) for z in entre_a + entre_b)):
                continue
            casos.append((x1, y1, x2, y2, i1))
        return casos

    def _informar_paralelas(self, a: Voz, b: Voz, casos, por_pulso: bool = False):
        grupos: list[list] = []
        for caso in casos:
            if grupos and caso[0] is grupos[-1][-1][2]:
                grupos[-1].append(caso)        # encadenadas: la llegada de una es la salida de la otra
            else:
                grupos.append([caso])
        for g in grupos:
            x1, y1, x2, y2, iv = g[0]
            unisono = x1.midi == y1.midi
            tipo, gen = ("5.as", "as") if iv == 7 else (("unísonos", "os") if unisono else ("8.as", "as"))
            ejemplo = f"{es(x1.nota.nombre)}/{es(y1.nota.nombre)} → {es(x2.nota.nombre)}/{es(y2.nota.nombre)}"
            compases = [x1.nota.compas] + [c[2].nota.compas for c in g]
            cuantas = f"{len(g) + 1} {tipo} seguid{gen}" if len(g) > 1 else f"{tipo} paralel{gen}"
            donde = (f"{x1.nota.compas}" if x1.nota.compas == x2.nota.compas
                     else f"{x1.nota.compas}→{x2.nota.compas}")
            extra = (" de pulso a pulso, con una nota de paso entre medias (se oyen igual)" if por_pulso else "")
            self.aviso("paralelas", f"{cuantas} entre {a.nombre} y {b.nombre}{extra}: {ejemplo} "
                       f"(c. {donde}).", compases,
                       [x1.nota, x2.nota, y1.nota, y2.nota])

    def armonia(self):
        if not self.segmentos:
            return
        coinciden = n_figuras = 0
        for s in self.segmentos:
            a = s.acorde
            etiqueta = f"c. {s.compas} ({a.cifrado}, {NOMBRE_CLASE[s.ton.tonica]} {'mayor' if s.ton.mayor else 'menor'})"
            fallo = False
            bajo = self.bajo.en(s.t) if self.bajo else None
            if bajo is not None and bajo.midi % 12 != a.bajo:
                self.aviso("armonía", f"{etiqueta}: el bajo da {es(bajo.nota.nombre)} y el plan pide "
                           f"{NOMBRE_CLASE[a.bajo]}.", [s.compas], [bajo.nota])
                fallo = True
            primer = _sonando(self.partes, s.t, min(s.fin, s.t + self.unidad))
            todo = _sonando(self.partes, s.t, s.fin)
            # Las notas de paso y las bordaduras cortas que van por grado a una nota del acorde en su pulso son
            # figura, no notas ajenas (`figura`, calibrada con el corpus).
            figuras = {id(n) for n in primer if n.midi % 12 not in a.clases and self.figura(n)}
            n_figuras += len(figuras)
            reales = [n for n in primer if id(n) not in figuras]
            ajenas = sorted({n.midi % 12 for n in reales} - a.clases)
            if len(ajenas) >= 2:
                nombres = sorted({es(n.nombre) for n in reales if n.midi % 12 in ajenas})
                self.aviso("armonía", f"{etiqueta}: en el 1.er tiempo suenan notas ajenas al acorde "
                           f"({', '.join(nombres)}); el plan pide {'–'.join(a.notas)}.", [s.compas],
                           [n for n in reales if n.midi % 12 in ajenas])
                fallo = True
            if not a.especial and not self.anacrusa_sin_acorde(s):
                terceras = {(a.fundamental + 3) % 12, (a.fundamental + 4) % 12} & a.clases
                if todo and not terceras & {n.midi % 12 for n in todo}:
                    suenan = "–".join(sorted({NOMBRE_CLASE[n.midi % 12] for n in todo}))
                    self.aviso("armonía", f"{etiqueta}: falta la 3.ª del acorde "
                               f"({'/'.join(NOMBRE_CLASE[x] for x in terceras)}); suena {suenan}.",
                               [s.compas], todo[:1])
                    fallo = True
            if a.sensible is not None:
                self._sensible_duplicada(s, primer, etiqueta)
            self._nota_de_resolucion(s, etiqueta)
            coinciden += not fallo
        self.tablas.append(
            f"## Armonía frente al plan\n\n{coinciden} de {len(self.segmentos)} acordes planificados "
            f"coinciden con lo escrito (bajo, 3.ª y sin dos o más notas ajenas en el 1.er tiempo)."
            + (f" No cuentan como ajenas {n_figuras} notas de paso o bordaduras cortas (≤ ½ pulso) que van por grado "
               f"a una nota del acorde en su pulso: es la figura que escriben los maestros "
               f"(`docs/investigacion/fricciones-analizador-2.md` §5)." if n_figuras else "") + "\n")
        self._resoluciones()

    def anacrusa_sin_acorde(self, s) -> bool:
        """El segmento es la anacrusa (lo que suena antes del primer compás entero) y en ella toca un solo
        pentagrama: un impulso melódico sin acorde, como en casi todas las danzas con anacrusa. No se le pide el
        acorde completo del plan (la 3.ª, la 7.ª o la sensible)."""
        if self.inicio.get(s.compas, 0.0) >= self.t_min - EPS:
            return False
        return len({n.pentagrama for n in _sonando(self.partes, s.t, s.fin)}) < 2

    def figura(self, n) -> bool:
        """Nota de paso o bordadura (acentuada o no): corta (≤ ½ pulso), sola en su pentagrama en su ataque, y la
        siguiente nota de su pentagrama, sin silencio entre medias y no más tarde que el ataque del pulso siguiente,
        está a 1–2 semitonos y es del acorde del plan en ese instante. Es la figura de los maestros (el giro de la
        tarantela, las semicorcheas de paso del estribillo rápido): en el corpus, 66 de 94 maestros rápidos y 35 de
        74 lentos ponen alguna acentuada (`herramientas/calibrar_figura.py`; fricciones-analizador-2.md §5).
        Quien la llama decide que la nota es ajena al acorde; esto solo dice si es figura."""
        if n.dur > self.unidad / 2 + EPS:
            return False
        if not hasattr(self, "_por_pent"):
            self._por_pent = {}
            for p in self.partes:
                ns = sorted(p.notas, key=lambda x: (x.t, x.midi))
                self._por_pent[p.pentagrama] = (ns, [x.t for x in ns])
        ns, ts = self._por_pent.get(n.pentagrama, ([], []))
        i0, i1 = bisect_left(ts, n.t - EPS), bisect_right(ts, n.t + EPS)
        if i1 - i0 > 1 or i1 >= len(ns):
            return False                                   # un acorde (no una línea), o la última nota
        t2 = ns[i1].t
        c = self.compas_de(n.t)
        rel = (n.t - self.inicio[c]) / self.unidad
        fin_pulso = self.inicio[c] + (int(rel + 1e-4) + 1) * self.unidad
        if t2 > n.fin + EPS or t2 > fin_pulso + EPS:
            return False                                   # silencio entre medias, o resuelve fuera de su pulso
        segs = [x for x in self.segmentos if x.t - EPS <= t2 < x.fin - EPS]
        if not segs:
            return False
        clases = segs[0].acorde.clases
        return any(1 <= abs(y.midi - n.midi) <= 2 and y.midi % 12 in clases
                   for y in ns[i1:bisect_right(ts, t2 + EPS)])

    def _nota_de_resolucion(self, s: Segmento, etiqueta: str):
        """`armonia.md` §7: mientras suena una apoyatura, ninguna otra voz toca su resolución
        (salvo que la resolución sea el bajo, como en el 9–8)."""
        bajo = self.bajo.en(s.t) if self.bajo else None
        for v in self.voces:
            if v is self.bajo:
                continue
            x = v.en(s.t)
            if x is None or abs(x.t - s.t) > EPS or x.midi % 12 in s.acorde.clases:
                continue
            y = v.siguiente(x)
            if y is None or y.t > s.fin - EPS or not 1 <= abs(y.midi - x.midi) <= 2:
                continue
            r = y.midi % 12
            if r not in s.acorde.clases or (bajo is not None and bajo.midi % 12 == r):
                continue
            choques = [n for n in _sonando(self.partes, x.t, y.t)
                       if n.midi % 12 == r and n is not y.nota]
            if choques:
                donde = ", ".join(sorted({es(n.nombre) for n in choques}))
                self.aviso("apoyatura", f"{etiqueta}: la apoyatura {es(x.nota.nombre)} ({v.nombre}) "
                           f"suena a la vez que su nota de resolución ({donde}) en otra voz.",
                           [s.compas], [x.nota] + choques)

    def _sensible_duplicada(self, s: Segmento, primer, etiqueta: str):
        por_parte: dict[str, set[int]] = defaultdict(set)
        for n in primer:
            if n.midi % 12 == s.acorde.sensible:
                por_parte[n.pentagrama].add(n.midi)
        voces = 0
        for alturas in por_parte.values():
            al = sorted(alturas)
            # Un bajo doblado a la octava en la misma mano cuenta como una sola voz.
            voces += 1 if len(al) == 2 and al[1] - al[0] == 12 else len(al)
        if voces >= 2:
            ns = [n for n in primer if n.midi % 12 == s.acorde.sensible]
            nombres = ", ".join(sorted({es(n.nombre) for n in ns}))
            self.aviso("sensible", f"{etiqueta}: sensible duplicada ({nombres}).", [s.compas], ns)

    def _resoluciones(self):
        externas = [v for v in self.voces if v.externa]
        # Tramos seguidos del mismo acorde («%») forman uno solo.
        unidos: list[Segmento] = []
        for s in self.segmentos:
            if unidos and s.acorde is unidos[-1].acorde and abs(s.t - unidos[-1].fin) < EPS:
                u = unidos[-1]
                unidos[-1] = Segmento(u.compas, u.t, s.fin, u.cifrado, u.acorde, u.ton)
            else:
                unidos.append(s)
        for s, sig in zip(unidos, unidos[1:]):
            a, b = s.acorde, sig.acorde
            if a.especial or abs(sig.t - s.fin) > EPS or a is b:
                continue
            for v in externas:
                x = v.antes_de(sig.t)
                if x is None or x.fin <= s.t + EPS:      # puede venir preparada del acorde anterior
                    continue
                y = v.siguiente(x)
                if y is None or y.t > sig.fin + EPS:
                    continue
                d = y.midi - x.midi
                pc = x.midi % 12
                cs = f"{s.compas}" if s.compas == sig.compas else f"{s.compas}→{sig.compas}"
                trans = f"c. {cs} ({s.cifrado} → {sig.cifrado})"
                if a.sensible is not None and pc == a.sensible and b.sensible != a.sensible:
                    bajo_lamento = v is self.bajo and d in (-1, -2)
                    if d not in (0, 1) and d % 12 != 0 and not bajo_lamento:   # cambio de octava: se mantiene
                        self.aviso("sensible", f"{trans}: la sensible {es(x.nota.nombre)} ({v.nombre}) "
                                   f"va a {es(y.nota.nombre)} en vez de subir por semitono.",
                                   [s.compas, sig.compas], [x.nota, y.nota])
                if a.septima is not None and pc == a.septima and b.septima != a.septima:
                    if d not in (0, -1, -2) and d % 12 != 0 and not cadencia_torcida(self.plan, s, sig, d, y.midi):
                        self.aviso("séptima", f"{trans}: la 7.ª {es(x.nota.nombre)} ({v.nombre}) "
                                   f"va a {es(y.nota.nombre)} en vez de bajar por grado.",
                                   [s.compas, sig.compas], [x.nota, y.nota])

    def tension(self):
        if not self.compases:
            return
        # Dinámica vigente por flujo (cada pentagrama o contexto Dynamics).
        dinamicas = sorted((e.t, e.pentagrama, DINAMICAS[e.valores[0]]) for e in self.eventos
                           if e.tipo == "dinamica" and e.valores and e.valores[0] in DINAMICAS)
        notas = [n for p in self.partes for n in p.notas]
        crudo = []
        for c in self.compases:
            medio = self.inicio[c] + self.largo[c] / 2
            vig: dict[str, int] = {}
            for t, flujo, v in dinamicas:
                if t > medio + EPS:
                    break
                vig[flujo] = v
            ns = [n for n in notas if n.compas == c]
            pulsos = max(self.largo[c] / self.unidad, 1)
            crudo.append((statistics.mean(vig.values()) if vig else 4,
                          len(ns) / pulsos, max((n.midi for n in ns), default=None)))
        regs = [r for _, _, r in crudo if r is not None]
        reg_min = min(regs, default=0)

        def norm(vals):
            lo, hi = min(vals), max(vals)
            return [0.5 if hi == lo else (v - lo) / (hi - lo) for v in vals]

        dyn = norm([d for d, _, _ in crudo])
        den = norm([x for _, x, _ in crudo])
        reg = norm([r if r is not None else reg_min for _, _, r in crudo])
        indice = [10 * (a + b + c) / 3 for a, b, c in zip(dyn, den, reg)]
        suave = [statistics.mean(indice[max(0, i - 1): i + 2]) for i in range(len(indice))]
        por_compas = dict(zip(self.compases, suave))

        filas, plan_t, medido = [], [], []
        for s in self.secciones:
            if "tension" not in s:
                continue
            vals = [por_compas[c] for c in range(int(s["inicio"]), int(s["fin"]) + 1) if c in por_compas]
            if not vals:
                continue
            m = statistics.mean(vals)
            plan_t.append(float(s["tension"]))
            medido.append(m)
            filas.append(f"| {s.get('id', '?')} | c. {s['inicio']}–{s['fin']} | {s['tension']} | {m:.1f} |")
        tabla = ["## Curva de tensión", "",
                 "Índice medido por compás (0–10): media de dinámica, densidad de ataques y nota más "
                 "aguda, normalizadas en la obra y suavizadas en 3 compases. No mide la disonancia.", ""]
        if filas:
            tabla += ["| Sección | Compases | Tensión del plan | Índice medido |", "|---|---|---:|---:|"] + filas
        r = None
        if len(plan_t) >= 3 and len(set(plan_t)) > 1 and len(set(round(x, 6) for x in medido)) > 1:
            r = statistics.correlation(plan_t, medido)
            tabla += ["", f"Correlación con la curva del plan: **{r:.2f}** (umbral {UMBRAL_CORRELACION})."]
            if r < UMBRAL_CORRELACION:
                self.aviso("tensión", f"La tensión medida se parece poco a la planificada "
                           f"(correlación {r:.2f} < {UMBRAL_CORRELACION}): revisa la dinámica, la "
                           f"densidad y el registro de las secciones (tabla «Curva de tensión»).", [])
        cima = max(por_compas, key=por_compas.get)
        tabla += ["", f"Compás más tenso medido: **c. {cima}**."]
        climax = self.plan.get("climax", {}).get("compas")
        if climax:
            tol = max(2, round(0.05 * len(self.compases)))
            tabla[-1] += f" Clímax del plan: c. {climax}."
            if abs(cima - int(climax)) > tol:
                self.aviso("tensión", f"El punto más tenso medido está en el c. {cima} y el plan pone "
                           f"el clímax en el c. {climax}.", [cima, int(climax)])
        self.tablas.append("\n".join(tabla) + "\n")

    def melodia(self):
        lineas = self._lineas_melodia()
        if not lineas:
            return
        # Culminante único por instrumento melódico.
        for v in self.voces:
            if v is self.bajo or v.nombre == "la voz superior del piano" or not v.tramos:
                continue
            tope = max(x.midi for x in v.tramos)
            cs = sorted({x.nota.compas for x in v.tramos if x.midi == tope})
            grupos = [[cs[0]]]
            for c in cs[1:]:
                (grupos[-1].append(c) if c - grupos[-1][-1] <= 1 else grupos.append([c]))
            if len(grupos) > 1:
                nombre = es(next(x for x in v.tramos if x.midi == tope).nota.nombre)
                self.aviso("melodía", f"{v.nombre}: la nota más aguda ({nombre}) aparece en "
                           f"{len(grupos)} lugares (c. {', '.join(_rango(g) for g in grupos)}): el "
                           f"culminante no es único.", cs)
        # Repetición rítmica y literal de la melodía, compás a compás.
        firmas, completas = {}, {}
        for c, tramos in lineas.items():
            if not tramos or self.inicio[c] < self.t_min - EPS:
                continue                       # la anacrusa no es un compás entero: no tiene «ritmo de compás»
            t0 = self.inicio[c]
            firmas[c] = tuple((round((x.t - t0) / 0.25, 3), round((min(x.fin, t0 + self.largo[c]) - x.t) / 0.25, 3))
                              for x in tramos)
            completas[c] = (firmas[c], tuple(x.midi for x in tramos))
        if len(firmas) >= 8:
            self._molde_ritmico(firmas)
        # (Retirado el 15-12-2026: el aviso `[ritmo]` de «compases de la melodía que repiten literalmente
        # uno anterior», con umbral del 20 %, castigaba lo que hace el maestro: con el corpus corregido, la
        # mitad de los compases del maestro repiten literal. Lo que se avisa ahora es lo contrario: el tema
        # que no vuelve como él mismo (`[regreso literal]`, analisis_economia) y la melodía que repite con el
        # acompañamiento cambiado (`[repetición rearmonizada]`, analisis_bajo). docs/investigacion/calibracion-bajo.md.)

    def _molde_ritmico(self, firmas: dict[int, tuple]):
        """Variedad rítmica de la melodía, compás a compás: avisa si un solo ritmo, o los tres
        más frecuentes, cubren demasiados compases."""
        cuenta = Counter(firmas.values())
        total = len(firmas)
        comun, n = cuenta.most_common(1)[0]
        top3 = cuenta.most_common(3)
        cubre1, cubre3 = n / total, sum(k for _, k in top3) / total
        if cubre1 > UMBRAL_RITMO_UNO or cubre3 > UMBRAL_RITMO_TRES:
            ritmos = "; ".join(f"{self._describir_ritmo(f)} ({k})" for f, k in top3)
            cs = [c for c, f in firmas.items() if f == comun]
            self.aviso("ritmo", f"Poca variedad rítmica en la melodía: {len(cuenta)} ritmos de compás "
                       f"distintos en {total} compases. El más frecuente cubre el {100 * cubre1:.0f} % "
                       f"(umbral {100 * UMBRAL_RITMO_UNO:.0f} %) y los tres más frecuentes el "
                       f"{100 * cubre3:.0f} % (umbral {100 * UMBRAL_RITMO_TRES:.0f} %): {ritmos}.", cs)

    def _lineas_melodia(self) -> dict[int, list[Tramo]]:
        """Tramos de la melodía por compás, según el campo `melodia` de cada sección."""
        por_nombre = {v.nombre: v for v in self.voces}
        melodicas = [v for v in self.voces if v is not self.bajo and v.nombre != "la voz superior del piano"]
        piano_sup = por_nombre.get("la voz superior del piano")
        defecto = melodicas[0] if melodicas else piano_sup
        if defecto is None:
            return {}
        quien: dict[int, Voz] = {}
        for s in self.secciones:
            m = str(s.get("melodia", "")).lower()
            v = piano_sup if m.startswith("piano") else next(
                (x for x in melodicas if m and m in x.nombre.lower()), None)
            if v is None and m:
                v = next((x for p in self.partes for x in melodicas
                          if p.instrumento and p.instrumento in m and x.nombre == p.etiqueta), None)
            for c in range(int(s["inicio"]), int(s["fin"]) + 1):
                quien[c] = v or defecto
        res: dict[int, list[Tramo]] = {}
        for c in self.compases:
            v = quien.get(c, defecto)
            t0, t1 = self.inicio[c], self.inicio[c] + self.largo[c]
            res[c] = [x for x in v.tramos if t0 - EPS <= x.t < t1 - EPS]
        return res

    @staticmethod
    def _describir_ritmo(firma) -> str:
        partes, pos = [], 0.0
        for inicio, dur in firma:
            if inicio > pos + 1e-3:
                partes.append(f"silencio {_negras((inicio - pos) / 4)}")
            partes.append(_negras(dur / 4))
            pos = inicio + dur
        return " + ".join(partes) + " negras"

    def variedad(self):
        cambios = defaultdict(int)
        for e in self.eventos:
            if e.tipo in ("dinamica", "cresc", "decresc") and (e.tipo == "dinamica" or e.valores[:1] == ["-1"]):
                cambios[e.compas] += 1
        for s in self.secciones:
            ini, fin = int(s["inicio"]), int(s["fin"])
            if fin - ini >= 3 and not any(cambios[c] for c in range(ini, fin + 1)):
                self.aviso("variedad", f"Sección {s.get('id', '?')} (c. {ini}–{fin}): ningún cambio de "
                           f"dinámica ni regulador.", list(range(ini, fin + 1)))

    # ----- todo

    def ejecutar(self) -> tuple[list, list[str]]:
        self.paralelas()
        self.armonia()
        self.melodia()
        self.variedad()
        self.tension()
        from herramientas import analisis_oficio   # H9: comprobaciones de oficio
        analisis_oficio.comprobar(self)
        from herramientas import analisis_escritura   # m25: errores de escritura que ve el juez G1
        analisis_escritura.comprobar(self)
        return self._aplicar_licencias(), self.tablas

    def _aplicar_licencias(self) -> list:
        """Un aviso no se cuenta si todos sus compases tienen una licencia que lo cubre (`licencia_cubre`):
        la que nombra su comprobación (`aviso = "sensible"`, o `[sensible]` en la regla) solo tapa esa; la que
        no nombra ninguna sigue tapando todo el compás, y el informe lo anota."""
        conocidas = COMPROBACIONES | {h.comprobacion.lower() for h in self.hallazgos}
        licencias = []                    # (compás, comprobaciones o None, licencia)
        for l in self.plan.get("licencias", []):
            if "compas" in l:
                licencias.append((int(l["compas"]), comprobaciones_licencia(l, conocidas), l))
        quedan, cubiertos = [], []
        from herramientas.analisis_escritura import NO_LICENCIABLES
        for h in self.hallazgos:
            if h.comprobacion in NO_LICENCIABLES or not h.compases:   # errores de escritura y avisos de toda la
                quedan.append(h)                                    # obra: se corrigen, no se licencian
                continue
            if all(any(cl == c and licencia_cubre(qs, h) for cl, qs, _ in licencias) for c in set(h.compases)):
                cubiertos.append(h)
            else:
                quedan.append(h)
        if not licencias:
            return quedan
        lineas = ["## Licencias", ""]
        todas = sorted({c for c, _, _ in licencias})
        lineas.append(f"{len(cubiertos)} aviso(s) musical(es) cubiertos por una licencia del plan "
                      f"(c. {', '.join(map(str, todas))}); no se cuentan."
                      + (" Cubiertos: " + "; ".join(f"[{h.comprobacion}] c. {_rango(h.compases)}" for h in cubiertos)
                         + "." if cubiertos else ""))
        sin = sorted({c for c, qs, _ in licencias if qs is None})
        if sin:
            lineas += ["", f"- **Licencia sin comprobación: silencia todo el compás** (c. {', '.join(map(str, sin))}). "
                       f"Nombra el aviso que licencia: `aviso = \"armonía\"` (el nombre entre corchetes del informe), "
                       f"o `[armonía]` en la regla."]
        raras = sorted({(c, q) for c, qs, _ in licencias for q in (qs or ()) if not _nombre_conocido(q, conocidas)})
        if raras:
            lineas += ["", "- Licencias que nombran una comprobación que el analizador no tiene (no silencian nada): "
                       + "; ".join(f"c. {c} «{q}»" for c, q in raras) + "."]
        self.tablas.insert(0, "\n".join(lineas) + "\n")
        return quedan


# --------------------------------------------------------------------------- licencias

# Las comprobaciones (el nombre entre corchetes del informe) que una licencia del plan puede nombrar: las de
# este módulo, `analisis_oficio`, `analisis_bajo`, `analisis_global`, `analisis_gramatica`, `analisis_forma`,
# `analisis_economia`, `analisis_piano`, `analisis_voz_interior` y `analisis_escritura`. A las que aparecen en el
# informe se suman en cada análisis las de sus hallazgos, por si se añade una nueva y no se apunta aquí.
COMPROBACIONES = frozenset({
    "paralelas", "armonía", "sensible", "séptima", "apoyatura", "tensión", "melodía", "ritmo", "variedad",
    "acompañamiento", "bajo", "regreso", "duplicación", "registro", "registro relativo", "catálogo", "escalera",
    "clímax", "cima reservada", "fórmulas", "cadencias", "línea larga", "piano socio", "ideas por minuto", "tempo",
    "bajo inquieto", "bajo clavado", "bajo saltarín", "plantilla de bajo", "repetición rearmonizada",
    "cadencia de fórmula", "sin apoyaturas", "diatonismo plano", "cromatismo de catálogo", "piano cambiante",
    "salto de manual", "forma", "forma de catálogo", "un solo ritmo", "reexposición nueva", "regreso literal",
    "piano sin voz interior", "choque de manos", "grave cerrado", "disonancia suelta",
})


def _nombre_conocido(nombre: str, conocidas) -> bool:
    """«sensible» o «sensible duplicada» (la comprobación y una palabra de su mensaje)."""
    return any(nombre == c or nombre.startswith(c + " ") for c in conocidas)


def comprobaciones_licencia(licencia: dict, conocidas=COMPROBACIONES) -> frozenset[str] | None:
    """Las comprobaciones que licencia una `[[licencias]]` del plan, o None si no nombra ninguna (entonces
    vale para todo su compás, como antes del 16-12-2026).

    - `aviso = "sensible duplicada"` o `aviso = ["armonía", "séptima"]` (con o sin corchetes): solo esas.
      Un nombre puede llevar detrás palabras de su mensaje: «sensible duplicada» licencia los `[sensible]`
      que dicen «duplicada», no los de la sensible que no sube.
    - Sin `aviso`, los nombres entre corchetes de la `regla` que son comprobaciones del analizador
      («[armonía]/[séptima] notas de paso»), o el nombre con que empieza la regla, seguido de «:», «(», «;»,
      «,» o «/», o la regla entera («armonía: notas ajenas…», «repetición rearmonizada (rep.inmediata)»).
    """
    campo = licencia.get("aviso", licencia.get("avisos"))
    if campo:
        valores = [campo] if isinstance(campo, str) else list(campo)
        res = set()
        for v in valores:
            v = str(v).strip().lower()
            entre = re.findall(r"\[([^\]]+)\]", v)
            res |= {x.strip() for x in (entre or [v]) if x.strip()}
        return frozenset(res) or None
    regla = str(licencia.get("regla", "")).strip().lower()
    entre = {x.strip() for x in re.findall(r"\[([^\]]+)\]", regla)}
    entre = {x for x in entre if _nombre_conocido(x, conocidas)}
    if entre:
        return frozenset(entre)
    for c in sorted(conocidas, key=len, reverse=True):
        if regla == c or re.match(re.escape(c) + r"\s*[:(;,/]", regla):
            return frozenset({c})
    return None


def licencia_cubre(comprobaciones: frozenset[str] | None, h) -> bool:
    """¿Cubre la licencia el hallazgo `h`? Sin comprobaciones, cualquiera de su compás."""
    if comprobaciones is None:
        return True
    c = h.comprobacion.lower()
    for q in comprobaciones:
        if q == c or (q.startswith(c + " ") and q[len(c) + 1:] in h.mensaje.lower()):
            return True
    return False


def comprobar_musica(partes, eventos, plan: dict | None, Hallazgo, ly=None) -> tuple[list, list[str]]:
    a = Analisis(partes, eventos, plan, Hallazgo)
    a.ly = ly             # la partitura: `analisis_economia` cuenta en ella las marcas de metrónomo visibles
    return a.ejecutar()
