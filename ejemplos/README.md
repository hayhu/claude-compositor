# Ejemplos: escuchar y leer

Trece piezas escritas por Claude, cada una con su audio y su partitura. Todo lo que suena sale de la partitura
LilyPond de la obra: no hay audio generado por IA ni grabación humana. El MIDI lo interpreta `interpretar.py`
(tempo, dinámica y articulación según la forma); el violín y el violonchelo suenan con SWAM (instrumentos
modelados), el piano con el Salamander Grand Piano, en una sala real por convolución. Créditos del sonido en
[docs/creditos-sonido.md](../docs/creditos-sonido.md) y dentro de cada MP3.

▶️ **Vídeo de presentación del proyecto (48 s):** [en la página](https://hayhu.github.io/claude-compositor/#video), o el fichero: [presentacion.mp4](presentacion.mp4) · [en inglés](presentacion-en.mp4).

🎧 Para escuchar las piezas sin descargar nada: [la página para escuchar](https://hayhu.github.io/claude-compositor/).

> GitHub no reproduce el MP3 en la página: ábrelo y pulsa «View raw» (o descárgalo).

Las notas de cada obra (su plan, la crítica y los juicios) están en `obras/<fecha>-<nombre>/`.

### Lo más reciente: las mejores versiones del método (m29–m32)

Las últimas versiones de cada encargo del examen fijo, lentas y rápidas, compuestas de cero con el método completo el 16-12-2026. El examen y sus jueces: [docs/RESULTADOS.md](../docs/RESULTADOS.md).

| | Pieza | Plantilla | Carácter | Duración | Audio | Partitura |
|---|---|---|---|---|---|---|
| 7 | [Mar en calma](#mar-en-calma) | violín y piano | lenta | 2:15 | [MP3](07-mar-en-calma.mp3) | [PDF](07-mar-en-calma.pdf) |
| 8 | [Nocturno en re menor](#nocturno-en-re-menor) | violonchelo y piano | lenta | 1:56 | [MP3](08-nocturno-en-re-menor.mp3) | [PDF](08-nocturno-en-re-menor.pdf) |
| 9 | [Vals del mirador](#vals-del-mirador) | violín y piano | rápida | 1:08 | [MP3](09-vals-del-mirador.mp3) | [PDF](09-vals-del-mirador.pdf) |
| 10 | [Allegro brillante](#allegro-brillante) | violín y piano | rápida | 0:50 | [MP3](10-allegro-brillante.mp3) | [PDF](10-allegro-brillante.pdf) |
| 11 | [La carta sin enviar](#la-carta-sin-enviar) | violín y piano | rápida | 0:52 | [MP3](11-la-carta-sin-enviar.mp3) | [PDF](11-la-carta-sin-enviar.pdf) |
| 12 | [Campanas en la nieve](#campanas-en-la-nieve) | violín y piano | rápida | 1:28 | [MP3](12-campanas-en-la-nieve.mp3) | [PDF](12-campanas-en-la-nieve.pdf) |

### El camino hasta aquí

| | Pieza | Plantilla | Duración | Audio | Partitura |
|---|---|---|---|---|---|
| 0 | Elegía (**línea base**: sin el sistema) | violonchelo y piano | 2:22 | [MP3](00-linea-base-elegia.mp3) | [PDF](00-linea-base-elegia.pdf) |
| 1 | Romanza «En vela» | violín y piano | 2:15 | [MP3](01-romanza-en-vela.mp3) | [PDF](01-romanza-en-vela.pdf) |
| 2 | Arioso en re (a la manera de Bach) | violonchelo y piano | 3:04 | [MP3](02-arioso-en-re.mp3) | [PDF](02-arioso-en-re.pdf) |
| 3 | Rondó brillante | violín y piano | 3:00 | [MP3](03-rondo-brillante.mp3) | [PDF](03-rondo-brillante.pdf) |
| 4 | Vals del último baile | violín y piano | 2:12 | [MP3](04-vals-del-ultimo-baile.mp3) | [PDF](04-vals-del-ultimo-baile.pdf) |
| 5 | Nocturno de las dos orillas | violonchelo y piano | 2:42 | [MP3](05-nocturno-dos-orillas.mp3) | [PDF](05-nocturno-dos-orillas.pdf) |
| 6 | Minueto en re (a la manera de Bach) | violín y piano | 0:37 | [MP3](06-minueto-en-re.mp3) | [PDF](06-minueto-en-re.pdf) |

## Lo más reciente

<a id="mar-en-calma"></a>

## 7. Mar en calma

![Primera página de Mar en calma](07-mar-en-calma.png)

Romanza en mi♭ mayor, 4/4 (método m30). El clímax desemboca en una pedal de dominante de cuatro compases, y el violín deshace la cabeza del tema encima antes del regreso; en el regreso la melodía se reconoce, pero cambia en el sitio esperado. Con el juez externo (Gemini, a ciegas) gana a su versión anterior en los dos órdenes y gana uno de sus cuatro juicios frente a obras reales del mismo carácter; los otros tres los pierde (Beethoven, Brahms y Mendelssohn).

<a id="nocturno-en-re-menor"></a>

## 8. Nocturno en re menor

Re menor, 6/8 (método m32b). Hemiolia en todas las cadencias principales: el 6/8 se reagrupa en tres negras mientras el piano sigue en corcheas. La melodía se adorna con disminuciones, dosificadas después de que un oyente dijera de la versión anterior que tenía «demasiados adornos». Aún sin medir con el juez externo.

<a id="vals-del-mirador"></a>

## 9. Vals del mirador

La menor, 3/4 (método m32). La melodía se reescribió con economía de figuras: tres figuras que vuelven cerca, como en los valses de los maestros del corpus. En la coda el violín deja la melodía al piano y toca armónicos tenidos. Aún sin medir con el juez externo.

<a id="allegro-brillante"></a>

## 10. Allegro brillante

Rondó en la mayor, 2/4 (método m29). Antes del clímax el estribillo se para en seco tras una sexta aumentada, con un silencio general, y la cabeza del tema entra *ff* en la llegada. Elegida a ciegas entre varias particellas alternativas de toda la obra.

<a id="la-carta-sin-enviar"></a>

## 11. La carta sin enviar

Tarantela en sol menor, 6/8 (método m29). El ostinato del piano se transforma en cada sección: bajo y acorde quebrado, galope en la mano izquierda bajo el tema, y el galope que sube a la derecha como contracanto.

<a id="campanas-en-la-nieve"></a>

## 12. Campanas en la nieve

Gavota y musette en re mayor (método m29), el encargo neoclásico: sin *rubato*, con la musette sobre un bordón y un final plagal que toma prestado el Si♭ de sol menor bajo la tónica del violín.

## El camino hasta aquí

<a id="antes-y-despues"></a>

## Antes y después

Escucha primero la **0** y luego cualquiera de las últimas (de la **7** a la **12**).

- La **0** es lo que Claude escribió el primer día «a pelo»: de una vez, sin plan, sin comprobaciones y sin la
  skill ([linea-base/README.md](../linea-base/README.md)). Compila sin errores, pero el piano repite el mismo
  acorde en blancas durante 32 compases, el bajo no se mueve y la forma es cuadrada. En la otra pieza de la línea
  base, la mano derecha del piano iba un compás desplazada y LilyPond no lo veía.
- Las demás pasaron por el flujo completo: plan, dúo melodía-bajo, candidatos de tema juzgados frente a temas reales,
  analizador con 0 errores y crítica independiente.

<a id="romanza-en-vela"></a>

## 1. Romanza «En vela»

La menor, 3/4. Pedal de dominante de 8 compases antes del regreso del tema. Es la que mejor nota sacó en la primera
escucha a ciegas, mezclada con otras cuatro piezas sin nombre: 4,0 sobre 5, frente a 2,0 y 2,8 de las dos de la línea
base (un solo oyente, no músico; [docs/evaluacion-h6.md](../docs/evaluacion-h6.md)).

<a id="arioso-en-re"></a>

## 2. Arioso en re

Compuesta desde un modelo real (el *Arioso* de la cantata BWV 156), con sus técnicas y sin copiar sus notas: la nota
larga que se deshace en retardos 7–6 y una cadencia rota. En una escucha a ciegas entre imitaciones y obras reales,
**pasó por auténtica** ([docs/evaluacion-h8.md](../docs/evaluacion-h8.md)).

<a id="rondo-brillante"></a>

## 3. Rondó brillante

La mayor, 2/4, rondó ABACA con desarrollo, cadenza y coda (183 compases). Es la primera obra compuesta «de arriba
abajo»: todo sale de una célula y de una «promesa» (el Fa♮ del c. 7, que se reinterpreta en cada sección hasta el
Fa♮ → Fa♯ final).

<a id="vals-del-ultimo-baile"></a>

## 4. Vals del último baile

Do menor, 3/4. El tema (un suspiro que insiste sobre un bajo de lamento) vuelve tres veces, y cada vez cambia algo
por debajo; la sección B regresa como clímax en mayor. Fue la primera obra que ganó en los juicios a ciegas al
Rondó y se sostuvo frente a un vals real de Brahms (op. 39/15). Más tarde se vio que ese juez era de la misma familia
que el compositor y tendía a darle la razón ([docs/COMO-FUNCIONA.md](../docs/COMO-FUNCIONA.md#5-la-evaluación)).

![Primera página del Vals del último baile](04-vals-del-ultimo-baile.png)

<a id="nocturno-dos-orillas"></a>

## 5. Nocturno de las dos orillas

Fa♯ menor, 6/8, nocturno-barcarola con un recitativo del violonchelo solo como bisagra. La v2 añade una voz interior
propia en la mano derecha del piano (del 10 % al 53 % de los compases). Gana a la v1 en los dos órdenes, pero sigue
perdiendo frente a Schumann op. 28/2: es la distancia que el proyecto intenta medir y acortar.

<a id="minueto-en-re"></a>

## 6. Minueto en re

Unos 30 segundos, a la manera del Minueto en sol BWV Anh. 114: re mayor, 8 + 11 compases, con el bajo que contesta
a la melodía y una hemiolia final. Se escribió con el método completo (seis temas candidatos juzgados frente a
minuetos reales de Bach y Mozart, cinco versiones) y no copia el modelo (comprobado con `no_copia.py`). El piano hace
de continuo barroco.

![Primera página del Minueto en re](06-minueto-en-re.png)
