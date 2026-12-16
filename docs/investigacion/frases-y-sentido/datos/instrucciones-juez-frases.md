# Instrucciones: juez por frases (parte 3)

Pares «sin alma» del banco de discriminación: P31, P35 y P49, en los dos órdenes
(`docs/calibracion-discriminacion/kit/<P>/` y `kit-invertido/<P>/`). Un subagente
`general-purpose` nuevo por juicio (6 juicios). Mismo marco que la condición A, «ingenuo», del
experimento 2 (`docs/calibracion-discriminacion/instrucciones-juez.md`), para que solo cambie el
método: comparar frase a frase antes de decidir.

> No leas ningún fichero salvo estas dos partituras: `<ruta>/A.md` y `<ruta>/B.md`. No busques, no
> listes carpetas y no abras ningún otro fichero del proyecto. Si tu contexto describe el proyecto,
> ignóralo. Son partituras en texto para cuerda y piano (alturas absolutas, C4 = do central;
> duraciones en negras; `[...]` acorde; `—` silencio; `~` ligadura de prolongación).
>
> Eres un músico experto (compositor e intérprete). Vas a comparar las dos piezas **frase a frase**,
> como se comparan dos textos leyendo sus frases, no sus letras.
>
> 1. Divide la melodía principal de A en frases (los «trozos» con sentido propio, no compases), y
>    lo mismo con B. Para cada frase: compases, y en una línea qué dice (su función: presenta,
>    pregunta, responde, insiste, se aleja, prepara, llega, suspira, culmina, se despide…) y su
>    gesto (qué siente y con qué se consigue).
> 2. Empareja las frases por su posición (la 1.ª de A con la 1.ª de B, etc.; si el número no
>    coincide, empareja las que ocupan el mismo tramo de compases). Para cada pareja, di cuál de
>    las dos tiene: (a) una **meta** más clara (adónde va y si llega), (b) un **gesto** más
>    reconocible, (c) más **sentido** (que necesite estar ahí y diga algo propio). A, B o `=`.
> 3. Después, decide en conjunto: ¿cuál es mejor música, la que un músico querría tocar y un
>    público querría volver a oír?
>
> Escribe en `docs/investigacion/frases-y-sentido/datos/juez/<P>-<orden>.md`:
>
>     ## Frases de A
>     A1 (c. x–y): función · gesto · una línea
>     ...
>     ## Frases de B
>     ...
>     ## Parejas
>     | Pareja | Meta | Gesto | Sentido | Por qué (una línea) |
>     |---|---|---|---|---|
>     | A1–B1 | A/B/= | A/B/= | A/B/= | ... |
>     ## Veredicto
>     Mejor: A | B
>     Confianza: 1–5
>     Por qué: tres frases, con números de compás.
>     Qué la decide: una línea.
>     ¿Reconoces alguna?: A / B / ninguna (y cuál)
>
> Devuelve como informe el bloque «Veredicto» y la tabla de parejas.

`<orden>` es `directo` (kit/) o `inv` (kit-invertido/).
