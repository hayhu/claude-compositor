"""Anatomía global de obras: economía, repetición, tonalidad, melodía, ritmo, acompañamiento.

python anatomia.py medir   -> imprime JSON con las medidas de todas las piezas
python anatomia.py mapa <id> -> mapa compás a compás (categoría y compás de origen)
"""
from __future__ import annotations

import json
import math
import statistics
import sys
import tomllib
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
sys.stdout.reconfigure(encoding="utf-8")

from herramientas import perfil_estilo as pe  # noqa: E402
from herramientas import analisis_global as gl  # noqa: E402
from herramientas.analisis_musical import Analisis  # noqa: E402
from herramientas.analizar import Hallazgo, construir_partes  # noqa: E402

Q = 96  # cuantización: 1/96 de redonda

CORPUS = {p["id"]: p for p in tomllib.loads((RAIZ / "repertorio/corpus.toml").read_text(encoding="utf-8"))["pieza"]}

PIEZAS = {
    # id: (ly, melodia, tempo_negra o None, plan o None, pulso)
    "dvorak-op75-1": None, "dvorak-op75-2": None, "dvorak-op75-3": None, "dvorak-op75-4": None,
    "beethoven-op30-2-finale": None, "beethoven-op69-scherzo": None, "beethoven-kreutzer-presto": None,
    "mozart-alla-turca": None, "beethoven-op79-vivace": None, "beethoven-patetica-rondo": None,
    "mendelssohn-scherzo-op16-2": None, "arioso-bach": None, "vivaldi-rv356-nachez": None,
    "rieding-op35-allegro": None, "dvorak-op96-lento": None, "beethoven-op10-2-presto": None,
    "schubert-ungarische": None, "handel-cara-sposa": None, "bach-air": None,
    "faure-berceuse": ("repertorio/berceuse-faure.ly", ["violin"], None, None, "4."),
    "faure-sicilienne": ("repertorio/sicilienne-faure.ly", ["cello"], None, None, "4."),
}
OBRAS = {
    "rondo-brillante": ("2026-12-14-rondo-brillante", "violin"),
    "tarantela-en-mi": ("2026-12-14-tarantela-en-mi", "violin"),
    "humoresque-en-fa": ("2026-12-14-humoresque-en-fa", "cello"),
    "csardas": ("2026-12-14-csardas", "cello"),
    "arioso-en-re": ("2026-12-13-arioso-en-re", "cello"),
    "largo-en-do": ("2026-12-13-largo-en-do", "cello"),
    "romanza-en-sol": ("2026-12-13-romanza-en-sol", "violin"),
}

NOMBRES = ["do", "do#", "re", "mib", "mi", "fa", "fa#", "sol", "lab", "la", "sib", "si"]
DIN = {"ppp": 1, "pp": 2, "p": 3, "mp": 4, "mf": 5, "f": 6, "ff": 7, "fff": 8, "sf": 6, "sfz": 6, "fp": 3, "sfp": 3}


def nombre_nota(m):
    return f"{NOMBRES[m % 12]}{m // 12 - 1}"


def config(pid):
    if pid in OBRAS:
        carpeta, mel = OBRAS[pid]
        d = RAIZ / "obras" / carpeta
        ly = d / f"{carpeta[11:]}.ly"
        plan = tomllib.loads((d / "plan.toml").read_text(encoding="utf-8"))
        return ly, [mel], plan["obra"].get("tempo") and None, plan, plan["obra"].get("unidad_tempo", "4")
    if PIEZAS.get(pid):
        ly, mel, tn, plan, pulso = PIEZAS[pid]
        return RAIZ / ly, mel, tn, plan, pulso
    p = CORPUS[pid]
    return RAIZ / p["ly"], p["melodia"], p.get("tempo_negra"), None, p.get("pulso", "4")


