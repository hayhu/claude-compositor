# El oyente entrenado: primera prueba (16-12-2026)

Es un experimento aparte del flujo del compositor. Pone a prueba la única pieza que sobrevivió a la
[revisión crítica de la ley del aprendizaje](../reports/Revisi%C3%B3n%20cr%C3%ADtica%20de%20la%20ley%20del%20aprendizaje.md):
**la sorpresa que se cobra**, medida como PIR puntual bajo un oyente fijo. Las predicciones se escribieron antes de
medir, en [preregistro.md](preregistro.md).

## Qué es

`oyente.py` no es un agente ni un LLM, sino un modelo de probabilidades. Usa el de `herramientas/expectativa.py`, al
estilo de IDyOM:

- una memoria larga, el corpus de 188 obras, del que se excluye la obra medida;
- una memoria corta, que aprende de la propia pieza;
- varios puntos de vista: intervalo, grado, contorno y ritmo.

Por cada nota de la melodía (la voz superior del solista o de la mano derecha) calcula:

- **IC**: la sorpresa de la nota para el oyente que solo ha oído lo anterior;
- **PIR(t)** = IC − IC_todo, donde IC_todo es la sorpresa para el oyente que ya conoce la obra entera salvo esa nota.
  Mide cuánto «explica» el resto de la obra a esa nota.
- **Variante H2 («generaliza»)**: igual, pero el oyente no puede usar las repeticiones literales del pasaje (las
  ventanas de ±4 notas idénticas en intervalo y ritmo, con su entorno). Solo cuenta lo que se cobra a través de una
  variación.

```powershell
python -I docs/investigacion/evaluador-calidad/oyente/oyente.py prueba0 | banco | revisiones [--generaliza]
```

## Resultados

**Prueba 0: forma de la medida.** Secuencias sintéticas de 400 notas y 3 semillas ([prueba0.md](prueba0.md) y
[generaliza/prueba0.md](generaliza/prueba0.md)). Cifras en bits por nota:

| Secuencia | PIR simple | H2 |
|---|---|---|
| Azar | 0,065 | 0,065 |
| Bucle literal | 0,124 | **−0,043** |
| Motivo con variación | 0,18–0,21 | 0,16–0,20 |
| Markov, 2–3 sucesores | 0,48 | 0,47–0,49 |
| Forma A A' B A | 0,21 | 0,22 |

Las dos pasan: el azar y el bucle quedan por debajo de todo lo que tiene estructura intermedia. H2 deja el bucle en
cero, como pide la teoría. Al construirla aparecieron dos fugas que hubo que cerrar:

- las vecinas de una copia filtraban el mismo pasaje;
- las copias del principio y del final no se emparejaban.

**Banco FLIP/STAY.** Rondó, Tarantela y Vals 4 ([banco.md](banco.md), [generaliza/banco.md](generaliza/banco.md)):

| Cambio | PIR simple | H2 |
|---|---|---|
| STAY (transporte, ligaduras partidas, enarmonía) | 9 de 9 sin cambio | 9 de 9 sin cambio |
| F4: B con el ritmo de A | baja en 3 de 3 ✔ | baja en 3 de 3 ✔ |
| F1: regresos literales | **sube en 2 de 3** ✘ | baja en 2 de 3 (en el vals sube) |
| F2: clímax aplanado | casi nulo, no lo ve | casi nulo, no lo ve |
| F3 y F5 (bajo y acompañamiento) | ciego: solo mira la melodía | ciego |

**Revisiones aparentes** (18 obras maestras revisadas por Claude; [revisiones.md](revisiones.md),
[generaliza/revisiones.md](generaliza/revisiones.md)). En 3 de las 18 la melodía no cambia, así que quedan 15 pares.

| Medida | PIR simple | H2 |
|---|---|---|
| PIR total mayor en el original (**primaria; umbral 12 de 15**) | 11 de 15 (p = 0,059) ✘ | 11 de 15 (p = 0,059) ✘ |
| PIR de los compases cambiados mayor en el original | 10 de 15 | 12 de 15 |
| La revisión tiene más sorpresa (IC) en los compases cambiados | 13 de 15 | 13 de 15 |
| … medida por nota | 9 de 13 | 9 de 13 |
| La revisión tiene más sorpresa y menos cobro («sorpresa gratuita») | 8 de 15 | 10 de 15 |

