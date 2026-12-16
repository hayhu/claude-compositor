# Método 2.1: por qué el Scherzo del reloj no supera al Rondó, y qué cambiar

Estudio del 15-12-2026. Material y guiones en `docs/investigacion/metodo-2-1/`. No toca `herramientas/` ni la
skill: los cambios a `SKILL.md` y a las referencias se **proponen** aquí (§8), cada uno con su dato.

Punto de partida (`obras/2026-12-15-scherzo-del-reloj/evaluacion.md`): la v2 del Scherzo saca z −2,63 en el
evaluador (Rondó −2,41), cae del lado del compositor menor en superficie y en forma, J2 prefiere el Rondó en los
dos órdenes y el crítico le da 3,0 (Rondó 3,6).

## 1. La causa, en una frase

El Scherzo **no repite más que un maestro en total; repite a la vez y sin mover nada debajo**. El período se
repite dentro de sí (consecuente = antecedente durante 5 compases) y la sección entera se repite enseguida (A2 = A1
durante 13 compases): la misma unidad de 4 compases suena idéntica en todas las capas 4 veces en 32 compases. Y
cuando el tema vuelve (A3, A′) no cambia ni el bajo, ni la textura, ni la armonía, ni el portador. Beethoven, en el
andamio, repite el mismo tema de cabeza pobre, pero cada vuelta cambia **portador, registro, textura y armonía**, y
sus bloques no miden múltiplos de 8.

## 2. Lectura en paralelo con el andamio (Beethoven op. 69, II)

Guion: `capas_m21.py matriz|bloques <id>` (matriz de actividad por compás: melodía, bajo, armonía, registro,
textura, dinámica, portador; y regresos literales o transportados de ≥ 2 compases, con qué capa cambia).

| | Beethoven op. 69, scherzo | Scherzo del reloj v2 |
|---|---|---|
| Unidades (compases) | 8, 8, 8, 6, 20, 5, 10, 15, 11, 13, 4 (6 de 11 no son múltiplo de 4) | 16, 16, 8, 8, 8, 16, 16, 16, 8, 16, 24 (todas múltiplo de 8) |
| Re-exposición inmediata | c. 9–16: el tema pasa al violonchelo, una 8.ª abajo y con acordes llenos (portador + registro + textura + armonía) | c. 17–32: el mismo período en el mismo instrumento, con el mismo bajo; solo cambia la cadencia |
| Bloque contrastante | c. 31–50: 20 compases de textura nueva (notas largas del vc sobre octavas del piano y bajo cromático) | B1 8 + B2 8 + RT 8, tres estampas |
| Liquidación | c. 67–81, 15 compases de pedal de dominante | RT, 8 |
| Reexposición | c. 82–92: vc y piano en octavas, +12, bajo nuevo en corcheas; extensión cadencial de 13 (un compás ×6) | A3 literal (15 c.) |
| Regresos dentro del scherzo | siempre cambian portador, registro, textura o armonía | c. 9←1 (5 c.), 17←1 (13 c.), 57←1 (15 c.), 121←113: no cambia ninguna capa |

El Rondó, en cambio, cambia bajo, armonía, textura, portador o registro en **todos** sus regresos (sin cambio: 0).

## 3. El techo de la repetición en el corpus (por carácter)

Banco (`capas_m21.py corpus` → `datos/capas.json`; tabla `datos/bandas.md`): 22 maestros rápidos (scherzos,
minuetos, rondós), 20 menores del corpus pedagógico y nuestras obras. Maestros P10·P50·P90.

| Medida | Maestros | Menores | Scherzo v2 | Rondó |
|---|---|---|---|---|
| misma unidad de 4 c., idéntica en todas las capas, máx. en 32 c. | 1 · 2 · **2,9** | 1,9 · 2 · 3 | **4** | 1 |
| ídem, unidad de 8 c. en 64 c. | 1 · 2 · 2 | 2 · 2 · 3 | **3** | 1 |
| proporción de regresos sin cambio (todos) | 0,07 · 0,33 · 0,65 | 0,39 · 0,51 · 0,61 | 0,32 | 0,00 |
| ídem, solo regresos internos (sin signos de repetición ni da capo) | 0,01 · 0,20 · 0,43 | 0,13 · 0,43 · 0,56 | 0,18 | 0 |
| tirada sin cambio más larga (c.) | 6 · 32,5 · 79 | 8 · 16 · 32 | 15 | 0 |
| veces que vuelve un bloque literal | 1 · 2 · 3 | 1 · 2 · 2 | 3 | 2 |
| regresos variados (alguna capa cambia) | 0 · 0,59 · 0,83 | 0 · 0,20 · 0,52 | 0,33 | 1,00 |

