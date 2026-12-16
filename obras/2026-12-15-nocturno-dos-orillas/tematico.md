# Material temático: Nocturno de las dos orillas

> F5 (método 2.2). Motivo, línea de fondo, dúo, potencial de desarrollo y elección entre candidatos
> (`melodia-y-motivo.md` §10–§11, `dos-voces.md`, `elegir-versiones.md`). Los candidatos están en `candidatos/`
> (o en `bocetos.ly`) y compilados. En F6, la elección entre particellas va al final (`elegir-versiones.md` §7).

## Motivo

- Ritmo: negra–corchea–negra–corchea (siciliana) y una negra con puntillo ligada (la nota que se queda).
- Intervalos: nota repetida (Do♯4–Do♯4) y salto de 4.ª al 2.º pulso (Fa♯4), subida por grado (Sol♯4) a La4, que se queda
  y suspira La–Sol♯.
- Carácter: una canción que insiste en la misma nota mientras debajo el bajo baja.

## Línea de fondo y miembros

- Notas que se prolongan en la primera frase: La4 (c. 4 y 6), Sol♯4 (c. 9), Mi♯4 (c. 10).
- Ámbito de la primera frase: Do♯4–Re5 (se abre a Mi5 en el consecuente, c. 15).
- Miembros 2 + 2 | 4: c. 3–4 → La4; c. 5–6 → La4 (sobre otro bajo); c. 7–10 → SC (Cad64–V).
- Qué se repite y qué cambia: c. 11–14 = c. 3–6 en todas las capas (el bloque); c. 15–16 cambian hacia la meta (cima Mi5 y
  Re–Si–Sol♮, la promesa); CAI en 3̂ (c. 18).
- La cima: La5 solo en el clímax (c. 51), con el tema una 8.ª arriba.

## Candidatos (cada uno, como dúo)

`candidatos/gen_temas.py` → `tema-a.ly`, `tema-b.ly`, `tema-c.ly` y `tema-b2.ly`.

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos: ¿de maestro? | Descartado por |
|---|---|---|---|---|---|
| a | la llamada y el eco (Do♯5 largo, 8.ª abajo) | mixto, Fa♯ → SC en Do♯ | sí | la 8.ª en anacrusa, de catálogo | ancla 1 de 2 válidos |
| b | la canción (nota repetida, 4.ª, La que se queda) | mixto (fundamental por compás) | sí | 4.ª desde la nota repetida, sí | sustituido por b2 |
| c | la subida por grados hasta Re5 | mixto | no (línea sin célula) | sin saltos | ancla 1 de 2 válidos; sin célula |
| **b2** | la melodía de b con el bajo como línea | grados: lamento Fa♯–Mi–Re–Do♯ (III6) y Re–La–Sol♯ (iv6–iv42–ii°) → Do♯ | sí | sí | **elegido** |

## Ancla (`elegir-versiones.md` §8, método 2.2)

Temas reales: `mendelssohn-op19-6` (*Venetianisches Gondellied*, c. 7–22) y `muller-siciliano` (c. 1–8 y 17–24),
transportados a fa♯ menor. El corpus solo tiene una pieza de maestro lenta, menor y en 6/8 fuera de la prueba (K. 421/II
es mayor; Beethoven op. 59/3-II está apartado), así que el segundo real es un siciliano pedagógico («menor»).

| Candidato | Gondellied: o1 · o2 | Siciliano: o1 · o2 | Juicios válidos ganados | ¿Pierde con todos? |
|---|---|---|---|---|
| a | descartados (los dos nombran op. 30/6) | 1–1 | 1 de 2 | no |
| b | gana · gana | pierde · pierde (confianza 4) | 2 de 4 | no |
| c | 1 descartado · pierde | 1 descartado · gana | 1 de 2 | no |
| b2 (tanda 2) | — | 1 descartado · pierde | 0 de 1 | sí (el único válido) |
| b2 frente a b (tanda 2) | — | — | gana 2–0 | — |

Juicios descartados: 5 de 12 en la tanda 1. Los jueces nombran el *Gondellied* op. 30 n.º 6 ante cualquier pieza en fa♯
menor y 6/8 con barcarola (la tonalidad del encargo es la del andamio): el par contra el andamio no sirve como ancla.
Lo que los jueces nombran a favor de los reales: el bajo da la fundamental por compás (b); el consecuente copia; el mismo
ritmo en todo el tema. b2 corrige los dos primeros; el tercero queda (aviso [ritmo] 66 %).
**Ancla no superada frente al Siciliano** (se anota y se sigue, `elegir-versiones.md` §8).

## Elección

- Tema elegido: b2.
- Por qué: es el único que gana juicios frente al Gondellied y gana a b 2–0; corrige lo que los jueces le reprochan a b.
- Técnicas de desarrollo: secuencia de la célula (TR, c. 21–23); el tema sobre el pedal de dominante con la m.d. en
  imitación (A′, c. 42–46); el tema una 8.ª arriba con la napolitana debajo (clímax, c. 50–52); la cabeza truncada en el
  piano (c. 63).

## Particellas (F6, `elegir-versiones.md` §7)

| Particella | Mapa | Asimetrías | Qué cambia en cada regreso |
|---|---|---|---|
| a (64 c.) | Intro · A1 · TR · B · Recit · A′ + clímax · Coda (B en Fa♯ mayor) | TR 6, B 13, A′ 13, coda 10 | A′: bajo (pedal), armonía, textura; clímax: registro, armonía (N6) |
| b (58 c.) | Intro · A1 · B · A′ · Recit · Coda | B 13 | A′: bajo y textura |

| Par | J2 A/B | J2 B/A | 3.er J2 | Gana |
|---|---|---|---|---|
| a frente a b | 1–1 | | a | **a, 2–1** |

- Elegida: a. El tercer juez critica la TR como «tercera exposición»: se acortó a 2 compases de cabeza y la secuencia de la célula.

## Clímax (F6; `elegir-versiones.md` §2, método 2.2)

Kit cortado a los c. 38–58 (recitativo, A′ y clímax), el resto igual.

| Candidato | Cómo se densifica | ¿Conserva la figura del carácter? | Resultado |
|---|---|---|---|
| x | el tema una 8.ª arriba; La5 de paso (c. 51); ff en la napolitana (Sol♮5, c. 52) | sí: la barcarola sigue en la m.i. | **gana 2–1** |
| y | cadencia rota y Si5 como 7.ª de V7 (c. 52) | sí | pierde |

- Elegido: x. El juez de audio no hizo falta (no hubo empate); además, la cuota de Antigravity estaba agotada.
- Los juicios están en `juicios-j2/` (`clave.json`).
