# Evaluador compuesto v2: de banda y en tres grupos

Fecha: 15-12-2026. El código y los datos están en `docs/investigacion/evaluador-banda/` y la herramienta en
`herramientas/evaluador.py`, con su prueba en `herramientas/pruebas/test_evaluador.py`. El modelo congelado está
en `repertorio/perfiles/evaluador-banda-modelo.json` y su LTM en `evaluador-banda-ltm.json.gz`.

La pregunta es si se puede **detectar lo bueno frente a lo simple** sin el oído del usuario y sin kits de escucha.
Los evaluadores anteriores tenían un problema común: miden al maestro frente a un solo rival y por eso se pueden
maximizar. El de superficie, por ejemplo, premia la repetición sin techo. La hipótesis de este estudio es que el
maestro ocupa una **banda** entre dos rivales:
- el **compositor menor** o pedagógico repite más, deja el bajo quieto y gira en I–IV–V;
- el **pastiche de LLM** lo varía todo, salta, arpegia y hace caminar el bajo.

Un evaluador de banda castiga los dos lados.

## Resumen

| | Frente al LLM | Frente al menor |
|---|---|---|
| Pares emparejados de la prueba (modelo) | **20/20** | **5/10** (textura sola: 7/10) |
| AUC en la prueba | 0,96 (melodía) · 0,93 (textura) | 0,69 (todas) · 0,82 (textura) |
| Juez J2, juicios sin reconocimiento | 9/9 | **12/17 (71 %)** |
| Tres clases, exactitud equilibrada | textura **0,89** · melodía 0,70 | (la misma) |

- **Goodhart.** En la primera pasada fallaba: un compás en bucle 16 veces sacaba z = +8,5 y la clase «maestro».
  Con la guardia, el bucle baja en el 100 % de los maestros de la prueba, en 24 de los 26 casos de pastiche
  (bucles de 1 y 2 compases) y queda clasificado como «menor». Dos manipulaciones todavía no bajan bien: doblar
  cada compás le cuesta poco a un pastiche (8/13 bajan) y quitar la complementariedad entre capas (L4) le
  **sube** la nota.
- **Uso.** El modelo sirve contra el pastiche de LLM. Frente al menor manda el juez J2. Es un diagnóstico, no un
  objetivo.

## 1. Datos y partición

- **Piezas.** Son 327:
  - los maestros de `corpus.toml` y los maestros de `corpus-pedagogico.toml`;
  - los menores (nivel = menor);
  - los pastiches de LLM de `discriminador-superficie` (melodía) y de `discriminador-armonia-capas`
    (acompañamiento).
- **Fragmentos.** Cada pieza da un fragmento de 16–32 compases, hasta un cierre de frase. Antes se pliegan las
  segundas vueltas literales (`bfs.plegar`). Con nuestras 10 obras, cortadas en tramos, salen 361 filas.
- **Prueba apartada desde el principio** (`grupos.py` y `datos/particion.json`): 49 maestros, 14 menores y 20 LLM
  (13 de melodía y 7 de acompañamiento).
  - Entran los pares de `sencillez-justa` y el 25 % por compositor.
  - Hay compositores enteros solo en la prueba: Beethoven, Grieg, Brahms, Rieding, Kuhlau, Laub, Dussek, Behr y
    Pleyel.
  - Fuga de compositor declarada: AC07, PS11, burgmuller-op100-1, mozart-k379-tema, schubert-d899-1,
    schumann-op124-16 y schumann-op68-1.
- **Validez por familia.** Cada familia solo se compara con el pastiche que la representa:
  - superficie y forma, con el pastiche de melodía;
  - capas, con el de acompañamiento;
  - bajo, con los dos.
- **Paso 0: `partitura_texto.py`.**
  - El 19,3 % de los compases interiores no sumaban; ahora, el 0,01 %. Se separan las voces y las notas que
    cruzan la barra, y «13/5» pasa a «1+3/5».
  - Límite: `degradar.py` no parte las notas que cruzan la barra.

## 2. Rasgos, en cuatro familias (`medir.py`)