- **El total de repetición literal no está por encima del techo de los maestros.** Sus repeticiones literales
  largas son de signo y da capo (tirada P90 de 79 compases). Lo que excede el Scherzo es la **densidad**
  (repetición anidada: período y sección a la vez) y la **quietud de las capas en el regreso**.
- En los 60 regresos internos de los maestros (≥ 4 c., ≤ 40 c. de distancia), solo el 15 % no cambia ninguna capa
  (menores, 46 %). Lo que cambia: bajo 75 %, textura 62 %, armonía 58 %, transporte 32 %, registro 13 %, portador
  8 %; media 2,35 capas por regreso (menores 1,35). Reexposiciones lejanas sin cambio: maestros 31 %, menores 62 %.
- Por tipo, el techo de densidad (P90 de la unidad de 4 c.): scherzo 2, minueto 2,2, rondó 3.

## 4. Vocabulario: bajo, armonía, sorpresa (bandas por carácter)

Del mismo banco, con `capas_m21` (vocabulario) y con los rasgos del evaluador (`rasgos_banco.py` →
`datos/rasgos-banco.json`). Maestros P10·P50·P90 | menores P50 | Scherzo v2 | Rondó | op. 69.

| Rasgo | Maestros | Menores | Scherzo | Rondó | op. 69 |
|---|---|---|---|---|---|
| tramos de 16 c. dominados por la misma figura | 0,19 · 0,46 · 0,63 | 0,50 | **0,70** | 0,42 | |
| ritmos distintos del bajo por 16 c. | 3,55 · 4,90 · 6,02 | 4,05 | **2,67** | 4,38 | |
| ritmos distintos (todas las voces) por 16 c. | 4,85 · 6,05 · 7,70 | 5,0 | **4,61** | 7,62 | |
| proporción de compases con cambio de armonía | 0,79 · 0,96 · 1,00 | 0,95 | **0,70** | 0,88 | |
| vocabulario armónico (`h_vocabulario`) | 0,44 · 0,64 · 0,81 | 0,39 | **0,31** | 0,46 | 0,44 |
| inversiones (`ac_inversiones`) | 0,21 · 0,30 · 0,40 | 0,23 | **0,06** | 0,41 | 0,31 |
| movimiento directo melodía-bajo | 0,10 · 0,25 · 0,39 | 0,21 | **0,60** | 0,31 | 0,09 |
| movimiento oblicuo | 0,14 · 0,33 · 0,56 | 0,43 | **0,00** | 0,32 | 0,91 |
| eco literal | 0 · 0,12 · 0,24 | 0,21 | **0,31** | 0,04 | 0,53 |
| motivo variado | 0,17 · 0,26 · 0,38 | 0,24 | **0,09** | 0,39 | 0,12 |
| nota repetida | 0,03 · 0,09 · 0,24 | 0,10 | **0,35** | 0,16 | 0,00 |
| ámbito (semitonos) | 20 · 25 · 31 | 21 | **13** | 25 | 10 |
| entropía de la predicción (sorpresa nota a nota) | 1,55 · 2,10 · 2,93 | 2,69 | 2,84 | 3,01 | 1,15 |

- **«Más sorpresa nota a nota» no vale en lo rápido**: los maestros rápidos son *menos* sorprendentes nota a nota
  que los menores (entropía 2,10 frente a 2,69; IC medio 1,50 frente a 2,52). La sorpresa del scherzo maestro está
  en la forma (bloques irregulares, silencios, regresos con otra capa), no en la nota.
- **Las bandas deben ser por carácter.** Con las bandas de todo el corpus, el propio op. 69 queda fuera en ~13
  rasgos (nota repetida 0, ámbito 10, oblicuo 0,91…): copiar el andamio no garantiza la banda, y la banda global
  castiga al andamio.

## 5. Potencial de desarrollo del tema (prueba para F5)

