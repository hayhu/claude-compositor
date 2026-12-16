# Notas (F10) · «Mar en calma», romanza para violín y piano (examen, lento-violin, m31)

Mi♭ mayor, 4/4, ♩ = 66, 34 c. (2:05). Forma a (1–8) · a′ (9–16) · b (17–24) · a″ (25–34: 8 + 2 de extensión).
**m31 = m29 con un solo cambio de diseño**: la norma del maestro lento de
`docs/investigacion/repeticion-frente-a-maestros.md` (§6 y §8). En a′ y a″ la cabeza vuelve literal y la continuación
se recompone. El acompañamiento se queda quieto: la figura de a y su bajo. b, la coda, el tema, la promesa del Do♭ y
el clímax son los de m29. Sin rondas de G1 (m31 − m29 mide solo esto) y sin audio (`build.py --sin-audio`).

## Qué cambió, compás a compás

**a (c. 1–8):** igual que m29.

**a′ (c. 9–16).** En m29 era la melodía de a nota por nota, con su bajo y su armonía, y los tresillos en el piano.

| c. | Violín | Armonía y bajo | Piano |
|---|---|---|---|
| 9–10 | cabeza literal (= c. 1–2) | I vi \| IV ii6, el bajo de a | = c. 1–2, nota por nota |
| 11 | la célula una 5.ª arriba: Re5 tenido, Mi♭–Fa–La♭5 (la 7.ª) | V7, Si♭1 (el de c. 3) | figura de c. 3 (Fa4–Mi♭4–Fa4 sobre Si♭3) |
| 12 | la bajada en negras con puntillo: Sol5 (resuelve la 7.ª), Fa, Mi♭, Do | I vi, Mi♭–Do (el bajo de c. 1) | figura de c. 4 |
| 13 | **eco**: c. 12 un grado arriba, La♭5 (cima de a′), Sol, Fa, Do | IV ii6, La♭ (el bajo de c. 2) | figura de c. 5 |
| 14 | **eco** otra vez, abajo: Fa5, Mi♭, Do, La4 | V7/V, Fa2 (nuevo: lo pide la melodía) | figura de c. 6 (La3–Do4–Mi♭4) |
| 15 | la cadencia de c. 7 (mismo ritmo), con un salto de 7.ª Si♭4–La♭5 | 6/4 cadencial y V7, Si♭1 | figura de c. 7 |
| 16 | llega **arriba**: Sol5 sobre I (CAI); en a, Sol4 sobre vi (CR) | I, Mi♭2 | figura de c. 8 |

Otra meta (Sol5 y la tónica, no Sol4 y la cadencia rota), una secuencia por eco y dos saltos de registro (la célula en
Re5 en el c. 11; el salto de 7.ª en el c. 15). La figura del piano es la de a en los 8 compases. El bajo es el de a en
c. 9–13 y cambia solo en c. 14–15, porque la melodía nueva pide la dominante de la dominante y el 6/4.

**b (c. 17–24):** igual que m29.

**a″ (c. 25–34).** En m29 era la melodía de a literal (c. 25–31) sobre el bajo nuevo de P5, con una textura de tenor y halo.

| c. | Violín | Armonía y bajo | Piano |
|---|---|---|---|
| 25–28 | cabeza literal (= c. 1–4), en la tónica | la de a, con su bajo | = c. 1–4, nota por nota |
| 29 | **salto de 8.ª** Si♭4–Si♭5 (la cima de las tres a: a Sol5, a′ La♭5); la célula baja: La♭–Fa–Re | vi7 \| V7, Do–Si♭ (bajo de c. 5) | = c. 5 |
| 30 | **eco** más abajo: Mi♭5 tenido (nota común de IV, iv e I6), Re, Si♭4, Sol4 | IV iv \| I6, La♭–Sol (bajo de c. 6) | = c. 6, con el Do4–Do♭4–Si♭3 del iv |
| 31 | **eco**: Do5 tenido, Si♭, La♭ y Sol4, ligado al c. 32 (la 7.ª resuelve) | ii65 \| V7, La♭–Si♭ (bajo de c. 7) | figura de c. 7 (Mi♭4 arriba para no hacer 8.as con el violín) |
| 32–34 | igual que m29 (cadencia evitada, «one more time» con el Do♭5, Mi♭4) | igual que m29: I6 · iv en el t. 4 · ii⌀65 V7 · I | la figura de a hasta la cadencia; el Do♭ del c. 32 lo canta solo el violín |