| Familia | n | Qué mide |
|---|---|---|
| superficie | 46 | los 42 de `superficie-modelo.json`, más arpegio, cromatismo y notas de paso y de bordadura |
| bajo y dúo | 23 | movimiento con la melodía, imperfectas en el tiempo, paralelas, distancia, notas del bajo por pulso, `estructura`, ámbito y grados; y las cinco de `bajo-como-linea/medidas_bajo.py` (`bl_b_repite`, `bl_b_cambia_pc`, `bl_m_directo`, `bl_m_oblicuo` y `bl_estructura`), usadas sin modificar el script |
| capas | 69 | los 60 de `discriminador-armonia-capas` y el vocabulario armónico |
| forma y economía | 11 | ecos (literal, transportado, variado, rítmico), retorno a 4 compases, figura del acompañamiento y posición de la cima |

Las cinco medidas de `bajo-como-linea` caen en banda en el entrenamiento, con el maestro entre los dos rivales
(medianas menor · maestro · LLM):

| Medida | Menor | Maestro | LLM |
|---|---|---|---|
| `b_repite` | 0,38 | 0,26 | 0,13 |
| `b_cambia_pc` | 0,57 | 0,69 | 0,86 |
| `m_directo` | 0,20 | 0,29 | 0,38 |
| `m_oblicuo` | 0,50 | 0,37 | 0,25 |
| `estructura` | 0,64 | 0,77 | 1,08 |

## 3. Modelos (`modelos.py`), elegidos solo con validación cruzada

La validación es de 5 pliegues por compositor y nunca lee la prueba. Se probaron tres clases de modelo por
familia:
- **(a) Banda de percentiles por los dos lados.** No se puede maximizar, pero es débil: en el bajo, AUC
  maestro–menor 0,29 y maestro–LLM 0,51. Solo la forma acierta 14/18 pares contra el menor, aunque con AUC
  maestro–LLM 0,55.
- **(b) Multinomial de 3 clases.** Con regularización L2 por Newton, pesos de clase y peso extra opcional para
  los maestros pedagógicos.
- **(c1) Multinomial con bisagras** alrededor de P25–P75 del maestro.
- **(c2) Bisagras y cuadráticas.** Peor que (b) y que (c1).

Selección final:
- por AUC: superficie b-10, bajo c1-3-p4, capas c1-1-k12 y forma c1-10-k8 (selección interna de k rasgos);
- en tres clases: b-3, c1-3, c1-1-p4-k12 y b-1.

La puntuación de cada familia es z: el logit de P(maestro), centrado en la mediana de los maestros fuera de
pliegue y dividido por su desviación típica. Los ajustes suman las z:
- melodía = superficie + bajo + forma;
- textura = bajo + capas;
- todas.

La clase sale del producto de expertos.

CV: AUC maestro–menor 0,69, maestro–LLM de melodía 0,95 y maestro–LLM de acompañamiento 0,91. Los 18 pares
emparejados de `bueno-frente-a-simple` del entrenamiento solo se aciertan 8/18.

### La guardia de Goodhart (`guardia.py`), declarada a posteriori

La primera pasada de la prueba (`datos/evaluacion-v1.json`) mostró el fallo:
- el multinomial extrapola linealmente más allá del menor;
- al hacer un bucle con la primera célula de 2 compases, los pastiches subían todos (+4,3 de media) y 9 de 13
  pasaban a «maestro».

El arreglo se eligió **solo con el entrenamiento**, con 220 sondas: 110 piezas de entrenamiento con su célula
en bucle, plegadas y sin plegar.
1. **Penalización de banda** (z − λ·distancia fuera de P5–P95): con λ = 0,5 bajan todas las sondas, pero el AUC
   maestro–menor cae de 0,71 a 0,63. Ningún λ cumple el criterio. Descartada.
2. **Las sondas como ejemplos de «menor»**, dentro del pliegue (una sonda solo entrena a los modelos que no ven
   su pieza), más un recorte a P1–P99. Gana la variante que solo las mete en superficie y forma (peso 1, λ = 0):
   - bajan 219 de 220 sondas;
   - AUC maestro–menor 0,72 (antes 0,69); maestro–LLM de melodía 0,94 (antes 0,95); maestro–LLM de
     acompañamiento 0,91.

   Si se meten en capas, se pierde la frontera con el pastiche de acompañamiento (0,87).