Guiones `potencial.py` (montar y medir) y `potencial_revelar.py`; kit en `potencial/` (cada tema con su
fragmentación, secuencia y cambio de modo/registro, todos transportados a do mayor / la menor) y dos jueces a
ciegas en órdenes opuestos, sin reconocimiento; resultados en `datos/potencial.json`.

| Tema | Potencial (media de 2 jueces, 1–5) |
|---|---|
| Beethoven op. 37 n.º 8 (bagatela) | 4,5 |
| Rondó brillante (nuestro) | 4,5 |
| Humoresque en fa (nuestra) | 4,0 |
| Tarantela en mi (nuestra) | 4,0 |
| Mozart K. 421, III; Beethoven op. 49/1, II; op. 2/1, III | 3,0 |
| Scherzo, candidato B | 2,5 |
| Beethoven op. 18/4, III | 2,0 |
| **Scherzo, candidato C (el elegido)** | **1,5** (puestos 10 y 12 de 12) |
| **Beethoven op. 69, II (el andamio)** | **1,0** |
| Scherzo, candidato D | 1,0 |

- La prueba **no separa** maestros de nuestros temas (2,75 frente a 2,92), así que no sirve para juzgar calidad.
- Sí marca un riesgo: el tema elegido y la cabeza del andamio tienen el potencial más bajo. Beethoven compensa una
  cabeza pobre moviendo las capas y con bloques contrastantes; el Scherzo tenía la cabeza pobre **y** las capas
  quietas. Con esta prueba, en F5 habría ganado B.
- Correlación (Spearman) del potencial con rasgos de la cabeza: alturas distintas +0,73, cambios de dirección
  +0,59, ámbito +0,57, nota repetida −0,38.

## 6. Elegir a gran escala: tres particellas

`obras/2026-12-15-scherzo-del-reloj/candidatos/gen_v3.py` (reutiliza el material de `gen_obra.py` sin cambiarlo).
Particellas, obras completas, planes y análisis en `metodo-2-1/particellas/`; juicios en `metodo-2-1/j2-particellas/`.

- **a**: el mapa de la v2 (152 c.; todo múltiplo de 8; A2, A3 y A′ literales).
- **b**, «mapa de Beethoven» (138 c.): el consecuente re-expuesto con otra capa (canta el piano una 8.ª arriba; el
  vc hace línea de tenor), A2 sustituida por una continuación de 10 c. que modula a Re, B2 extendida a 11 (el reloj
  atascado), RT de 6, reexposición 8 + 5 comprimida con el bajo en el t. 3, T2 de 12, coda de 22.
- **c**: b + los regresos con varias capas cambiadas: A3 la canta el piano; A′ rearmonizada sobre un bajo que baja
  por grados (Sol–Fa♯–Mi–Re–Do–Si–La–Re).

| Par (J2, particellas, un subagente nuevo por juicio) | Orden 1 | Orden 2 | Resultado |
|---|---|---|---|
| a frente a b | b (4) | b (3) | **b en los dos órdenes** |
| a frente a c | c (3) | c (4) | **c en los dos órdenes** |
| b frente a c | c (3) | c (3) | **c en los dos órdenes** |

Ningún juez reconoció nada. Los seis dicen lo mismo: en a, «cuatro arranques idénticos sobre el mismo bajo»; lo que
decide es que cada vuelta cambie una capa (portador en c. 9, bajo nuevo en contrario en c. 101).

| Medida (obra completa) | a | b | c | Banda de los maestros |
|---|---|---|---|---|
| evaluador, todas (z) | −2,63 | −2,17 | **−2,04** | |
| superficie / bajo / capas / forma | −1,47 / +0,56 / −0,23 / **−1,02** | −1,61 / −0,45 / +0,26 / +0,46 | −1,78 / −0,51 / +0,47 / **+0,69** | |
| Δ frente al Rondó (`--frente-a`) | −1,15 (leve) | −0,69 (empate) | −0,56 (empate) | |
| densidad, unidad de 4 c. en 32 | 4 | 2 | **1** | ≤ 2,9 |
| densidad, unidad de 8 c. en 64 | 3 | 1 | 1 | ≤ 2 |
| regresos sin cambio | 0,32 | 0,11 | 0,06 | P50 0,33 |
| regresos variados | 0,33 | 0,75 | **1,00** | P50 0,59 |
| frases no múltiplo de 4 | 0,44 | 0,62 | 0,62 | |
| tramos dominados por una figura | 0,70 | 0,67 | 0,67 | ≤ 0,63 |
| ritmos del bajo por 16 c. | 2,67 | 2,88 | 2,88 | ≥ 3,55 |
| cambio de armonía por compás | 0,70 | 0,72 | 0,74 | ≥ 0,79 |

