"""Avisos de economía y repetición de la obra entera (`references/obra-completa.md` §2, §4 y §12.1).

Salen de la anatomía del corpus (`docs/investigacion/anatomia-obras-redondas-corpus.md`): las obras
reales repiten literal y estrenan poco; las nuestras de H9 varían cada regreso, estrenan una idea
cada 20–25 s y llenan de novedades el tramo del 60 al 80 %. Todas son **avisos**, como los de H5 y
H9, y los umbrales salen del corpus (`docs/investigacion/calibracion-h9.md`, «Economía y
repetición»; `python -m herramientas.calibrar_economia`).

- `[regreso literal]`: ningún regreso literal de ≥ 8 compases en el mismo instrumento **y** el tema
  ocupa < 20 % de la obra. La parte literal de los regresos del tema se mide, pero no avisa (ver
  `regreso_literal_falla`: cada condición sola salta en muchas obras reales).
- `[ideas por minuto]`: más de 2 ideas nuevas por minuto, **solo si además falla el regreso
  literal**. Con plan, una idea es un bloque del plan (las secciones seguidas de la misma letra se
  juntan: A1 + A2 = A) que no es regreso de otro; sin plan, una tirada de compases nuevos.
- `[reexposición nueva]`: demasiados compases nuevos en el tramo del 60 al 80 % de la obra.
- `[tempo]`: más de 6 marcas de metrónomo, un tempo base que no ocupa el 75 % del tiempo, una
  aceleración de más del 15 % sobre él o un máximo por encima de 144 pulsos por minuto (♩ ≈ 144 en
  2/4, ♩. ≈ 144 en 6/8; el techo sale de la escucha de la Csárdás, no del corpus).
- **Medida de la repetición** (tabla, sin aviso): % de compases literales, variados y nuevos, y
  cuántos compases dura de media la figura del piano.

**Clase de cada compás de la melodía** (la de `anatomia.py`): *literal* (alturas y ritmo de un
compás anterior), *transportada* (intervalos y ritmo), *variada* (ritmo y contorno, o alturas
parecidas en ≥ 75 %), *nueva* (lo demás; también la que solo repite el ritmo) o *silencio*.
La melodía es la nota más aguda del instrumento que la lleva: con plan, el de `secciones[].melodia`
(el piano cuando la sección lo dice); sin plan, el solista (o `mel`).

No depende de `docs/` ni de `perfil_estilo.py`: la lógica de `anatomia.py` está copiada aquí.
"""
from __future__ import annotations

import re
import statistics
from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path

EPS = 1e-6
Q = 96                       # cuantización: 1/96 de redonda
LARGO_TEMA = 8               # compases del tema que se buscan en la obra (como en anatomia.py)
MIN_COMPASES = 24            # por debajo, la obra es de un solo tramo y no se mira la repetición
TOLERANCIA_BASE = 0.10       # ± sobre el tempo base que aún es «el mismo tempo» (rubato)
AGOGICA = 2                  # compases: un cambio de tempo más breve (rit., calderón) es agógica, no una zona

# Umbrales (calibración: docs/investigacion/calibracion-h9.md, «Economía y repetición»).
UMBRALES = {
    "tirada_literal": 8,     # compases del regreso literal más largo…
    "tema_pct": 20.0,        # …o % de la obra que ocupan el tema y sus regresos: avisa si fallan los dos
    "tema_literal": 50.0,    # % de los regresos del tema que son literales: solo informa (no separa)
    "ideas_min": 2.0,        # ideas nuevas por minuto (solo si falla el regreso literal)
    "reexpo_nueva": 25.0,    # % máximo de compases nuevos en el tramo del 60 al 80 % (antes, en todo carácter; ahora
                             # REEXPO_NUEVA por casilla: con 25 saltaba en el 35 % de los maestros lentos)
    "marcas": 6,             # marcas de metrónomo (visibles) en toda la obra
    "base_pct": 75.0,        # % mínimo del tiempo en el tempo base (± TOLERANCIA_BASE)
    "aceleracion": 15.0,     # % máximo del tempo más rápido sobre el base
    "techo_pulso": 144.0,    # pulsos por minuto (♩ en 2/4, ♩. en 6/8); escucha de la Csárdás
}


# [reexposición nueva] por carácter (15-12-2026): P90 de los maestros de la casilla; en la familia «canto» lenta,
# P95 (el P90 deja el 14 %). docs/investigacion/calibracion-caracter.md (`calibrar_caracter.py`).
REEXPO_NUEVA = {"lento": 49.0, "lento-canto": 61.0, "rapido": 32.0}


def reexpo_umbral(a) -> float:
    from herramientas import analisis_global as gl
    car = gl.caracter(gl.negras_por_minuto(a, None)[1])
    return REEXPO_NUEVA[gl.casilla(a, car)]


@dataclass
class N:
    t: float
    dur: float
    midi: int

    @property
    def fin(self) -> float:
        return self.t + self.dur


# --------------------------------------------------------------------------- notas y líneas