El gesto de a″ es distinto del de a (sube a Sol5 por grados) y del de a′ (secuencia en negras y llegada arriba): un
salto de octava a la nota más alta de las a y una bajada lenta en tres ecos de la célula. Antes, la melodía era igual
y cambiaba lo de debajo. Ahora es al revés: la melodía cambia y lo de debajo es lo de a.

**Enlaces y correcciones heredadas.**
- c. 9: desaparecen las 5.as Sol4/Do2 → Si♭4/Mi♭3 y las notas ajenas que el analizador nuevo veía en m29. El c. 9 es
  ahora el c. 1.
- c. 32: el piano ya no lleva el Do♭4 en el t. 4. Era el aviso `[apoyatura]` de m29: el Si♭4 del violín sonaba con su
  resolución.
- c. 32: el bajo baja a Sol1/La♭1, el registro de a.
- c. 34: igual que m29.

## Porcentajes

Medidos con las funciones del estudio (`repeticion.py` y su envoltorio `m31/mide.py`, en el *scratchpad* de la sesión).
Las clases son las del estudio: «literal» incluye la 8.ª. El bajo y el patrón se cuentan compás por compás.

| Medida | m29 | m31 | Maestros lentos (P50) |
|---|---:|---:|---:|
| a′ frente a a: melodía literal (8 c.) | 100 % | **38 %** (c. 9, 10 y el Sol5 del c. 16, a la 8.ª) | 0 % (líricos 25 %) |
| a′: literal en los c. 13–16 (frente a 5–8) | 100 % | **25 %** (solo el c. 16) | — |
| a′: melodía nueva | 0 % | 50 % | 80 % (líricos 50 %) |
| a′: patrón del piano igual al de a | 0 % | **100 %** | 38 % (líricos 50 %) |
| a′: bajo igual al de a (compás por compás) | 88 % | 38 % (c. 9–11; c. 12–13 llevan el de c. 1–2) | 12 % |
| a′: distancia de los compases que cambian | — | 0,64 | 0,68 |
| a″ (8 c. desde la cabeza): literal | 88 % | **50 %** | 56 % |
| a″: literal en los c. 1–4 · c. 5–8 | 100 · 75 % | **100 · 0 %** | 75 · 38 % |
| a″: patrón igual · bajo igual | 0 · 0 % | **88 · 88 %** | 69 % · — |
| a″: distancia de los compases que cambian | 0,67 | 0,63 | 0,62 |
| Eco (compases que repiten o varían el anterior) | 3 % (1) | **16 %** (5: c. 13, 14, 23, 30, 31) | 11 % (P90 26 %) |
| Ritmos distintos por 8 c. | 6,28 | **5,53** | 5,05 (líricos 4,64) |
| Compases con el ritmo del anterior | 3 % | 19 % | 19 % |
| Compases literales en la obra · tirada más larga | 45 % · 8 c. | 21 % · 4 c. | 37 % · 7 c. |
| Figura del piano (analizador): dura de media | 1,7 c. | 6,8 c. | 2,9 (lento ≥ 4) |

Desviación consciente en a″: la cabeza va 4 c. sobre el piano de a, una copia en todas las capas, y la continuación
es 0 % literal. Es el plan de Schumann op. 28/2 y Chopin op. 27/2 (§6): la cabeza literal 4 c. y luego otra cosa. Los
maestros dejan algo más de literal en los c. 5–8 (38 %).

## Analizador, plan y evaluador

- `analizar.py --plan`: **0 errores, 0 avisos**. Las licencias cubren `[sensible]` en los c. 4 y 28 y `[plantilla de
  bajo]` en los c. 17–32.
- 62 de 62 acordes del plan coinciden con lo escrito; correlación con la curva de tensión, 0,91.
- Escritura (G1): todo a 0 % salvo `[roce largo]` (29 %, sin umbral). Voz interior: 38 % de los compases (P10 27 %).
- Avisos que salieron por el camino y se corrigieron escribiendo, no con licencia:
  - 5.as y 8.as entre la m.d. y el bajo (c. 11–13), entre el violín y el bajo (c. 29–30) y entre el violín y la m.d.
    (c. 30–31);
  - la apoyatura del c. 30, la sensible de la m.d. en c. 29 y 33, y la 7.ª duplicada en c. 31 y 33;
  - el unísono entre manos (c. 12, 34) y la abertura de la m.i. (c. 32, 34);
  - `[ritmo]`: los tres ritmos más frecuentes cubrían el 71 % (umbral 65 %). Se arregló dando a los ecos de c. 12–14
    el ritmo de negra con puntillo, sin perder el eco.
