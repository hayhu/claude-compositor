# -*- coding: utf-8 -*-
"""Vals del último baile, v3 (método 2.2): candidatos de tema, tanda 1 (F5).

Tres enfoques distintos de la fórmula de la v2 (giro sobre la dominante y salto de 6.ª a la blanca), a partir
de lo que los jueces del ancla vieron en los temas reales (`docs/investigacion/ancla-tema.md` §4):
- D «suspiros sobre el lamento»: la célula (apoyatura larga que resuelve) insiste en el Fa5 mientras el bajo
  baja cromático hasta la dominante; en el consecuente, el bajo sube cromático y la cima (Do6) se insiste.
- E «la línea larga en hemiolia»: un solo miembro largo que sube por grados en blancas contra el compás
  (hemiolia), con el bajo que se mueve debajo; el consecuente se desvía por debajo (La♮, Si♮) y la cima
  (La♭5) se queda.
- F «la frase que se repite y se desvía»: oración clásica (idea básica en i, respuesta en V) con un salto de
  maestro (a nota breve, a contratiempo, que vuelve); en el consecuente, la respuesta va sobre otro bajo y la
  cima (Do6) se insiste.

Cada candidato: c. 1–16, el tema como dúo con el acorde mínimo de la m.i.; c. 17–26, la prueba de potencial
(fragmentación 17–20, secuencia de dos eslabones 21–24, cambio de modo 25–26).

    python gen_temas_v3.py   → vals3-tema-d.ly, vals3-tema-e.ly, vals3-tema-f.ly
"""
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "candidatos"))
from lyb import escribir  # noqa: E402


def W(bajo, acorde, tercero=True):
    return f"{bajo}4 {acorde}-. {'q-.' if tercero else 'r4'}"


def tema_d():
    v = [
        # antecedente: el suspiro insiste en el Fa5; el bajo baja Do–Si–Si♭–La–La♭–(La♭)–Sol
        "f'2\\f( es'4)", "f'2( d'4)", "f'2( es'4)", "fis'2( es'4)",
        "es'4( f' g')", "as'2( es'4)", "es'2( d'4~)", "d'2 r4",
        # consecuente: el suspiro igual tres compases; el bajo sube Do–Re–Mi♭–Mi–Fa–Fa♯–Sol; cima Do6 tres veces
        "f'2( es'4)", "f'2( d'4)", "f'2( es'4)", "g'4( a' bes')",
        "c''2( as'4)", "c''2( a'4)", "c''4.( b'8 d'4)", "c'2 r4",
        # potencial
        "f'4\\mp( es') f'(", "es'4) f'( d')", "f'4( es') f'(", "es'2) r4",
        "bes'2( as'4)", "bes'2( as'4)", "c''2( bes'4)", "c''2( a'4)",
        "f'2\\p( e'4)", "f'2( d'4)",
    ]
    i = [W("c", "<g c'>"), W("b,", "<d g>"), W("bes,", "<c g>"), W("a,", "<c es>"),
         W("as,", "<c es>"), W("as,", "<c es fis>"), "g,4 <c es>-. <b, d>-.", W("g,", "<b, d f>", False),
         W("c", "<g c'>"), W("d", "<as c'>"), W("es", "<g c'>"), W("e", "<g bes c'>"),
         W("f", "<as c'>"), W("fis", "<a es'>"), "g4 <c' es'>-. <b d' f'>-.", W("c", "<g c' es'>", False),
         W("c", "<g c'>"), W("b,", "<d g>"), W("bes,", "<c g>"), W("c", "<g c'>", False),
         W("f", "<as c'>"), W("e", "<g c'>"), W("g", "<d' g'>"), W("fis", "<a c' d'>"),
         W("c", "<g c'>"), W("b,", "<d g>")]
    return v, i