def notas_ligadas(a) -> dict[str, list[N]]:
    """Notas de cada pentagrama con las ligaduras (`~`) unidas: el extractor emite cada nota."""
    ligas: dict[str, set] = defaultdict(set)
    for e in a.eventos:
        if e.tipo == "liga":
            ligas[e.pentagrama].add(round(e.t, 5))
    res: dict[str, list[N]] = {}
    for p in a.partes:
        notas = sorted((N(n.t, n.dur, n.midi) for n in p.notas), key=lambda n: (n.t, n.midi))
        por_inicio: dict[float, list[N]] = defaultdict(list)
        for n in notas:
            por_inicio[round(n.t, 5)].append(n)
        quitar: set[int] = set()
        for n in notas:
            if id(n) in quitar:
                continue
            actual = n
            while round(actual.t, 5) in ligas[p.pentagrama]:
                sig = [m for m in por_inicio.get(round(actual.fin, 5), []) if m.midi == n.midi and id(m) not in quitar]
                if not sig:
                    break
                quitar.add(id(sig[0]))
                n.dur = sig[0].fin - n.t
                actual = sig[0]
        res[p.pentagrama] = [n for n in notas if id(n) not in quitar]
    return res


def linea(notas: list[N]) -> list[N]:
    """Línea monofónica: la nota más aguda de cada ataque, cortada en el ataque siguiente."""
    por_t: dict[float, list[N]] = defaultdict(list)
    for n in notas:
        por_t[round(n.t, 5)].append(n)
    res = []
    for t in sorted(por_t):
        n = max(por_t[t], key=lambda x: x.midi)
        res.append(N(n.t, n.dur, n.midi))
    for x, y in zip(res, res[1:]):
        if x.fin > y.t + EPS:
            x.dur = y.t - x.t
    return res


def _rango(cs) -> str:
    from herramientas.analisis_global import _rango as r
    return r(cs)


def _pulso_redondas(texto) -> float:
    u = str(texto or "4").strip()
    base = 1 / int(u.rstrip("."))
    return base * (1.5 if u.endswith(".") else 1)


# --------------------------------------------------------------------------- medida

