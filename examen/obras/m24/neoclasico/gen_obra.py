# -*- coding: utf-8 -*-
"""Gavota neoclásica en re mayor (examen m24, `neoclasico`): particellas (F6) y partitura (F7) desde un solo origen.
    python examen/obras/m24/neoclasico/gen_obra.py particellas     # candidatos/neo-particella-a.ly y -b.ly
    python examen/obras/m24/neoclasico/gen_obra.py climax          # candidatos/neo-climax-x.ly y -y.ly
    python examen/obras/m24/neoclasico/gen_obra.py obra [a|b]      # neoclasico.ly
Violín y m.d. en \\fixed c' (d' = Re5), m.i. en \\fixed c (d = Re3): alturas reales.
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "candidatos"))
from lyb import escribir  # noqa: E402


def B(v=None, d=None, i=None, **kw):
    out = dict(kw)
    for k, x in (("v", v), ("d", d), ("i", i)):
        if x is not None:
            out[k] = x
    return out


# ---------------------------------------------------------------- Gavota (c. 0–16): el tema A y su repetición escrita
ANA = B("a4-.\\mf b-.", "r2", "r2")
TEMA_V = ["d'4-. a-. fis'-. d'-.", "g'2 fis'4( e')", "d'4-. bes( a) d'-.", "e'2 a4( b)",
          "d'4-. a-. fis'-. d'-.", "g'2 b'4( a')", "g'4-. e'-. cis'-. e'-."]
TEMA_I = ["d1", "b,2 a,2", "bes,2 e2", "a,2 cis2", "d1", "b,2 g,2", "e2 a,2"]   # F9 R1: sin 8.as con el canto
SECO = ["r4 <d fis>-. r <fis a>-.", "r4 <b d'>-. r <a cis'>-.", "r4 <d f>-. r <cis g>-.", "r4 <cis e>-. r <e g>-.",
        "r4 <d fis>-. r <fis a>-.", "r4 <b d'>-. r <b d'>-.", "r4 <g b>-. r <g a>-."]
GAV1 = [B(v, d, i) for v, d, i in zip(TEMA_V, SECO, TEMA_I)]
GAV1[0]["p"] = "\\mf"
GAV1.append(B("d'2 a4-.\\p b-.", "r4 <fis a>-. r2", "d2 r2"))            # c. 8: CAP limpia; anacrusa en eco
# la repetición escrita (c. 9–16): eco en p; el cambio colocado está en las capas: el bajo camina en negras
# (bajo.neo-caminante) y la m.d. deja el acorde seco por una línea de tenor; la cadencia se tuerce por semitono:
# ♭II7 (Mi♭7) por V7 (cad.neo-torcida)
TENOR = ["fis4( g fis g)", "b4( cis' d' g)", "f4( d cis b,)", "cis4( b, cis d)", "fis4( g fis g)", "b4( a g cis')"]
CAMINA = ["d4 cis d b,", "g,4 b, a, g,", "bes,4 f e gis,", "cis4 a, e a,", "d4 cis d b,", "g,4 fis, e, a,"]
GAV2 = [B(v, d, i) for v, d, i in zip(TEMA_V[:6], TENOR, CAMINA)]
GAV2[0]["p"] = "\\p"
GAV2 += [B("g'4-. e'-. es'( des')", "d'2 <g bes>2", "b,2 es2"),
         B("d'2 r2", "fis2 r2", "d2 r2")]

# ---------------------------------------------------------------- Musette en re menor (c. 17–26), sobre el bordón
BORDON = "<d, a,>1"
CANTO = ["a4( d') e'( f')", "g'2 f'4( e')", "d'4( b) c'( a)", "e'2( d'2)"]          # dórico (Si♮), sin sensible
CANTO2 = ["a4( d') e'( f')", "g'2 a'4( g')", "f'4( e') c'( e')", "<f d'>2 r2"]           # cadencia modal: v menor → i
AL_AIRE = "<d a>4-- q-- q-- q--"
ALTO = ["d4( f e d)", "d4( e f g)", "a4( g e f)", "g4( f d e)"]   # contracanto por grados, contrario al canto


def musette(orden):
    """orden «piano»: canta el piano y el violín hace el bordón al aire; luego al revés. «violin»: al revés."""
    out = []
    for k in range(4):
        if orden == "piano":
            out.append(B(AL_AIRE if k < 3 else "<d a>2-- r2", CANTO[k], BORDON, pd=CANTO[k], b=BORDON))
        else:
            out.append(B(CANTO[k], ALTO[k], BORDON))   # la m.d., un contracanto de alto sobre el bordón
    for k in range(4):
        if orden == "piano":
            out.append(B(CANTO2[k], ALTO[k], BORDON))
        else:
            out.append(B(AL_AIRE if k < 3 else "<d a>2-- r2", CANTO2[k], BORDON, pd=CANTO2[k], b=BORDON))
    out[0]["p"] = "\\p"
    return out


RT = [B("cis'4(\\< e') a'( g')", "<e a>2 <e a>2", "a,1"),
      B("fis'4( e')\\! a4-.\\mf b-.", "<cis g>2 r4 a,4", "a,2 r2")]

# ---------------------------------------------------------------- Gavota abreviada (c. 27–34)
# mapa a: el tema con la m.d. en canon a un tiempo, una 8.ª abajo (el clímax textural); la cadencia final, torcida
CANON = ["b,4 d a, fis", "d4 g2 fis4", "e4 d bes, a,", "d4 e2 a,4", "b,4 d a, fis", "d4 g2 b4"]
REG_A = [B(v, d, i) for v, d, i in zip(TEMA_V[:6], CANON, TEMA_I[:6])]
REG_A[0]["p"] = "\\f"
FINAL = [B("g'4-.^\\markup { \\italic rit. } e'-. bes'(\\> g')", "b4( d') <g bes des'>2", "e2 es2", t=None),
         B("<d' a'>2->\\p r2", "<fis a d'>2-> r2", "<d, d>2-> r2")]
# mapa b: el tema sin canon, con un bajo nuevo que baja por grados (otra capa que cambia)
BAJO_B = ["d2 cis2", "b,2 cis2", "g,2 a,2", "a,2 a,2", "d2 cis2", "b,2 g,2"]
REG_B = [B(v, d, i) for v, d, i in zip(TEMA_V[:6], SECO[:6], BAJO_B)]
REG_B[0]["p"] = "\\mf"
# en la vuelta, la m.d. evita doblar la sensible y completa el V7 (c. 28–30)
REG_B[1]["d"] = "r4 <b d'>-. r <e a>-."
REG_B[2]["d"] = "r4 <d f>-. r <e a>-."
REG_B[3]["d"] = "r4 <cis e>-. r <cis g>-."


def reg_climax(c):
    """F6, el clímax de la gavota abreviada: X gana Re6 por grados en el c. 32; Y sube la cabeza una 8.ª (terraza) y
    toca Sol6 en el c. 32."""
    r = [dict(x) for x in REG_B]
    if c == "x":
        r[4] = dict(r[4], v="d'4-.\\< a-. fis'-. a'-.")
        r[5] = dict(r[5], v="g'4( b') d''(\\f b')")
    else:
        r[4] = dict(r[4], v="d''4-.\\ff a'-. fis''-. d''-.")
        r[5] = dict(r[5], v="g''2 b'4( a')")
    return r


def secciones(mapa, reg=None):
    rt = [dict(x) for x in RT]
    if mapa == "b":
        rt[1] = dict(rt[1], d="<cis g>2 r2")
    return [
        dict(id="Gavota", bars=[ANA] + GAV1 + GAV2, rotulo=False),
        dict(id="Musette", bars=musette("piano" if mapa == "a" else "violin"), key="d \\minor", rotulo=False),
        dict(id="RT", bars=rt, key="d \\major", rotulo=False),
        dict(id="Gavota2", bars=(reg or (REG_A if mapa == "a" else REG_B)) + FINAL, rotulo=False),
    ]


def revision_r1(secs):
    """F9, ronda 1 (mejoras 2 y 3 de la crítica): una célula de corcheas antes de cada cadencia (c. 7, 15, 33) y la
    cima ganada por grados y sostenida (c. 31–32, el bajo en negras); en la musette (c. 21–24) el bordón queda solo
    en el violín, en blancas, y la m.i. hace una línea por grados bajo el canto del piano."""
    gav, mus, rt, gav2 = [[dict(b) for b in s["bars"]] for s in secs]
    gav[7]["v"] = "g'4-. fis'8( e') cis'4-. d'8( e')"                       # c. 7
    gav[15]["v"] = "g'4-. fis'8( e') es'4( des')"                           # c. 15
    gav2[4]["i"] = "d4 cis b, fis,"                                         # c. 31
    gav2[5] = dict(gav2[5], v="g'8( a' b' cis'') d''2\\f", d="r4 <a e'>-. r <b d'>-.", i="e,4 a, b,2")  # c. 32
    gav2[6]["v"] = "g'4-.^\\markup { \\italic rit. } fis'8( e') bes'4(\\> g')"   # c. 33
    BAJO_M = ["d4( c b, a,)", "g,4( a, b, a,)", "d4( c a, a,)", "d,2 r2"]
    for k in range(4):                                                      # c. 21–24
        mus[4 + k]["v"] = "<d a>2-- q2--" if k < 3 else "<d a>2-- r2"
        mus[4 + k]["i"] = BAJO_M[k]
        mus[4 + k].pop("b", None)
    for s, bars in zip(secs, (gav, mus, rt, gav2)):
        s["bars"] = bars
    return secs


KW = dict(compas="4/4", sil="s1", rest="R1", anacrusa="2", tempo_txt="Allegretto", tempo_unidad="4", tempo=104,
          key0="d \\major")

if __name__ == "__main__":
    que = sys.argv[1] if len(sys.argv) > 1 else "particellas"
    if que == "particellas":
        for m in "ab":
            s = secciones(m)
            if m == "a":  # en la particella, el canon de la m.d. es parte del dúo
                s[-1]["bars"] = [dict(b, pd=b["d"]) for b in s[-1]["bars"][:6]] + s[-1]["bars"][6:]
            print(m, escribir(AQUI / "candidatos" / f"neo-particella-{m}.ly", s, f"Particella {m.upper()}",
                              particella=True, compositor="", **KW))
    elif que == "climax":
        for c in "xy":
            print(c, escribir(AQUI / "candidatos" / f"neo-obra-climax-{c}.ly", secciones("b", reg_climax(c)),
                              f"Gavota {c.upper()}", compositor="", **KW))
    elif que == "obra":  # F6: particella b (2–0) y clímax X (2–0)
        m = sys.argv[2] if len(sys.argv) > 2 else "b"
        secs = secciones("b", reg_climax("x"))
        if m == "r1":
            secs = revision_r1(secs)
        print("obra", m, escribir(AQUI / "neoclasico.ly", secs, "Gavota",
                                  subtitulo="para violín y piano", compositor="Claude (examen m24)", **KW))