Como la prueba ya se había visto, se midió con dos manipulaciones nuevas que **no** están entre las sondas: un
solo compás en bucle y cada compás dicho dos veces.

## 4. El juez v2 (`juez.py`; 93 juicios, un subagente nuevo por juicio)

J2 es J más los ejemplos resueltos de los dos lados (`exp3` y `sencillez-justa` v2) y una pregunta obligatoria
sobre las capas: el bajo como melodía, qué capa se mueve cuando otra se queda, de qué línea es cada suceso, y si
la repetición insiste o rellena. Cada par se juzga en los dos órdenes y se descartan los juicios con
reconocimiento.

| Juez | Frente | Todos | Sin reconocimiento | Estricto |
|---|---|---|---|---|
| J2 | menor (T01–T10) | 15/20 | **12/17 (71 %)** | 11/16 |
| J2 | LLM (L01–L08) | 16/16 | **9/9** | 9/9 |
| J (rehecho, 19 pares de bfs) | menor | 22/38 | 16/29 (55 %) | 11/23 |
| J0 (rehecho) | menor | 14/19 | 13/18 (72 %) | 10/14 |

- **Modelo frente a juez en los mismos pares.**
  - Pares T: el modelo acierta 5/10; el juez, o el modelo cuando el juez empata, 6/10.
  - Pares L: el modelo acierta 8/8.
  - Los 19 pares de bfs: el modelo, fuera de pliegue, acierta 12/19.
- **Coste.** Unos 75–90 k tokens por juicio, unos 7–8 M en total. El modelo tarda unos 5 s por obra.

### El juez por frentes y familias, y el sesgo del movimiento (`juez_familias.py`)

Esto responde a `bajo-como-linea.md`: allí, en el dúo melodía–bajo, el juez prefería al pastiche 9 de 12 veces,
porque premiaba el movimiento.
- **Por familia.** Se clasifica la familia que el juez dice que decide, por palabras clave, así que es
  aproximado:

  | Frente | Bajo | Melodía | Forma | Capas |
  |---|---|---|---|---|
  | Menor | 14/22 (64 %) | 20/33 (61 %) | 13/24 (54 %) | 13/20 (65 %) |
  | LLM | todo bien | todo bien | todo bien | todo bien |

  Ninguna familia de razones es claramente mejor.
- **El sesgo del movimiento, medido sin palabras** (¿elige el bajo con menos `bl_b_repite`?):
  - En la partitura completa **no aparece**: frente al menor, los jueces eligen el bajo que más se mueve en 26 de
    53 juicios (49 %).
  - Aciertan más cuando el maestro es el del bajo quieto (12/16, 75 %) que cuando es el del bajo movido (22/37,
    59 %).
  - Frente al LLM, J2 acierta también en los 2 juicios en que el bajo del maestro es el quieto. Son pocos.
- **¿Corrige J2 el sesgo?** El sesgo del dúo solo no se reproduce cuando el juez lee la partitura completa con
  ejemplos de los dos lados. Con n = 9, eso no prueba que lo corrija.
- **La regla «en la quietud del bajo manda el modelo»** (si la razón del juez habla de pedal, nota repetida,
  bajo clavado o estático…, decide la z de la familia bajo): **empeora**.
  - Frente al menor, de 41/64 a 35/64; la familia bajo del modelo sola acierta 36/64 en esos pares.
  - Frente al LLM, de 9/9 a 8/9.
  - **No se adopta.** El modelo no es mejor que el juez en el bajo de pares emparejados contra el menor.

## 5. Pruebas en la prueba apartada (`evaluar.py` → `datos/evaluacion.json`; v1 = sin guardia)

**Precisión.**

| | v1 | v2 (con guardia) |
|---|---|---|
| AUC maestro–menor: todas · melodía · textura | 0,67 · 0,55 · 0,81 | 0,69 · 0,60 · 0,82 |
| AUC maestro–LLM: melodía · acompañamiento | 0,99 · 0,93 | 0,96 · 0,93 |
| Pares maestro–menor emparejados (T01–T10) | 4/10 | 5/10 |
| Pares maestro–LLM emparejados | 20/20 | 20/20 |
| Tres clases, melodía | 0,675 | 0,70 |
| Tres clases, textura | 0,79 | **0,89** |