class Economia:
    """Las medidas de economía y repetición de una obra (con plan o sin él).

    `mel`: pentagramas del solista (sin plan: la melodía); `minutos`: la duración (si no, la de
    los tempos de la partitura); `tempo_negra`: el tempo de referencia del corpus, que fija la
    escala del techo; `pulso`: el pulso sentido («4», «4.», «2»…); `ly`: la partitura, para contar
    las marcas de metrónomo visibles (sin `\\tempoOculto`)."""

    def __init__(self, a, mel: list[str] | None = None, minutos: float | None = None,
                 tempo_negra: float | None = None, pulso: str | None = None, ly: Path | None = None,
                 usar_plan: bool = True):
        self.a = a
        self.cs = list(a.compases)
        self.n = len(self.cs)
        self.notas = notas_ligadas(a)
        self.ly = ly
        self.tempo_negra = tempo_negra
        self.con_plan = bool(usar_plan and a.secciones)
        con_notas = [p.pentagrama for p in a.partes if p.notas]
        pianos = [p.pentagrama for p in a.partes if p.instrumento == "piano" and p.notas]
        if mel is None:
            mel = [p for p in con_notas if p not in pianos][:1] or pianos[:1]
        self.solo = list(mel)
        self.acomp = [p for p in con_notas if p not in self.solo]
        self.mel_de = self._melodia_por_compas(pianos)
        self._lineas: dict[tuple, dict[int, list]] = {}
        self.lit, self.tra, self.rit, self.con, self.octv = self._claves()
        plan = a.plan.get("obra", {})
        self.pulso = _pulso_redondas(pulso or plan.get("unidad_tempo") or self._pulso_del_compas())
        if minutos is None:
            from herramientas.analizar import calcular_duracion
            fin = max((n.fin for ns in self.notas.values() for n in ns), default=0.0)
            minutos = calcular_duracion(a.eventos, fin) / 60
        self.minutos = max(minutos, 1e-6)

    # ------------------------------------------------------------ melodía por compás

    def _melodia_por_compas(self, pianos: list[str]) -> dict[int, tuple[str, ...]]:
        res = {c: tuple(self.solo) for c in self.cs}
        if not self.con_plan:
            return res
        der = [p.pentagrama for p in self.a.partes if p.instrumento == "piano" and "m.d." in p.etiqueta and p.notas]
        der = der or pianos[:1]
        for s in self.a.secciones:
            m = str(s.get("melodia", "")).lower()
            if not m:
                continue
            if m.startswith("piano"):
                ps = der
            else:
                ps = [p.pentagrama for p in self.a.partes if p.notas and p.instrumento != "piano"
                      and ((p.instrumento and p.instrumento in m) or p.pentagrama in m)]
            if not ps:
                continue
            for c in range(int(s["inicio"]), int(s["fin"]) + 1):
                if c in res:
                    res[c] = tuple(ps)
        return res

    def _por_compas(self, pents: tuple[str, ...]) -> dict[int, list[tuple[int, int, int]]]:
        """{compás: [(posición, duración, midi)]} de la línea superior de esos pentagramas."""
        if pents not in self._lineas:
            a = self.a
            res: dict[int, list] = defaultdict(list)
            for x in linea([n for p in pents for n in self.notas.get(p, [])]):
                c = a.compas_de(x.t)
                ini = a.inicio[c]
                res[c].append((round((x.t - ini) * Q), round((min(x.fin, ini + a.largo[c]) - x.t) * Q), x.midi))
            self._lineas[pents] = res
        return self._lineas[pents]

    def _claves(self):
        lit, tra, rit, con, octv = {}, {}, {}, {}, {}
        for c in self.cs:
            xs = tuple(self._por_compas(self.mel_de[c]).get(c, []))
            lit[c] = xs
            if xs:
                m0 = xs[0][2]
                tra[c] = tuple((o, d, m - m0) for o, d, m in xs)
                rit[c] = tuple((o, d) for o, d, _ in xs)
                con[c] = rit[c] + tuple((y[2] > x[2]) - (y[2] < x[2]) for x, y in zip(xs, xs[1:]))
                octv[c] = (tra[c], m0 % 12)          # literal salvo la octava
            else:
                tra[c] = rit[c] = con[c] = octv[c] = ()
        return lit, tra, rit, con, octv

    def _pulso_del_compas(self) -> str:
        largos = Counter(round(self.a.largo[c], 5) for c in self.cs)
        largo = largos.most_common(1)[0][0] if largos else 1.0
        return "4." if any(abs(largo - k * 0.375) < 1e-4 for k in (1, 2, 3, 4)) else "4"

    # ------------------------------------------------------------ clase de cada compás

    def clasificar(self) -> tuple[dict[int, str], dict[int, int]]:
        """Clase de cada compás de la melodía y el compás del que viene (anatomia.py)."""
        lit, tra, rit, con = self.lit, self.tra, self.rit, self.con
        cat, origen = {}, {}
        vl, vt, vc, vr = {}, {}, {}, {}
        previos: list[int] = []
        for c in self.cs:
            if not lit[c]:
                cat[c] = "silencio"
            elif lit[c] in vl:
                cat[c], origen[c] = "literal", vl[lit[c]]
            elif tra[c] in vt:
                cat[c], origen[c] = "transportada", vt[tra[c]]
            elif con[c] in vc:
                cat[c], origen[c] = "variada", vc[con[c]]
            else:
                mejor, mj = 0.0, None
                ps = [m for _, _, m in lit[c]]
                for j in previos[-64:]:
                    pj = [m for _, _, m in lit[j]]
                    if not pj or abs(len(pj) - len(ps)) > max(len(ps), len(pj)) * 0.6:
                        continue
                    r = SequenceMatcher(None, ps, pj, autojunk=False).ratio()
                    if r > mejor:
                        mejor, mj = r, j
                if mejor >= 0.75 and len(ps) >= 3:
                    cat[c], origen[c] = "variada", mj
                elif rit[c] in vr:
                    cat[c], origen[c] = "ritmo", vr[rit[c]]
                else:
                    cat[c] = "nueva"
            if lit[c]:
                vl.setdefault(lit[c], c)
                vt.setdefault(tra[c], c)
                vc.setdefault(con[c], c)
                vr.setdefault(rit[c], c)
                previos.append(c)
        return cat, origen

    def reparto(self, cat: dict[int, str]) -> dict[str, float]:
        cuenta = Counter(cat.values())
        con_mel = max(1, self.n - cuenta["silencio"])
        return {"literal": 100 * cuenta["literal"] / con_mel,
                "variado": 100 * (cuenta["transportada"] + cuenta["variada"]) / con_mel,
                "nuevo": 100 * (cuenta["nueva"] + cuenta["ritmo"]) / con_mel,
                "silencio": 100 * cuenta["silencio"] / max(1, self.n)}

    # ------------------------------------------------------------ regreso literal

    def tiradas_literales(self, minimo: int = 4) -> list[tuple[int, int, int]]:
        """Regresos literales (alturas y ritmo, salvo la octava, en el mismo instrumento): [(inicio,
        largo, inicio del original)], de ≥ `minimo` compases. El regreso no se solapa con su original: una tirada
        más larga que la distancia es una frase que se repite seguida, y cuenta la frase (un
        compás o una célula repetidos no son un regreso). Los compases en silencio no cortan una
        tirada si lo están en los dos sitios, pero no la empiezan ni la acaban."""
        k = [(self.octv[c], self.mel_de[c]) if self.octv[c] else () for c in self.cs]
        n = self.n
        res = []
        for d in range(minimo, n):
            i = d
            while i < n:
                if not (k[i] and k[i] == k[i - d]):
                    i += 1
                    continue
                j = i
                while j < n and k[j] == k[j - d]:
                    j += 1
                fin = j
                while fin > i and not k[fin - 1]:
                    fin -= 1
                largo = min(fin - i, d)
                if largo >= minimo:
                    res.append((self.cs[i], largo, self.cs[i - d]))
                i = j + 1
        return res

    def tirada_maxima(self) -> tuple[int, int | None, int | None]:
        ts = self.tiradas_literales(4)
        if not ts:
            return 0, None, None
        ini, largo, orig = max(ts, key=lambda x: (x[1], -x[0]))
        return largo, ini, orig

    def pct_retorno_literal(self, minimo: int = 4) -> float:
        cubiertos = set()
        idx = {c: i for i, c in enumerate(self.cs)}
        for ini, largo, _ in self.tiradas_literales(minimo):
            cubiertos |= set(self.cs[idx[ini]: idx[ini] + largo])
        return 100 * len(cubiertos) / max(1, self.n)

    # ------------------------------------------------------------ el tema

    def inicio_tema(self) -> int | None:
        """Primer compás del tema: con plan, el del primer bloque que vuelve (o el primero que no
        es introducción); sin plan, el primer compás con melodía."""
        if self.con_plan:
            bs = self.bloques()
            vuelven = {b["origen"] for b in bs if b["regreso"]}
            for b in bs:
                if b["letra"] in vuelven:
                    return b["inicio"]
            for b in bs:
                if not re.match(r"(?i)intro", b["letra"]):
                    return b["inicio"]
        return next((c for c in self.cs if self.lit[c]), None)

    def _tops(self) -> dict[str, dict[int, tuple]]:
        if not hasattr(self, "_tops_cache"):
            self._tops_cache = {p: {c: tuple(v) for c, v in self._por_compas((p,)).items()} for p in self.notas}
        return self._tops_cache

    def _parecido(self, c: int, j: int) -> str | bool:
        """¿El compás c (en cualquier pentagrama) es el compás j de la melodía? «L» literal (salvo
        la octava), «T» transportado, «V» variado (alturas o intervalos parecidos en ≥ 60 %)."""
        a_ = [m for *_, m in self.lit[j]]
        if len(a_) < 2:
            return False
        ia = [y - x for x, y in zip(a_, a_[1:])]
        mejor: str | bool = False
        for s, por in self._tops().items():
            xs = por.get(c, ())
            b = [m for *_, m in xs]
            if len(b) < 2:
                continue
            if xs and self.lit[j] and [(o, d) for o, d, _ in xs] == [(o, d) for o, d, _ in self.lit[j]]:
                dif = {y - x for x, y in zip(a_, b)} if len(a_) == len(b) else set()
                if len(dif) == 1:
                    if next(iter(dif)) % 12 == 0:
                        return "L"
                    mejor = "T"
                    continue
            ib = [y - x for x, y in zip(b, b[1:])]
            if not mejor and (SequenceMatcher(None, ia, ib, autojunk=False).ratio() >= 0.6
                              or SequenceMatcher(None, a_, b, autojunk=False).ratio() >= 0.6):
                mejor = "V"
        return mejor

    def tema(self) -> dict:
        """El tema (los LARGO_TEMA primeros compases con melodía desde `inicio_tema`) en la obra:
        sus regresos (tiradas de ≥ 4 compases parecidos, en cualquier pentagrama), qué parte de la
        obra ocupan y cuántos son literales.

        Un regreso es **literal** si lo son ≥ la mitad de los `LARGO_TEMA` compases que siguen a su vuelta
        (frente a los compases del tema desde el que vuelve), no solo del tramo que coincide: medido en el tramo,
        el regreso que se aparta tras la cabeza se cortaba donde cambia y salía literal (los maestros lentos daban
        una mediana del 100 %; `docs/investigacion/repeticion-frente-a-maestros.md` §4.3). La medida antigua
        queda en `literal_tramo` y `compases_literales_tramo`."""
        t0 = self.inicio_tema()
        cs, n = self.cs, self.n
        if t0 is None:
            return {"inicio": None, "pct": 0.0, "regresos": [], "literales": 0, "literal_pct": 0.0,
                    "compases_literales_pct": 0.0}
        ini = [c for c in cs if c >= t0 and self.lit[c]][:LARGO_TEMA]
        fin_tema = ini[-1] if ini else t0
        marcado: dict[int, str] = {}
        regresos = []
        i = next((k for k, c in enumerate(cs) if c > fin_tema), n)
        while i < n:
            mejor = (0, None, [], 0)
            for k, j in enumerate(ini):
                run, tipos = 0, []
                while i + run < n and k + run < len(ini):
                    t = self._parecido(cs[i + run], ini[k + run])
                    if not t:
                        break
                    tipos.append(t)
                    run += 1
                if run > mejor[0]:
                    mejor = (run, j, tipos, k)
            if mejor[0] >= 4:
                run, _, tipos, k = mejor
                tramo = cs[i: i + run]
                for c, t in zip(tramo, tipos):
                    marcado[c] = t
                lit = sum(t == "L" for t in tipos)
                ventana = [(cs[i + r], ini[k + r]) for r in range(min(LARGO_TEMA, len(ini) - k)) if i + r < n]
                lit8 = lit + sum(1 for c, j in ventana[run:] if self._parecido(c, j) == "L")
                regresos.append({"inicio": tramo[0], "fin": tramo[-1], "literal": lit8 >= len(ventana) / 2,
                                 "compases_literales": lit8, "ventana": len(ventana),
                                 "literal_tramo": lit >= len(tramo) / 2, "compases_literales_tramo": lit})
                i += run
            else:
                i += 1
        tipos = Counter(marcado.values())
        literales = sum(r["literal"] for r in regresos)
        return {"inicio": ini[0] if ini else t0, "fin": fin_tema,
                "pct": 100 * (len(marcado) + len(ini)) / max(1, n),
                "regresos": regresos, "literales": literales,
                "literal_pct": 100 * literales / len(regresos) if regresos else 0.0,
                "compases_literales_pct": 100 * sum(r["compases_literales"] for r in regresos)
                / max(1, sum(r["ventana"] for r in regresos)),
                "compases_literales_tramo_pct": 100 * tipos["L"] / max(1, len(marcado))}

    # ------------------------------------------------------------ bloques del plan e ideas

    def bloques(self) -> list[dict]:
        """Bloques formales del plan: las secciones seguidas de la misma letra se juntan (A1 + A2 =
        A, D1–D3 = D). Un bloque es regreso si una sección lo declara (`de`, o un `material` ya
        oído), si lleva prima o «r» (A′1, T1r) o si repite la letra de un bloque anterior no
        contiguo y su música lo confirma (≥ 3 de sus 4 primeros compases parecidos a los de ese
        bloque: así T2 no pasa por regreso de T1)."""
        if hasattr(self, "_bloques"):
            return self._bloques
        res: list[dict] = []
        ids_vistos: list[str] = []
        materiales: set[str] = set()
        for s in self.a.secciones:
            sid = str(s.get("id", "?"))
            nucleo = re.sub(r"['′″’]", "", sid)
            explicito = nucleo != sid
            if nucleo.endswith("r") and nucleo[:-1] in ids_vistos:
                nucleo, explicito = nucleo[:-1], True
            letra = re.sub(r"\d+", "", nucleo) or nucleo
            de = str(s.get("de", "")).strip()
            mat = str(s.get("material", "")).strip().lower()
            declarado = bool(de) or bool(mat and mat in materiales)
            ini, fin = int(s["inicio"]), int(s["fin"])
            if res and res[-1]["letra"] == letra:       # A1 + A2: el bloque es lo que sea A1
                b = res[-1]
                b["fin"] = fin
                b["ids"].append(sid)
            else:
                res.append({"letra": letra, "inicio": ini, "fin": fin, "ids": [sid],
                            "explicito": explicito or declarado, "de": de})
            ids_vistos.append(re.sub(r"['′″’]", "", sid))
            if mat:
                materiales.add(mat)
        for k, b in enumerate(res):
            previos = [x for x in res[:k - 1] if x["letra"] == b["letra"]] if k else []
            b["regreso"], b["origen"] = False, None
            if b["explicito"]:
                b["regreso"], b["origen"] = True, (previos[0]["letra"] if previos else b["letra"])
            elif previos and self._confirma(b, previos[0]):
                b["regreso"], b["origen"] = True, b["letra"]
        self._bloques = res
        return res

    def _confirma(self, b: dict, orig: dict) -> bool:
        nuevos = [c for c in self.cs if b["inicio"] <= c <= b["fin"] and self.lit[c]][:4]
        viejos = [c for c in self.cs if orig["inicio"] <= c <= orig["fin"] and self.lit[c]]
        if len(nuevos) < 2 or not viejos:
            return False
        mejor = 0
        for k in range(len(viejos)):
            acierto = sum(1 for i, c in enumerate(nuevos) if k + i < len(viejos) and self._parecido(c, viejos[k + i]))
            mejor = max(mejor, acierto)
        return mejor >= min(3, len(nuevos))

    def ideas(self, cat: dict[int, str] | None = None) -> dict:
        """Ideas nuevas. Con plan: los bloques que no son regreso. Sin plan: las tiradas de ≥ 4
        compases nuevos (una interrupción de un compás no corta la tirada)."""
        if self.con_plan:
            bs = self.bloques()
            nuevos = [b for b in bs if not b["regreso"]]
            return {"n": len(nuevos), "por_min": len(nuevos) / self.minutos, "segun": "plan",
                    "lista": [f"{'+'.join(b['ids'])} ({b['inicio']}–{b['fin']})" for b in nuevos],
                    "regresos": [f"{'+'.join(b['ids'])} ({b['inicio']}–{b['fin']})" for b in bs if b["regreso"]]}
        if cat is None:
            cat, _ = self.clasificar()
        nueva = [cat[c] in ("nueva", "ritmo") for c in self.cs]
        relleno = [x or (0 < i < len(nueva) - 1 and nueva[i - 1] and nueva[i + 1]) for i, x in enumerate(nueva)]
        tiradas, ini = [], None
        for i, x in enumerate(relleno + [False]):
            if x and ini is None:
                ini = i
            elif not x and ini is not None:
                if i - ini >= 4:
                    tiradas.append((self.cs[ini], i - ini))
                ini = None
        return {"n": len(tiradas), "por_min": len(tiradas) / self.minutos, "segun": "tiradas",
                "lista": [f"{i}–{i + r - 1}" for i, r in tiradas], "regresos": []}

    # ------------------------------------------------------------ tramo del 60 al 80 %

    def nuevo_en_tramo(self, cat: dict[int, str], desde: float = 0.6, hasta: float = 0.8) -> tuple[float, list[int]]:
        tramo = [c for c in self.cs[int(desde * self.n): int(hasta * self.n)] if cat[c] != "silencio"]
        nuevos = [c for c in tramo if cat[c] in ("nueva", "ritmo")]
        return 100 * len(nuevos) / max(1, len(tramo)), nuevos

    # ------------------------------------------------------------ acompañamiento

    def figura_piano(self) -> float | None:
        """Compases que dura de media la figura del acompañamiento (ataques del compás en los
        pentagramas que no son del solista) antes de cambiar; anatomia.py, «c./cambio acomp.»."""
        if not self.acomp:
            return None
        pat: dict[int, set] = defaultdict(set)
        a = self.a
        for p in self.acomp:
            for x in self.notas.get(p, []):
                c = a.compas_de(x.t)
                pat[c].add(round((x.t - a.inicio[c]) * Q))
        fam = [tuple(sorted(pat[c])) for c in self.cs]
        tir, run = [], 1
        for x, y in zip(fam, fam[1:]):
            if y == x and y:
                run += 1
            else:
                tir.append(run)
                run = 1
        tir.append(run)
        return statistics.mean(tir)

    # ------------------------------------------------------------ tempo

    def tempos(self) -> dict:
        """Zonas de tempo con todos los cambios (también los de `\\tempoOculto`), tempo base, máximo,
        aceleración, pulsos por minuto y marcas de metrónomo visibles."""
        a = self.a
        fin = max((n.fin for ns in self.notas.values() for n in ns), default=0.0)
        ts = sorted({(round(e.t, 6), float(e.valores[0]) * float(e.valores[1])) for e in a.eventos
                     if e.tipo == "tempo" and len(e.valores) >= 2})
        cambios: list[tuple[float, float]] = []
        for t, v in ts:                       # un tempo por instante (el último)
            if cambios and abs(cambios[-1][0] - t) < EPS:
                cambios[-1] = (t, v)
            else:
                cambios.append((t, v))
        if not cambios or cambios[0][0] > EPS:
            cambios.insert(0, (0.0, 15.0))    # MIDI por defecto: negra = 60
        segs = []
        for (t0, v), (t1, _) in zip(cambios, cambios[1:] + [(fin, 0.0)]):
            t1 = min(t1, fin)
            if t1 > t0 + EPS and v > 0:
                segs.append((t0, t1, v, (t1 - t0) / v * 60))
        largos = Counter(round(a.largo[c], 5) for c in self.cs)
        compas = largos.most_common(1)[0][0] if largos else 1.0
        candidatos = sorted({s[2] for s in segs})
        base, mejor = (candidatos[0] if candidatos else 15.0), 0.0
        for v in candidatos:              # el tempo en que está escrita más música (±3 %: el rubato)
            q = sum(s[1] - s[0] for s in segs if abs(s[2] / v - 1) <= 0.03)
            if q > mejor + EPS:
                base, mejor = v, q
        dentro = [s for s in segs if abs(s[2] / base - 1) <= TOLERANCIA_BASE]
        # Fuera del base, solo cuenta como zona lo que dura ≥ AGOGICA compases: un rit. de cadencia,
        # un calderón o los pasos de un accel. de medio compás son agógica, no otro tempo.
        zonas = [s for s in segs if s not in dentro and s[1] - s[0] >= AGOGICA * compas - EPS]
        cuota = sum(s[3] for s in dentro)
        total = cuota + sum(s[3] for s in zonas) or 1.0
        maximo = max([s[2] for s in zonas + dentro], default=base)
        donde = [a.compas_de(s[0]) for s in zonas + dentro if s[2] == maximo]
        fuera = [a.compas_de(s[0]) for s in zonas]
        escala = (self.tempo_negra / 4) / base if self.tempo_negra else 1.0
        visibles, fuente = self.marcas_visibles()
        distintos = sum(1 for x, y in zip(cambios, cambios[1:]) if abs(x[1] - y[1]) > EPS) + (1 if ts else 0)
        return {"base": base * escala / self.pulso, "base_negras": base * escala * 4,
                "base_pct": 100 * cuota / total, "max": maximo * escala / self.pulso,
                "max_negras": maximo * escala * 4, "max_compas": donde[0] if donde else None,
                "aceleracion": 100 * (maximo / base - 1), "cambios": distintos,
                "marcas": visibles if visibles is not None else distintos, "marcas_fuente": fuente,
                "fuera_compases": sorted(set(fuera)), "pulso": self.pulso}

    def marcas_visibles(self) -> tuple[int | None, str]:
        """Marcas de metrónomo visibles en el .ly: `\\tempo … N = M` sin contar `\\tempoOculto`
        (la agógica del MIDI). Si la partitura no usa `\\tempoOculto` o no se tiene el .ly, se
        cuentan los cambios de tempo de los eventos."""
        if self.ly is None or not Path(self.ly).exists():
            return None, "eventos"
        texto = Path(self.ly).read_text(encoding="utf-8", errors="replace")
        texto = re.sub(r"%\{.*?%\}", "", texto, flags=re.S)
        texto = re.sub(r"%[^\n]*", "", texto)
        if "tempoOculto" not in texto:
            return None, "eventos"
        marcas = re.findall(r"\\tempo(?![A-Za-z])\s*(?:\"[^\"]*\"|\\markup\s*\{[^}]*\})?\s*\d+\.*\s*=\s*\d+", texto)
        return len(marcas), "partitura"

    # ------------------------------------------------------------ todo junto

    def medir(self) -> dict:
        cat, origen = self.clasificar()
        rep = self.reparto(cat)
        tirada, t_ini, t_orig = self.tirada_maxima()
        tema = self.tema()
        ideas = self.ideas(cat)
        nuevo, nuevos_c = self.nuevo_en_tramo(cat)
        return {"compases": self.n, "minutos": self.minutos, "con_plan": self.con_plan,
                "reparto": rep, "tirada": tirada, "tirada_inicio": t_ini, "tirada_origen": t_orig,
                "retorno_literal_4c": self.pct_retorno_literal(4), "tema": tema, "ideas": ideas,
                "nuevo_60_80": nuevo, "nuevo_60_80_compases": nuevos_c, "figura_piano": self.figura_piano(),
                "tempo": self.tempos(), "cat": cat}


