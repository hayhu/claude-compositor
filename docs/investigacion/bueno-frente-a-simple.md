# Lo bueno frente a lo simple: ¿distinguen los evaluadores a un maestro de un compositor menor?

*14-12-2026. Carpeta de trabajo: `docs/investigacion/bueno-frente-a-simple/`.*

## La pregunta

El evaluador compuesto (el juez de autenticidad **J**, el modelo de superficie **A** y el modelo ciego
a la guía **B**) se construyó y se validó con pares **maestro frente a pastiche de LLM**. Ahí separa casi
siempre. Pero eso puede medir solo «no es de máquina». La prueba de verdad es otra: frente a un
compositor **humano, correcto y menor** (Burgmüller, Czerny, Kuhlau, Clementi, Dussek, Pleyel, Behr,
Petzold, Laub…), ¿siguen prefiriendo al maestro?

## Respuesta corta

| Evaluador | Pares con el maestro por delante | p (signos) |
|---|---|---|
| **A**, modelo de superficie congelado (fragmento plegado) | **9/32 (28 %)** | 0,02: **al revés** |
| A\*, el mismo reajustado sin los 13 maestros de la prueba | 9/32 (28 %) | 0,02 |
| A sobre el fragmento con las repeticiones desplegadas | 16/32 (50 %) | 1,0 |
| **B**, modelo ciego a la guía (plegado / desplegado) | 15/32 / 19/32 | 0,86 / 0,38 |
| B\* (plegado / desplegado) | 14/32 / 20/32 | 0,60 / 0,22 |
| Avisos de economía (gana la pieza con menos) | 10/22 | 0,83 |
| Piano socio % / fórmula % (obra entera) | 16/31 / 16/32 | 1,0 |
| **J**, juez D+E con ejemplos, dos órdenes, todos los juicios | **33/48 (69 %)** | 0,013 |
| J sin los juicios en que dice reconocer una pieza | 25/35 (71 %) | 0,017 |
| J estricto (fuera también los que nombran al compositor de una pieza del par) | 17/26 (65 %) | 0,17 |
| **J0**, juez ingenuo, partitura completa, sin ejemplos, un orden | 16/24 (67 %) | 0,15 |
| J0 sin reconocer / estricto | 15/20 (75 %) / 14/18 (78 %) | 0,04 / 0,03 |
| Clasificador por pares, rasgos de superficie, 3 rasgos (dejando un par fuera) | 27/32 (84 %) | < 0,001 |
| El mismo con un solo rasgo (`mov_directo`, elegido en todos los pliegues) | 25/32 (78 %) | 0,002 |

1. **El evaluador compuesto mide sobre todo «no es de LLM», no la calidad.**
   - Las dos patas estadísticas (A y B), los avisos de economía y los de piano quedan en el azar.
   - A sale incluso **al revés**: prefiere al compositor menor en 23 de 32 pares.
   - Solo el juez LLM conserva señal, y es modesta: 65–75 %, según cuánto se filtre el reconocimiento.
2. **A se invierte por la forma de U invertida de la repetición.**
   - Los pesos mayores de A premian lo previsible: `motivo_literal` +0,41, `compas_transportado` +0,35,
     `entropia_prediccion` −0,32, `lz_contorno` −0,43, `motivo_variado` −0,31 y `saltos` −0,38.
   - Frente al pastiche de LLM (que varía todo, cada compás), lo previsible delata al maestro. Frente al
     compositor menor ocurre lo contrario: el menor repite **todavía más**, literal y transportado. Cada
     uno de esos seis rasgos cambia de signo en los pares humanos (tabla de rasgos, abajo).
   - El maestro está **en medio**: repite más que la máquina y menos, y con más variación, que el
     pedagogo.
   - «Repetir es de maestro» vale solo contra el LLM. Es la regla de `superficie-maestro` y de los
     ejemplos resueltos de J. Contra el humano mediocre, repetir tal cual es lo que hace el mediocre.
3. **Los ejemplos resueltos no ayudan a J aquí.** J (con los ejemplos maestro–pastiche) no supera a J0
   (sin ejemplos, con la partitura completa). En algún fallo, J cita como mérito justo lo que enseñan los
   ejemplos. En P22, por ejemplo, elige el minueto de Petzold por «la audacia de repetir los cuatro
   primeros compases tal cual».
4. **La estabilidad de J es media.** 17 de 24 pares dan lo mismo en los dos órdenes: 13 bien los dos
   juicios y 4 mal los dos. Los otros 7 cambian con el orden.
5. **J y A fallan en pares distintos.** La correlación por par entre los aciertos de J y la diferencia
   de A\* es −0,09.

## Qué separa lo bueno de lo simple (32 pares, maestro − menor)

Ningún rasgo sobrevive a la corrección por comparaciones múltiples: hay 95 rasgos y todos dan q ≥ 0,19.
Pero un clasificador que elige sus rasgos dentro de cada pliegue sí generaliza (27/32), y los rasgos
que elige concuerdan con lo que escriben los jueces.

