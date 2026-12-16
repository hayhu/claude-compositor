# m32 · vals · economía de figuras (experimento de un factor frente a m29)

**Qué cambia.** Solo la melodía del violín. Forma, plan armónico, bajo, piano, clímax (c. 29) y coda (armónicos,
c. 44–48) son los de m29. El piano no se ha tocado (no hizo falta quitar ningún choque). La hemiolia final
(c. 41–43) y el tema de B en el violín (c. 23–29) se quedan como en m29.

**Hipótesis** (`docs/investigacion/disminucion-y-economia.md` §3.6): el maestro usa pocas figuras que vuelven
cerca, y la variedad le viene del grado, de la nota de llegada, del registro y de la armonía de debajo, no de
células nuevas. m29 hacía lo contrario: el 71 % de sus células eran nuevas.

## Las tres figuras (de la célula de m29: la nota pisada dos veces y su octava)

| | Figura | Ritmo | Dónde |
|---|---|---|---|
| 1 | **La célula**: X X X′ (8.ª al tercer tiempo, picadas) | negra – negra – negra | sobre La (i), Si (vii°), Do (VI, cima de A); en B, sobre Sol y Re (mayor) |
| 2 | **La caída**: tres notas por grados hacia abajo | negra con puntillo – corchea – negra | respuesta a la célula (Mi5. Re5 Si4), eslabón de la secuencia (La5. Sol5 Fa5 / La5. Sol♯5 Fa♯5), cadencia (Re5. Do5 Si4); desde la cima, en blanca y dos corcheas |
| 3 | **El suspiro**: un grado abajo | blanca – negra | la célula que se queda en la nota de llegada (Fa5 Mi5, Fa♯5 Mi5, Mi5 Re5) |

Lo literal es la figura; la frase se recompone (no hay copias de bloque de ≥ 4 c.).

## Las frases, compás a compás

**A1 (c. 1–8, antecedente, SC).**
- c. 1–2: la célula sobre La + la caída (La4 La4 La5 | Mi5. Re5 Si4); i–V6/5.
- c. 3–4: **eco** de la célula un grado arriba, sobre la sensible (Si4 Si4 Si5), + el suspiro (Fa5 Mi5); vii°6/5–i.
- c. 5–7: **secuencia** de la caída en tres eslabones sobre el bajo que sube Re–Re♯–Mi, con el suspiro de bisagra:
  La5. Sol5 Fa5 (iv7) | Fa♯5 Mi5 (vii°7/V, la promesa) | La5. Sol♯5 Fa♯5 (V7).
- c. 8: **ruptura**: Mi5 blanca y silencio (SC).

**A2 (c. 9–16, consecuente, CAI).**
- c. 9–12: la célula + **el suspiro** (Mi5 Re5, donde A1 tenía la caída) | el eco sobre Si + el suspiro, como en A1.
- c. 13: la célula sube a Do (Do5 Do5 Do6, sobre VI: cima de A).
- c. 14–15: la caída dos veces, un grado abajo cada vez (La5. Sol5 Fa5 | Re5. Do5 Si4: iv, V7).
- c. 16: **ruptura**: Do5 blanca (CAI, 3̂ arriba).

**B1 (c. 17–22).** El piano canta el tema de B (no se toca). El violín contesta con la célula en mayor y su
respuesta, en **secuencia a 2 c.**: Sol4 Sol4 Sol5 | Do5 Re5 Do5 y Re4 Re4 Re5 | Sol4 La4 Sol4; cierre Do5.
(m29 tenía la segunda respuesta sobre Fa y Re5–Sol4; ahora es la misma figura una 5.ª abajo.)

**B2 y subida (c. 23–29).** Como m29 (el tema de B en el violín, la cuña Do5–Sol5–Fa5–Mi5–Fa5–La5–Do6–Re♯6–Mi6).

**Descenso de la RT (c. 30–32).** La caída sin puntillo, en **secuencia** desde la cima: Re6 blanca, Do6 Si5
corcheas | La5 blanca, Sol5 Fa♯5 corcheas | Mi5. El ritmo se cambió (antes negra con puntillo) para dar variedad
rítmica a la obra entera ([ritmo]: los tres ritmos más frecuentes cubrían el 69 %; ahora, por debajo del 65 %).

**A′ (c. 33–43, CR y CAP).**
- c. 33–35 = c. 1–3 (célula, caída, eco sobre Si); c. 36: **la caída** Fa5. Mi5 Re5 (sobre i6/4), que lleva por
  grados al Do5 (evita las 8.as Mi/Mi → Do/Do con el bajo).
- c. 37–39 = c. 13–15 (la célula sobre Do y las dos caídas): la continuación del consecuente.
- c. 40: **ruptura**: La4 blanca (cadencia rota a VI); c. 41–43, la hemiolia de m29.

