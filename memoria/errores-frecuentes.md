# Errores frecuentes del compositor

> Lo lee el compositor en F1 y antes de F7. Se amplía en F9 (crítica) y F11 (escucha).
> Cada entrada: el error, cómo se detecta y cómo se evita.

## De la línea base H0 (13-12-2026)

| Error | Cómo se detecta | Cómo se evita |
|---|---|---|
| Una parte con un compás de más: armonía desplazada entre instrumentos, compilando sin avisos | `analizar.py` (longitudes); la armonía vertical llegará en H5 | Escribir por secciones, todas las partes con los mismos compases; `% c. N` en cada línea |
| `\repeat unfold` con una dinámica dentro: se imprime repetida | Lectura de la partitura | No usar `\repeat` |
| Acompañamiento idéntico de principio a fin | Lectura; validador (textura por sección) | Plan de textura en F6, una figura por sección |
| Misma célula rítmica en la mitad de los compases, sin dirección | Lectura (métrica en H5) | Repetir la célula es de maestro; el defecto es que no lleve a ninguna parte. Que la frase tenga meta y que el bajo se mueva debajo (`melodia-y-motivo.md`) |
| Frases siempre de 4 compases | Lectura | Al menos una irregularidad cada 16–24 compases |
| Regreso de A copiado una octava más alto | Lectura | El regreso literal es legítimo: lo que falla es el cambio sin intención. Repetir el bloque y colocar **un** cambio audible (registro, portador o el final), según `forma.md` §6 (corregido con el método 2, 15-12-2026) |
| *Crescendo* de un compás hacia el clímax | Lectura | Preparación de 4–8 compases con varios ejes |
| Finales con notas tenidas sin contenido o con el solista callado | Lectura | Coda con liquidación del motivo; la última palabra es del tema |
| No respetar el número de compases del plan | `analizar.py --plan` | Plan validado antes de escribir |

## De la revisión de H2 (13-12-2026)

| Error | Cómo se detecta | Cómo se evita |
|---|---|---|
| Acordes de piano con más de una 9.ª en una mano | `analizar.py` (tocabilidad piano) | Arpegiar (`\arpeggio`) o repartir entre las manos |
| 2.ª aumentada en el bajo (iv6 → V65 en menor) | Lectura del bajo del plan armónico | Comprobar siempre la línea del bajo resultante |
| `\flageolet` en notas que no son armónicos naturales | Lectura | Solo las alturas de `cuerdas.md` §3 |
| «rit.» / «a tempo» en texto plano: `articulate.ly` cambia el tempo del MIDI de golpe | Escucha del MP3 | Agógica como `\markup` + `\tempoOculto`, y volver al tempo |
| Confiar en reguladores sobre notas tenidas para dar expresión al MIDI | Escucha del MP3 | Repartir los *crescendos* en varias notas |
| Cambio de `\key` solo en `marcas` (los demás pentagramas no cambian) | Lectura de la partitura | `\key` en la variable de sección de cada instrumento |
| Apoyatura con la nota de resolución sonando en otra voz | Lectura (H5) | Regla de la nota de resolución (`armonia.md` §7) |

## De la obra 1, «Primera luz» (13-12-2026)