# --------------------------------------------------------------------------- avisos

def regreso_literal_falla(m: dict, u: dict = UMBRALES) -> list[str]:
    """Por qué falla el regreso literal (vacío si no falla).

    Falla si **a la vez** no hay ningún regreso literal de ≥ `tirada_literal` compases y el tema
    ocupa menos del `tema_pct` % de la obra. Cada condición sola salta en 6 y 4 de las 16 obras
    reales del corpus; juntas, en 2 (calibración). La parte literal de los regresos del tema
    (`tema_literal`) se da en la tabla, pero no avisa: no separa (el corpus tiene regresos
    ornamentados que la medida ve, y los nuestros, cuando se reconocen, son casi literales)."""
    t = m["tema"]
    if m["tirada"] >= u["tirada_literal"] or t["pct"] >= u["tema_pct"]:
        return []
    que = [f"ningún regreso literal de ≥ {u['tirada_literal']} compases en el mismo instrumento ("
           + (f"el más largo, {m['tirada']}: c. {m['tirada_inicio']} = c. {m['tirada_origen']}" if m["tirada"]
              else "ni siquiera de 4") + ")",
           f"el tema y sus regresos ocupan el {t['pct']:.0f} % de la obra (mínimo {u['tema_pct']:.0f} %)"]
    if t["regresos"]:
        que.append(f"literales, {t['literales']} de sus {len(t['regresos'])} regresos reconocibles")
    else:
        que.append("ningún regreso reconocible del tema")
    return que