class Pieza:
    def __init__(self, pid):
        self.id = pid
        ly, mel, tn, plan, pulso = config(pid)
        self.plan = plan
        ev = pe._eventos(ly)
        self.ev = ev
        partes = construir_partes(ev)
        self.partes = partes
        self.a = Analisis(partes, ev, plan, Hallazgo)
        a = self.a
        self.compases = list(a.compases)
        largo = sum(a.largo[c] for c in a.compases)
        minutos = 4 * largo / tn if tn else None
        self.minutos, self.npm = gl.negras_por_minuto(a, minutos)
        self.pulso = pe.unidad_pulso(pulso)
        notas = pe._notas_con_ligaduras(ev, partes)
        self.mel_p = [p for p in notas if p in mel]
        if not self.mel_p:
            raise SystemExit(f"{pid}: sin pentagrama de melodía {mel} en {list(notas)}")
        self.acomp_p = [p for p in notas if p not in mel]
        todas_mel = [n for p in self.mel_p for n in notas[p]]
        self.mel = pe._linea(todas_mel, alta=True)
        self.notas = notas
        self.fin = max(n.fin for p in notas.values() for n in p)
        self.t0 = a.inicio[self.compases[0]]

    # ------------------------------------------------------------ compases
    def q(self, x):
        return int(round(x * Q))

    def por_compas(self, linea):
        a = self.a
        res = defaultdict(list)
        for n in linea:
            c = a.compas_de(n.t)
            ini = a.inicio[c]
            fin_c = ini + a.largo[c]
            res[c].append((self.q(n.t - ini), self.q(min(n.fin, fin_c) - n.t), n.midi))
        return res

    def claves_mel(self):
        pc = self.por_compas(self.mel)
        lit, tra, rit, con = {}, {}, {}, {}
        for c in self.compases:
            xs = pc.get(c, [])
            lit[c] = tuple(xs)
            if xs:
                m0 = xs[0][2]
                tra[c] = tuple((o, d, m - m0) for o, d, m in xs)
                rit[c] = tuple((o, d) for o, d, _ in xs)
                con[c] = rit[c] + tuple((b[2] > a_[2]) - (b[2] < a_[2]) for a_, b in zip(xs, xs[1:]))
            else:
                tra[c] = rit[c] = con[c] = ()
        return lit, tra, rit, con

    def clasificar(self):
        lit, tra, rit, con = self.claves_mel()
        cat, origen = {}, {}
        vistos_l, vistos_t, vistos_c, vistos_r = {}, {}, {}, {}
        previos = []
        for c in self.compases:
            if not lit[c]:
                cat[c] = "silencio"
            elif lit[c] in vistos_l:
                cat[c], origen[c] = "literal", vistos_l[lit[c]]
            elif tra[c] in vistos_t:
                cat[c], origen[c] = "transportada", vistos_t[tra[c]]
            elif con[c] in vistos_c:
                cat[c], origen[c] = "variada", vistos_c[con[c]]
            else:
                # variante ornamentada: alturas casi iguales con ritmo parecido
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
                elif rit[c] in vistos_r:
                    cat[c], origen[c] = "ritmo", vistos_r[rit[c]]
                else:
                    cat[c] = "nueva"
            if lit[c]:
                vistos_l.setdefault(lit[c], c)
                vistos_t.setdefault(tra[c], c)
                vistos_c.setdefault(con[c], c)
                vistos_r.setdefault(rit[c], c)
                previos.append(c)
        return cat, origen

    def claves_textura(self):
        """Compás entero (todas las partes) como clave literal."""
        res = defaultdict(list)
        a = self.a
        for p, ns in self.notas.items():
            for n in ns:
                c = a.compas_de(n.t)
                res[c].append((p, self.q(n.t - a.inicio[c]), self.q(n.dur), n.midi))
        return {c: tuple(sorted(res.get(c, []))) for c in self.compases}

    def retornos(self, claves, minimo=4):
        """Compases en una tirada de ≥ `minimo` compases iguales a una tirada anterior."""
        cs = self.compases
        idx = {c: i for i, c in enumerate(cs)}
        n = len(cs)
        k = [claves[c] for c in cs]
        marcado = [False] * n
        origen = [None] * n
        # diagonales
        for d in range(1, n):
            run = 0
            for i in range(d, n + 1):
                ok = i < n and k[i] and k[i] == k[i - d]
                if ok:
                    run += 1
                else:
                    if run >= minimo:
                        for x in range(i - run, i):
                            if not marcado[x]:
                                marcado[x] = True
                                origen[x] = cs[x - d]
                    run = 0
        return {cs[i]: origen[i] for i in range(n) if marcado[i]}

    # ------------------------------------------------------------ tonalidad
    def tonalidad_por_compas(self, ventana=6):
        a = self.a
        pcs = defaultdict(lambda: defaultdict(float))
        for ns in self.notas.values():
            for n in ns:
                c = a.compas_de(n.t)
                pcs[c][n.midi % 12] += n.dur
        cs = self.compases
        res = {}
        for i, c in enumerate(cs):
            agg = defaultdict(float)
            for j in range(max(0, i - ventana // 2), min(len(cs), i + ventana // 2)):
                for k_, v in pcs[cs[j]].items():
                    agg[k_] += v
            t, may, r = pe._clave(agg)
            res[c] = (t, may)
        # filtro de moda (5 compases)
        lab = [res[c] for c in cs]
        suav = []
        for i in range(len(lab)):
            w = lab[max(0, i - 2): i + 3]
            suav.append(Counter(w).most_common(1)[0][0])
        # regiones
        regiones = []
        for c, k_ in zip(cs, suav):
            if regiones and regiones[-1][2] == k_:
                regiones[-1][1] = c
            else:
                regiones.append([c, c, k_])
        # fusiona regiones de < 4 compases con la anterior
        limpio = []
        for r in regiones:
            if limpio and (r[1] - r[0] + 1) < 4:
                limpio[-1][1] = r[1]
            elif limpio and limpio[-1][2] == r[2]:
                limpio[-1][1] = r[1]
            else:
                limpio.append(list(r))
        return limpio

    # ------------------------------------------------------------ medidas
    def medir(self):
        cs = self.compases
        n = len(cs)
        cat, origen = self.clasificar()
        cuenta = Counter(cat.values())
        con_mel = n - cuenta["silencio"]
        r = {"id": self.id, "compases": n, "minutos": round(self.minutos, 2), "negras_min": round(self.npm, 1)}
        for k in ("literal", "transportada", "variada", "ritmo", "nueva", "silencio"):
            r[f"pct_{k}"] = round(100 * cuenta[k] / max(1, con_mel), 1) if k != "silencio" else round(100 * cuenta[k] / n, 1)
        r["pct_repet_literal"] = r["pct_literal"]
        r["pct_repet_variada"] = round(r["pct_transportada"] + r["pct_variada"], 1)
        r["pct_nueva_total"] = round(r["pct_nueva"] + r["pct_ritmo"], 1)
        # ideas = tiradas de ≥2 compases nuevos (nueva o solo-ritmo)
        ideas, run = 0, 0
        tiradas = []
        for c in cs + [None]:
            if c is not None and cat[c] in ("nueva",):
                run += 1
            else:
                if run >= 2:
                    ideas += 1
                    tiradas.append(run)
                run = 0
        r["ideas"] = ideas
        r["ideas_min"] = round(ideas / self.minutos, 2)
        r["compases_por_idea"] = round(n / max(1, ideas), 1)
        lit, tra, rit, con = self.claves_mel()
        ret_l = self.retornos(lit, 4)
        ret_t = self.retornos(tra, 4)
        r["pct_retorno_literal_4c"] = round(100 * len(ret_l) / n, 1)
        r["pct_retorno_transp_4c"] = round(100 * len(set(ret_t) | set(ret_l)) / n, 1)
        tex = self.claves_textura()
        ret_x = self.retornos(tex, 4)
        r["pct_retorno_textura_4c"] = round(100 * len(ret_x) / n, 1)
        # melodía
        mel = self.mel
        ms = [x.midi for x in mel]
        hi, lo = max(ms), min(ms)
        r["ambito"] = hi - lo
        r["cima"] = nombre_nota(hi)
        r["grave"] = nombre_nota(lo)
        r["registro_mediana"] = nombre_nota(int(statistics.median(ms)))
        dur_total = self.fin - self.t0
        ataques = []
        prev = None
        for x in mel:
            if x.midi == hi and prev != hi:
                ataques.append(round(100 * (x.t - self.t0) / dur_total))
            prev = x.midi
        r["cima_ataques"] = len(ataques)
        r["cima_pos"] = ataques
        r["cima_primera_pct"] = ataques[0]
        # cima a ≤2 semitonos (zona)
        zona = [round(100 * (x.t - self.t0) / dur_total) for x in mel if x.midi >= hi - 2]
        r["zona_cima_pct_notas"] = round(100 * len(zona) / len(ms), 1)
        iv = []
        for x, y in zip(mel, mel[1:]):
            if y.t - x.fin >= self.pulso - 1e-6:
                continue
            iv.append(abs(y.midi - x.midi))
        ivc = Counter(min(i, 12) for i in iv)
        tot = max(1, len(iv))
        r["pct_rep_nota"] = round(100 * ivc[0] / tot, 1)
        r["pct_grado"] = round(100 * (ivc[1] + ivc[2]) / tot, 1)
        r["pct_salto3_4"] = round(100 * (ivc[3] + ivc[4]) / tot, 1)
        r["pct_salto5"] = round(100 * sum(v for k, v in ivc.items() if k >= 5) / tot, 1)
        r["grado_salto"] = round((ivc[1] + ivc[2]) / max(1, tot - ivc[0] - ivc[1] - ivc[2]), 2)
        # ritmo
        durs = Counter(self.q(x.dur) for x in mel)
        tn = sum(durs.values())
        r["figuras"] = sum(1 for v in durs.values() if v / tn >= 0.03)
        rs = Counter(rit[c] for c in cs if rit[c])
        top = rs.most_common(3)
        r["ritmo_compas_top1"] = round(100 * top[0][1] / con_mel, 1)
        r["ritmo_compas_top3"] = round(100 * sum(v for _, v in top) / con_mel, 1)
        r["ritmos_distintos_100c"] = round(100 * len(rs) / con_mel, 1)
        # densidad melódica (notas por pulso)
        r["notas_por_pulso"] = round(len(ms) / (dur_total / self.pulso), 2)
        # acompañamiento
        a = self.a
        pat = defaultdict(lambda: defaultdict(int))
        for p in self.acomp_p:
            for x in self.notas[p]:
                c = a.compas_de(x.t)
                pat[c][self.q(x.t - a.inicio[c])] += 1
        claves_ac = [tuple(sorted((o, min(k_, 3)) for o, k_ in pat[c].items())) for c in cs]
        ac = Counter(k_ for k_ in claves_ac if k_)
        tot_ac = sum(ac.values())
        acum, nf = 0, 0
        for _, v in ac.most_common():
            acum += v
            nf += 1
            if acum >= 0.8 * tot_ac:
                break
        r["acomp_figuras_80"] = nf
        r["acomp_top1"] = round(100 * ac.most_common(1)[0][1] / max(1, tot_ac), 1) if ac else 0
        tiradas_ac, run = [], 1
        for x, y in zip(claves_ac, claves_ac[1:]):
            if y == x and y:
                run += 1
            else:
                tiradas_ac.append(run)
                run = 1
        tiradas_ac.append(run)
        r["acomp_compases_por_cambio"] = round(statistics.mean(tiradas_ac), 2)
        # figura de acompañamiento por «familia» (onsets solamente): cuánto dura antes de cambiar
        fam = [tuple(sorted(pat[c])) for c in cs]
        tir, run = [], 1
        for x, y in zip(fam, fam[1:]):
            if y == x and y:
                run += 1
            else:
                tir.append(run)
                run = 1
        tir.append(run)
        r["acomp_onsets_compases_por_cambio"] = round(statistics.mean(tir), 2)
        r["acomp_onsets_tirada_max"] = max(tir)
        # tonalidad
        regs = self.tonalidad_por_compas()
        etiquetas = [(NOMBRES[k_[0]] + ("" if k_[1] else "m")) for _, _, k_ in regs]
        r["tonal_regiones"] = [f"{x}:{a_}-{b}" for (a_, b, _), x in zip(regs, etiquetas)]
        casa = regs[0][2]
        r["tonal_n"] = len(set(k_ for *_, k_ in regs))
        r["tonal_cambios"] = len(regs) - 1
        r["tonal_pct_casa"] = round(100 * sum(b - a_ + 1 for a_, b, k_ in regs if k_ == casa) / n, 1)
        r["tonal_vuelve"] = regs[-1][2] == casa or (regs[-1][2][0] == casa[0])
        # intensidad (clímax global): registro + densidad + dinámica
        din = {}
        nivel = 4
        din_ev = sorted([(e.t, e.valores[0]) for e in self.ev if e.tipo == "dinamica" and e.valores], key=lambda z: z[0])
        i = 0
        for c in cs:
            while i < len(din_ev) and din_ev[i][0] < a.inicio[c] + a.largo[c] - 1e-6:
                nivel = DIN.get(din_ev[i][1], nivel)
                i += 1
            din[c] = nivel
        ataq = Counter()
        for ns in self.notas.values():
            for x in ns:
                ataq[a.compas_de(x.t)] += 1
        pcm = self.por_compas(mel)
        reg = {c: max((m for *_, m in pcm[c]), default=None) for c in cs}
        def z(d):
            vs = [v for v in d.values() if v is not None]
            mu, sd = statistics.mean(vs), statistics.pstdev(vs) or 1
            return {k_: ((v - mu) / sd if v is not None else 0) for k_, v in d.items()}
        zr, za, zd = z(reg), z({c: ataq[c] / a.largo[c] for c in cs}), z(din)
        sc = [zr[c] + za[c] + zd[c] for c in cs]
        sm = [statistics.mean(sc[max(0, j - 2): j + 2]) for j in range(n)]
        jm = max(range(n), key=lambda j: sm[j])
        r["climax_intensidad_c"] = cs[jm]
        r["climax_intensidad_pct"] = round(100 * jm / n)
        r["din_max"] = max(din.values())
        # frases (heurística): cortes tras silencio ≥ 1 pulso o nota larga
        largos = sorted(x.dur for x in mel)
        med = statistics.median(largos)
        cortes = [self.t0]
        for x, y in zip(mel, mel[1:]):
            hueco = y.t - x.fin
            if hueco >= self.pulso - 1e-6 or (x.dur >= max(2 * self.pulso, 3 * med) - 1e-6):
                cortes.append(y.t)
        cortes.append(self.fin)
        long_c = statistics.mean(a.largo[c] for c in cs)
        frs = []
        for x, y in zip(cortes, cortes[1:]):
            L = (y - x) / long_c
            if frs and L < 1.5:
                frs[-1] += L
            else:
                frs.append(L)
        frs = [round(f) for f in frs if f > 0.25]
        r["frases_n"] = len(frs)
        r["frase_mediana"] = statistics.median(frs) if frs else None
        r["pct_frases_2_4_8"] = round(100 * sum(1 for f in frs if f in (2, 4, 8)) / max(1, len(frs)), 1)
        r["frases"] = frs
        # comienzo: compases antes de la melodía
        primera = mel[0].t
        r["intro_compases"] = round((primera - self.t0) / long_c, 1)
        # coda: compases tras la última aparición de la cabeza (c. 1–2 de la melodía, literal o transportada)
        c1 = [c for c in cs if lit[c]][:2]
        ultima = None
        for c in cs[2:]:
            if c in origen and origen[c] == c1[0] and cat[c] in ("literal", "transportada"):
                ultima = c
        r["ultima_cabeza_c"] = ultima
        r["pct_tras_ultima_cabeza"] = round(100 * (cs[-1] - ultima) / n, 1) if ultima else None
        r["cabeza_vuelve"] = sum(1 for c in cs if c in origen and origen[c] == c1[0] and cat[c] in ("literal", "transportada"))
        if self.plan and self.plan.get("secciones"):
            r["secciones_plan"] = [(s["id"], s["inicio"], s["fin"], s.get("tonalidad", "")) for s in self.plan["secciones"]]
        return r

    def mapa(self):
        cat, origen = self.clasificar()
        lit, tra, *_ = self.claves_mel()
        ret = self.retornos(lit, 4)
        rett = self.retornos(tra, 4)
        tex = self.retornos(self.claves_textura(), 4)
        regs = self.tonalidad_por_compas()
        ton = {}
        for a_, b, k_ in regs:
            for c in range(a_, b + 1):
                ton[c] = NOMBRES[k_[0]] + ("" if k_[1] else "m")
        sigla = {"literal": "L", "transportada": "T", "variada": "V", "ritmo": "r", "nueva": "N", "silencio": "-"}
        lineas = []
        for c in self.compases:
            o = origen.get(c)
            mel = " ".join(nombre_nota(m) for *_, m in lit[c][:6])
            extra = ""
            if c in tex:
                extra = f" TEX<{tex[c]}"
            elif c in ret:
                extra = f" RET<{ret[c]}"
            elif c in rett:
                extra = f" ret-t<{rett[c]}"
            lineas.append(f"{c:4d} {ton.get(c,''):5s} {sigla[cat[c]]} {('<'+str(o)) if o else '':6s}{extra:10s} {mel}")
        return "\n".join(lineas)


if __name__ == "__main__":
    orden = sys.argv[1]
    if orden == "medir":
        ids = sys.argv[2:] or (list(PIEZAS) + list(OBRAS))
        res = []
        for pid in ids:
            try:
                res.append(Pieza(pid).medir())
                print(f"ok {pid}", file=sys.stderr)
            except Exception as e:  # noqa: BLE001
                import traceback
                traceback.print_exc()
                print(f"FALLO {pid}: {e!r}", file=sys.stderr)
        out = Path(__file__).parent / "medidas.json"
        out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        print(out)
    elif orden == "mapa":
        print(Pieza(sys.argv[2]).mapa())


def resumen_mapa(pid):
    p = Pieza(pid)
    cat, origen = p.clasificar()
    lit, tra, *_ = p.claves_mel()
    retl = p.retornos(lit, 4)
    rett = p.retornos(tra, 4)
    tex = p.retornos(p.claves_textura(), 4)
    def etiqueta(c):
        if c in tex:
            return ("TEX", c - tex[c])
        if c in retl:
            return ("RET", c - retl[c])
        if c in rett:
            return ("RETt", c - rett[c])
        return ({"literal": "l", "transportada": "t", "variada": "v", "ritmo": "r", "nueva": "N", "silencio": "-"}[cat[c]], None)
    runs = []
    for c in p.compases:
        e = etiqueta(c)
        k = e if e[0] in ("TEX", "RET", "RETt") else ("otro", None)
        if runs and runs[-1][2] == k:
            runs[-1][1] = c
            runs[-1][3].append(e[0])
        else:
            runs.append([c, c, k, [e[0]]])
    out = []
    for a_, b, k, es in runs:
        if k[0] == "otro":
            cnt = Counter(es)
            out.append(f"{a_}-{b}: " + "".join(f"{x}{v}" for x, v in cnt.most_common()))
        else:
            out.append(f"{a_}-{b}: {k[0]}<{a_-k[1]}-{b-k[1]}")
    regs = p.tonalidad_por_compas()
    print(pid, len(p.compases), "c.,", round(p.minutos, 2), "min")
    print("  " + " | ".join(out))
    print("  TON: " + " ".join(f"{NOMBRES[k_[0]]}{'' if k_[1] else 'm'}:{a_}-{b}" for a_, b, k_ in regs))


if __name__ == "__main__" and sys.argv[1] == "resumen":
    for pid in sys.argv[2:]:
        resumen_mapa(pid)


def _runs_diagonal(cs, sim, minimo=4):
    """Compases en tiradas de ≥ minimo compases c..c+k parecidos a j..j+k (j < c), con sim(c, j)."""
    n = len(cs)
    marcado = {}
    for d in range(1, n):
        run = 0
        for i in range(d, n + 1):
            ok = i < n and sim(cs[i], cs[i - d])
            if ok:
                run += 1
            else:
                if run >= minimo:
                    for x in range(i - run, i):
                        marcado.setdefault(cs[x], cs[x - d])
                run = 0
    return marcado


def extra(p):
    cs = p.compases
    n = len(cs)
    lit, tra, rit, con = p.claves_mel()
    def sim_var(c, j):
        if not lit[c] or not lit[j]:
            return False
        if lit[c] == lit[j] or tra[c] == tra[j] or con[c] == con[j]:
            return True
        a_ = [m for *_, m in lit[c]]
        b = [m for *_, m in lit[j]]
        if len(a_) < 2 or len(b) < 2:
            return False
        if SequenceMatcher(None, a_, b, autojunk=False).ratio() >= 0.6:
            return True
        ia = [y - x for x, y in zip(a_, a_[1:])]
        ib = [y - x for x, y in zip(b, b[1:])]
        return SequenceMatcher(None, ia, ib, autojunk=False).ratio() >= 0.6
    rv = _runs_diagonal(cs, sim_var, 4)
    # material en cualquier pentagrama (línea superior de cada uno), transportado
    por_p = {}
    for s, ns in p.notas.items():
        linea = pe._linea(ns, alta=True)
        pc = p.por_compas(linea)
        por_p[s] = {}
        for c in cs:
            xs = pc.get(c, [])
            if len(xs) >= 3:
                m0 = xs[0][2]
                por_p[s][c] = tuple((o, d, m - m0) for o, d, m in xs)
    def sim_mat(c, j):
        kc = {por_p[s].get(c) for s in por_p} - {None}
        kj = {por_p[s].get(j) for s in por_p} - {None}
        return bool(kc & kj)
    rm = _runs_diagonal(cs, sim_mat, 4)
    # economía de células: pulsos cuya figura (ritmo + intervalos) ya ha sonado
    pul = p.pulso
    celdas = defaultdict(list)
    for x in p.mel:
        k = int((x.t - p.t0) / pul + 1e-6)
        celdas[k].append((p.q((x.t - p.t0) - k * pul), x.midi))
    vistos, rep, tot = set(), 0, 0
    for k in sorted(celdas):
        xs = celdas[k]
        if len(xs) < 2:
            continue
        key = tuple((o, m - xs[0][1]) for o, m in xs)
        tot += 1
        if key in vistos:
            rep += 1
        vistos.add(key)
    return {"pct_retorno_variado_4c": round(100 * len(rv) / n, 1),
            "pct_retorno_material_4c": round(100 * len(rm) / n, 1),
            "pct_pulsos_celula_repetida": round(100 * rep / max(1, tot), 1),
            "celulas_distintas_100p": round(100 * len(vistos) / max(1, tot), 1)}


if __name__ == "__main__" and sys.argv[1] == "extra":
    out = Path(__file__).parent / "extra.json"
    res = {}
    for pid in (sys.argv[2:] or (list(PIEZAS) + list(OBRAS))):
        res[pid] = extra(Pieza(pid))
        print(pid, res[pid], flush=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def tema_en_obra(p, largo_tema=8):
    """¿Cuánto de la obra es el tema inicial? Tiradas (≥ 4 c.) parecidas a los c. del tema, en cualquier pentagrama."""
    cs = p.compases
    n = len(cs)
    # el tema: los primeros `largo_tema` compases con melodía
    lit, tra, rit, con = p.claves_mel()
    ini = [c for c in cs if lit[c]][:largo_tema]
    tema = set(ini)
    por_p = {}
    for s, ns in p.notas.items():
        linea = pe._linea(ns, alta=True)
        pc = p.por_compas(linea)
        por_p[s] = {c: tuple(pc.get(c, [])) for c in cs}
    def sim(c, j, solo_mel):
        fuentes = p.mel_p if solo_mel else list(por_p)
        a_ = [m for *_, m in lit[j]]  # el tema en la melodía
        if len(a_) < 2:
            return False
        for s in fuentes:
            xs = por_p[s][c] if not solo_mel else lit[c]
            b = [m for *_, m in xs]
            if len(b) < 2:
                continue
            if xs == lit[j]:
                return "L"
            ia = [y - x for x, y in zip(a_, a_[1:])]
            ib = [y - x for x, y in zip(b, b[1:])]
            if ia == ib and [o for o, *_ in xs] == [o for o, *_ in lit[j]]:
                return "T"
            if SequenceMatcher(None, ia, ib, autojunk=False).ratio() >= 0.6 or SequenceMatcher(None, a_, b, autojunk=False).ratio() >= 0.6:
                return "V"
        return False
    res = {}
    for solo in (True, False):
        marcado = {}
        idx = {c: i for i, c in enumerate(cs)}
        apariciones = 0
        i = len(ini)
        while i < n:
            mejor = (0, None, [])
            for k, j in enumerate(ini):
                run, tipos = 0, []
                while i + run < n and k + run < len(ini):
                    t = sim(cs[i + run], ini[k + run], solo)
                    if not t:
                        break
                    tipos.append(t)
                    run += 1
                if run > mejor[0]:
                    mejor = (run, j, tipos)
            if mejor[0] >= 4:
                apariciones += 1
                for x in range(mejor[0]):
                    marcado[cs[i + x]] = mejor[2][x]
                i += mejor[0]
            else:
                i += 1
        tipos = Counter(marcado.values())
        suf = "mel" if solo else "tex"
        res[f"tema_pct_{suf}"] = round(100 * (len(marcado) + len(ini)) / n, 1)
        res[f"tema_apariciones_{suf}"] = apariciones
        res[f"tema_literal_frac_{suf}"] = round(100 * tipos["L"] / max(1, len(marcado)), 1)
        res[f"tema_compases_{suf}"] = sorted(marcado)
    return res


if __name__ == "__main__" and sys.argv[1] == "tema":
    out = Path(__file__).parent / "tema.json"
    res = {}
    for pid in (sys.argv[2:] or (list(PIEZAS) + list(OBRAS))):
        r = tema_en_obra(Pieza(pid))
        res[pid] = r
        print(pid, {k: v for k, v in r.items() if "compases" not in k}, flush=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
