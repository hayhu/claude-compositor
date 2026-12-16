# -*- coding: utf-8 -*-
"""F5: tres candidatos de tema (período de 16 c., 8 + 8, oración en cada mitad), cada uno como dúo con el
acompañamiento mínimo del piano (bajo + figura abierta en corcheas; m.d. en díadas por encima del violonchelo).

    python gen_temas.py   → tema-a.ly, tema-b.ly, tema-c.ly

a  «la cabeza que sube y gira»: La3–Re4–Fa4 (la tríada, una vez: el nombre), el Fa se queda y cruza la barra, y
   gira Fa–Mi–Re–Mi; su versión en dominante La–Do♯–Sol gira a Fa. Continuación: secuencia que baja en un compás
   (Si♭–La–Sol | La–Sol–Fa), corcheas en medio compás, semicadencia con retardo 4–3.
b  «la nota repetida y el salto a contratiempo»: La3 repetido y salto de 8.ª a la corchea débil (La4) que vuelve
   al centro; la versión en dominante salta a la 7.ª (Sol4). Continuación con la nota repetida y saltos de 6.ª.
c  «el suspiro que baja»: La4 que se queda y baja; la 7.ª de la dominante que se resuelve (Sol–Fa) como suspiro;
   repetición en secuencia una 3.ª más abajo sobre un bajo que baja (Re–Do♯–Re | Si♭ | Sol–La).
Los tres cierran el consecuente con la hemiolia (recurso firma).
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from lyb import construir, escribir  # noqa: E402


def f(b, x, y):
    return f"{b}8 {x} {y}"


I = f("d,", "a,", "f")
BAJO_AB = {
    1: f"{I} {I}",
    2: f"{I} " + f("cis,", "a,", "e"),
    3: f("a,,", "e,", "cis") + " " + f("a,,", "e,", "cis"),
    4: f"{I} {I}",
    5: f("g,", "d", "bes") + " " + f("c,", "g,", "e"),
    6: f("f,", "c", "a") + " " + f("bes,,", "f,", "d"),
    7: f("g,,", "e,", "bes,") + " " + f("g,,", "d", "bes,"),
    8: f("a,,", "e,", "a,") + " " + f("a,,", "e,", "cis"),
    15: "g,,8 bes, a,,8 e, a,,8 g,",
    16: f"{I} {I}",
}
DER_AB = {
    1: "<a d'>2.", 2: "<a d'>4. <a cis'>4.", 3: "<cis' e'>2.", 4: "<a d'>2.",
    5: "<d' g'>4. <c' e'>4.", 6: "<c' f'>4. <d' f'>4.", 7: "<bes e'>4. <bes d'>4.", 8: "<e' a'>4. <cis' e'>4.",
    15: "<bes d'>4 <a cis'> <a cis'>", 16: "<a d'>2.",
}
BAJO_C = {
    1: f"{I} {I}",
    2: f("cis,", "a,", "e") + f" {I}",
    3: f("bes,,", "f,", "d") + " " + f("bes,,", "f,", "d"),
    4: f("g,,", "e,", "bes,") + " " + f("a,,", "e,", "cis"),
    5: f("g,", "d", "bes") + " " + f("g,", "d", "bes"),
    6: f("f,", "c", "a") + " " + f("f,", "c", "a"),
    7: f("g,,", "e,", "bes,") + " " + f("a,,", "e,", "cis"),
    8: f("a,,", "e,", "a,") + " " + f("a,,", "e,", "cis"),
    15: BAJO_AB[15],
    16: BAJO_AB[16],
}
DER_C = {
    1: "<d' f'>2.", 2: "<cis' e'>4. <d' a'>4.", 3: "<d' f'>2.", 4: "<g bes>4. <a e'>4.",
    5: "<d' g'>2.", 6: "<c' f'>2.", 7: "<bes e'>4. <a cis'>4.", 8: "<e' a'>2.",
    15: DER_AB[15], 16: DER_AB[16],
}
CAD = {15: "g'4( f' e')", 16: "d'4. r4."}
MEL = {
    "a": ["a4( d'8 f'4.~", "f'8 e' d' e'4.)", "a4( cis'8 g'4.~", "g'8 f' e' f'4.)",
          "bes'4( a'8 g'4.)", "a'4( g'8 f'4.)", "e'8( f' g' f' e' d'~", "d'4 cis'8 e'4.)"],
    "b": ["a4 a8 a8( a'8 f'8)", "d'4.~ d'8 cis'( e')", "a4 a8 a8( g'8 e'8)", "f'4.~ f'8 e'( d')",
          "d'8 d'( bes') g'4.", "c'8 c'( a') f'4.", "e'8 e'( g') f'( e' d'~", "d'4 cis'8 e'4.)"],
    "c": ["a'4.~ a'8 g'( f')", "g'4.( f'4.)", "f'4.~ f'8 e'( d')", "e'4.( cis'4.)",
          "d'8( g' bes') a'4( g'8)", "c'8( f' a') g'4( f'8)", "bes8( e' g') f'4( e'8)", "cis'2."],
}


def candidato(letra):
    m = MEL[letra]
    bajo, der = (BAJO_C, DER_C) if letra == "c" else (BAJO_AB, DER_AB)
    bars = []
    for c in range(1, 17):
        k = c - 8 if 9 <= c <= 14 else c
        v = m[k - 1] if c <= 14 else CAD[c]
        b = {"v": v, "i": bajo[k], "d": der[k], "ped": "on" if c == 1 else "onoff"}
        if c == 1:
            pri, resto = v.split(" ", 1)
            b["v"] = pri + "\\p " + resto
            b["p"] = "\\p"
        if c == 15:
            b["t"] = 66
        if c == 16:
            b["t"] = 70
        bars.append(b)
    sec = [{"id": "T", "bars": bars, "rotulo": False}]
    return construir(sec, f"Tema {letra}", comentario=f"Candidato de tema {letra} (m29, lento-chelo)",
                     sin_marcas=True)


if __name__ == "__main__":
    for x in "abc":
        escribir(AQUI / f"tema-{x}.ly", candidato(x))


# Prueba de potencial (tema.potencial): por candidato, 4 c. de fragmentación, una secuencia de 2 eslabones (2 c.)
# y un cambio de modo o de registro (2 c.), como dúo (violonchelo y bajo).
POT = {
    "a": [("a4( d'8 f'4.)", "d,4. d,4."), ("bes4( d'8 f'4.)", "g,4. g,4."),
          ("a8( d' f') bes( d' f')", "f,4. bes,,4."), ("a8( d') f'( e') d'( cis')", "a,,4. a,,4."),
          ("a4( d'8 f'4.~", "d,4. d,4."), ("f'8 e' d' e'4.)", "d,4. cis,4."),
          ("a4( d'8 fis'4.~", "d,4. d,4."), ("fis'8 e' d' e'4.)", "fis,4. a,,4.")],
    "b": [("a4 a8 a8( a'8 f'8)", "d,4. d,4."), ("bes4 bes8 bes8( bes'8 g'8)", "g,4. g,4."),
          ("a8 a( a') bes bes( bes')", "f,4. g,4."), ("a8 a( f') e'4.", "a,,4. a,,4."),
          ("a4 a8 a8( a'8 f'8)", "d,4. d,4."), ("c'4 c'8 c'8( c''8 a'8)", "f,4. f,4."),
          ("a4 a8 a8( a'8 fis'8)", "d,4. d,4."), ("d'4.~ d'8 cis'( e')", "fis,4. a,,4.")],
    "c": [("a'4.~ a'8 g'( f')", "d,4. d,4."), ("a'4.~ a'8 g'( f')", "c,4. c,4."),
          ("a'8( g' f') a'( g' f')", "bes,,4. bes,,4."), ("g'4.( f'4.)", "a,,4. d,4."),
          ("a'4.~ a'8 g'( f')", "d,4. d,4."), ("c''4.~ c''8 bes'( a')", "f,4. f,4."),
          ("a'4.~ a'8 g'( fis')", "d,4. d,4."), ("g'4.( fis'4.)", "cis,4. d,4.")],
}


def potencial(letra):
    bars = [{"v": v, "i": i, "d": "R2."} for v, i in POT[letra]]
    sec = [{"id": "P", "bars": bars, "rotulo": False}]
    return construir(sec, f"Potencial {letra}", comentario="Prueba de potencial: c. 1–4 fragmentación, c. 5–6 "
                     "secuencia de 2 eslabones, c. 7–8 cambio de modo (re mayor)", sin_marcas=True)


if __name__ == "__main__":
    for x in "abc":
        escribir(AQUI / f"potencial-{x}.ly", potencial(x))


# ---------------------------------------------------------------- tanda 2 del ancla (eleg.ancla, §8.5)
# d  «la cabeza que sube y gira», revisada con lo que los jueces nombraron a favor de los reales: la nota meta de
#    cada miembro sube por grados (Mi4 c. 2, Fa4 c. 4, Sol4 c. 5, La4 c. 6, Si♭4 c. 7) sin saltos de relleno; la
#    cima Do5 se guarda para el consecuente (c. 13), ganada por grados sobre una armonía nueva (V65/iv); el bajo es
#    una línea con meta (Re–Do♯–Mi–Fa–Sol–La | Fa–Fa♯–Sol–La–Re); el consecuente repite solo la presentación (4 c.).
MEL_D = ["a4( d'8 f'4.~", "f'8 e' d' e'4.)", "a4( cis'8 g'4.~", "g'8 f' e' f'4.)",
         "f'8( g' a' g'4.)", "g'8( a' bes' a'4.)", "bes'4( a'8 g' f' d'~", "d'4 cis'8 e'4.)",
         None, None, None, None,
         "a'8( bes' c''~ c''4.", "bes'4 a'8 g'4.~", "g'4 f' e')", "d'4. r4."]
BAJO_D = {
    1: f"{I} {I}", 2: f"{I} " + f("cis,", "a,", "e"), 3: f("e,", "a,", "cis") + " " + f("e,", "a,", "cis"),
    4: f("f,", "a,", "d") + " " + f("f,", "a,", "d"), 5: f("g,", "d", "f") + " " + f("g,", "d", "bes"),
    6: f("a,", "e", "cis") + " " + f("a,", "e", "g"), 7: f("g,", "d", "bes") + " " + f("g,", "d", "bes"),
    8: f("a,,", "e,", "a,") + " " + f("a,,", "e,", "cis"),
    13: f("f,", "c", "a") + " " + f("fis,", "c", "a"), 14: f("g,", "d", "bes") + " " + f("g,", "d", "bes"),
    15: "g,8 bes, a,8 e a,8 g", 16: f"{I} {I}",
}
DER_D = {
    1: "<a d'>2.", 2: "<a d'>4. <a cis'>4.", 3: "<cis' e'>2.", 4: "<a d'>2.", 5: "<bes d'>2.",
    6: "<cis' e'>2.", 7: "<d' f'>4. <bes d'>4.", 8: "a'4. <cis' e'>4.",
    13: "<f' a'>4. <d' fis'>4.", 14: "<d' g'>4. <bes d'>4.", 15: "<bes d'>4 <a cis'> <a cis'>", 16: "<a d'>2.",
}


def candidato_d():
    bars = []
    for c in range(1, 17):
        k = c - 8 if 9 <= c <= 12 else c
        b = {"v": MEL_D[k - 1], "i": BAJO_D[k], "d": DER_D[k], "ped": "on" if c == 1 else "onoff"}
        if c == 1:
            pri, resto = b["v"].split(" ", 1)
            b["v"] = pri + "\p " + resto
            b["p"] = "\p"
        if c == 15:
            b["t"] = 66
        if c == 16:
            b["t"] = 70
        bars.append(b)
    return construir([{"id": "T", "bars": bars, "rotulo": False}], "Tema d",
                     comentario="Candidato de tema d (tanda 2 del ancla, m29)", sin_marcas=True)


if __name__ == "__main__":
    escribir(AQUI / "tema-d.ly", candidato_d())
