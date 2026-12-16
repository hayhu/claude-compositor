# -*- coding: utf-8 -*-
"""F6–F7: particellas y obra del Nocturno de las dos orillas (método 2.2).

    python gen_obra.py                      → particella-a.ly, particella-b.ly, climax-x.ly, climax-y.ly y
                                              ../nocturno-dos-orillas.ly (mapa a, clímax x)
    python gen_obra.py --mapa b --climax y  → elegir otra combinación para la obra

Cada compás: v (violonchelo, \\fixed c), H (dos medios compases: (bajo, nota, nota) en \\fixed c; o el acorde de
la m.d. en B), dm (la m.d. cuando canta, \\fixed c'), y opcionales p (dinámica del piano), t (tempo en negras).
La textura la da la sección:
  barc  barcarola de la m.i. por medio compás (bajo en corchea + dos notas del acorde), la m.d. canta o calla;
  B     la m.i. el bajo en negras con puntillo; la m.d. acordes repetidos en corcheas (palpitante);
  lit   m.i. y m.d. literales (el recitativo).
En la particella (dúo de la obra entera), la m.i. es solo el bajo (negras con puntillo) y la m.d. solo cuando canta.
"""
import argparse
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb6 import bar, escribir  # noqa: E402


def B(v, h1, h2=None, dm=None, **kw):
    d = {"v": v, "H": [h1, h2 or h1], "dm": dm}
    d.update(kw)
    return d