- `validar_plan.py`: 0 errores; 1 aviso heredado de m29, el clímax al 62 %.
- `evaluador.py` (`salida/examen-m31-lento-violin/evaluador.txt`), solo diagnóstico:
  - z = −0,35, con los 4 tramos de maestro (m29: −0,15, con 2 de maestro, 1 de menor y 1 de LLM);
  - superficie, capas y forma en banda; el bajo, hacia el LLM (−1,31, como en m29).
  - El `--frente-a` m29 no sirve: los dos `.ly` se llaman igual y el evaluador lee los mismos eventos.

## Licencias (con `aviso`, por comprobación)

| c. | Regla | `aviso` |
|---|---|---|
| 9 | `rep.inmediata` (última frase) y P5: a′ no cambia la textura, cambia la melodía | `repetición rearmonizada` |
| 25 | `rep.regreso-literal`: la tirada literal más larga es de 4 c., no de 8 | `regreso literal` |
| 25 | `bajo.regreso`, `rep.regreso` y P5: el bajo y la figura de a vuelven bajo la cabeza; cambia la melodía | `regreso` |
| 4, 28 | sensible duplicada en el V6/5: Re del bajo, Re5 del violín (c. 28 = c. 4) | `sensible duplicada` |
| 17–20, 29–32 | `[plantilla de bajo]`: la cuña de b (P4) y la de a, que vuelve en a″ con el bajo de a | `plantilla de bajo` |

Las tres primeras no silencian nada hoy, porque esas comprobaciones no saltan; quedan como registro de la
contradicción con el canon. Se quitaron las licencias de m29 que ya no aplican: `rep.inmediata` en el c. 9, la
sensible en los c. 12 y 29.

## Fricciones

1. **`rep.regreso-literal` («≥ 1 regreso literal de ≥ 8 c.»).** En m31 no hay ninguno: la tirada más larga es de 4 c.
   El analizador no avisa, porque solo lo hace si además el tema ocupa < 20 %; aquí ocupa el 35 %.
2. **`rep.inmediata`, última frase, y P5.** Las dos piden cambiar lo de debajo cuando la melodía repite. m31 hace lo
   contrario en a′ y en a″.
3. **`bajo.regreso` y `rep.regreso`** («debajo cambia al menos una capa, el bajo primero»). Los c. 25–28 de a″ son
   una copia en todas las capas (0 capas cambian), y el cambio llega en la melodía del c. 29. Se roza `rep.sin-cambio`
   en 4 c.
4. **El eco corto frente a P3** («una nota cruza la barra cada dos compases»). Los ecos (c. 12–14, 29–31) son de un
   compás cerrado y repiten su ritmo. En a′ ninguna nota cruza la barra desde el c. 10; en a″, solo la del c. 31 al
   32. Es el «cierre por compás» que P3 quería evitar.
5. **«Menos ritmos» frente a `[ritmo]`.** Con la célula en los ecos, los tres ritmos más frecuentes pasaron del umbral
   (71 % frente al 65 %). El umbral de variedad del canon empuja contra la cifra del estudio (5,05 ritmos por 8 c.
   en los maestros). Hubo que añadir un ritmo, la negra con puntillo, para no pedir licencia.
6. **El bajo quieto, en el borde.**
   - «Repite la nota del pulso anterior»: 69 % (banda 11–68 %). La figura de a da dos ataques del mismo bajo por
     compás en los c. 26, 27, 30–31 y los de a′. No es aviso, pero está en el borde.
   - El evaluador ve `ac_bajo_repite_pulso` hacia el menor.
   - La otra cara de «el acompañamiento se queda quieto».
7. **`[plantilla de bajo]` en a″.** Ya no viene del bajo nuevo de P5: viene de la cuña de a, que vuelve. La licencia
   sigue, extendida al c. 29.
8. **Medidas.**
   - La llegada de a′ al Sol5 cuenta como literal, porque el estudio cuenta la 8.ª como literal.
   - El cálculo del bajo en `repeticion.py` transporta +12 al ver esa 8.ª: da «bajo 0 %» en la exposición 8 + 8. El
     38 % de la tabla está contado sin transporte.
9. **Cadencia interna en el c. 12.** El V del c. 11 resuelve en I: el analizador la lee como V–I. Es el mismo paso que
   a hace en c. 3–4.
