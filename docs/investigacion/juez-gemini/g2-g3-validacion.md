# G2 y G3: jueces por la API de AI Studio (16-12-2026)

G1 (Gemini por agy) no tiene cuota hasta el 22-12. Con la clave de AI Studio del usuario (nivel gratuito; se lee de
`GEMINI_API_KEY`, nunca se muestra) se probaron dos jueces con el mismo encargo que G1 (`g2.py`):

| Juez | Modelo | Límite gratuito | Anclaje maestro–menor (36) | Entre nuestras versiones |
|---|---|---|---|---|
| G2 | gemini-3.8-flash | **20 peticiones/día** por modelo (`GenerateRequestsPerDayPerProjectPerModel-FreeTier`) | 11/12 al maestro, 5/6 coherentes (sin terminar: cuota) | sin datos |
| G3 | gemma-4-31b-it | holgado (solo 503 de demanda) | **31/32 al maestro, 15/15 coherentes**, A elegida 50 % | **elige la posición A en 24 de 25** |

**G3 no sirve para el examen.** Pasa el anclaje (maestro frente a menor es una diferencia grande), pero cuando las
dos piezas están cerca elige la que va primero: A en 24 de 25 pares entre nuestras versiones y en 20 de 26 frente a
reales, frente al 16 de 32 entre reales. Su escala pone todas nuestras obras por encima de los maestros (lento-chelo
+0,6 a +1,2), lo que es artefacto de esa ventaja de posición repartida en un diseño desequilibrado. La única
preferencia que sobrevive a los dos órdenes: **violín m32 > m29** (2 de 2). Lección para todo juez nuevo: el anclaje
maestro–menor no basta; hay que medir también la coherencia en pares cercanos (el banco FLIP/STAY lo hace).

**G2** fue coherente en el anclaje, pero 20 peticiones al día dan ~6–8 juicios útiles (los reintentos cuentan).
Uso posible: desempate diario de los pares decisivos (`lote-exp-m31-m32.json`, q01–q12: m32b, m32 y m29 en los
dos órdenes). El examen de verdad sigue esperando a G1 (22-12).

Respuestas: `respuestas-g2/<modelo>/`; registros: `evaluacion/juicios.jsonl` (`juez` G2 y G3); logs: `log-g2-*.txt`,
`log-g3-*.txt`.