# --------------------------------------------------------------------------- material A (el tema, b2)
I = ("fis,", "cis", "a")
TEMA_ANT = [  # c. 3–10
    B("\\clef tenor cis'4\\p cis'8 fis'4( gis'8)", I),
    B("a'4.~ a'4 gis'8", I, ("e,", "cis", "a")),
    B("fis'4 fis'8 b'4( a'8)", ("d,", "a,", "fis"), ("d,", "b,", "a")),
    B("a'4.~ a'4 gis'8", ("cis,", "e", "a")),
    B("fis'4(\\< gis'8 a'4 b'8)", ("d,", "b,", "fis"), ("a,,", "d", "fis")),
    B("d''4(\\mp cis''8 b'4 gis'8)", ("gis,,", "d", "b")),
    B("a'4.(\\> gis'4.)", ("cis,", "fis", "a"), ("cis,", "eis", "gis")),
    B("eis'4.~ eis'4\\! r8", ("cis,", "gis,", "cis"), ("cis,", "gis,", "eis")),
]
TEMA_CON = [  # c. 11–18: el bloque de 4 igual; cambia la cadencia (sube a Mi5; la napolitana; Sol♮–Fa♯–Mi♯)
    B("cis'4\\p cis'8 fis'4( gis'8)", I),
    B("a'4.~ a'4 gis'8", I, ("e,", "cis", "a")),
    B("fis'4 fis'8 b'4( a'8)", ("d,", "a,", "fis"), ("d,", "b,", "a")),
    B("a'4.~ a'4 gis'8", ("cis,", "e", "a")),
    B("b'4(\\< cis''8 d''4 e''8)", ("d,", "b,", "fis"), ("b,,", "fis,", "d")),
    B("d''4.(\\mp b'4 g'8)", ("d,", "b,", "fis")),
    B("fis'4(\\> eis'8 gis'4 b'8)", ("cis,", "gis", "b"), ("cis,", "eis", "gis")),
    B("a'4.~\\pp a'4 r8", I),
]
INTRO = [
    B("R2.", I, p="\\mp"),
    B("R2.", I, ("fis,", "d", "b")),
]
# Transición: la m.d. canta la cabeza del tema dos compases (otro portador) y el vc contesta abajo; c. 21–24 el vc
# retoma la célula y la sube en secuencia (Fa♯–Si, Sol♯–Do♯, La–Re) hacia la SC en La (V/III). Tras el tercer juicio
# J2 de las particellas, la transición deja de ser una tercera exposición del tema: dos compases, y la secuencia.
TR = [
    B("\\clef bass a2.\\pp", I, dm="cis'4\\mp cis'8 fis'4( gis'8)", p="\\mp"),
    B("a4.( cis'4.)", I, ("e,", "cis", "a"), dm="a'4.~ a'4 gis'8"),
    B("\\clef tenor fis'4\\p fis'8 b'4( a'8)", ("d,", "b,", "fis"), iz="d,4 <b, fis>8 d,4 <b, fis>8"),
    B("gis'4 gis'8 cis''4( b'8)", ("e,", "b,", "d"), iz="e,4 <b, d>8 e,4 <b, d>8"),
    B("a'4\\< a'8 d''4( cis''8)", ("fis,", "cis", "a"), ("d,", "a,", "fis"), iz="fis,4 <cis a>8 d,4 <a, fis>8"),
    B("b'4.~\\mp b'4 r8", ("e,", "gis,", "b,"), iz="e,4 <gis, b,>8 e,4."),
]
# --------------------------------------------------------------------------- material B (la otra orilla)
# Hemiolia: tres negras por compás contra el 6/8 del piano. H = (bajo \fixed c, acorde de la m.d. \fixed c').
BB = [
    B("e'4(\\mp fis'4 gis'4~", ("a,", "<a, cis e>"), p="\\p"),
    B("gis'4 e''4 d''4)", ("b,", "<b, d e>"), ("cis", "<a, cis e>")),
    B("cis''4( b'4 a'4~", ("d", "<fis, a, d>"), ("d", "<f, a, d>")),
    B("a'4 gis'4) r4", ("e", "<b, d>"), ("e", "<b, d>"), dm="r2 a'8( gis'8)"),
    B("a'4( b'4 cis''4", ("a,", "<e, a, cis>"), ("g,", "<a, e>")),
    B("d''4 cis''4 b'4)", ("fis,", "<a, cis fis>")),
    B("a'4( g'4 e'4~", ("a,", "<a, cis e>")),
    B("e'4 fis'4) r4", ("d,", "<a, d>"), dm="r2 e'8( fis'8)"),
    B("fis'4(\\< a'4 d''4~", ("d,", "<fis, a, d>"), ("b,,", "<fis, b, d>"), p="\\<"),
    B("d''4 cis''4 b'4)", ("b,,", "<fis, b, d>"), ("gis,,", "<b, d>")),
    B("b'4( cis''4 d''4~\\f", ("cis,", "<gis, eis>"), p="\\f"),
    B("d''4\\> cis''4 b'4~", ("eis,", "<gis, cis>"), p="\\>"),
    B("b'4 gis'2)\\p\\fermata", ("cis,", "<gis, cis eis>"), p="\\p", dm="<gis, cis eis>2.\\fermata", iz="cis,2.\\fermata"),
]
# --------------------------------------------------------------------------- recitativo (firma)
RECIT = [
    {"v": "\\clef tenor cis''4.\\fermata\\p^\\markup \\italic \"Recitativo, senza misura\" cis'8( b a)",
     "i": "R2.", "d": "R2.", "t": 60, "ped": "s2.\\sustainOff"},
    {"v": "\\clef bass gis4(\\> fis8 eis4 cis8)", "i": "R2.", "d": "R2.", "t": 66},
    {"v": "cis,4.\\fermata\\pp g,8(\\< fis, eis,)", "i": "R2.", "d": "R2.", "t": 56},
    {"v": "fis,8( cis eis b4.\\fermata\\p)", "i": "r4. cis,4.\\fermata", "d": "r4. <cis eis gis>4.\\fermata",
     "p": "s4. s4.\\pp", "t": 60, "ped": "s4. s4.\\sustainOn"},
]
# --------------------------------------------------------------------------- A′ (el tema sobre otro bajo)
C64 = ("cis,", "fis", "a")
V7 = ("cis,", "eis", "b")
APRIMA = [
    B("\\clef tenor cis'4\\p cis'8 fis'4( gis'8)", C64, ("cis,", "eis", "gis"), p="\\pp", iz="cis,8 fis a cis' a fis"),
    B("a'4.~ a'4 gis'8", C64, V7, dm="r8 cis'8(\\p cis' fis'4 gis'8)", iz="cis,8 fis a cis' b eis"),
    B("fis'4 fis'8 b'4( a'8)", ("cis,", "fis", "b"), C64, dm="d'4.~ d'4 r8", iz="cis,8 fis b d' b fis"),
    B("a'4.~ a'4 gis'8", C64, V7, dm="r8 cis'8( cis' fis'4 gis'8)", iz="cis,8 fis a cis' b eis"),
    B("fis'4(\\< gis'8 a'4 b'8)", ("d,", "a,", "fis"), ("d,", "b,", "fis"), dm="d'4.~ d'4 r8", p="\\<"),
    B("d''4( cis''8 b'4 gis'8)", ("b,,", "fis,", "d"), ("gis,,", "d", "b")),
    B("a'4.(\\mf gis'4.)", ("cis,", "fis", "a"), ("cis,", "eis", "gis"), p="\\mf"),
    B("eis'4.(\\< fis'4 gis'8)", ("cis,", "gis,", "cis"), ("gis,,", "b,", "eis")),
]
CLIMAX = {
    # x: ARMÓNICO. El tema sube una 8.ª (c. 50) y el suspiro La–Sol♯ se vuelve La–Sol♮ sobre la napolitana (c. 52,
    # ff): la promesa con su acorde. El bajo baja Fa♯–Mi–Re–Si (el lamento) a la napolitana y sube a Do♯.
    "x": [
        B("\\clef treble cis''4\\f cis''8 fis''4( gis''8)", I, ("e,", "cis", "a"), p="\\f", dm="<fis a>4. <e a>4."),
        B("a''4.~\\< a''4 gis''8", ("d,", "a,", "fis"), dm="<d fis a>4. <d fis a>4."),
        B("g''4.~\\ff g''4 fis''8", ("b,,", "b,", "d"), dm="<b d' b'>4. <b d' b'>4.", p="\\ff", t=72),
        B("fis''4.(\\> eis''4.)", ("cis,", "fis", "a"), ("cis,", "gis,", "b,"), dm="<fis a cis'>4. <gis b cis'>4.",
          p="\\>", t=74),
        B("\\clef tenor cis''4.(\\> gis'4.)", ("cis,", "gis,", "b,"), ("cis,", "eis", "b"), dm="<gis b>2.", t=72),
    ],
    # y: REGISTRAL. Cadencia rota (V → VI, c. 50) y la cima Si5 como 7.ª de V7 sobre el Do♯ (c. 52, ff).
    "y": [
        B("cis''4\\f cis''8 fis''4( gis''8)", ("d,", "a,", "fis"), p="\\f", dm="<d fis a>4. <d fis a>4."),
        B("a''4.~\\< a''4 gis''8", ("b,,", "fis,", "d"), ("bis,,", "fis,", "dis"), dm="<d fis a>4. <dis fis a>4."),
        B("b''4.(\\ff a''4 gis''8)", ("cis,", "gis,", "eis"), dm="<eis gis b>4. <eis gis b>4.", p="\\ff", t=72),
        B("fis''4.(\\> eis''4.)", ("cis,", "fis", "a"), ("cis,", "gis,", "b,"), dm="<fis a cis'>4. <gis b cis'>4.",
          p="\\>", t=74),
        B("cis''4.(\\> gis'4.)", ("cis,", "gis,", "b,"), dm="<gis b>2.", t=72),
    ],
}
# --------------------------------------------------------------------------- coda: B en la tónica, las dos voces juntas
FISM = ("fis,", "cis", "ais")
CODA = [
    B("cis'4(\\p dis'4 eis'4~", FISM, ("fis,", "gis", "b"), dm="ais4( b4 cis'4~", p="\\p", t=78, iz="fis,8 cis ais cis' b gis"),
    B("eis'4 fis'4 gis'4)", ("fis,", "gis", "b"), dm="cis'4 dis'4 eis'4)", iz="fis,8 gis b cis' b gis"),
    B("ais'4( gis'4 fis'4~", FISM, ("fis,", "dis", "b"), dm="fis'4( eis'4 dis'4~", iz="fis,8 cis ais dis' b fis"),
    B("fis'4 eis'4) r4", ("fis,", "gis", "b"), dm="dis'4 cis'4) r4", iz="fis,8 gis b cis' b gis"),
    B("cis'4.(\\p^\\markup \\italic espress. b4 a8)", ("fis,", "cis", "fis"), ("d,", "a,", "d"), dm="a4.( gis4 fis8)",
      p="\\pp"),
    B("g4.( fis4.)", ("d,", "a,", "d"), ("cis,", "gis,", "cis"), dm="b4.( a4.)"),
    B("eis4( fis8 gis4.)", ("cis,", "gis,", "cis"), dm="gis4( a8 b4.)", t=72),
    B("\\clef bass fis2.~", FISM, dm="ais2.", t=70),
    B("fis2.~", FISM, dm="cis'4(\\ppp cis'8 fis'4.~", t=66),
    B("fis2.\\fermata", ("fis,", "cis", "ais"), dm="fis'2.)\\fermata", t=60),
]


