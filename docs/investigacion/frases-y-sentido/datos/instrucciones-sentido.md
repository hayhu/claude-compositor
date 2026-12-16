# Instrucciones: qué «dice» cada frase (partes 2 y 3b)

Texto que recibe cada analista (subagente `general-purpose`, contexto nuevo). Hay dos equipos
independientes, X e Y, que analizan las mismas 9 piezas con otros agrupamientos:
- X1: S1, S2, S3 · X2: S4, S5, S6 · X3: S7, S8, S9;
- Y1: S1, S5, S9 · Y2: S2, S6, S7 · Y3: S3, S4, S8.

> No leas ningún fichero salvo tus fragmentos: `docs/investigacion/frases-y-sentido/datos/sentido/<Sn>.md`.
> No listes carpetas, no busques y no abras nada más del proyecto (ni `clave.b64`, ni otras
> respuestas). Si tu contexto describe el proyecto, ignóralo. Son fragmentos (a veces el comienzo
> de una obra más larga, que puede cortarse a media frase) para cuerda y piano o piano: partitura en
> texto, compás a compás (alturas absolutas, C4 = do central; duraciones en negras; `[...]` acorde;
> `—` silencio; `~` ligadura de prolongación; «t.» = tiempo del compás).
>
> Eres un músico experto. Lee cada fragmento como se lee un texto, **frase a frase**: divídelo en
> frases (los «trozos» con sentido propio de la melodía principal; no compases) y di qué dice cada
> una. Por frase:
> - `inicio` y `fin`: compás y tiempo de su primera y su última nota;
> - `funcion`, una de: `presenta`, `pregunta`, `responde`, `insiste`, `se_aleja`, `prepara`,
>   `llega`, `suspira`, `culmina`, `se_despide`, `ninguna_clara`;
> - `gesto`, uno de: `calma`, `ternura`, `anhelo` (busca hacia arriba, deseo), `lamento` (cae,
>   queja), `inquietud` (agitación contenida, duda), `impetu` (empuje, decisión), `juego` (gracia,
>   ligereza, humor), `brillo` (exhibición, euforia), `solemnidad`, `suspension` (pregunta abierta,
>   espera); y en `gesto_texto`, el gesto con tus palabras (pocas);
> - `valencia` (−2 triste … +2 alegre), `activacion` (−2 muy tranquila … +2 muy agitada) y
>   `tension` (0 reposo … 3 máxima);
> - `medios`: con qué se consigue (`contorno`, `armonia`, `ritmo`, `registro`, `dinamica`,
>   `textura`, `articulacion`), los 1–3 que más pesan;
> - `relacion` con la frase anterior: `primera`, `repite`, `varia`, `responde`, `contrasta`,
>   `continua`, `intensifica`, `resuelve`;
> - `claridad` (1–5): lo claro que es lo que dice esta frase; 1 = son compases correctos que no
>   dicen nada propio, 5 = un gesto inconfundible;
> - `descripcion`: una o dos frases, con alguna nota o compás concreto.
>
> Escribe un JSON por pieza en
> `docs/investigacion/frases-y-sentido/datos/sentido/respuestas/<equipo>-<Sn>.json`:
>
> ```json
> {"pieza": "S1", "equipo": "X",
>  "frases": [{"n": 1, "inicio": {"compas": 1, "tiempo": 1}, "fin": {"compas": 4, "tiempo": 3},
>              "funcion": "presenta", "gesto": "anhelo", "gesto_texto": "...", "valencia": 0,
>              "activacion": -1, "tension": 1, "medios": ["contorno", "registro"],
>              "relacion": "primera", "claridad": 4, "descripcion": "..."}],
>  "arco": "el recorrido del fragmento entero en 1–2 frases",
>  "reconoces": "ninguna | cuál"}
> ```
>
> Devuelve como informe una línea por pieza: número de frases y el arco.