| Rasgo | Maestro > menor | Mediana maestro · menor | Lectura |
|---|---|---|---|
| `mov_directo` (melodía y bajo en la misma dirección) | 25/32, p = 0,002 | 0,41 · 0,19 | el bajo es una línea que se mueve con el canto |
| `mov_oblicuo` | 10/32, p = 0,05 | 0,29 · 0,46 | el menor deja el bajo quieto: pedal, bajo de Alberti reducido a su nota grave, nota repetida |
| `entropia_prediccion` (sorpresa media de la melodía, LTM) | 24/32, p = 0,007 | 2,80 · 2,55 | el maestro es menos previsible nota a nota |
| `ic_medio` (información por nota) | 23/32, p = 0,02 | 2,75 · 2,39 | ídem |
| `x_h_vocabulario` (acordes distintos por compás) | 22/29, p = 0,008 | 0,55 · 0,44 | más vocabulario armónico (el «I–V» del menor) |
| `motivo_literal` | 9/32, p = 0,02 | 0,41 · 0,63 | el menor repite el motivo tal cual |
| `compas_transportado` | 9/31, p = 0,03 | 0,40 · 0,74 | el menor secuencia mecánicamente |
| `motivo_variado` | 22/32, p = 0,05 | 0,30 · 0,20 | el maestro repite variando |
| `nct_bordadura` | 8/29, p = 0,02 | 0,003 · 0,019 | la bordadura de relleno es del menor |
| `lz_complejidad`, `lz_contorno`, `saltos` | 22/32, p = 0,05 | — | más información y más saltos en el maestro |
| `x_densidad_acomp` | 22/32, p = 0,05 | 2,33 · 1,87 notas/pulso | el acompañamiento del maestro tiene más notas |

No separan:
- la nota repetida (13/31) ni la fracción de arpegio (17/27), dos rasgos que contra el LLM eran centrales;
- el cromatismo (17/32), los acordes no diatónicos (14/31) y el bajo por semitonos (13/31);
- las regiones tonales (11/22) y la repetición literal de la textura entera (15/29);
- la economía de la obra entera: `lit` (18/32) y `tema` (17/32);
- el piano socio y la fórmula, ni sus avisos.

Los jueces explican sus aciertos con lo mismo, en palabras:
- la armonía se mueve frente al «I–V7» o el pedal de tónica del menor;
- el bajo tiene línea propia;
- la cima se gana por grados o por secuencia;
- la repetición insiste mientras la armonía cambia;
- el menor hace figuración de estudio sin canto.

## Lo que queda sin explicar

- **Los fallos son siempre los mismos: maestros deliberadamente llanos.**
  - J falla los dos juicios en cuatro pares: el tema de variaciones de Mozart (K. 379), la
    «Schlummerlied» de Schumann (op. 124 n.º 16), su «Schnitterliedchen» (op. 68 n.º 18) y el minueto de
    la Suite francesa n.º 6 de Bach.
  - En los cuatro, el menor tiene más «sucesos» (modulación, cromatismo, clímax, una melodía romántica
    que el juez confunde con Elgar). El maestro, en cambio, se contenta con una canción popular, un bordón
    o un minueto de dos voces.
  - Los jueces premian lo que se ve en el papel, no la sencillez justa: ninguno es capaz de valorar «lo
    bueno de lo simple».
  - Incluso usan el buen criterio en la dirección equivocada. En P15, J elige la «Pastorale» de Burgmüller
    porque «repite para cambiar la armonía debajo», mientras que Schumann «repite para rellenar».
- **La verdad de fondo es aproximada.** «Maestro > menor» no se cumple en todos los pares. El minueto de
  Petzold (BWV Anh. 114) es una pieza célebre, y la «Pastorale» de Burgmüller, en reducción, es
  objetivamente más rica que la canción de Schumann. Un 70–80 % puede estar cerca del techo de esta prueba.
- **El reconocimiento contamina.** J dice reconocer una pieza en 13 de 48 juicios, y acierta a menudo:
  BWV 772, BWV Anh. 114, «La chasse», K. 545, el op. 36 de Clementi. Con el filtro estricto quedan solo 26
  juicios, y la señal deja de ser significativa (65 %).
- **Qué hace bueno un bordón o una canción de cuatro compases** no lo explica ningún rasgo medido. Los que
  separan describen la complejidad de la textura (bajo que se mueve, armonía más variada, menos secuencia
  literal), no su acierto.

## Diseño