def tempo_falla(tp: dict, u: dict = UMBRALES) -> list[str]:
    que = []
    if tp["marcas"] > u["marcas"]:
        que.append(f"{tp['marcas']} marcas de metrónomo (máximo {u['marcas']})")
    if tp["base_pct"] < u["base_pct"]:
        que.append(f"el tempo base (♩ ≈ {tp['base_negras']:.0f}) ocupa el {tp['base_pct']:.0f} % del tiempo "
                   f"(mínimo {u['base_pct']:.0f} %)")
    if tp["aceleracion"] > u["aceleracion"]:
        que.append(f"el tempo más rápido (♩ ≈ {tp['max_negras']:.0f}, c. {tp['max_compas']}) está un "
                   f"{tp['aceleracion']:.0f} % por encima del base (máximo {u['aceleracion']:.0f} %)")
    if tp["max"] > u["techo_pulso"] + 0.5:
        que.append(f"el máximo es de {tp['max']:.0f} pulsos por minuto ({_pulso_txt(tp['pulso'])}; techo "
                   f"{u['techo_pulso']:.0f})")
    return que


def _pulso_txt(p: float) -> str:
    return {0.25: "♩", 0.375: "♩.", 0.5: "𝅗𝅥", 0.75: "𝅗𝅥.", 0.125: "♪"}.get(round(p, 4), f"{p:g} de redonda")