El regreso del tema (desde el c. 33) es reconocible para el analizador (≥ 4 c. seguidos «parecidos» a c. 1–8) sin copiar 4 c.
seguidos: c. 9–12 tampoco copia c. 1–4 (cambia el c. 10).

## Cifras (`economia.py` + `frase_eco.py`, del estudio; m29 y m32 medidos igual)

| Medida | m29 | **m32** | Maestros P10 · P50 · P90 | Objetivo |
|---|---:|---:|---|---|
| Células | 76 | 73 | | |
| Células que reaparecen (sin copias) | 33,9 (P0) | **65,8** (P24) | 52 · 75 · 87 | ≥ 65 ✔, ≤ 87 ✔ |
| Ídem, diatónicas | 47,5 (P3) | **80,8** (P38) | 66 · 84 · 92 | |
| Figura completa | 23,7 (P0) | **52,1** (P16) | 42 · 67 · 83 | ≥ 50 ✔ |
| Molde vacío | 58,1 (P99) | **28,6** (P65) | 12 · 23 · 44 | ≤ 35 ✔ |
| Vuelve a ≤ 2 c. | 0,0 (P1) | **14,3** (P4) | 24 · 47 · 62 | |
| Distancia mediana (c.) | 8 (P87) | **24** (P99) | 2 · 4 · 9 | |
| Células en copias de bloque | 22,4 | **0,0** | 6 · 41 · 62 | sin copias ✔ |
| En su frase: figura que vuelve (mediana de ventanas de 8 c.) | 0 (P0) | **42,1** (P37) | 23 · 47 · 71 | ≥ 45 ✘ (por 3 puntos) |
| En su frase: figuras distintas por célula | 1,00 (P100) | **0,79** (P74) | 0,53 · 0,70 · 0,86 | ≥ 0,53 ✔ |
| Cómo vuelven: nueva / literal / secuencia tonal | 71 / 12 / 10 % | **45 / 22 / 16 %** | | |

Ventanas de frase (c. 1–8, 9–16, 17–24, 25–32, 33–40): m29 0 / 0 / 0 / 0 / 0; m32 35 / 71 / 50 / 20 / 42.

**Lo que no llega.** Las figuras vuelven a 2 c., pero sus células de 4 notas no: la célula que cruza la barra
(cola de una figura + cabeza de la siguiente) cambia cada vez que cambia la nota de llegada, y eso es justo la
variedad que pide el encargo. Por eso «≤ 2 c.» se queda en el 14 % (P4) y la distancia mediana en 24 c. (P99): las
recurrencias exactas están entre A1/A2 y A′, lejos. La ventana de A1 (35 %) es la más floja: la presentación
(célula + caída | eco + suspiro) cambia de figura cada compás.

## «Repetición frente a los maestros» (tabla del analizador; maestros rápidos)

| Medida | m29 | m32 | P10 · P50 · P90 |
|---|---|---|---|
| Eco corto (compases que repiten o varían el anterior) | 19 % (P53) | 21 % (P59) | 5 · 18 · 35 |
| Ritmos distintos por cada 8 c. | 5,04 (P78) | 4,40 (P60) | 2,84 · 4,20 · 5,73 |
| 2.ª frase: melodía literal / en sus c. 1–4 | 50 % (P77) / 100 % (P96) | 38 % (P74) / 75 % (P84) | 0·0·88 / 0·0·75 |
| Regreso del tema (8 c.): cuántos | 1 (P48) | 2 (P60) | 0 · 1 · 5,8 |
| … melodía literal en los 8 c. | 50 % (P43) | 19 % (P10) | 19 · 55 · 100 |
| … literal en c. 1–4 / c. 5–8 | 100 % / 0 % | 38 % / 0 % | 23·75·100 / 2·47·100 |
| Tramos que vuelven: melodía literal | 78 % (P73) | 67 % (P57) | 25 · 60 · 91 |
| … distancia del compás que cambia | 1,00 (P100) | 0,47 (P21) | 0,32 · 0,75 · 0,89 |
| Repetición inmediata: % de la obra / melodía literal | 17 % / 50 % | 25 % (P49) / 25 % (P40) | 4·25·62 / 6·29·75 |

m32 es más económico célula a célula, pero **menos literal en los regresos de 8 c.** (19 %, P10): se pidió no
copiar bloques, y el maestro sí los copia (copias de bloque: P50 41 %). Las dos cosas a la vez (recomponer la frase
y que el regreso sea literal) no caben en 48 compases.

## Analizador

`analizar.py --plan`: **0 errores, 0 avisos**; `validar_plan.py`: 0 errores, 0 avisos. Compila; PNG revisados.