**Prueba 3: maestro frente a compositor menor.** Corpus pedagógico, 32 piezas de maestros escribiendo sencillo y 51
de compositores menores. El LTM se entrena sin las obras del mismo compositor ([pedagogico.md](pedagogico.md)).

| Medida por nota | Maestros | Menores | AUC (maestro > menor) | p unilateral |
|---|---|---|---|---|
| PIR simple | 0,800 | 0,776 | 0,53 | 0,33 |
| **PIR H2** | 0,268 | 0,185 | **0,61** | **0,041** ✔ (preregistrado) |
| IC (sorpresa) | 2,761 | 2,507 | 0,69 | 0,001: los menores son más previsibles |

H2 casi no correlaciona con la sorpresa (r = 0,13). Descontada la sorpresa, la dirección se mantiene, pero se debilita:
AUC 0,58, p = 0,11.

**Prueba 4: el bajo como línea** (preregistrada; [banco-bajo.md](banco-bajo.md), [pedagogico-bajo.md](pedagogico-bajo.md)).
La misma PIR H2 sobre la línea del bajo, con un oyente del bajo entrenado con los bajos del corpus.

- **Banco:** el bajo clavado (F3) baja la PIR del bajo en 3 de 3 (−8, −18 y −29 bits) ✔. Los STAY no la mueven
  (9 de 9) ✔. Los regresos literales la suben en 2 de 3, porque el bajo de un regreso literal también se copia.
- **Maestro frente a menor:** PIR H2 del bajo 0,292 frente a 0,230; AUC 0,62, p = 0,036 ✔. El IC del bajo es mucho
  menor en los menores (AUC 0,74): es el bajo clavado.
- **Melodía y bajo juntos** (suma de z): AUC 0,65, p = 0,011. Sin la sorpresa de cada línea, AUC 0,60, p = 0,059.
  Las dos PIR correlacionan r = 0,47.

**Prueba 5: ¿ordena como G1?** (preregistrada; [examen-g1.md](examen-g1.md)). Encargos lento-chelo y lento-violin:
4 referencias reales y nuestras versiones m24–m28 frente a su fuerza en la escala de G1.

| Predicción | Resultado |
|---|---|
| (a) Spearman con G1 en las 18 piezas > 0 | **−0,18** ✘ |
| (b) solo nuestras 10 versiones > 0 | +0,15 (lento-chelo −0,60; lento-violin +0,60): ✘ sin señal |
| (c) maestros (6) por encima de nuestras (10) | **AUC 0,42** ✘ |

**El cobro no sirve para ordenar piezas sueltas ni versiones.** Hay dos razones medibles:

1. **Efecto pequeño.** Con un AUC de grupo de alrededor de 0,6, el acierto por par ronda el 60 %, y ordenar 9 piezas
   sale casi al azar.
2. **Nuestro método ya lo practica.** «Regresar con un cambio colocado» es justo lo que premia H2. Nuestras obras
   cobran tanto como los maestros (la m27 del violín tiene la PIR de melodía más alta de las 18): la medida está
   saturada por el propio método, una forma de Goodhart anterior a la medida.

**Prueba 6: distancia a la nube de maestros** (H6, preregistrada; [prueba6.md](prueba6.md),
[prueba6b.md](prueba6b.md)). Rasgos: IC y PIR H2 de melodía y bajo; nube: 186 obras de `corpus.toml`.

- **Falla.** Los maestros escribiendo sencillo quedan *más lejos* de la nube que los menores: AUC 0,40 con los cuatro
  rasgos. En las revisiones, el original está más cerca en 10 de 15.
- **Hallazgo:** de media, los maestros se parecen más a la nube (PIR de melodía 0,268, con la nube en 0,275 y los
  menores en 0,185), pero cada uno se aparta a su manera, mientras que los menores forman un grupo apretado. Una
  distancia castiga la individualidad. **«Parecerse a los maestros» no puede ser el criterio.**