def aplica(a, m: dict | None = None) -> bool:
    """La repetición no se mira en las obras de un solo tramo (barrocas o de menos de
    MIN_COMPASES compases): Bach y Vivaldi no hacen regresos (calibración)."""
    estilo = str(a.plan.get("obra", {}).get("estilo", "")).lower()
    return estilo != "barroco" and len(a.compases) >= MIN_COMPASES


def comprobar(a) -> None:
    """Añade los avisos de economía y repetición y su tabla al análisis `a`."""
    if len(a.compases) < 16:
        return
    e = Economia(a, ly=getattr(a, "ly", None))
    m = e.medir()
    u = UMBRALES | {"reexpo_nueva": reexpo_umbral(a)}
    rep, t, ideas, tp = m["reparto"], m["tema"], m["ideas"], m["tempo"]
    repeticion = aplica(a, m)
    lineas = ["## Economía y repetición", "",
              f"Umbrales: `docs/investigacion/calibracion-h9.md`, «Economía y repetición»"
              + ("" if repeticion else "; obra barroca o de un solo tramo: la repetición se mide, pero no avisa") + ".", "",
              f"- Compases de la melodía: **{rep['literal']:.0f} % literales, {rep['variado']:.0f} % variados y "
              f"{rep['nuevo']:.0f} % nuevos** (obras reales 35 / 33 / 30 %; objetivo 25–50 % literal, ≤ 40 % variado).",
              f"- Regreso literal más largo: **{m['tirada']} compases**"
              + (f" (c. {m['tirada_inicio']}, de c. {m['tirada_origen']})" if m["tirada"] else "")
              + f" (mínimo {u['tirada_literal']}); compases en regresos literales de ≥ 4: {m['retorno_literal_4c']:.0f} %.",
              f"- El tema (c. {t['inicio']}–{t.get('fin')}): ocupa el **{t['pct']:.0f} %** de la obra (mínimo "
              f"{u['tema_pct']:.0f} %); regresos: "
              + (", ".join(f"c. {r['inicio']}–{r['fin']}{' (literal)' if r['literal'] else ''}" for r in t["regresos"])
                 or "ninguno")
              + (f"; literales {t['literales']} de {len(t['regresos'])} (≥ la mitad de los {LARGO_TEMA} compases desde "
                 f"su vuelta; compases literales, {t['compases_literales_pct']:.0f} %)" if t["regresos"] else "") + ".",
              f"- Ideas nuevas: **{ideas['n']}** en {m['minutos']:.1f} min, **{ideas['por_min']:.1f} por minuto** "
              f"(umbral {u['ideas_min']:.1f}; obras reales ≈ 1,2)"
              + (f": {', '.join(ideas['lista'])}" if ideas["lista"] else "")
              + (f". Regresos: {', '.join(ideas['regresos'])}" if ideas["regresos"] else "") + ".",
              f"- Compases nuevos entre el 60 y el 80 % de la obra: **{m['nuevo_60_80']:.0f} %** (umbral "
              f"{u['reexpo_nueva']:.0f} %, P90 de los maestros del mismo carácter; obras reales ≈ 11 %).",
              (f"- Figura del piano: dura de media **{m['figura_piano']:.1f} compases** antes de cambiar "
               f"(obras reales 2,9; lento ≥ 4, rápido ≥ 2)." if m["figura_piano"] is not None else
               "- Figura del piano: no hay acompañamiento."),
              f"- Tempo: base ♩ ≈ {tp['base_negras']:.0f} ({tp['base']:.0f} {_pulso_txt(tp['pulso'])} por minuto) en el "
              f"**{tp['base_pct']:.0f} %** del tiempo (mínimo {u['base_pct']:.0f} %); máximo ♩ ≈ {tp['max_negras']:.0f} "
              f"(**{tp['max']:.0f}** {_pulso_txt(tp['pulso'])} por minuto, techo {u['techo_pulso']:.0f}; "
              f"{tp['aceleracion']:+.0f} % sobre el base, máximo +{u['aceleracion']:.0f} %); **{tp['marcas']}** marcas "
              f"de metrónomo (máximo {u['marcas']}) y {tp['cambios']} cambios de tempo con la agógica."]
    a.tablas.append("\n".join(lineas) + "\n")

    if repeticion:
        falla = regreso_literal_falla(m)
        if falla:
            a.aviso("regreso literal", "El tema no vuelve como él mismo: " + "; ".join(falla) + ". Al menos un "
                    "regreso debe copiar 8 compases de la melodía (en su instrumento y en la tónica) y cambiar "
                    "una sola capa: el acompañamiento, el registro, un contracanto o el final "
                    "(`obra-completa.md` §4).", [])
            if ideas["por_min"] > u["ideas_min"]:
                a.aviso("ideas por minuto", f"{ideas['n']} ideas nuevas en {m['minutos']:.1f} min: "
                        f"{ideas['por_min']:.1f} por minuto (umbral {u['ideas_min']:.1f}; obras reales ≈ 1,2)"
                        + (f": {', '.join(ideas['lista'])}" if ideas["lista"] else "") + ". Una idea que no vuelve "
                        "no se fija: elimina o deriva de otra la que suena una sola vez, y deja que el tema "
                        "vuelva (`obra-completa.md` §2).", [])
        if m["nuevo_60_80"] > u["reexpo_nueva"]:
            a.aviso("reexposición nueva", f"El {m['nuevo_60_80']:.0f} % de los compases entre el 60 y el 80 % "
                    f"de la obra es material nuevo (umbral {u['reexpo_nueva']:.0f} %; obras reales ≈ 11 %): "
                    f"c. {_rango(m['nuevo_60_80_compases'])}. Es donde el oyente espera lo conocido: el regreso "
                    f"del tema y el clímax con él, no ideas nuevas (`obra-completa.md` §4).",
                    m["nuevo_60_80_compases"])
    falla_t = tempo_falla(tp)
    if falla_t:
        a.aviso("tempo", "Demasiado movimiento de tempo: " + "; ".join(falla_t) + ". Un tempo base en ≥ 75 % de "
                "la obra, como mucho una zona contrastante y un escalón final de +8–15 %; el brillo sale de "
                "la escritura, no del metrónomo (`obra-completa.md` §12.1).",
                [c for c in [tp["max_compas"]] if c is not None and tp["max"] > u["techo_pulso"] + 0.5])