| Error | Cómo se detecta | Cómo se evita |
|---|---|---|
| `pianoDin` con 2 compases de más (`s2.*4` donde tocaba `s2.*3`): todas las dinámicas del piano, también el *ff* del clímax, sonaban 2 compases tarde | `analizar.py` (desde esta obra: indicaciones después del final de la música); números de compás de más en el PNG | En `pianoDin` y `pianoPedal`, sumar los compases de cada línea y comprobar que coinciden con el rango del comentario |
| `\tempoOculto` escrito **después** del `s2.` del compás: el cambio de tempo llega un compás tarde | Lectura de `marcas` | `\tempoOculto N s2.`: el tempo va antes del silencio del compás al que afecta |
| 5.as y 6.as de la m.i. por debajo de Si♭1/Fa2 (`<a,, fis,>`, `<fis,, cis,>`) | Lectura (límites de `piano.md` §1) | En el grave, octavas; los intervalos abiertos, desde Si♭1 (5.ª) o Fa2 (6.ª) |
| Acorde de m.i. de una 12.ª (`<g,, g, d>`) | `analizar.py` (tocabilidad) | `\arpeggio` o repartir entre las manos |
| 8.as paralelas melodía–bajo en un bajo cromático (Do♯–Re contra Do♯5–Re5) | Lectura de las voces externas en F8 | Al escribir un bajo cromático, comprobar que la melodía no le hace la 8.ª |
| Sensible doblada en la m.d. y en el violonchelo que resuelve en 8.as (tres veces en una secuencia) | Crítica 1 (c. 35–40) | En los acordes de dominante secundaria, la sensible la lleva **una** voz; la m.d. baja mientras la melodía sube |
| «Contracanto» de la m.d. que es el bajo duplicado a varias octavas | Crítica 1 (c. 55–59) | Si el bajo es cromático, la voz superior del piano va por notas comunes o en movimiento contrario: compruébalo nota a nota, no te fíes de la descripción del plan |
| Hemiolia o cadencia con la voz superior del piano en 8.as con el violonchelo | Crítica 1 (c. 16, 62–63) | Voz superior en 6.as o 10.as con la melodía |
| Sección de contraste que repite el ritmo de la anterior (B con el molde `r q q \| h q` de A) | Crítica 1 | El contraste se planifica también en el ritmo: al menos una figura nueva (corcheas, síncopa) en la melodía |
| 15 compases de acompañamiento idéntico (> 30 s) | Crítica 1 (c. 1–15) | Cambiar la figura del piano en el consecuente; si el plan prevé una voz interior, escribirla |
| Melodía del piano en registro medio, pegada a la cresta del arpegio de la m.i. y al violonchelo | Crítica 1 (B) | Respetar el registro que fija el plan; dejar una octava libre entre la melodía y el acompañamiento |
| Correcciones de la ronda 2 que crean errores nuevos: V7 completo añadido en c. 30 cuya sensible (La♯5) baja a Sol5; 7.ª de la voz superior que sube (Mi5→Fa♯5, c. 63–64) aunque el Re♯ esté en el acorde | Calibración de H4 (crítico con partitura en texto) | Tras cada corrección, regenerar `partitura_texto.py` y leer la **voz superior** del piano en el enlace corregido: la sensible sube y la 7.ª baja *en esa misma voz* |

## De H6: «El camino alto» y «En vela» (13-12-2026)

| Error | Cómo se detecta | Cómo se evita |
|---|---|---|
| El bajo salta raíz → 5.ª dentro del compás a la vez que la melodía hace el mismo salto: 8.as paralelas en el gesto principal del tema (c. 3, 6, 8, 42) | Crítica 1; desde H6, `analizar.py` (el bajo que dura un pulso y salta en el pulso cuenta como movimiento) | Si la melodía salta a la 5.ª, el bajo va a la 3.ª u octava; nunca copiar el salto del tema en el bajo |
| Acordes de la m.d. cuya voz superior coincide al unísono con la melodía (Re4, Mi4) | Crítica 1 (c. 3–4) | Los acordes, por debajo de la nota más grave de la melodía en ese compás |
| Clímax en una doble cuerda inmóvil, a un semitono de lo que ya sonó antes | Crítica 1 (c. 30) | La cima es una nota cantada y **nueva** (al menos una 3.ª por encima de cualquier culminante anterior), con subida cantada |
| Descarga del clímax en un compás, o que cae a *p* y la sección siguiente vuelve a *mf* (hueco) | Crítica 1 de las dos obras | Sostener la cima un compás más (el motivo en la cima) y bajar cantando hasta la dinámica de la sección siguiente |
| *ff* antes de la cima: la cima no añade dinámica | Crítica 2 (c. 28) | Reservar el *ff* al compás del clímax; antes, *f* con *crescendo* |
| 6.ª alemana → V con las 5.as de Mozart en el piano y la 6.ª aumentada solo en el violín | Crítica 1 (c. 25–26) | Al6 → Cad64 → V; la 6.ª aumentada en una sola voz, sonando casi todo el compás |
| Cifrados con 7.ª (ii°65, V7, V65/x) que suenan sin ella | Crítica 1 (c. 5, 9, 16) | Al escribir cada acorde con 7.ª, comprobar que la 7.ª está en alguna voz, y que baja |
| Escalera de compases idénticos un grado más arriba (5 veces) para preparar el clímax | Crítica 1 (c. 27–31) | Variar la unidad: hemiolia, disminución, cambio de figura del piano |
| Última nota aislada que evoca una obra célebre (Mi–Re♯–Mi en la menor: *Para Elisa*) | Crítica 1 | Revisar el gesto final aislado frente a citas famosas; cerrar con un giro propio |
| Acordes graves de la m.d. en clave de sol con 3–4 líneas adicionales | Crítica 2 | Cambiar a clave de fa cuando la m.d. baja de Fa3 varios compases |
| Una corrección de la crítica crea un parecido nuevo: la «disminución obsesiva» Mi6–Re♯6 en la menor (c. 31) es la célula de *Para Elisa* | Crítica 2 | Tras cada corrección melódica, releer la célula resultante contra las citas famosas de la tonalidad; la obsesión, por giro completo o por arpegio, no por oscilación de semitono |