def up8(acorde):
    """Un acorde escrito en \fixed c' («<a, cis e>») a \fixed c (la misma altura: «<a cis' e'>»)."""
    notas = acorde.strip("<>").split()
    return "<" + " ".join(n[:-1] if n.endswith(",") else n + "'" for n in notas) + ">"


def barc(H):
    return " ".join(f"{b}8 {x} {y}" for b, x, y in H)


def bajo(H):
    b1, b2 = H[0][0], H[1][0]
    return f"{b1}2." if b1 == b2 else f"{b1}4. {b2}4."


def ped(H):
    return "onoff" if H[0][0] == H[1][0] else "medio"


def render(secs, particella):
    out = []
    for s in secs:
        bars = []
        for k, c in enumerate(s["bars"]):
            if "H" not in c:
                d = dict(c)
                if particella:
                    d.pop("ped", None)
                bars.append(d)
                continue
            H, extra = c["H"], {x: c[x] for x in ("p", "t", "m") if x in c}
            if particella:
                i = bajo(H)
                d = c["dm"] or "R2."
                if s["tex"] == "B":
                    d = "R2."
                bars.append(bar(c["v"], i, d, ped="", **extra))
            elif s["tex"] == "B":
                # el 6/8 audible: el bajo en corchea y el acorde en las dos corcheas siguientes, por medio compás;
                # la m.d. calla y contesta en los silencios del violonchelo (crítica 1, mejora 1)
                i = c.get("iz") or " ".join(f"{b}8 {up8(ch)}8 q" for b, ch in H)
                bars.append(bar(c["v"], i, c["dm"] or "R2.", ped=ped(H), **extra))
            else:
                bars.append(bar(c["v"], c.get("iz") or barc(H), c["dm"] or "R2.", ped=c.get("ped0") or ped(H), **extra))
        sec = {k: v for k, v in s.items() if k not in ("bars", "tex")}
        sec["bars"] = bars
        out.append(sec)
    return out