Licencias, por comprobación (`aviso = [...]`), en **22 compases** (m29: 19):

| Aviso | Compases | Por qué |
|---|---|---|
| [salto de manual] | 2, 4, 5, 7, 10, 12, 34, 36 (+ 17, 20, 23 de B, como en m29) | es la figura 1: la 8.ª picada cae una 4.ª o 5.ª a la nota larga, y la secuencia vuelve a su cabeza (Mi5–La5) |
| [repetición rearmonizada] | 9, 10, 12, 13, 14, 31, 35, 37 (+ 20, 24, 25, 28 de B) | la figura vuelve sobre otro acorde: es lo que pide el encargo (variedad desde la armonía de debajo) |
| [armonía] | 3, 7, 11, 31, 35 | acordes incompletos: el piano de m29 no se toca y en m29 era el violín quien ponía la 7.ª y la sensible (Sol♯4 Sol♯4 Fa5); 31, pedal de Mi |
| [séptima] | 10–11 | la 7.ª Re5 del V6/5 salta a la célula sobre Si; resuelve el piano |
| [apoyatura] | 12 | el suspiro Fa5–Mi5 sobre el Mi3 de la voz del piano |

Corregidos (no licenciados): 8.as paralelas c. 36→37 (Mi/Mi → Do/Do; la caída de c. 36 baja a Re5) y 5.as c. 15→16
(Si/Mi → Mi/La; el c. 16 acaba en Do5) y c. 39→40 (el c. 40 acaba en La4); sensible duplicada en c. 6 (Re♯5 sobre
Re♯3: ahora Fa♯5); disonancias sueltas en c. 14 y 38 (el Sol5 es ahora de paso); [regreso literal] e
[ideas por minuto] (ver fricción 1); [ritmo] (fricción 4); [duplicación] de la sensible en c. 21 (al probar
corcheas en las respuestas de B1, que eran del piano para el analizador; descartado).

## Fricciones

1. **[regreso literal] contra «sin copias de bloque».** Sin un regreso literal de 8 c. (lo que hacía m29: c. 33–39 =
   c. 9–15), el aviso pide que el tema y sus regresos ocupen ≥ 20 % de la obra, y un regreso cuenta solo si ≥ 4 c.
   seguidos se «parecen» a c. 1–8. Con compases de dos notas (blanca–negra) el parecido casi nunca llega al 0,6: el
   regreso tuvo que apoyarse en un compás de tres notas (la caída del c. 36 frente al suspiro del c. 4). Es un aviso
   global y no se puede licenciar.
2. **[repetición rearmonizada] contra el encargo.** Pedir la figura literal con la variedad en la armonía de debajo
   es, para el analizador, «melodía que repite con el acompañamiento cambiado». Son 8 compases de A licenciados por
   eso; el aviso es el mayor coste en licencias del experimento.
3. **La armonía del plan, compás a compás y cromática** (V6/5, vii°6/5, vii°7/V, Al6), deja secuencias tonales pero no
   reales: Fa/Fa♯ y Sol/Sol♯ rompen la reaparición exacta. «Diatónicas» (80,8 %) mide mejor lo que se hizo que
   «células que reaparecen» (65,8 %). No se cambió ningún acorde del plan.
4. **Pocas figuras = pocos ritmos.** Con tres figuras, los tres ritmos más frecuentes cubrían el 69 % de los
   compases ([ritmo], umbral 65 %); se arregló con el descenso de la RT (blanca + dos corcheas), que es la caída
   con otro ritmo. El techo del maestro (≤ 87 % de reaparición) no se rozó; el límite real lo pone [ritmo].
5. **[salto de manual] es la célula de m29.** La caída de la 8.ª a la blanca es un salto «de manual» por definición
   (85 % frente a la banda de ≤ 19 %); con una sola figura que salta, cada aparición es una licencia más.
6. **El piano fijo no completa los acordes** que en m29 completaba el violín (c. 3, 7, 11, 35): un experimento de un
   solo factor deja estas licencias; con el piano libre se irían cambiando una nota de la m.d.

**Cómo se eligió.** Candidatos escritos a mano para cada compás de A, A2, RT y A′ (todos compatibles con el acorde
del plan), una réplica sin LilyPond de las medidas del estudio y búsqueda local con los objetivos y, como
restricciones, el regreso reconocible del tema en A′, sin 8.as ni 5.as paralelas con el bajo y sin la sensible
doblada; luego, el analizador real. Riesgo a vigilar: es fácil componer para la métrica; la melodía elegida se leyó
compás a compás (frases arriba), y las correcciones finales (c. 14, 16, 36, 38) siguen la conducción de voces, no
la cifra.