- **Corpus menor:** 51 piezas pedagógicas o menores de Mutopia (dominio público, CC BY y CC BY-SA), con la
  misma tubería y las mismas reglas de seguridad que el corpus ampliado.
  - El manifiesto es `repertorio/corpus-pedagogico.toml` (83 entradas; 32 son maestros nuevos para los
    pares). Lo genera `bueno-frente-a-simple/corpus.py`, y la lista está en
    `repertorio/corpus/pedagogico.toml`.
  - El campo nuevo `nivel` vale `"menor"` o `"maestro"`. Los grupos son `pedagogico-<nivel>` y
    `pedagogico-<carácter>`.
  - Va en un manifiesto aparte a propósito: todas las calibraciones leen `corpus.toml` como «maestros».
  - Mutopia no tiene a Gurlitt, Köhler, Spindler, Lemoine, Duvernoy, Hünten ni Lichner. Diabelli solo está
    a cuatro manos.
- **Pares:** 32, en `pares.toml`, cada uno con un maestro del mismo carácter, dificultad y extensión.
  - J y J0 juzgan 24 de ellos.
  - Se excluyen las obras con ficha en `references/lecturas/` y las de los ejemplos de exp3.
- **Fragmentos:** el comienzo, desde el primer compás con melodía, con la longitud de la superficie
  (16 compases en 4/4, 3/4 y 6/8) hasta el cierre de frase.
  - Las repeticiones con signo se pliegan: se quita la segunda vuelta literal de bloques de 4 o más
    compases, con primera y segunda casilla. Así, los signos de repetición no inflan la repetición.
  - A y B se miden también sin plegar, como control. Plegar cambia mucho a A: 9/32 plegado frente a
    16/32 sin plegar.
- **A\* y B\*:** el mismo ajuste (`congelar.ajustar`) sin las 13 obras de la prueba que estaban en el
  entrenamiento. El LTM de cada pieza es el del pliegue que no la vio. El resultado es idéntico a A y B:
  el fallo no viene del sobreajuste.
- **Textos a ciegas:**
  - las dos piezas de cada par, transportadas a la misma tónica (do, re, fa, sol o la);
  - sin título, tempo, dinámica ni nombres;
  - el carácter, sin tonalidad ni género que delate;
  - un subagente nuevo por juicio;
  - la clave, en base64.

## Limitaciones

- **24 pares para los jueces, 32 para los modelos.** Los intervalos son anchos: 69 % de 48 da un IC del
  95 % de aproximadamente 55–80 %, y los juicios de un mismo par no son independientes.
- **El texto completo (J0) tiene compases que no suman.**
  - No escribe los silencios finales, y las voces de un mismo pentagrama van seguidas.
  - Varios jueces lo señalaron y dijeron no tenerlo en cuenta. Afecta a los dos niveles por igual, pero
    añade ruido.
  - La reducción de J tiene la misma convención que el banco de exp3.
- **Pares imperfectos:**
  - En P06 la siciliana está en menor y la loure en mayor: misma tónica, no mismo modo.
  - Algunas longitudes difieren: P12 (16 frente a 32 compases), P27, P31.
  - P05 es violín y piano; los demás, piano solo.
- **El piano socio en piano solo** es una adaptación: la mano derecha hace de canto y la izquierda de
  acompañamiento. Su azar puede deberse a eso.

## Consecuencias para el proyecto

- **No usar A como medida de calidad.** Detecta la superficie de la máquina, y frente a lo humano mediocre
  premia la repetición equivocada. La regla de `superficie-maestro` («repetir, nota repetida…») hay que
  leerla como «no varíes cada compás como un LLM», nunca como «cuanto más repitas, mejor».
- **El paso siguiente que medir es «repetir sobre una armonía que cambia».** Es la conducta del maestro
  frente a los dos extremos, y estos son los candidatos:
  - el bajo que se mueve con el canto (`mov_directo`) frente al bajo quieto;
  - la variedad armónica por compás;
  - la repetición variada frente a la literal o transportada.
- **El juez LLM es la única pata con señal, y es modesta.** Sin ejemplos, con la partitura completa, vale
  igual o más. No sabe valorar la sencillez justa.

## Reproducir

```powershell
python -I docs/investigacion/bueno-frente-a-simple/corpus.py todo          # descargar, revisar, envolver, compilar eventos
python -I docs/investigacion/bueno-frente-a-simple/medir.py                # A, B, A*, B*, economía y piano → datos/medidas.json
python -I docs/investigacion/bueno-frente-a-simple/juez.py montar          # kits J y J0 (juez/kit, juez/kit-invertido)
#   un subagente por juicio: instrucciones-J.md (kit y kit-invertido) e instrucciones-J0.md → juez/respuestas/
python -I docs/investigacion/bueno-frente-a-simple/juez.py revelar         # → datos/juez.json
python -I docs/investigacion/bueno-frente-a-simple/analizar.py             # tabla, rasgos y clasificador → datos/analisis.json
```

Las piezas, los fragmentos y los textos salen de `bfs.py`. Las respuestas completas de los 72 juicios
(las fichas y el canto mental de J) están en `bueno-frente-a-simple/juez/respuestas/`.