def tema_e():
    v = [
        # antecedente: un miembro largo; blancas contra el compás (hemiolia) que suben Do–Re–Mi♭–Fa–Sol y bajan
        "c'2\\f( d'4~", "d'4 es'2)", "f'2( g'4~", "g'4 f'2)",
        "es'2( d'4~", "d'4 c'2)", "es'2( c'4)", "b2 r4",
        # consecuente: igual dos compases; debajo, La♮ y Si♮ en lugar de La♭ y Sol; la cima La♭5 se queda
        "c'2( d'4~", "d'4 es'2)", "f'2( g'4~", "g'4 as'2)",
        "g'2( as'4~", "as'4 f'2)", "es'2( d'4)", "c'2 r4",
        # potencial
        "c'2\\mp( d'4~", "d'4 es'2)", "d'2( es'4~", "es'4 f'2)",
        "es'2( f'4~", "f'4 g'2)", "as'2( bes'4~", "bes'4 c''2)",
        "c'2\\p( d'4~", "d'4 e'2)",
    ]
    i = [W("c", "<g c' es'>"), W("bes,", "<es g>"), W("as,", "<c f>"), W("g,", "<b, d>"),
         W("c", "<g c'>"), W("f,", "<as c'>"), W("fis,", "<a c' es'>"), W("g,", "<d g>", False),
         W("c", "<g c' es'>"), W("bes,", "<es g>"), W("a,", "<c f>"), W("b,", "<d f>"),
         W("c", "<g c'>"), W("d", "<f as c'>"), "g,4 <c es>-. <b, d f>-.", W("c", "<g c' es'>", False),
         W("c", "<g c'>"), W("bes,", "<es g>"), W("g,", "<b, d>"), W("as,", "<c f>"),
         W("es", "<g bes>"), W("bes,", "<es g>"), W("f", "<as c'>"), W("es", "<g bes des'>"),
         W("c", "<g c'>"), W("c", "<g c'>")]
    return v, i


def tema_f():
    v = [
        # antecedente (oración): idea básica en i (c. 1–2), respuesta en V (c. 3–4), con un salto a nota breve;
        # continuación que fragmenta el ritmo con puntillo y cae a la SC
        "c'4.\\f( d'8 es'4)", "d'4( as'8 g' d'4)", "b4.( c'8 d'4)", "es'4( c''8 bes' g'4)",
        "as'4.( g'8 f'4)", "f'4.( es'8 d'4)", "es'4( d' c')", "b2 r4",
        # consecuente: la idea básica igual; la respuesta, igual en la melodía y sobre otro bajo (La♭, Sol);
        # la continuación sube y la cima Do6 se insiste
        "c'4.( d'8 es'4)", "d'4( as'8 g' d'4)", "b4.( c'8 d'4)", "es'4( c''8 bes' g'4)",
        "as'4.( bes'8 c''4)", "c''2( a'4)", "c''4( b' d')", "c'2 r4",
        # potencial
        "c'4.\\mp( d'8 es'4)", "c'4.( d'8 es'4)", "d'4.( es'8 f'4)", "es'2 r4",
        "es'4.( f'8 g'4)", "f'4( c''8 bes' f'4)", "f'4.( g'8 as'4)", "g'4( des''8 c'' g'4)",
        "c'4.\\p( d'8 e'4)", "d'4( a'8 g' d'4)",
    ]
    i = [W("c", "<g c' es'>"), W("b,", "<d f g>"), W("g,", "<d f>"), W("c", "<g c' es'>"),
         W("as,", "<c es>"), W("f,", "<as c'>"), "g,4 <b, d>-. <b, d f>-.", W("g,", "<d f>", False),
         W("c", "<g c' es'>"), W("b,", "<d f g>"), W("as,", "<d f>"), W("g,", "<c es>"),
         W("f,", "<as c'>"), W("fis,", "<a c' es'>"), W("g,", "<d f>"), W("c", "<g c' es'>", False),
         W("c", "<g c' es'>"), W("c", "<g c' es'>"), W("g,", "<b, d f>"), W("c", "<g c'>", False),
         W("es", "<g bes>"), W("d", "<f as bes>"), W("f", "<as c'>"), W("e", "<g bes des'>"),
         W("c", "<g c' e'>"), W("b,", "<d f g>")]
    return v, i


def sec(v, i):
    bars = []
    for k, (vv, ii) in enumerate(zip(v, i)):
        b = {"v": vv, "i": ii, "d": "R2."}
        if k == 0:
            b["p"] = "\\mp"
        bars.append(b)
    return [{"id": "x", "bars": bars, "rotulo": False}]


if __name__ == "__main__":
    for letra, f in (("d", tema_d), ("e", tema_e), ("f", tema_f)):
        v, i = f()
        assert len(v) == len(i) == 26, (letra, len(v), len(i))
        n = escribir(AQUI / f"vals3-tema-{letra}.ly", sec(v, i), f"Tema {letra.upper()}", subtitulo="candidato",
                     comentario="Candidato de tema v3 (F5): tema 1–16, potencial 17–26")
        print(letra, n)
