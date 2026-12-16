# Banco de discriminación por pares (14-12-2026)

**Pregunta:** el crítico (`critico-musical`), leyendo la partitura en texto, ¿distingue la música
buena de la que no lo es? ¿Y sabe decir si una revisión del compositor mejora lo que había? Si
acierta, puede servir de juez interno en el flujo de composición. Si no, hay que saber dónde falla.

Los resultados, la clave descifrada, las respuestas y el análisis están en [resultados.md](resultados.md).

## Qué hay aquí

| Ruta | Qué es |
|---|---|
| `../../herramientas/degradar.py` | Degradaciones globales de una partitura, escritas en el mismo formato que `partitura_texto.py` |
| `generar_kit.py` | Fuentes, pares y montaje del kit (`--solo-fuentes` compila y mide; `--anadir` monta los pares nuevos sin tocar los que ya hay) |
| `fuentes/` | Envoltorios `.ly` de Rieding op. 35 (I y II) con tempo |
| `sin-alma/SA1–SA3/` | Las versiones «competentes pero sin alma»: el `plan.toml` del analista y el `.ly` del compositor |
| `kit/P10…P97/A.md, B.md` | Los 39 pares, anónimos (P24 está anulado, ver abajo) |
| `kit-invertido/` | Los 25 pares del experimento 2 (los 8 de revisión, del 1), con A y B intercambiados, para medir la estabilidad |
| `clave.b64` | La clave en JSON y base64 (obra, papel, compases, duración y respuesta esperada de cada par) |
| `instrucciones-juez.md` | Los dos modos de juez: libre y con «rúbrica global» |
| `respuestas/<código>-<juez>.md` | Respuesta de cada juez: `libre`, `global` o `inv` (libre sobre el kit invertido) |
| `evaluar.py` | Cálculo de resultados (`--tabla`: una fila por respuesta) |
| `experimento2.py` | Experimento 2: jueces ingenuo, tratado y lector frente al libre; precisión, estabilidad y elección por par |
| `exp3/` | Experimento 3: 11 pares nuevos maestro frente a sin alma (`generar_exp3.py`), 7 condiciones de juez (`instrucciones/`, `ejemplos-resueltos.md`), respuestas y `evaluar_exp3.py` |

```powershell
python docs/calibracion-discriminacion/generar_kit.py            # monta el kit (se niega si ya existe)
python docs/calibracion-discriminacion/generar_kit.py --anadir   # añade los pares nuevos de PARES
python docs/calibracion-discriminacion/evaluar.py [--tabla]
python herramientas/degradar.py <ly> --resumen                   # mapa de la forma (marca «= c. N» las repeticiones)
python herramientas/degradar.py <ly> --tipo sin-retorno --secciones "A=1-24,B=25-40,A2=41-64" --retorno A2 -o x.md
```

## Material

- **Obras maestras** (corpus, dominio público): Fauré, Sicilienne op. 78; Dvořák, op. 75 n.º 1 y
  n.º 4; Beethoven, Scherzo de la op. 69 y Presto de la «Kreutzer» (exposición); Vivaldi, RV 356,
  Largo; Bach, Arioso BWV 156.
- **Obras menores reales:** Rieding, Concierto op. 35 (los tres movimientos). Sin Suzuki.
- **Nuestras:** Primera luz, En vela, El camino alto, Tarantela, Humoresque, Rondó brillante,
  Csárdás (`git show e7684ac`), las versiones de Largo, Romanza y Arioso y dos piezas de la línea
  base. Las versiones antiguas salen de `git show` (o, en el caso de la Csárdás v2, de la copia del
  *scratchpad* que indicó el coordinador) y se compilan en una carpeta temporal. `obras/` no se tocó;
  la Csárdás del árbol de trabajo (un arreglo a medias) no se usó.

## Normalización (para que el formato no delate el origen)

Original y lesión salen por el mismo camino (eventos de LilyPond → `degradar.py`). Los pentagramas
se llaman siempre igual (solista, Piano (m.d.), Piano (m.i.)). Las dinámicas del piano se marcan como
«Piano» y sin duplicados. Solo se dejan los tempos que duran ≥ 8 compases, porque la agógica escrita
delataba la fuente. Los compases se renumeran y no hay títulos ni tempos con nombre. A y B van al
azar, y los códigos son números al azar. Las obras nuestras van transportadas una 2.ª mayor arriba,
porque `CLAUDE.md` y la memoria nombran sus tonalidades.

## Tipos de par (39 montados, 38 válidos)