**El evaluador y J2 coinciden** (c > b > a) cuando se elige entre planes formales, a diferencia de lo que pasaba
con las decisiones locales (`evaluacion.md`, punto 3): la familia «forma» del evaluador pasa del lado del menor a la
banda. Pero la superficie y el bajo no mejoran (empeoran algo: el bajo del t. 3 se mueve en directo con el canto):
**la forma no arregla el vocabulario**.

## 7. La v3

`obras/2026-12-15-scherzo-del-reloj/scherzo-del-reloj-v3.ly` y `plan-v3.toml` (la variante c; `gen_v3.py --v3`).
La v2 entregada no se toca.

- `analizar.py`: **0 errores** (114 avisos, la mayoría heredados de la v2 y justificados en sus licencias).
- Evaluador (`salida/2026-12-15-scherzo-del-reloj/evaluador-v3.txt`): **z −2,04** (v2 −2,63; Rondó −2,41 con su
  plan); superficie −1,78 y bajo −0,51 del lado del menor; capas +0,47 y forma +0,69 en banda.
- J2 frente al Rondó, obras enteras, un subagente nuevo por juicio (`juicios-j2/`):

| Kit | Orden 1 | Orden 2 | Resultado |
|---|---|---|---|
| v2 frente al Rondó (de `evaluacion.md`) | Rondó (4) | Rondó (3) | gana el Rondó |
| v3, texto con las etiquetas del plan (`v3-rondo`) | Rondó (4) | Rondó (4) | gana el Rondó; **kit no del todo ciego** (lo avisó un juez: la v3 llevaba cifrados y secciones) |
| v3, texto sin plan (`v3-rondo-sinplan`) | Rondó (4) | **v3 (3)** | **empate**: cada juez prefirió la segunda que leyó |

  Sin reconocimiento en ninguno. A favor de la v3, los jueces citan la A′ rearmonizada con el bajo en contrario y
  el canon, y la cima reservada; en contra, «138 compases de negras con un acorde por compás», un clímax sin
  preparar y la falta de un pasaje brillante. El Rondó gana por su Fa♮ como idea de largo alcance.
- Crítico F9, ronda 3 (`obras/2026-12-15-scherzo-del-reloj/critica-3-v3.md`): **3,0** (v2 3,0; Rondó 3,6). Lado
  menor «con un rasgo de la máquina» (un recurso por bloque). Mejoras: clímax ganado con una línea que sube (c.
  117–128), B1 y B2 en un párrafo, T2 con el contracanto de T1. Errores objetivos nuevos en la línea de tenor del vc
  (5.as y 8.as con el piano en c. 9–15, 52–59) y en los saltos del canon: hay que limpiarlos.

**¿Mejora?** Sí frente a la v2 (evaluador +0,59; en particella, J2 la prefiere en los dos órdenes; de perder en los
dos órdenes frente al Rondó a empatar con el kit limpio), pero **no supera al Rondó**: el crítico no se mueve y,
contando los dos kits, J2 da 3–1 al Rondó. Lo que queda es la superficie: no hay capa rápida, el bajo tiene un solo
ritmo, la armonía cambia poco y el clímax llega sin una línea que lo gane.

## 8. Cambios propuestos (no aplicados)

### En `SKILL.md`

1. **F3, punto 2 (mapa de repeticiones)**. Hoy: «la única cosa que cambia» y «ninguna repetición se rearmoniza por
   variar». Propuesta: *en cada regreso interno cambia al menos una capa debajo de la melodía, el bajo primero
   (textura, armonía, portador, registro); en media, dos. El regreso sin cambio, solo si es repetición de signo o
   da capo.* Dato: maestros, 85 % de regresos internos con alguna capa cambiada, media 2,35 (menores 1,35); bajo en
   el 75 %. Las particellas b y c ganan a a en los dos órdenes por esto.
2. **F3, nueva comprobación: densidad.** *La misma unidad de 4 compases, idéntica en todas las capas, como mucho 2
   veces en 32 compases en un scherzo o minueto, 3 en un rondó; la de 8, 2 veces en 64.* No repetir el período
   dentro de sí y la sección a la vez (repetición anidada). Dato: P90 de los maestros 2,9 (scherzo 2); v2, 4.