**Prueba 7: detector local de «sorpresa gratuita»** (preregistrada; [prueba7.md](prueba7.md)). Se estropean 4
compases de 60 melodías maestras con notas al azar de la escala:

- la sorpresa sube en el 98 %;
- la PIR local baja en el 73 % (predije al menos el 75 %: ✘ por poco);
- las dos cosas a la vez, en el 72 % (predije al menos el 70 %: ✔).

Para daños al azar, la sorpresa sola basta.

**Prueba 8: H8, el idiolecto de la obra** (preregistrada; [prueba8.md](prueba8.md), [prueba8b.md](prueba8b.md)).
Ganancia del idiolecto = IC solo con el corpus − IC con el corpus y la memoria de la propia pieza, sin las copias
literales. Mide cuánto establece la obra sus propias normas.

| Contraste | Resultado |
|---|---|
| Maestro frente a menor, melodía | **AUC 0,64, p = 0,019** ✔ |
| Maestro frente a menor, bajo | **AUC 0,66, p = 0,007** ✔ |
| Maestro frente a menor, suma z | **AUC 0,69, p = 0,002** ✔ (el mejor de esta línea) |
| Original frente a revisión de Claude | **13 de 15** ✔ (p = 0,004; el umbral era 12) |
| Orden de G1 en el examen (18) | ρ = −0,27 ✘ |
| Maestros del examen (6) frente a nuestras versiones (10) | AUC 0,27 ✘: las nuestras puntúan más |

Apenas depende de la sorpresa (r = 0,19 con el IC) y es de la familia del cobro (r = 0,66 con la PIR H2). **Funciona
dentro de un mismo idioma** (el corpus pedagógico, o un original frente a su revisión), pero **depende de la forma**:
las referencias maestras del examen son sobre todo Lieder durchkomponiert, que repiten poco. Además, el método 2
produce justo lo que la medida premia (repetir en bloque con un cambio).

**Prueba 9: el gusto del usuario** (retirada como verdad: el usuario no quiere que su gusto cuente, 16-12-2026; queda
como dato) (preregistrada; [prueba9.md](prueba9.md)). Son los 16 pares en que el usuario
escuchó y eligió: 8 de revisión (¿mejoró la versión?) y 8 veredictos entre obras.

- El idiolecto acierta 6 de 16 ✘ (predije al menos 12). La PIR, 8 de 16.
- **Descriptivo:** la versión elegida tiene **menos** sorpresa melódica en 11 de 16 pares, y en 6 de 8 de los
  veredictos.
- El usuario prefirió nuestro Largo al Larghetto de Dvořák, con un idiolecto de 0,08 frente a 1,71.
- **Rasgo de maestro y gusto del oyente son cosas distintas.**

**Prueba 10: H10, «gusta lo que se sigue con facilidad»** (preregistrada; [prueba10.md](prueba10.md)). Son los 9
pares célebre frente a olvidada del mismo compositor, con la fama medida en Spotify.

- **H10 falla, y al revés:** la célebre tiene *más* sorpresa melódica en 7 de 9 pares.
- **Descriptivo:** la PIR H2, el cobro, es mayor en la célebre en 7 de 9; el idiolecto, en 5 de 9.

**Lectura provisional:**

- Entre obras maestras, la que el público adopta sorprende más y lo cobra.
- Entre nuestras obras, el usuario prefiere la menos sorprendente, quizá porque nuestra sorpresa no se cobra
  (ver la prueba 1: las revisiones de Claude añaden sorpresa sin cobro).

Con 9 y 16 pares, todo esto es una pista. La prueba 11 la pone a prueba con una verdad pública y más grande: la
popularidad dentro de una misma grabación.

**Prueba 11: popularidad dentro de la colección** (preregistrada; [prueba11.md](prueba11.md)). La verdad es
pública, ajena a cualquier juez de Claude y más grande que las anteriores:
[reproducciones de Spotify](../popularidad/) de 93 piezas en 13 colecciones, comparadas dentro de la misma grabación
(log de las reproducciones centrado por álbum). Se hace un Spearman en cada colección y luego la media ponderada.