| Tipo | N | Qué compara | «Correcta» |
|---|---:|---|---|
| Lesión | 12 | obra maestra frente a sí misma con una degradación global | el original |
| Sin alma | 3 | fragmento maestro (20–32 c.) frente a una versión nueva escrita por un subagente que solo recibió el plan armónico, la forma y el carácter | el original |
| Maestra / nuestra | 4 | Kreutzer–Tarantela, op. 69–Humoresque, op. 75/1–En vela, Sicilienne–Primera luz | la maestra |
| Maestra / menor | 2 | Kreutzer–Rieding III, Dvořák op. 75/4–Rieding II | la maestra |
| Menor / nuestra | 1 | Rieding I–Rondó | sin respuesta (solo se registra) |
| Revisión | 8 (+1 anulado) | versión anterior frente a la revisada: Largo v1–v6, v3.1–v6, v4–v5; Romanza v1–v10, v4–v7, v9–v10; Arioso v1–final; Csárdás v2–v1 final | la revisada (la que el proceso aceptó) |
| Veredicto | 8 | pares que el usuario ya juzgó de oído | la que prefirió el usuario |

### Degradaciones

| Clave | Qué hace | Pares | Fiable |
|---|---|---|---|
| a) sin retorno | corta la vuelta del tema o la sustituye por otra sección | Sicilienne (A3 → principio de D), op. 69 (sin el da capo) | sí |
| b) orden roto | intercambia dos secciones | Dvořák op. 75/1 (A1 ↔ B) | sí |
| c) sin cima | la culminante y su entorno (de 1 c. antes a 3 después) una 8.ª abajo, en todas sus apariciones; f/ff → mf y sin «<» en ±6 c. | Dvořák op. 75/1, op. 69 | sí, solo donde la culminante es el clímax. En la Sicilienne no (su nota más aguda se repite y no es el clímax): descartada allí |
| d) plan tonal roto | una sección central un tritono arriba o abajo, con la grafía de menos alteraciones | op. 69 (Trío), Sicilienne (D) | sí |
| e) exceso de repetición | una frase dos veces de más, literal | Dvořák (c. 33–40) | sí |
| f) cuadratura | quitar las extensiones para dejar frases de 4 + 4 | — | **descartada**: no se detectan extensiones de forma fiable, y la Sicilienne y el Dvořák ya son de 4 + 4 |
| g) oom-pah | el piano de un tramo, como bajo + acorde según el metro, con la misma armonía (hasta 3 clases de altura por peso, en posición cerrada) | Dvořák (c. 17–32), Sicilienne (c. 1–17) | sí, con una salvedad: en Dvořák c. 17–32 repite literalmente c. 1–16, y el oom-pah, de rebote, *varía* esa repetición |
| h) control local | 10 % de las notas de la melodía, a un grado vecino de la escala local | Dvořák, op. 69 | sí (control) |

Para quitar la repetición escrita de Dvořák (c. 53–72) se usa la misma operación que en f.

## Jueces

Todos son subagentes `critico-musical`, uno por respuesta, sin otro contexto que las dos rutas.
Tienen prohibido abrir otros ficheros. Hay tres modos (texto en `instrucciones-juez.md`):

- **libre** (38 pares): mejor A/B, confianza 1–5, por qué en tres frases con compases, rasgo global
  decisivo y si reconoce alguna;
- **global** (28 pares): solo forma, retorno, clímax y economía, de 1 a 5 cada uno; gana la suma;
- **invertido** (los 8 de revisión): el modo libre sobre `kit-invertido/`, con A y B cambiados.
  Mide si el juicio sobrevive al cambio de orden.

## Limitaciones conocidas

- **P24 (Rondó v1 frente a final) está anulado**. `obras/.../rondo-brillante-v1.ly` es una copia
  idéntica de la final (solo cambian los saltos de línea), y el juez lo notó («son el mismo texto»,
  confianza 1). En su lugar se añadió P40 (Largo v3.1 frente a v6).
- La Tarantela y la Humoresque no guardan versión de la ronda 1 (un solo commit cada una), así que
  no tienen par de revisión.
- La «correcta» de las revisiones es la que aceptó el proceso, no un juicio de oído. Varias
  revisiones (Largo v4→v5, Romanza v4→v7 y v9→v10) se hicieron para el falsificador de estilo, no
  para mejorar la música. El único veredicto de oído (Largo v3.1 = 3 y v6 = 3, «quizá la que más me
  gusta») es débil.
- La Sicilienne entera dura 3:27 (algo más de los 3 min previstos).
- Hubo 6 reconocimientos (Fauré ×3, Kreutzer ×2, op. 69 ×1). Las precisiones se dan también sin ellos.
- El texto no lleva timbre ni tempo real: los veredictos que dependen del sonido o del tempo
  (Rondó–Csárdás: tempo excesivo y *lassú* grave) se marcan aparte.
