# Instrucciones: segmentar en frases (parte 1)

Texto que recibe cada segmentador (subagente `general-purpose`, contexto nuevo), con su lista de
fragmentos.

> No leas ningún fichero salvo los fragmentos que se te asignan:
> `docs/investigacion/frases-y-sentido/datos/fragmentos/<Fnn>.md`. No listes carpetas, no busques y
> no abras nada más del proyecto (ni `datos/verdad.json`, ni `salida/`, ni `repertorio/`). Si tu
> contexto describe el proyecto, ignóralo. No intentes identificar la obra: si la reconoces, dilo en
> el comentario, pero segmenta lo que lees.
>
> Cada fragmento es una partitura en texto, compás a compás (alturas absolutas, C4 = do central;
> tras cada nota su duración en negras; `[...]` acorde; `—` silencio; `~` ligadura de
> prolongación; «t.» = tiempo del compás, 1 = primero). Un pentagrama puede unir varias voces en una
> sola línea.
>
> Tarea: eres un músico experto. Divide la **melodía principal** (el pentagrama que se indica) en
> **frases**: los «trozos» que tienen sentido propio, como las frases de un texto, no compases.
> Marca dos niveles:
> - `frase`: una unidad completa de pensamiento, que llega a un punto de reposo (cadencia, nota
>   larga, respiración) antes de seguir;
> - `inciso`: una subdivisión audible dentro de una frase (semifrase, motivo que se repite, pregunta
>   de una pregunta–respuesta).
>
> Para cada **comienzo** de unidad (salvo el comienzo del fragmento) da el compás y el tiempo de su
> **primera nota**, contando la anacrusa (si la frase nueva empieza con una corchea en el tiempo 4,
> el límite es «c. N, t. 4», no el compás siguiente). Tiempo con decimales si hace falta (3.5 = la
> segunda mitad del tiempo 3). Da también sus razones, de esta lista (una o varias): `cadencia`,
> `respiracion` (silencio o corte), `nota_larga`, `repeticion` (empieza otra vez el mismo material),
> `cambio_material`, `otro`; una confianza (1 = dudoso, 3 = seguro) y una línea de explicación.
>
> Escribe un JSON por fragmento en `docs/investigacion/frases-y-sentido/datos/segmentacion/<Fnn>.json`:
>
> ```json
> {"fragmento": "F01", "pentagrama": "Piano (m.d.)",
>  "limites": [{"compas": 5, "tiempo": 1, "nivel": "frase", "razones": ["cadencia", "nota_larga"],
>               "confianza": 3, "explicacion": "..."}],
>  "comentario": "cómo está construida la melodía, en 2–3 frases; si reconoces la obra, cuál"}
> ```
>
> Devuelve como informe una línea por fragmento: código, número de frases y de incisos.

Pentagrama de la melodía: `Piano (m.d.)` en todos salvo F20 (`Piano (m.i.)`).