def obra(mapa="a", climax="x"):
    intro = {"id": "Intro", "tex": "barc", "bars": [dict(INTRO[0], ped0="on")] + INTRO[1:], "rotulo": False, "clave_i": "bass"}
    a1 = {"id": "A1", "tex": "barc", "bars": TEMA_ANT + TEMA_CON, "rotulo": "A", "barra": ""}
    tr = {"id": "TR", "tex": "barc", "bars": TR, "rotulo": False, "barra": ""}
    bb = {"id": "B", "tex": "B", "bars": BB, "key": "a \\major", "rotulo": "B", "tempo_txt": "Poco più mosso",
          "tempo_imp": 56}
    for c in bb["bars"][1:]:
        c.setdefault("t", 84)
    rec = {"id": "Recit", "tex": "lit", "bars": RECIT, "key": "fis \\minor", "rotulo": False}
    ap = {"id": "Aprima", "tex": "barc", "bars": APRIMA + CLIMAX[climax], "rotulo": "A′", "tempo_txt": "Tempo I",
          "tempo_imp": 52}
    coda = {"id": "Coda", "tex": "barc", "bars": CODA, "rotulo": "Coda"}
    if mapa == "a":
        return [intro, a1, tr, bb, rec, ap, coda]
    # mapa b: sin transición (A1 → B directo), el recitativo después del clímax, como puente a la coda.
    ap_b = dict(ap, key="fis \\minor")
    rec_b = dict(rec, key=None)
    return [intro, a1, dict(bb), ap_b, rec_b, coda]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mapa", default="a")
    ap.add_argument("--climax", default="x")
    a = ap.parse_args()
    for m in ("a", "b"):
        n = escribir(AQUI / f"particella-{m}.ly", render(obra(m, "x"), True), "Particella", subtitulo="",
                     comentario=f"particella {m}")
        print("particella", m, n)
    for cx in ("x", "y"):
        n = escribir(AQUI / f"climax-{cx}.ly", render(obra("a", cx), False), "Nocturno", subtitulo="",
                     comentario=f"clímax {cx}")
        print("climax", cx, n)
    n = escribir(AQUI.parent / "nocturno-dos-orillas.ly", render(obra(a.mapa, a.climax), False),
                 "Nocturno de las dos orillas", subtitulo="para violonchelo y piano",
                 comentario=f"generado por candidatos/gen_obra.py (mapa {a.mapa}, clímax {a.climax})")
    print("obra", n)


if __name__ == "__main__":
    main()