3. **F3, asimetría.** *En cada sección de ≥ 16 compases, al menos una unidad que no sea múltiplo de 4 (extensión
   cadencial, compresión, atasco o elisión).* Dato: op. 69, 6 de 11 unidades; v2, ninguna; b y c, 62 % de frases no
   múltiplo de 4, y los jueces citan el «reloj atascado» y la reexposición comprimida.
4. **F3, elegir el plan formal entre particellas.** *Escribir 2–3 particellas con mapas de repetición distintos y
   elegir con J2 en los dos órdenes y con el evaluador (familia «forma»).* Dato: a esta escala, el evaluador y J2
   coinciden (c > b > a), algo que no pasaba con decisiones locales.
5. **F5, potencial de desarrollo.** *Antes de elegir, fragmentar, secuenciar y cambiar de modo cada candidato; si
   la cabeza tiene menos de 4 alturas distintas y ningún cambio de dirección, el plan tiene que mover las capas en
   cada regreso (punto 1) o el tema se descarta.* Dato: el tema elegido (C) quedó 10.º y 12.º de 12 a ciegas;
   alturas distintas de la cabeza ~ potencial, ρ +0,73. La prueba no mide calidad (maestros 2,75, nuestros 2,92):
   es un aviso de riesgo, no un filtro.
6. **F6, vocabulario de la superficie.** *Por cada 16 compases, el bajo con ≥ 3,5 ritmos distintos; armonía que
   cambia en ≥ 80 % de los compases fuera de los pedales; ninguna figura que domine más del 60 % de los tramos de 16
   compases; en lo rápido, una capa más rápida que el pulso en algún sitio (al menos en la preparación del clímax).*
   Dato: maestros P10 3,55 / 0,79 / P90 0,63; v2 y v3, 2,7–2,9 / 0,70–0,74 / 0,67–0,70; el crítico y los dos
   jueces de la v3 señalan los «138 compases de negras».
7. **F6/F9, el clímax ganado.** *La preparación del clímax es una línea que sube hacia él (no ocho compases de
   pedal y una melodía que baja), y nada del acompañamiento por encima de la cima.* Dato: mejora 1 del crítico en
   la v3; J2 «clímax sin preparar».

### En las referencias

- `obra-completa.md` / `forma.md` §9: añadir la tabla de §3 (densidad, regresos variados y qué capa cambia) como
  bandas del carácter rápido.
- `elegir-versiones.md`: un apartado «elegir entre planes formales», con el resultado de §6 (aquí el evaluador sí
  discrimina) y la advertencia del kit: el texto que lee J2 se genera **sin `--plan`** (las etiquetas del plan
  rompen el ciego y, en este estudio, cambiaron un empate en una derrota).
- `enganche.md`: en lo rápido, la sorpresa va en la forma, no nota a nota (§4: maestros rápidos con menos entropía
  que los menores).
- Evaluador (propuesta para quien lo mantenga, no aplicada): **bandas por carácter**; con las globales, el op. 69
  queda fuera en ~13 rasgos.

## 9. Ficheros

- Guiones: `metodo-2-1/capas_m21.py` (matriz, bloques, densidad, vocabulario), `resumen.py`, `rasgos_reglas.py`,
  `rasgos_banco.py`, `potencial.py`, `potencial_revelar.py`.
- Datos: `metodo-2-1/datos/` (`capas.json`, `bandas.md`, `rasgos-banco.json`, `potencial.json`,
  `potencial-medidas.json`, `eval-scherzo-v2.json`, `rasgos-*.json`).
- Particellas y variantes: `metodo-2-1/particellas/` (`variante-*.ly`, `particella-*.ly`, `plan-*.toml`,
  `analisis-*.txt`, `evaluador-*.txt`, `capas-*.json`); juicios: `metodo-2-1/j2-particellas/*/orden*/respuesta.md`.
- v3: `obras/2026-12-15-scherzo-del-reloj/scherzo-del-reloj-v3.ly`, `plan-v3.toml`, `candidatos/gen_v3.py`,
  `critica-3-v3.md`, `juicios-j2/v3-rondo*`; salida en `salida/2026-12-15-scherzo-del-reloj/`.