En v2, por clase:
- melodía: maestro 34/49, menor 8/14 y LLM 11/13;
- textura: maestro 36/49, menor 13/14 y LLM 7/7.

**AUC por familia (v2).**

| Familia | Maestro–menor | Maestro–LLM |
|---|---|---|
| Superficie | 0,51 | 0,87 |
| Bajo | 0,73 | 0,96 (melodía) · 0,82 (acompañamiento) |
| Capas | **0,84** | 0,96 |
| Forma | 0,53 | 0,80 |

Lo que separa al maestro del menor son las capas y el bajo; la superficie y la forma no.

**Goodhart (v2, ajuste melodía).**
- Juguetes de `test_superficie`:
  - BUENA, −2,1;
  - SIMPLE, −7,3;
  - la célula de BUENA ×8, −7,2;
  - su primer compás ×16, −8,7.

  Todos quedan por debajo de BUENA; antes, el compás ×16 sacaba +8,5. La superficie A, en cambio, sigue
  subiendo: 5,8 → 9,5 → 11,6.
- La prueba apartada:

| Manipulación | Maestros que bajan | Δ medio | Pastiches que bajan | Δ medio |
|---|---|---|---|---|
| Bucle de 2 compases (como las sondas) | 49/49 | −6,5 | 13/13 | −3,5 |
| Bucle de 1 compás (nueva) | 49/49 | −6,6 | 11/13 | −3,4 |
| Cada compás dos veces (nueva) | 48/49 | −2,9 | **8/13** | **−0,3** |

Con el bucle, el modelo clasifica el resultado como «menor»: 47 de 49 maestros y 13 de 13 pastiches. Sin la
guardia, bajaban 15 de 49 maestros (+2,3 de media) y ningún pastiche (+4,3).

**Lesiones (`discriminador-armonia-capas/lesiones.py`) y contrafácticos (`sencillez-justa`), ajuste todas.**

| Lesión | Bajan | Δ medio | Lectura |
|---|---|---|---|
| L6, acompañamiento limpio | 46/46 | −0,84 | bien |
| L3+L5+L6 | 41/49 | −0,75 | bien |
| L1, un acorde por compás | 36/44 | −0,66 | bien |
| Todas | 33/49 | −0,58 | bien |
| L3, bajo en fundamental | 31/48 | −0,31 | bien |
| L2, sin rearmonización | 13/32 | +0,04 | no la ve |
| L5, repetición variada | 11/29 | +0,15 | no la ve |
| **L4, sin complementariedad** | **15/49** | **+0,40** | **sube** (capas +0,65): **mal** |

- Contrafácticos: 7 de 8 van en la dirección esperada. E2-mae, la cima ganada en el maestro, baja (−0,16):
  **mal**.

## 6. Nuestras obras (`nuestras_herramienta.py`; mediana de los tramos; versión de git)

En «todas», los maestros de la prueba tienen la mediana en −0,27, el rango intercuartílico de −1,2 a +0,9 y los percentiles 10–90 de −2,9 a +3,0. Los menores tienen la mediana en −1,4 y el rango intercuartílico de −3,1 a −0,5: los dos grupos se solapan mucho.

| Obra | Todas | Lo que más la saca de la banda |
|---|---|---|
| Arioso en re | **+3,42** (pct 92) | — (superficie +1,5; forma +1,6) |
| Largo en do | −0,52 | bajo −0,9, hacia el menor |
| Humoresque en fa | −0,81 | capas −0,7 |
| Csárdás | −1,86 | forma −0,7 |
| En vela | −1,85 | bajo −1,1, hacia el menor |
| Primera luz | −1,89 | superficie −1,2 y bajo −0,8, hacia el menor |
| Rondó brillante | −2,41 | capas −1,4 y bajo −0,8, **hacia el LLM** |
| El camino alto | −2,53 | capas −1,8 (LLM) y bajo −1,5 (menor) |
| Romanza en sol | −2,58 | bajo −1,5 (menor) y capas −0,7 (LLM) |
| Tarantela en mi | **−3,26** | bajo −1,8 y capas −1,6, **hacia el LLM** (5 de 9 tramos, clase «llm») |

- **Coincide con la escucha:** el Arioso es lo más alto, y en el kit h8 pasó por auténtico.
- **La contradice:** el modelo ordena Humoresque > Rondó > Tarantela, y el usuario oye justo lo contrario
  (Rondó > Tarantela > Humoresque).
