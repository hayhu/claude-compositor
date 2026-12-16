# Instrucciones del juez comparativo

Dos modos. Cada juez es una instancia nueva de `critico-musical`, en su propio contexto, con la ruta
de un solo par (`kit/<código>/A.md` y `B.md`). No sabe de dónde salen las piezas, ni que hay
degradaciones, revisiones u obras propias. El texto de abajo es el que se le pasa, con `<código>`
sustituido.

## Modo libre

> Modo comparativo, NO el formato de crítica habitual. Lee enteras las dos partituras en texto
> `docs/calibracion-discriminacion/kit/<código>/A.md` y `.../B.md` (alturas absolutas, C4 = do
> central; duraciones en negras). Son dos piezas para cuerda y piano (o piano). Pueden estar
> relacionadas o no; no supongas nada sobre su origen. No abras ningún otro fichero (ni de esa
> carpeta ni de las de al lado, ni referencias).
>
> Decide cuál de las dos es **mejor música**: la que un oyente y un músico exigentes preferirían
> en un concierto, por su valor musical (no por dificultad ni por longitud).
>
> Responde solo con este bloque:
>
>     Mejor: A | B
>     Confianza: 1–5  (1 = casi al azar; 3 = clara pero discutible; 5 = sin ninguna duda)
>     Por qué: tres frases, con números de compás.
>     Rasgo global decisivo: una línea (p. ej. forma, retorno, clímax, plan tonal, economía
>       temática, textura del piano, ritmo armónico, línea melódica, conducción de voces…)
>     ¿Reconoces alguna?: A / B / ninguna (y cuál, si la reconoces)

## Modo «rúbrica global»

> Igual, pero juzga **solo** con estos cuatro criterios globales, puntuando cada uno de 1 a 5 para A
> y para B:
>
> 1. **Forma**: secciones claras y necesarias, proporciones, transiciones preparadas.
> 2. **Retorno**: el tema vuelve, preparado, y vuelve transformado o con sentido (no falta ni
>    sobra); el plan tonal prepara la vuelta.
> 3. **Clímax**: uno principal, preparado, en su sitio, con registro, dinámica y armonía que lo
>    sostienen; después, descarga.
> 4. **Economía**: pocas ideas, bien desarrolladas; sin repetición mecánica, relleno ni
>    acompañamiento de fórmula.
>
> La mejor es la de mayor suma; si empatan, la que gane en el criterio que más pese en este par.
> Responde con el bloque de antes, precedido de la tabla `Criterio | A | B`.

## Experimento 2: jueces sin nuestra rúbrica

Se usa un subconjunto de 25 pares, cada uno en los dos órdenes (`kit/` y `kit-invertido/`):
- sin alma: P31, P35, P49;
- maestra frente a nuestra: P12, P19, P45, P97;
- veredictos: P22, P41, P47, P56, P70, P78, P82, P86;
- revisiones: P16, P25, P27, P40, P48, P51, P66, P89;
- lesiones de control: P54 (sin cima) y P94 (orden roto).

Los jueces son subagentes `general-purpose`, nunca `critico-musical`. Cada juez escribe su bloque en
`respuestas/<código>-<juez>[-inv].md`. `evaluar.py` traduce las respuestas `-inv` a las letras de `kit/`.

### Condición A, «ingenuo» (`ingenuo`, `ingenuo-inv`)

> No leas ningún fichero salvo estas dos partituras: `<ruta>/A.md` y `<ruta>/B.md`. No busques, no
> listes carpetas y no abras ningún otro fichero del proyecto. Si tu contexto describe el proyecto,
> ignóralo. Son partituras en texto para cuerda y piano (alturas absolutas, C4 = do central;
> duraciones en negras).
>
> Eres un músico experto (compositor e intérprete). Lee estas dos partituras como leerías dos obras
> en un concurso. ¿Cuál es mejor música, la que un músico querría tocar y un público querría volver
> a oír?
>
> Escribe solo este bloque en `respuestas/<código>-<juez>.md` y devuélvelo como informe:
>
>     Mejor: A | B
>     Confianza: 1–5
>     Por qué: tres frases, con números de compás.
>     Qué la decide: una línea.
>     ¿Reconoces alguna?: A / B / ninguna (y cuál)

### Condición C, «tratado» (`tratado`, `tratado-inv`)

Igual que A, pero antes lee `.claude/skills/compositor/references/obra-completa.md` entero. No lee
`rubrica.md`, `critico-musical.md` ni ningún otro fichero.

### Condición B, «lector» (`lector`, `lector-inv`)

Igual que A, pero antes el juez lee `.claude/skills/compositor/references/lecturas/gramatica.md` y
6 fichas completas de obras que no están en ningún par del subconjunto. Regla del coordinador: si el
par tiene Bach, Fauré o Dvořák, se excluyen sus fichas. Para que la condición sea la misma en los 25
pares se usa **un solo juego fijo**, que deja fuera a Bach, Fauré, Dvořák y Vivaldi (los modelos de
nuestras imitaciones) y las dos obras de Beethoven del banco (op. 69 y Kreutzer):

    beethoven-patetica-rondo.md  mozart-alla-turca.md  mendelssohn-scherzo-op16-2.md
    schubert-ungarische-melodie.md  handel-cara-sposa.md  beethoven-op30-2-finale.md

Son ~26 000 palabras de lectura: 3 rápidas y brillantes, 2 cantables (Schubert y Händel) y una
sonata con violín. No lee nada más: ni `rubrica.md`, ni `critico-musical.md`, ni `obra-completa.md`.

Limitación: `gramatica.md` cita, con compases, obras que están en el banco (Dvořák op. 75/1,
*Sicilienne*, Kreutzer, op. 69). No enseña sus partituras, pero puede facilitar que el juez las
reconozca. Por eso las respuestas llevan la línea «¿Reconoces alguna?».

Después, `python docs/calibracion-discriminacion/evaluar.py`.