| Rasgo | Media ponderada | Colecciones con signo + |
|---|---|---|
| PIR H2 de la melodía (predicha +) | +0,03 | 7 de 13 ✘ |
| IC de la melodía (predicha +) | −0,17 | 3 de 13 ✘ (al revés) |
| Idiolecto de la melodía | −0,13 | 6 de 13 |
| IC del bajo | −0,22 | 2 de 13 |

El patrón de los 9 pares célebres de la prueba 10 no se replica. Si acaso, la pieza más escuchada sorprende
**menos**, como en el gusto del usuario (prueba 9).

**Prueba 12: rasgos de «melodía pegadiza»** (preregistrada a partir de Jakubowski et al., 2017;
[prueba12.md](prueba12.md)). Falla: solo el arco sale con el signo predicho.

| Rasgo | Predicción | Media ponderada | Colecciones con signo + |
|---|---|---|---|
| Tempo (notas por segundo) | + | −0,14 | 6 de 13 ✘ |
| Arco por frase | + | +0,17 | 9 de 13 ✔ |
| Intervalos raros | + | −0,11 | 6 de 13 ✘ |

**Cuánto se puede predecir.** Dos grabaciones de la misma colección ordenan sus pistas con un ρ medio de 0,46
(41 pares de álbumes). La popularidad es, por tanto, una propiedad estable de la pieza, aunque ruidosa. Pesan
también los apodos, las listas de reproducción y la pista 1. Los rasgos de la partitura no pasan de |ρ| ≈ 0,2, y
sus signos dibujan un racimo débil de **sencillez**: menos sorpresa, intervalos comunes, ámbito estrecho y arco.

**Prueba 13: G1 frente a la popularidad** (incompleta; [resultado](../g1-popularidad/resultado.md)). La cuota se
agotó a los 5 juicios de 18. Elige la célebre en los 5, pero en los 5 reconoce la obra. Con pares famosos, un LLM
mide memoria, no lectura. Para repetirla hacen falta pares poco conocidos, con diferencias de popularidad moderadas,
que se pueden sacar de los datos de la prueba 11.

**Prueba 14: H13, «por encima del oficio, gusta lo fluido»** (preregistrada con un índice fijo y datos de reserva
que no había visto; [prueba14.md](prueba14.md)). Son 83 movimientos de 16 obras: cuartetos, suites y sonatas, con
sus reproducciones de Spotify.

- **Falla.** La fluidez da −0,06, con signo + en 7 de 16 obras. La sorpresa de la melodía cambia de signo respecto
  de la prueba 11 (+0,10).
- La «sencillez» de la prueba 11 era ruido. Solo el arco se repite, débil: +0,17 en los dos conjuntos.

**Conclusión sobre el gusto del público:**

- Con unas 180 piezas maestras y una verdad estable (ρ 0,46 entre grabaciones), ninguna medida de expectativa ni de
  «melodía pegadiza» predice qué pieza escucha más el público. Los jueces LLM tampoco: Claude queda al azar y G1
  reconoce las obras.
- **Entre obras de maestros, el gusto del público no se lee en estos rasgos de la partitura.** Encaja con la
  literatura: la popularidad depende mucho de factores sociales y de exposición (Salganik), y los modelos de
  contenido rinden poco.
- Las señales que sí funcionan son de **oficio**. Su uso natural es el objetivo (b): vigilar que una revisión no
  «claudice» la obra.

**Prueba 15: réplica de la alarma de «claudización»** (preregistrada; [prueba15.md](prueba15.md),
[revisiones2.py](revisiones2.py)). Son 30 maestros nuevos, «mejorados» por un Opus aislado con el mismo encargo de
la prueba 1.

- **Falla por poco:** el idiolecto de la melodía prefiere el original en 18 de 27 pares (67 %, p = 0,061), cuando
  el umbral preregistrado era el 70 %.
- El bajo (14 de 25) y la PIR H2 (15 de 27) quedan al azar.
- Medido solo en los compases cambiados, sale 20 de 27 (exploratorio).
- Con los dos bancos, 31 de 42 (74 %). El 13 de 15 del primer banco estaba inflado por la muestra.