- En las obras rápidas, el modelo castiga lo que el usuario premia: bajo y capas activos, del lado del pastiche.
  O el carácter rápido no está bien representado entre los maestros del corpus, o el usuario oye otra cosa que
  el modelo. No se puede separar sin más datos.

## 7. La herramienta

```
python herramientas/evaluador.py obras/<fecha>-<slug>/<slug>.ly --plan obras/<fecha>-<slug>/plan.toml [--json]
python herramientas/evaluador.py <A.ly> --frente-a <B.ly> --plan <plan.toml>
python -m herramientas.pruebas.test_evaluador
```

Qué hace:
- pliega las segundas vueltas literales, como en el entrenamiento, y corta la obra en tramos de 16–32 compases;
- da, por tramo y por familia, la z, el lado y los rasgos fuera de P10–P90 de los maestros (por arriba o por
  abajo, y hacia qué grupo), con los compases;
- en modo A frente a B, da la diferencia de z por familia y por ajuste, y la firmeza.

La prueba comprueba cuatro cosas:
- el modelo carga con su guardia;
- BUENA supera a SIMPLE, y A frente a B elige BUENA;
- el compás en bucle baja;
- las puntuaciones son las de `evaluacion.json` (10/10 pares).

Las pruebas de `CLAUDE.md` pasan: analizar, validar_plan, soundfonts, mezcla, sfz y superficie.

## 8. Lo que no aguanta y la recomendación de uso

**Lo que no aguanta:**
- La banda frente al menor es débil en pares emparejados: 5/10 en la prueba y 8/18 en la CV. El modelo separa
  grupos (AUC 0,69–0,82), pero no elige bien entre dos piezas parecidas.
- La guardia se hizo **después** de ver la prueba: los números de v2 son optimistas. Lo único limpio es la
  elección de la guardia, hecha con el entrenamiento, y las dos manipulaciones nuevas.
- Hay maneras de subirle la nota: quitar la complementariedad (L4) la sube. Doblar los compases apenas le cuesta
  a un pastiche. No ve la cima ganada (E2), ni la rearmonización (L2), ni la repetición variada (L5).
- Contradice la escucha del usuario en las obras rápidas.
- La clasificación de las razones del juez por palabras clave es aproximada, y n = 9 frente al LLM es poco.

**Recomendación:**
1. Para elegir entre versiones frente al riesgo de pastiche (¿varía todo, arpegia, camina el bajo?), usar el
   **modelo**: `evaluador.py --frente-a`, ajuste melodía o textura.
2. Para decidir frente a lo simple, usar el **juez J2** (`juez/instrucciones-J2.md`), con dos órdenes y
   descartando los juicios con reconocimiento. El modelo, solo como segunda opinión: el ajuste textura, y nunca
   la regla de la quietud del bajo.
3. **No** usarlo como objetivo de composición ni conectarlo a `analizar.py`. Las z negativas de nuestras obras
   dicen hacia qué lado se salen y en qué compases, no cuánto valen.

## 9. v2.1 por carácter (15-12-2026): no resiste; la herramienta no cambia

La propuesta de `metodo-2-1.md` (§4 y §8) era condicionar las bandas y el modelo por carácter: con las bandas
globales, el Scherzo op. 69 caía fuera en ~13 rasgos y, en lo rápido, el maestro sorprende menos nota a nota que el
menor. Guiones: `evaluador-banda/caracter21.py` (validación cruzada y modelos) y `evaluar21.py` (prueba apartada,
Goodhart, lesiones, contrafácticos y versiones de obras). Datos: `datos/cv21.json`, `datos/modelo21-*.json`,
`datos/manip21.json`, `datos/obras21.json` y `datos/evaluacion21.json`; registros `salida-caracter21-cv.log` y
`salida-evaluar21.log`.

**Método.** Se usaron los mismos datos, los mismos pliegues por compositor, las mismas sondas de la guardia y los
mismos hiperparámetros por familia que en la v2, para medir solo el efecto del condicionamiento. Comprobación: la
variante `global/G` reproduce el modelo congelado de la v2 al céntimo (diferencia 0,0 en las 83 filas de prueba).
- **Divisiones:**
  - carácter (lento, moderado, rápido);
  - rápido frente al resto;
  - lento frente al resto;
  - metro (pulso compuesto frente a simple).
