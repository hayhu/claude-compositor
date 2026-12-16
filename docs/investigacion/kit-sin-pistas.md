# Kit del examen sin pistas de formato (16-12-2026)

**Pregunta.** En los kits del examen fijo (`herramientas/examen.py montar`), ¿hay algo en el **formato** del texto, no
en la música, que delate cuál de las dos piezas es la nuestra? Si lo hay, el juez puede acertar la procedencia sin
leer la música, y la escala mide en parte el formato.

**Respuesta.** Sí: siete rasgos de formato separaban casi a la perfección las nuestras de las reales. Desde hoy,
`montar` los quita por defecto en los dos textos de cada par (`normalizar_texto`); `--sin-normalizar` reproduce lo de
antes. Quedan diferencias que no son de formato (las referencias solo de piano, la longitud, la densidad de
dinámicas en el vals, el registro de una canción), que se documentan abajo.

## 1. Cómo se buscaron

1. **A ciegas, sobre los kits existentes** (`tools/kit-examen/*/pNN/oN/{A,B}-completa.md`, 45 kits, 62 textos
   distintos; sin abrir `examen/claves/`): rasgos de cada texto (etiquetas y su orden, tempos y su posición,
   indicaciones repetidas, vocabulario de dinámicas, voces ‖, ligaduras, «×N», «(nada)», registro del solista, primer
   y último compás, cabecera). Salieron a la vista el tempo (unos textos con el ♩ «redondo» en el tiempo 1, otros con
   otro ♩, en la anacrusa o sin él), las dinámicas duplicadas («pp (t. 1); pp (t. 1)»), el orden de los pentagramas y
   los «(nada)».
2. **Con etiqueta, regenerando los textos** con la misma tubería (`examen.texto_pieza`, a partir de `obras.toml` y
   `referencias.toml`, que solo se leen): 33 textos nuestros (todas las versiones y los sistemas externos) y 24 reales
   listos. Así se mide cada rasgo por procedencia sin mirar ninguna clave.

## 2. Las fugas y cómo se quitan

| Rasgo (textos con el rasgo) | Nuestras | Reales con solista | Reales solo piano | Cómo se quita |
|---|---:|---:|---:|---|
| El tempo exacto del encargo, en el tiempo 1 | 32/33 | 0/17 | 0/7 | Sin ningún ♩ en los dos (el carácter lo da el encargo del juez) |
| Alguna indicación repetida en el mismo compás | 32/33 | 8/17 | 1/7 | Las nuestras ponen cada dinámica en el solista y en el piano; al quitar a quién se atribuye (ya se hacía) quedaba «p (t. 1); p (t. 1)». Se quitan las repetidas |
| mp o mf | 33/33 | 3/17 | 2/7 | Dinámicas en cuatro grados (ppp/pp → pp; p/mp → p; mf/f → f; ff/fff → ff; sf, sfz, fz, rf, rfz → sf; fp) y fuera la que repite el grado anterior. Se conserva el contorno (suave/fuerte, acentos, reguladores). Solo mp: 31/33 nuestras frente a 1/24 reales |
| Nombre del solista distinto del instrumento del encargo | 0/33 | 4/17 | — | «Solista» en los dos. En lento-chelo las tres canciones salían como «Violín» (transcripciones de otra plantilla) frente a «Violonchelo»; en el rápido, la sonata de Beethoven op. 69 salía como «Violonchelo» frente a «Violín» |
| Registro del solista de otra plantilla | — | 4 | — | Ver §3 |
| El piano antes que el solista | 0/33 | 2/17 | — | Orden fijo: solista, m.d., m.i., indicaciones |
| Pentagrama «(nada)» (fuente sin silencios escritos) | 0/33 | 2/17 | — | Silencio del compás entero («— 3») |

Después de normalizar, los siete rasgos quedan en 0 en los tres grupos. Además, las indicaciones de un compás se
ordenan por tiempo (y, en el mismo tiempo, dinámicas antes que reguladores), porque cada fuente las da en su orden. La
cabecera es la misma en las dos, con una línea más: «Solista» es el instrumento de cuerda que canta y no se indican
tempos. El encargo del juez (`claves/<encargo>/<ronda>.prompts.md`) lo dice también.

## 3. El registro del solista

Regla (`octava_solista`): el solista solo se mueve si está escrito para otro instrumento que el del encargo (la
plantilla del encargo frente a la etiqueta de la fuente) o tiene notas fuera del registro absoluto del instrumento del
encargo (`instrumentos.py`). Se prueban −2…+2 octavas que no saquen más notas de ese registro; gana la mediana más
cerca de la de una línea cantable del instrumento (violonchelo 62, violín 74). **No se mueve si así cruza por debajo
del bajo del piano** (la nota más grave del piano que suena a la vez) en más del 5 % de sus notas y más que sin
mover: cambiaría la armonía y sería otra pista (las nuestras cruzan en el 0–1 %).