**Qué mide en realidad la alarma.** El idiolecto premia que la obra siga sus propias normas, y cualquier revisión
se aparta de ellas, también una buena.

- Que penalice también las buenas revisiones es, por ahora, una hipótesis: la única evidencia eran las preferencias
  del usuario (prueba 9), que ya no cuentan como verdad. Para probarla hacen falta revisiones buenas con respuesta
  conocida, como las de los propios compositores (primera versión frente a la publicada).
- Detecta que una edición rompe la coherencia de una obra *maestra*, en torno a 3 de cada 4 veces.
- No dice si una versión nuestra mejora a la anterior: la anterior no es un original coherente que proteger.

**Como juez de versiones (objetivo b) no sirve**; como aviso, con ese 74 %, solo al tocar material de modelo, en el
modo «a la manera de».

**Pruebas 18 y 19: dos vías más de la literatura** (preregistradas; [prueba18-19.md](prueba18-19.md)). Son 176
piezas en 29 colecciones, con los dos conjuntos de popularidad juntos.

| Vía | Media ponderada | Colecciones con signo + |
|---|---|---|
| Incertidumbre × sorpresa (Cheung et al., 2019) | −0,11 | 11 de 29 ✘ |
| U invertida de la sorpresa (Gold et al., 2019) | +0,01 | 13 de 29 ✘ |
| Distintividad de los giros frente al corpus (Müllensiefen y Halpern, 2014) | −0,00 | 13 de 29 ✘ |
| Distintividad frente a las otras piezas de su colección | −0,07 | 13 de 29 ✘ |

Con esto son ocho familias de rasgos melódicos probadas contra la popularidad (sorpresa, cobro, idiolecto,
pegadizo, fluidez, Cheung, U invertida y distintividad), y todas dan cero. Esos efectos de la literatura se
midieron con oyentes en laboratorio y fragmentos breves. Aquí no aparecen en la popularidad real de obras enteras
de maestros, ni siquiera comparando dentro de una misma grabación.

**Prueba 17: revisiones del propio compositor** (preregistrada y enmendada antes de medir;
[../revisiones-autor/](../revisiones-autor/)). Son 18 pares de Bach, de la primera versión a la definitiva, leídos
del MusicXML de Tobis Notenarchiv (CC BY-NC-SA 4.0, uso de investigación), más 1 de Schubert que queda fuera.

- **En los 8 corales de órgano de igual longitud**, la definitiva tiene más idiolecto de melodía en 4 de 8 (50 %),
  de bajo en 5 de 8 y en la suma en 5 de 8. Todas las diferencias son pequeñas: **sin decidir**.
- **Lectura:**
  - El idiolecto **no castiga cualquier cambio**: con las revisiones de Bach queda en el 50 %, mientras que con las
    de Claude el original gana en el 74 %. Distingue algo la «claudización» de la revisión de un maestro.
  - Pero no premia la buena revisión: **no puede elegir entre versiones**.

**Prueba 20: un modelo grande ajeno al proyecto, el Anticipatory Music Transformer** (360 M de parámetros, entrenado
con MIDI de música popular; preregistrada; [../amt/](../amt/README.md)).

- **La sorpresa del modelo separa al maestro del menor:** AUC 0,78 (exploratorio; resiste el control por
  instrumentación y por carácter). Es la señal más fuerte en esa frontera.
- **La revisión de Claude sube la sorpresa** en el 71 % de los pares (✔). Las del propio Bach también la suben, aunque
  menos.
- **Fallan:**
  - la ganancia de contexto: no separa maestro de menor y va al revés con la popularidad (−0,20);
  - la elección entre las versiones de Bach.
- **Lectura:** el modelo confirma la **banda** (el menor, demasiado previsible; lo revisado por Claude, demasiado
  imprevisto), pero no ordena versiones parecidas ni predice qué obra maestra gusta más.

**Herramienta (16-12-2026).** El idiolecto está empaquetado en [`herramientas/idiolecto.py`](../../../../herramientas/idiolecto.py),
con la calibración de la prueba 8 (`herramientas/idiolecto_calibracion.json`) y sus pruebas
(`herramientas/pruebas/test_idiolecto.py`). Mide la obra, la sitúa frente a maestros y menores y, con `--frente-a`,
avisa si una versión baja el idiolecto.