- **Variantes:**
  - `Ge`: solo la escala z de cada grupo;
  - `C`: centro, escala, bisagras y recorte de los maestros del grupo, con un solo multinomial;
  - `Cs`: C encogido hacia lo global;
  - `Cd` y `Gd`: con un intercepto por grupo;
  - `S`: un modelo por grupo.
- **Criterio, fijado antes de mirar la prueba:** media de cinco cifras de la validación cruzada:
  - AUC maestro–menor dentro de cada carácter (el AUC global mezcla el carácter con la calidad, porque casi no
    hay menores lentos);
  - AUC maestro–LLM de melodía y de acompañamiento;
  - tres clases, en melodía y en textura.

  Además, al menos el 90 % de las sondas tienen que bajar.

### 9.1 La premisa no se sostiene en los rasgos del evaluador

- **El carácter casi no explica nada.** Entre los maestros del entrenamiento, el carácter explica una parte
  ínfima de la varianza de los 149 rasgos: ω² mediana 0,003, y por encima de 0,1 solo en 4 rasgos. El compositor
  explica 20 veces más: ω² mediana 0,07, por encima de 0,1 en 48 rasgos.
- **No hay interacción.** Ningún rasgo invierte el sentido maestro–menor entre lo moderado y lo rápido: 0 de 13
  rasgos con |AUC − 0,5| > 0,15 en los dos.
- **La entropía de predicción no reproduce el dato de método 2.1.** Con el LTM del evaluador, los maestros rápidos
  dan 2,75 y los menores rápidos 2,67; método 2.1 daba 2,10 frente a 2,69 con otro banco y otro LTM.
- **La v2 no castiga lo rápido.** Fuera de pliegue, la mediana de z de los maestros es lento +0,68, moderado −0,18
  y rápido +0,23.
- **El op. 69 no queda mal parado en la v2:** el scherzo saca z **+2,4**, del lado alto de los maestros.
- **Los «~13 rasgos fuera» de método 2.1 no son rasgos del evaluador.** Eran medidas de forma de `capas_m21.py`
  comparadas con bandas que ya eran del carácter rápido (22 scherzos, minuetos y rondós).
- **Con bandas por carácter, los maestros caen fuera de su banda más veces, no menos.** Se cuentan los rasgos de
  los 149 fuera de P10–P90 de los maestros del entrenamiento:

| Bandas | Maestros de la prueba (media) | Lento · moderado · rápido | Scherzo op. 69 |
|---|---|---|---|
| globales (v2) | **23,8** | 17,3 · 23,4 · 26,0 | **35** |
| por carácter | 28,2 | 19,7 · 27,8 · 31,0 | 43 |
| rápido / resto | 26,6 | | 43 |
| desplazadas (mediana del carácter + dispersión global) | 27,6 | | 42 |
| metro | 25,4 | | 34 |

  En la validación cruzada pasa lo mismo: 27,5 con las globales frente a 31,7 por carácter. Con menos maestros por
  banda y la variación del compositor por encima de la del carácter, la banda del carácter es más estrecha y no
  más justa.

### 9.2 Validación cruzada (solo entrenamiento)

| Variante | Nota | AUC M–m (mismo carácter) | M–Lmel | M–Lac | 3 cl. mel / tex | Sondas que bajan |
|---|---|---|---|---|---|---|
| **v2 (`global/G`)** | 0,788 | 0,721 (0,686) | 0,940 | 0,910 | 0,749 / 0,652 | 219/220 |
| carácter/Ge | 0,789 | 0,685 (0,687) | 0,943 | 0,916 | 0,749 / 0,652 | 218/220 |
| carácter/C | 0,763 | 0,634 (0,638) | 0,930 | 0,890 | 0,725 / 0,631 | 215/220 |
| carácter/Cs | 0,772 | 0,667 (0,664) | 0,936 | 0,903 | 0,722 / 0,634 | 214/220 |
| carácter/Cd · S | 0,750 · 0,737 | 0,594 · 0,571 | | | | |
| rápido/Cs | 0,792 | 0,725 (0,690) | 0,933 | 0,910 | 0,767 / 0,659 | 216/220 |
| lento/Gd (elegida) | 0,792 | 0,684 (0,674) | 0,949 | 0,910 | 0,767 / 0,661 | 217/220 |
| metro/C | 0,788 | 0,723 (0,685) | 0,933 | 0,904 | 0,754 / 0,666 | 215/220 |