## De la escucha a ciegas H8 (14-12-2026)

| Error | Cómo se detecta | Cómo se evita |
|---|---|---|
| **La huella del método.** Dos obras de estilos distintos (Romanza «Dvořák», Largo «Vivaldi») suenan «hechas igual». Las dos se escribieron desde el plan: un acorde por compás, la melodía encima y después una ronda de «más color» de la crítica. El arioso, que se rehízo desde el bajo con disminución sobre un esqueleto, «cambiaba más» | La escucha del usuario. En el falsificador: «secuencia construida acorde a acorde», «armonía primero y línea después», «catálogo», «forma cerrada» | En el modo modelo, escribir **la línea primero**: esqueleto de notas largas y bajo (`esqueleto.py`), después la disminución, y armonizar al final. Antes de entregar, comparar la obra con las últimas del catálogo: si comparten la misma manera de hacer (frases, cadencias, cómo vuelve el tema), cambiar al menos una |

## Tempo rápido excesivo (Csárdás, 14-12-2026)
- **Error:** subir el tempo en oleadas hasta ♩ = 160 y el Presto a 176–192 en 2/4. El oyente lo vive como «una locura» y deja de seguir la música.
- **Cómo se detecta:** el mapa de tempos del plan o del `.ly`. Hay que mirar el tempo máximo y cuánto sube respecto al tempo base.
- **Cómo se evita:** el tempo máximo de una obra rápida, hacia ♩ ≈ 144 en 2/4 (o su equivalente). Las aceleraciones, de un +10–15 % como mucho. El vértigo sale de la densidad y de la escritura, no del metrónomo.

## Lento y grave al empezar (Csárdás, 14-12-2026)
- **Error:** abrir con un lento largo en la cuerda Do del violonchelo. Al usuario no le gustó nada.
- **Cómo se evita:** usar el grave como color breve. Las secciones lentas cantan en el registro medio y agudo (cuerdas Re y La), y hay que entrar pronto en materia.

## Del método 2 (15-12-2026, `docs/investigacion/vision-de-conjunto.md`, tercera revisión)

| Error | Cómo se detecta | Cómo se evita |
|---|---|---|
| Bajo inquieto en las rápidas: camina por inversiones y cambia en cada pulso (lado de la máquina; Tarantela, Rondó) | `[bajo inquieto]`, `evaluador.py` | Dúo primero (`dos-voces.md`): oblicuo, notas repetidas y pedales en su sitio |
| Bajo clavado en las lentas: sin línea, en I–V (lado del compositor menor) | `[bajo clavado]`, `evaluador.py` | Un tipo de línea por frase; grados y 10.as en tiradas cortas |
| Rearmonizar cada repetición de la melodía | `[repetición rearmonizada]` | Repetir el bloque entero; la rearmonización, una vez y colocada |
| El salto de manual: 3.ª o 4.ª en tiempo fuerte rellenada enseguida; 6.ª en cada compás | Lectura; `superficie.py` | El salto del maestro: amplio, fuera del pulso, de vuelta al centro (`melodia-y-motivo.md`) |
| La misma bajada por grados del bajo en cada frase | `[plantilla de bajo]` | El tipo de bajo cambia con la función de la frase |

## Del Scherzo del reloj (15-12-2026, `docs/investigacion/metodo-2-1.md`)

| Error | Cómo se detecta | Cómo se evita |
|---|---|---|
| Repetición anidada: la misma unidad de 4 c., idéntica en todas las capas, 4 veces en 32 c. (lado del compositor menor) | Lectura; `evaluador.py` (superficie y forma del lado del menor) | Techo: ≤ 2 veces en 32 c. (3 en rondó); la repetición dentro del tema lleva un cambio hacia la meta |
| Regreso quieto: vuelve el bloque sin cambiar nada debajo | Lectura; el crítico lo comprueba | En cada regreso interno cambia ≥ 1 capa debajo, el bajo primero (maestros: 2,35 de media) |
| Bloques todos múltiplos de 8 | Lectura | Una unidad no múltiplo de 4 en cada sección ≥ 16 c. |
| Superficie pobre en lo rápido: nada más rápido que la negra, el bajo con 2–3 ritmos | `obra-completa.md` §12.3 | Mínimos de vocabulario por carácter; la sorpresa de lo rápido va en la forma |
| Elegir solo en lo local (4–8 c.) | — | Elegir entre 2–3 particellas enteras con J2 y el evaluador (`elegir-versiones.md` §7) |
| Elegir el tema por el dúo, no por lo que da de sí | Prueba de potencial (F5) | El tema debe dar material para fragmentar y secuenciar |