**La firma conjunta**, la lectura más interesante:

| Comparación | Sorpresa (IC) | Cobro (PIR H2) |
|---|---|---|
| Menor frente a maestro | el menor tiene menos | el menor cobra menos |
| Revisión de Claude frente a maestro | la revisión tiene más (13 de 15 en total; 9 de 13 por nota) | la revisión cobra menos (11–12 de 15) |

Es la «banda» del proyecto, vista ahora con una sola medida y sin juez: el menor sorprende poco, el maestro sorprende y
lo cobra, y la imitación sorprende sin cobrar. Ninguna medida de sorpresa sola puede ordenar los tres, porque el
maestro está en medio. El cobro va siempre en la dirección del maestro, aunque con efectos modestos.

## Lectura

1. **La medida tiene la forma que pide la teoría y es invariante donde debe.** Pasa la prueba 0, que la versión de la
   ley refutada no pasaba, y los STAY. Para ser una medida sin juez, sin LLM y sin parámetros ajustados a las
   respuestas, es un buen comienzo.
2. **No llega al umbral fijado.** Prefiere el original de los maestros en 11 de 15 pares (73 %), a un par del umbral.
   No se cambia el umbral a posteriori: queda como «prometedora, no validada».
3. **H2 corrige el defecto principal de la PIR simple**, que premiaba los regresos literales: ahora los castiga en el
   Rondó y la Tarantela. Coincide con la regla del método 2 (regresar con un cambio colocado) y con lo que dice la
   literatura sobre que lo valioso es aprender lo que generaliza.
4. **Las revisiones de Claude añaden notas y sorpresa que no se cobra.** Es un rasgo de «claudización» medible sin
   juez: concuerda con la tabla de rasgos de imitación de E1.
5. **Límites:**
   - solo mira la melodía, así que no ve el bajo ni el acompañamiento (F3, F5);
   - no ve el clímax, porque la PIR no mide registro ni dinámica;
   - hay pocos pares y una sola familia de cambios (los de Claude).

## Balance de las pruebas 1–8

- **Sí funciona, en un mismo idioma:** el idiolecto (H8) y el cobro (H2) separan maestros de menores y originales de
  «mejoras» de Claude (13 de 15). Es la primera señal sin juez que va hacia el maestro en los dos lados de la banda.
- **No funciona entre piezas distintas:** no ordena piezas sueltas ni nuestras versiones como G1, depende de la forma
  y del género, y nuestro método ya la satura.
- **Uso posible:**
  - como alarma de «claudización» al revisar una obra: si la revisión baja el idiolecto o el cobro respecto de la
    versión anterior, sospechar;
  - nunca como objetivo, por Goodhart, ni como juez entre obras de formas distintas.
- **Nota sobre la verdad:** la escala de G1 tampoco decide entre nuestras versiones (todas las diferencias, «sin
  decidir»). El cuello de botella del objetivo (b) no es solo la medida: es la precisión de la verdad.

## Siguientes hipótesis (por orden)

0. *(Hecha.)* **Idiolecto dentro de cada tipo de pieza** (corpus pedagógico): AUC 0,71 en 460 pares de maestro y menor
   del mismo tipo (piezas de carácter 0,70; minuetos 1,00, 4 frente a 4), frente a 0,69 global. El efecto no viene
   del género. El fallo del examen sigue atribuido, sin probar, a la forma durchkomponiert de los Lieder de
   referencia.

1. *(Hecha: prueba 3.)* Maestro frente a compositor menor: H2 no se invierte (AUC 0,61, p = 0,041), aunque el
   efecto es modesto.
2. *(Hecha: prueba 4.)* El bajo como línea: castiga el bajo clavado y va hacia el maestro (p = 0,036).
3. *(Hecha: prueba 5.)* Versiones nuestras frente a G1: no ordena (ρ = −0,18). Queda como diagnóstico de grupo
   (rasgo de maestro y de «claudización»), no como juez de versiones.