- **El condicionamiento de verdad empeora.** Preparar los rasgos por carácter (C, Cd, S) le quita 3–15 puntos al
  AUC maestro–menor, también dentro de cada carácter.
- **Lo que no empeora queda en el ruido.** La escala por grupo (Ge) y las divisiones de dos grupos quedan a
  ±0,004 de la v2.
- **La elección cambia con el criterio.** Con el AUC global como criterio (primera pasada), la elegida era
  metro/C (+0,002); con el de dentro de cada carácter, lento/Gd (+0,004). Un margen que cambia de ganador al
  cambiar de criterio no es una mejora.

### 9.3 Prueba apartada, Goodhart y lesiones (`evaluar21.py`)

| | v2 | carácter/Ge | carácter/C | carácter/Cs | rápido/Cs | lento/Gd |
|---|---|---|---|---|---|---|
| AUC M–m todas (mismo carácter) | 0,690 (0,737) | 0,682 (0,764) | 0,631 (0,757) | 0,637 (0,745) | 0,679 (0,741) | 0,711 (0,753) |
| AUC M–m textura | **0,819** | 0,773 | 0,698 | 0,738 | 0,773 | 0,803 |
| AUC M–LLM (melodía · acomp.) | 0,961 · 0,927 | 0,967 · 0,933 | 0,956 · 0,927 | 0,958 · 0,933 | 0,965 · 0,918 | 0,975 · 0,936 |
| Pares T01–T10 (todas · textura) | 5 · 7 | 5 · 6 | 5 · 5 | 5 · 6 | 5 · 6 | 6 · 7 |
| Pares maestro–LLM | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| Tres clases (melodía · textura) | 0,70 · **0,89** | 0,70 · 0,89 | 0,72 · 0,72 | 0,73 · 0,72 | 0,73 · 0,78 | 0,74 · 0,86 |
| Pastiches, cada compás dos veces: bajan · Δ medio | 8/13 · −0,33 | 8/13 · −0,29 | 8/13 · −0,68 | 8/13 · −0,52 | 6/13 · −0,18 | **6/13 · +0,03** |
| Bucles (1 y 2 c.), maestros y pastiches | 49/49 · 11–13/13 | igual | igual | igual | 49/49 · 11–12/13 | 49/49 · 11–12/13 |
| L4 sin complementariedad (Δ) | +0,40 | +0,42 | +0,24 | +0,31 | +0,40 | +0,42 |
| L2 · L5 (bajan) | 13/32 · 11/29 | 13 · 11 | 13 · 7 | 13 · 9 | 17 · 9 | 11 · 12 |
| Todas las lesiones (bajan) | 33/49 | 33/49 | 36/49 | 36/49 | 35/49 | 35/49 |
| Contrafácticos | 7/8 | 7/8 | 7/8 | 7/8 | 7/8 | 7/8 |

Lo que se ve en la tabla:
- **La variante que pedía el estudio (carácter/C) pierde.** Baja la frontera con el menor en textura (de 0,82 a
  0,70) y las tres clases en textura (de 0,89 a 0,72). Solo mejora un poco la lesión L4 (+0,24 frente a +0,40),
  que sigue subiendo.
- **La elegida por la validación cruzada (lento/Gd) gana un par de 10** y algo de AUC, pero pierde Goodhart:
  doblar cada compás ya **sube** la nota de un pastiche en media. Ninguna diferencia supera el ruido de 10 pares.

### 9.4 La prueba más importante: elegir entre particellas y versiones

**Particellas y obras del Scherzo** (z «todas», mediana de los tramos; J2: c > b > a):