| Pieza | Fuente | Mediana del solista antes → después | Decisión |
|---|---|---|---|
| lento-chelo, Brahms op. 7/3 | voz como «Violín» | 77 → 65 | −1 8.ª (cruza en 3 de 70 notas) |
| lento-chelo, Schubert D 772 | voz como «Violín» | 70 → 58 | −1 8.ª (0 de 103) |
| lento-chelo, Viardot, *Lamento* | voz como «Violín» | 74 → 74 | **sin mover**: una 8.ª abajo cruzaría el bajo del piano en 15 de 82 notas (18 %); el piano acompaña en el registro medio |
| rápido, Beethoven op. 69/III | «Violonchelo» | 64 → 76 | +1 8.ª (cruza en 2 de 161; sin mover, el violonchelo hace de bajo en 25 de 161); quedan 3 de 150 notas por debajo de sol3 (17 sin mover), imposibles en el violín, pero el juez lee «Solista» |
| las nuestras | el instrumento del encargo | 64–65 (violonchelo), 72–81 (violín) | sin mover |

## 4. Lo que no se pudo quitar (no es formato)

- **Siete referencias son de piano solo** (lento-chelo: Müller; vals: Streabbog; rápido: Vanhal; danza: Burgmüller;
  neoclásico: Bach, Händel, Czerny). Frente a una nuestra con solista, la diferencia salta a la vista y no se arregla
  con el texto: son las «referencias provisionales de otra instrumentación» del README (§7). Hasta cambiarlas, los
  pares con ellas no miden lo mismo que los demás.
- **Viardot** queda con el solista en el registro del violín (mediana 74 frente a 64–65 de las nuestras), por lo dicho.
- **Lento de violín**: las canciones (Beethoven op. 52/3, Claribel) están a la altura de la voz (mediana 67) y las
  nuestras algo más arriba (72–75). Están dentro del registro del violín y no se tocan.
- **Longitud**: las nuestras tienen la del encargo (lento-chelo 40–44, lento-violín 34–36, vals 46–48, rápido 48 c.);
  las reales, la de su corte (30–47). Igualarla obligaría a cortar música.
- **Densidad de dinámicas**: tras normalizar se solapan (nuestras 0,08–0,47 por compás; reales 0–0,34), salvo en el
  vals (nuestras 0,10–0,21; reales 0,02–0,06). Y las nuestras llegan a ff casi siempre; las reales, pocas veces. Es
  hábito de escritura, no formato: quitar las dinámicas borraría el contorno con el que el juez lee el clímax.
- **Voces del piano (‖)**: las nuestras hasta m27 escriben el piano sin voces separadas; las reales, con ellas a menudo
  (0–1,3 por compás). Desde m28 las nuestras también. Es la escritura del piano, no su presentación.
- **Último compás**: las reales con anacrusa (Bach, Händel, Schumann) acaban con el compás incompleto que la
  completa; las nuestras, con el compás entero.
- **Sistemas externos** (ext-*): sin reguladores. Es de su salida, no del kit.

## 5. Qué cambia y para quién

- `herramientas/examen.py`: `normalizar_texto`, `octava_solista`, `instrumento_encargo`; `montar` normaliza por
  defecto (anclaje incluido) y escribe en la clave `normalizado` y `normalizacion` (por pieza: etiqueta original,
  octavas y motivo, tempos, repetidas, vacías, dinámicas agrupadas y redundantes); `--sin-normalizar`.
- `docs/investigacion/juez-gemini/g1.py`: copia el texto del kit tal cual (ya normalizado si la clave lo dice) y lo
  anota en el lote.
- `docs/investigacion/juez-claude/montar_lote.py --normalizar`: si la clave dice `normalizado`, no vuelve a normalizar
  (la de `intruso.py`, más débil, sigue sirviendo para los kits viejos; sobre un texto ya normalizado no cambia nada).
- Los kits y las claves existentes no se tocan: sus juicios se hicieron con el formato viejo. **No se mezclan juicios
  viejos y nuevos en la misma comparación sin decirlo** (`examen/README.md`, §5).
- Pruebas: `herramientas/pruebas/test_examen.py`, `pruebas_normalizacion` (la misma música con las fugas conocidas sale
  idéntica byte a byte; la voz baja al registro del violonchelo; no baja si cruza el bajo; el violonchelo sube en un
  encargo de violín; idempotencia; la clave lleva el campo; `normalizar=False` reproduce lo de antes).

## 6. Límites

- No se ha medido con un juez si los kits nuevos se distinguen peor (no había presupuesto ni cuota de Gemini). La
  prueba barata sería un detector de procedencia a ciegas (¿cuál es la actual?) sobre pares viejos y normalizados de
  la misma obra: si el acierto baja hacia el 50 %, el formato pesaba.
- La búsqueda se hizo con los rasgos que se pueden contar. Un juez lector puede notar otros (la ortografía de la
  transcripción, el reparto de las voces del piano); si aparecen en sus razones, se añaden aquí.