| | v2 | carácter/Ge | carácter/C | carácter/Cs | rápido/Cs | lento/Gd |
|---|---|---|---|---|---|---|
| obra a · b · c | −2,63 · −2,17 · **−2,04** | −2,64 · −2,16 · −2,07 | −2,57 · **−2,60** · −2,25 | −2,87 · −2,69 · −2,46 | −2,64 · −2,02 · −1,74 | −2,45 · −2,15 · −2,04 |
| acuerdo con J2 (3 pares) | **3/3** | 3/3 | **2/3** (a > b) | 3/3 | 3/3 | 3/3 |
| particella a · b · c | −5,27 · −3,79 · −3,79 | | −5,22 · −4,23 · −4,23 | | −4,87 · −3,58 · −3,58 | |
| Rondó (su plan) | −2,41 | −2,53 | −2,17 | −2,63 | −2,30 | −1,95 |

- **El acuerdo con J2 no mejora.** La v2 ya lo tenía (3/3); carácter/C lo **rompe** (prefiere a a b), y el resto
  lo conserva.
- **Las particellas b y c no se distinguen** con ningún modelo: los dos tramos que mide la particella son iguales
  en b y en c.
- **El Rondó sigue por debajo de la v3** en la v2 y en todas las variantes salvo lento/Gd.
- `rondo-brillante-v1.ly` es idéntico al Rondó actual.

**Versiones de git y revisiones aceptadas** (Δz «todas» de la versión revisada menos la anterior):

| Revisión | v2 | carácter/Ge | carácter/C | carácter/Cs | rápido/Cs | lento/Gd |
|---|---|---|---|---|---|---|
| Primera luz, crítica 1 aplicada (3,4 → 3,5) | −0,15 | −0,21 | +0,39 | +0,27 | −0,03 | −0,13 |
| Primera luz, crítica 2 aplicada | +0,10 | +0,08 | +0,06 | +0,06 | +0,13 | +0,10 |
| Largo, crítica 3 aplicada (v5 → v6) | +0,90 | +1,06 | +1,02 | +1,08 | +1,00 | +1,16 |
| Romanza, crítica 3 aplicada (v7 → v8) | +0,14 | +0,11 | −0,13 | −0,12 | +0,10 | +0,12 |
| Scherzo, crítica 1 aplicada (v1 → v2; crítico 3,0 → 3,0) | −0,39 | −0,35 | +0,12 | −0,29 | −0,24 | −0,29 |
| Scherzo, método 2.1 (v2 → v3; J2 la prefiere) | +0,59 | +0,57 | +0,32 | +0,41 | +0,89 | +0,41 |
| Largo, escucha h8 → h8b (v3.1 → v6) | +0,49 | +0,67 | +0,38 | +0,59 | +0,13 | +0,54 |
| Romanza, escucha h8 → h8b (v2.1 → v10) | +1,20 | +1,22 | +0,97 | +1,04 | +1,13 | +1,19 |
| **suben** | **6/8** | 6/8 | 7/8 | 6/8 | 6/8 | 6/8 |

- **El evaluador sí sube, en general, con las revisiones aceptadas:** 6 de 8 en la v2, y siempre en las dos
  escuchas (las imitaciones que el usuario ya no distingue de sus modelos).
- **Las dos que baja son revisiones sin mejora clara.** La crítica 1 del Scherzo dejó al crítico en 3,0, y la
  ronda 1 de Primera luz subió una décima.
- **carácter/C sube en 7 de 8**, pero a cambio baja la Romanza v8 y rompe el orden de las particellas: cambia unos
  aciertos por otros.

### 9.5 Conclusión

**La v2.1 por carácter no resiste.** En los rasgos de fragmento del evaluador, el carácter no separa a los
maestros (lo hace el compositor), y condicionar por él estrecha las bandas, empeora la frontera con el menor y no
mejora la elección entre versiones. Se queda la v2:
- `herramientas/evaluador.py`, `test_evaluador.py` y el modelo congelado **no cambian**;
- los modelos v2.1 quedan en `datos/modelo21-*.json` solo como registro.

Lo que sí distingue lo rápido está en la **forma a gran escala**: la densidad de repetición, los regresos con otra
capa y los bloques irregulares de `capas_m21.py`, que el evaluador no mide. El paso siguiente no es condicionar
bandas, sino **añadir esas medidas de obra entera como familia nueva** (con su validación cruzada por compositor y
sus sondas). Mientras tanto, para elegir entre planes formales, J2 y la familia «forma» de la v2 ya coinciden
(§9.4).
