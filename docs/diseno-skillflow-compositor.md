# Diseño del skillflow «Compositor»

Música clásica para cuerda frotada y piano, escrita en LilyPond por Claude como agente.

> Estado (13-12-2026): **H0–H5 hechos**. H3 se probó con la primera obra («Primera luz»); H4 añade el crítico calibrado con el repertorio. Línea base en `linea-base/`, con su
> diagnóstico. Herramientas en `herramientas/`: compilar, extractor de eventos, analizador con
> comprobaciones duras y pruebas. Plantillas, convenciones y base de conocimiento en
> `.claude/skills/compositor/`. Orquestador en `.claude/skills/compositor/SKILL.md`. Crítico en `.claude/agents/critico-musical.md`. Comprobaciones musicales (H5) en `herramientas/analisis_musical.py`. H6 (evaluación a ciegas) en marcha: `docs/evaluacion-h6.md`; pendiente la escucha del usuario.

---

## 0. Resumen

La idea central es que **Claude no escriba notas hasta tener un plan**. Compone como lo haría
un compositor con oficio: concepto → arco emocional → forma → armonía → temas → textura →
escritura → revisión. Cada fase deja un **artefacto** escrito y pasa por una **compuerta**
(una comprobación) antes de seguir.

- **La creatividad** está en las fases de idea: varias propuestas de tema, concepto,
  sorpresas planificadas.
- **El oficio** está en una base de conocimiento: reglas de armonía, forma, melodía,
  escritura idiomática para cuerda y piano, y recursos que enganchan al oyente.
- **La verificación** tiene tres capas:
  1. **Scripts**: comprueban lo medible (compila, registros, compases, conducción de voces,
     cadencias, repetición frente a novedad, curva de tensión, tocabilidad).
  2. **Un crítico independiente** (subagente con contexto limpio) juzga lo estético con una
     rúbrica.
  3. **Tú, escuchando**: tus valoraciones se guardan y van ajustando el gusto del compositor.

---

## 1. Objetivo y alcance

**Objetivo:** piezas de cámara que (a) sean correctas y tocables, (b) tengan coherencia de
principio a fin y (c) enganchen: que se recuerden, emocionen y den ganas de volver a oírlas.

**Plantillas instrumentales**, de menor a mayor complejidad:

| Plantilla | Notas |
|---|---|
| Piano solo | La más sencilla para calibrar |
| Violín + piano / Violonchelo + piano | Melodía y acompañamiento: dúo clásico |
| Trío con piano (vl, vc, pno) | Tres planos sonoros |
| Cuarteto de cuerda (vl1, vl2, vla, vc) | Escritura a cuatro voces pura, la más exigente |
| Quinteto con piano / orquesta de cuerda | Extensiones posteriores |

**Duración inicial:** de 1,5 a 4 minutos. Las obras en varios movimientos quedan para más
adelante.

### Qué entendemos por «calidad» y «enganchar»

| Dimensión | Pregunta que se hace el crítico | En parte medible con |
|---|---|---|
| Corrección | ¿Compila sin avisos? ¿Cuadran los compases? ¿Es tocable? | Scripts |
| Coherencia | ¿Hay una idea que se desarrolla o solo una sucesión de cosas? | Repetición de motivos, plan formal |
| Memorabilidad | ¿Podrías tararear el tema después de oírlo? | Perfil del tema, repeticiones del gancho |
| Arco emocional | ¿Hay tensión que crece, un clímax y una resolución? | Curva de tensión |
| Sorpresa | ¿Hay algún momento inesperado pero lógico? | Registro de sorpresas planificadas |
| Idiomatismo | ¿Suena escrito para estos instrumentos? | Registros, tocabilidad |
| Originalidad | ¿Evita los clichés? ¿Tiene una seña de identidad? | Lista de anticlichés, catálogo de obras |

---

## 2. Por qué falla un LLM componiendo «a pelo», y cómo lo contrarrestamos

| Fallo típico | Contramedida en el flujo |
|---|---|
| Errores de octava con `\relative` y compases que no suman | Convenciones LilyPond estrictas (§9), comprobaciones de compás y *script* de registros |
| Melodías genéricas sin identidad | Fase temática con 3 a 5 candidatos de motivo y tema, evaluados y elegidos con criterios |
| Armonía sin dirección (acordes «bonitos» encadenados) | Plan armónico por compases **antes** de escribir: funciones, cadencias, ruta de modulación |
| Forma plana: repetición literal o deriva sin rumbo | Plan formal con tabla de compases, secciones y proporciones; desarrollo motívico explícito |
| Todo cuadrado (frases de 4 compases, siempre en la tónica) | Reglas de fraseo: oración/período, extensiones, elisiones, cadencias variadas |
| Dinámica y textura monótonas | Plan de textura y orquestación por sección, con curva de tensión numérica |
| Escritura poco idiomática (dobles cuerdas imposibles, piano intocable) | Referencias de cuerda y piano y *scripts* de tocabilidad |
| Clímax múltiples o inexistentes | Un único punto culminante planificado, y comprobado en el análisis |
| Clichés (I–V–vi–IV en bucle, Alberti eterno, melodía siempre en el violín) | Lista de anticlichés y crítico que la aplica |
| Obras demasiado parecidas entre sí | Semillas de variedad y catálogo de obras previas |
| Sonido MIDI plano, que perjudica la impresión | Partitura MIDI aparte con `articulate.ly`, cambios de instrumento (pizz), dinámicas y tempo explícitos (§10) |
| Claude no oye | Análisis simbólico, vista de la partitura en PNG, crítico independiente y **tu escucha** |

---

## 3. Principios de diseño

1. **De arriba abajo.** Primero concepto, forma y armonía; las notas al final. Cada fase
   produce un artefacto legible (Markdown/YAML) que puedes revisar o corregir.
2. **Divergir y luego converger.** En los puntos creativos (concepto, motivo, tema, sorpresa)
   se generan varias opciones y se elige con criterios explícitos. Así la creatividad no
   depende de un único intento.
3. **Separar composición y juicio.** Quien compone no se evalúa a sí mismo. El crítico es un
   subagente con contexto limpio que solo ve la partitura, el análisis y la rúbrica.
4. **Lo medible, al código; lo estético, al crítico y a ti.** No se pide a un modelo que
   cuente quintas paralelas.
5. **Las reglas son el comportamiento por defecto, no dogmas.** Se pueden romper si la
   ruptura se justifica en un *registro de licencias* (por ejemplo, «quintas paralelas en c. 34:
   efecto arcaico buscado»). El crítico revisa que la justificación se sostenga.
6. **Escribir por secciones y compilar cada una.** Nunca 120 compases de golpe.
7. **Aprendizaje acumulado.** Tus valoraciones y las lecciones del crítico actualizan un
   *perfil de gusto* y la lista de errores frecuentes, que la skill consulta en cada obra
   nueva.

---

## 4. El flujo: fases y compuertas

Cada obra vive en `obras/<AAAA-MM-DD>-<slug>/`.

| Fase | Qué hace el compositor | Artefacto | Compuerta (para avanzar) |
|---|---|---|---|
| **F0 Encargo** | Recoge o propone: plantilla, estilo, duración, carácter, imagen o idea poética. Si falta algo, usa las semillas de variedad (§5.8) | `encargo.md` | Todos los campos rellenos |
| **F1 Investigación** | Lee el perfil del estilo y las referencias pertinentes. Si el encargo pide algo específico (una danza, un recurso), investiga en la web. Anota 3 rasgos técnicos que emulará, descritos como técnica, nunca copiando obras | `investigacion.md` | Rasgos concretos y aplicables, no genéricos |
| **F2 Concepto y arco** | Narrativa en 3–6 frases. **Curva de tensión numérica** (0–10) por sección. Ubica el clímax (orientativo: 60–75 % de la duración). Planifica las sorpresas (como máximo 1 por sección) y una seña de identidad de la obra | `plan.toml` (`[obra]`, `[concepto]`, `[climax]`) | Un único clímax; sorpresas justificadas |
| **F3 Plan formal** | Tabla: sección, compases, función formal (Caplin: presentación, continuación, cadencia…), tonalidad, cadencia final de cada frase, carácter, tensión | `plan.toml` (secciones) | Compases totales coherentes con duración y tempo; proporciones razonables; cadencias variadas |
| **F4 Plan armónico** | Números romanos por compás o medio compás para cada sección. Ruta de modulaciones. Marca de cadencias (CAP, CAI, SC, CR: ver `forma.md` §8) | `plan.toml` (`armonia`) | `validar_plan.py`: un segmento por compás, cifrados válidos, cadencias; la lógica funcional se revisa leyendo (automática en H5) |
| **F5 Material temático** | Motivo (2–6 notas: ritmo e intervalos) y **3–5 candidatos de tema**. Evalúa cada uno: perfil, punto culminante, identidad rítmica, cantabilidad, potencial de desarrollo. Elige uno y lo justifica | `tematico.md` + `bocetos.ly` | Compila; el tema elegido supera los criterios de memorabilidad. **Opcional:** pausa para que escuches 2–3 candidatos y elijas |
| **F6 Textura y orquestación** | Por sección: quién lleva la melodía, figura de acompañamiento, registros, dinámica y técnicas (pizz, sordina, *divisi*, pedal) | `plan.toml` (`melodia`, `textura`, `dinamica`) | La melodía cambia de instrumento al menos una vez; la textura sigue la curva de tensión |
| **F7 Escritura** | Escribe el `.ly` **sección a sección**, siguiendo la plantilla y las convenciones. Compila tras cada sección | `<slug>.ly` | Compila sin avisos; las comprobaciones de compás pasan |
| **F8 Verificación** | Ejecuta `analizar.py` (§6). Corrige y repite | `informe-analisis.md` | Ningún error «duro»; los avisos «blandos» están corregidos o justificados en el registro de licencias |
| **F9 Crítica** | Lanza el subagente crítico (§7). Revisa según sus observaciones; como máximo 2 rondas | `critica-N.md` | Nota media ≥ umbral (inicial: 3,5/5) y ninguna dimensión < 3 |
| **F10 Entrega** | Genera PDF, MP3 y PNG. Te pasa un cuestionario corto de escucha. Registra la obra en el catálogo | `salida/`, `escucha.md` | — |
| **F11 Aprendizaje** | Con tu escucha, actualiza `perfil-gusto.md` y `errores-frecuentes.md` | — | — |

**Nivel de autonomía configurable:** *autónomo* (de F0 a F10 sin pausas) o *colaborativo*
(pausas en F2, F5 y F9 para que valides el concepto, elijas tema y escuches el borrador).

---

## 5. Base de conocimiento (`references/`)

Ficheros Markdown concisos y operativos (reglas, listas de comprobación, ejemplos breves en
LilyPond). La skill los carga **solo cuando la fase los necesita**, para no saturar el
contexto. Las fuentes en que se apoya cada uno van entre paréntesis.

### 5.1 `forma.md`
- Funciones formales clásicas: **oración** (idea básica ×2 + continuación + cadencia) y
  **período** (antecedente que termina en semicadencia + consecuente que termina en cadencia
  perfecta). Basado en Caplin, *Classical Form*.
- Formas: binaria, ternaria (ABA'), rondó, tema con variaciones, sonata abreviada. Plantillas
  de proporciones y tonalidades típicas.
- Recursos de fraseo: extensión, elisión, expansión cadencial, frases de 3 o 5 compases.
- Introducción, transición, retransición, coda: qué hace cada una y cómo suena.

### 5.2 `armonia.md` y `conduccion-voces.md`
- Armonía funcional (T–PD–D–T), progresiones normativas, dominantes secundarias, intercambio
  modal, sexta napolitana y aumentadas, modulación (acorde pivote, cromática, a tonos
  vecinos), secuencias (por quintas descendentes, por grados).
- Notas extrañas: retardos, apoyaturas, notas de paso y bordaduras, pedales.
- Conducción de voces: evitar paralelas de 5.ª y 8.ª entre voces reales, resolver la
  sensible y la séptima, espaciado, cruces. Cuándo se relajan estas normas en escritura
  idiomática para piano.
- Fuentes: Aldwell y Schachter, *Harmony and Voice Leading*; Piston, *Harmony*.

### 5.3 `melodia-y-motivo.md`
- Perfil melódico: un punto culminante por frase y uno global; equilibrio entre grados
  conjuntos y saltos; tras un salto grande, recuperar por grado en dirección contraria;
  ámbito por frase.
- Identidad rítmica: un ritmo característico vale más que un intervalo raro.
- Desarrollo motívico: repetición, secuencia, inversión, retrogradación, aumentación,
  disminución, fragmentación, liquidación, reharmonización. Schoenberg, *Fundamentals of
  Musical Composition*.
- **Criterios para evaluar un tema** (los usa F5): ¿se puede cantar? ¿tiene una «firma»
  rítmica? ¿tiene un punto culminante claro? ¿la cadencia es convincente? ¿se puede
  desarrollar?

### 5.4 `enganche.md`: psicología de la escucha y recursos que enganchan
Es la pieza que diferencia «correcto» de «que guste».
- **Expectativa (Huron, *Sweet Anticipation*, modelo ITPRA).** El placer surge del equilibrio
  entre predicción cumplida y sorpresa. Hace falta mucha regularidad para que la sorpresa
  funcione.
- **Repetición (Margulis, *On Repeat*).** La repetición crea familiaridad y gusto. El gancho
  debe volver varias veces, pero variado (reorquestado, reharmonizado, en otro registro).
- **Momentos de «escalofrío» (Sloboda, 1991).** Los oyentes los asocian sobre todo a
  apoyaturas, secuencias melódicas, cambios armónicos inesperados y cambios súbitos de
  textura o dinámica.
- **Recursos concretos** que el compositor planifica en F2 y F6:
  - Presentar el motivo con claridad en los primeros compases y volver a él al menos 3 veces.
  - Construir el clímax con varios ejes a la vez: registro ascendente, densidad, dinámica,
    ritmo armónico más rápido, pedal de dominante.
  - Apoyatura o retardo en el punto culminante.
  - Una sorpresa por sección: cadencia rota, acorde de intercambio modal, *subito piano*,
    entrada de una voz nueva, modulación inesperada pero preparada.
  - Que el tema vuelva transformado (por ejemplo, del violín al violonchelo una octava abajo,
    con contracanto).
  - Coda con liquidación del motivo, que deje «resonando» la identidad de la obra.
  - Contraste: las secciones B deben diferenciarse claramente en carácter, tonalidad y
    textura.

### 5.5 `cuerdas.md`
- Registros (en MIDI; la fuente única es `herramientas/instrumentos.py`): violín G3 (55) a
  G7 (103), cómodo hasta C7 (96); viola C3 (48) a G6 (91), cómoda hasta A5 (81); violonchelo
  C2 (36) a C6 (84), cómodo hasta E5 (76); contrabajo E1 (28) a G4 (67) sonoro, escrito una
  octava más alto.
- Cuerdas al aire y su resonancia; tonalidades «agradecidas» (D, G, A, C, F).
- Dobles cuerdas posibles (cuerdas adyacentes, intervalos cómodos), acordes de 3 y 4 notas,
  *divisi*.
- Técnicas y su notación: arco (ligaduras de arco, ↓↑), *pizz*/*arco*, *con sordino*,
  *sul tasto*, *sul ponticello*, trémolo, armónicos, *spiccato*, *détaché*, *legato*.
- Escritura de cuarteto: equilibrio, cruces útiles, la viola como voz interior con interés
  propio. Fuentes: Adler, *The Study of Orchestration*; Gould, *Behind Bars*.

### 5.6 `piano.md`
- Extensión A0 (21) a C8 (108); abertura de la mano ≤ 9.ª (cómodo ≤ 8.ª); máximo 5 notas
  por mano.
- Texturas: coral, acordes arpegiados, bajo de Alberti (con moderación), octavas, bajo y
  acorde (vals), arpegios amplios románticos, melodía con acompañamiento en la misma mano.
- Pedal: cuándo y cómo indicarlo.
- En el dúo con cuerda: no doblar la melodía de la cuerda en la misma octava; dejar sitio al
  registro del instrumento solista.

### 5.7 `estilos/`: perfiles de estilo
Una ficha por estilo: armonía típica, fraseo, texturas, formas preferidas, tempos, recursos
característicos y errores de estilo que evitar.
- `clasico.md` (Haydn y Mozart como referencia de técnica)
- `romantico.md` (lirismo, cromatismo, rubato, piano rico)
- `neoclasico-contemporaneo.md` (estética cinematográfica o posminimalista: armonía modal o
  diatónica ampliada, ostinatos, crescendos de textura). Probablemente el más «enganchador»
  para un público amplio.
- `barroco.md`, `impresionista.md`: más adelante.

### 5.8 Variedad y originalidad
- `anticliches.md`: lista de vicios que evitar (progresiones en bucle, frases siempre
  cuadradas, Alberti continuo, melodía siempre en el violín, dinámica estática, todas las
  frases terminando en la tónica, secuencias de más de 3 eslabones…).
- `semillas.md`: tablas de tonalidades, compases, tempos, formas, caracteres, imágenes
  poéticas y «recursos firma». Con ellas se elige al azar lo que el encargo no fije, para
  no componer siempre en Do mayor y 4/4.
- `obras/catalogo.md`: registro de obras hechas (tonalidad, forma, recursos), para no
  repetirse.

### 5.9 `lilypond-convenciones.md` y `plantillas/`
Ver §9.

### 5.10 Memoria evolutiva (la escriben F9 y F11)
- `perfil-gusto.md`: lo que te gusta y lo que no, según tus valoraciones.
- `errores-frecuentes.md`: lo que el compositor tiende a hacer mal, para tenerlo presente
  al escribir.

---

## 6. Comprobaciones automáticas (`herramientas/analizar.py`)

**Fuente de datos, ya verificada en este equipo:** `\include "event-listener.ly"` hace que
LilyPond exporte cada evento (tiempo, altura MIDI, duración, dinámica y **línea y columna del
`.ly`**). Así los errores pueden señalar la línea exacta del fuente. Como complemento,
se pensó en **music21** para los acordes y números romanos. Al final (H5) los cifrados del
plan se interpretan con un módulo propio (`herramientas/cifrados.py`): la gramática del plan
es pequeña y así no hay dependencia externa.

| Comprobación | Tipo | Cómo se mide | Umbral inicial (se calibrará) |
|---|---|---|---|
| Compila sin errores ni avisos | Duro | Salida de LilyPond | 0 avisos (incluye *barcheck failed*) |
| Duración y compases según el plan | Duro | Eventos frente a `plan.toml` (`--plan`) | Desviación de 0 compases |
| Registros por instrumento | Duro / blando | Altura mín./máx. por voz | Fuera del registro absoluto = error; fuera del cómodo = aviso |
| Tocabilidad del piano | Duro | Abertura y número de notas por mano | > 9.ª o > 5 notas = error |
| Dobles cuerdas | Duro / blando | Intervalos y cuerdas implicadas | Imposible = error; incómoda = aviso |
| Paralelas de 5.ª y 8.ª | Blando | Pares de voces reales | Aviso salvo licencia registrada |
| Cadencias al final de frase | Blando | Armonía en los compases de cadencia del plan | Coincide con la cadencia planificada |
| Perfil melódico | Blando | Puntos culminantes, saltos > 8.ª, recuperación de saltos | Un culminante global; saltos recuperados |
| Repetición frente a novedad | Blando | Similitud de patrones de intervalos y ritmo entre fragmentos (matriz de autosimilitud) | Gancho presente ≥ 3 veces; 25–50 % de compases literales y al menos un regreso literal de ≥ 8 c. (corregido el 14-12-2026: antes «literal < 20 %»; ver `enganche.md` §6 y `.claude/skills/compositor/references/obra-completa.md` §4) |
| Curva de tensión | Blando | Índice por compás (dinámica, densidad, registro, disonancia) comparado con la curva de F2 | Correlación ≥ 0,6 con la planificada |
| Variedad de textura y dinámica | Blando | Cambios de dinámica y de figura de acompañamiento | Al menos un cambio por sección |
| Engraving (aspecto visual) | Visual | PNG de cada página (`lilypond --png`) que Claude revisa | Sin colisiones ni páginas casi vacías |

El *script* genera `informe-analisis.md` con errores, avisos (cada uno con su línea del `.ly`)
y gráficos sencillos (curva de tensión planificada frente a real, registro por instrumento).

---

## 7. Crítico independiente (subagente)

- Definido en `.claude/agents/critico-musical.md`.
- **Recibe solo:** la partitura en texto (`herramientas/partitura_texto.py`: compás a compás,
  alturas absolutas y el cifrado del plan), las imágenes PNG, `informe-analisis.md` y
  `plan.toml` (que incluye el concepto). **No ve** el razonamiento del compositor ni las
  críticas anteriores, para no quedar condicionado. Sus herramientas son de solo lectura.
- **Vara de medir: el repertorio existente** (`references/repertorio-referencia.md`). La
  escala de 1 a 5 está anclada en obras reales: un 5 aguanta la comparación con la primera
  fila (Bach, Beethoven, Dvořák…), un 4 es repertorio de recital y de salón (Squire, Bréval,
  Popper) y un 3 es «correcto y de manual». Cada dimensión nombra su referencia más
  cercana, cada mejora puede apoyarse en una técnica concreta de un compositor, y el crítico
  señala los parecidos involuntarios con temas conocidos.
- **Rúbrica** (`references/rubrica.md`), de 1 a 5 por dimensión, con descriptores: corrección,
  coherencia formal, memorabilidad del tema, arco emocional, sorpresa, idiomatismo,
  originalidad, adecuación al estilo.
- **Devuelve** (`artefactos/critica.md`): notas con su referencia, comparación con el
  repertorio, las 3 mejoras de más impacto (concretas, con número de compás), qué conservar,
  parecidos con obras existentes y errores objetivos.
- **Iteración:** como máximo 2 rondas de revisión, para no «pulir hasta aplanar». Si no
  supera el umbral, se entrega igualmente con la crítica adjunta y lo decides tú.

---

## 8. Tu escucha: el juez final

- `escucha.md` por obra, con un cuestionario de 1 minuto:
  - Del 1 al 5: ¿te ha enganchado?, ¿recuerdas el tema?, ¿te ha emocionado?, ¿se te ha
    hecho larga?, ¿suena «a buena música»?
  - Momento favorito (aproximado), momento más flojo, y un comentario libre.
- F11 destila de ahí reglas de gusto para `perfil-gusto.md`. Por ejemplo: «prefiere temas
  amplios y líricos en el violonchelo», «los finales abruptos no le gustan».
- **Más adelante, A/B a ciegas:** dos versiones de un mismo pasaje para escoger. Es la forma
  más eficaz de afinar el gusto.

---

## 9. Convenciones LilyPond (fiabilidad para un LLM)

- Una **plantilla por plantilla instrumental** (`plantillas/*.ly`) con variables por
  instrumento, `\score` de partitura y `\score` MIDI separados.
- **Alturas:** `\fixed c' { … }` o alturas absolutas. **Prohibido `\relative`**, que es la
  principal fuente de errores de octava.
- **Comprobación de compás (`|`) obligatoria** en cada compás y comentario con el número cada
  compás o cada 4 (`% c. 17`).
- Una variable por sección e instrumento (`violinA`, `violinB`…) que se concatenan. Así se
  reescribe una sección sin tocar el resto.
- Cada `Voice` con nombre (`\new Voice = "violin"`) para que el análisis separe voces.
- Marcas de ensayo (`\mark \default`) al inicio de cada sección del plan.
- Tempo, dinámicas, articulaciones y técnicas siempre explícitas: nada de dejar al
  intérprete lo que el MIDI necesita saber.

---

## 10. Calidad del sonido

El MIDI con SoundFont condiciona cuánto «gusta» lo que oyes, así que merece su propia fase.
1. **Expresividad MIDI ya disponible:** `articulate.ly`, que viene con LilyPond y realiza
   *staccato*, ligaduras y trinos; dinámicas y reguladores; cambio a «pizzicato strings» en
   los *pizz*; *ritardandos* escritos como escalones de `\tempo`; ligera reverberación con
   ffmpeg.
2. **Mejores sonidos, por investigar:** SoundFonts de cuerda de más calidad (por ejemplo
   *Sonatina Symphonic Orchestra* o *VSCO-2 CE*, gratuitos) o renderizado con MuseScore 4.
   Hay que comprobar si su línea de comandos usa *Muse Sounds* o solo su SoundFont básico.
3. Humanización ligera (micro-variaciones de velocidad y tiempo) en un post-proceso del MIDI.

---

## 11. Arquitectura de ficheros propuesta

```
musica/
├── CLAUDE.md                          # convenciones del proyecto
├── build.py                           # atajo a herramientas/compilar.py
├── herramientas/                      # código compartido (las herramientas son del proyecto, no solo de la skill)
│   ├── compilar.py                    # .ly → PDF/PNG/MIDI/eventos/MP3 en salida/<obra>/
│   ├── analizar.py                    # §6
│   ├── eventos.ly                     # extractor de eventos (inyectado con -dinclude-settings)
│   ├── instrumentos.py                # registros y afinaciones
│   ├── lib/compositor.ly              # utilidades LilyPond (pizz/arco, tempoOculto…)
│   ├── validar_plan.py                # compuerta de F2–F6 sobre plan.toml
│   ├── nueva_obra.py                  # crea la carpeta de una obra (F0)
│   └── pruebas/                       # errores sembrados, test_analizar.py, test_validar_plan.py
├── linea-base/                        # H0: piezas sin skill + diagnóstico
├── .claude/
│   ├── skills/
│   │   └── compositor/
│   │       ├── SKILL.md               # orquestador: fases F0–F11, compuertas, artefactos
│   │       ├── references/            # §5: forma, armonia, melodia, enganche, cuerdas, piano,
│   │       │   └── estilos/           #     anticliches, semillas, rubrica, lilypond…
│   │       ├── plantillas/            # .ly por plantilla instrumental
│   │       └── artefactos/            # plantillas de encargo, investigación, temático, crítica,
│   │                                  #   escucha y plan.toml de ejemplo
│   └── agents/
│       └── critico-musical.md         # §7
├── memoria/
│   ├── perfil-gusto.md
│   └── errores-frecuentes.md
├── obras/
│   ├── catalogo.md
│   └── 2027-01-10-nocturno-en-re/     # encargo, investigación, plan.toml, temático, bocetos.ly, <slug>.ly, informes, críticas, escucha
├── salida/                            # (ignorado por git) PDF/MIDI/MP3/PNG
└── tools/                             # (ignorado por git) FluidSynth, SoundFonts
```

¿Una skill o varias? Propongo **una skill orquestadora** con referencias cargadas por fase,
más **un subagente crítico**. Si más adelante el flujo se hace pesado, puede dividirse
(`compositor`, `orquestar`, `revisar`) o automatizarse como *workflow* multiagente. Empezar
por ahí sería prematuro.

---

## 12. Hoja de ruta de construcción

Cada hito se puede probar por separado.

| Hito | Contenido | Cómo sabemos que funciona |
|---|---|---|
| **H0 Línea base** | 2 o 3 piezas cortas escritas por Claude **sin** skill (violín + piano, ~32 compases) | Sirven de referencia para medir la mejora y destapan los errores reales que comete |
| **H1 Infraestructura** | Git, `CLAUDE.md`, estructura de carpetas, convenciones y plantillas LilyPond, `build.py` con PNG y event-listener, `analizar.py` con los checks duros (compilación, compases, registros, tocabilidad) | Detecta errores sembrados a propósito en un `.ly` de prueba |
| **H2 Conocimiento núcleo** | `forma`, `armonia`, `conduccion-voces`, `melodia-y-motivo`, `enganche`, `cuerdas`, `piano`, `anticliches`, `semillas` y un perfil de estilo | Revisión de contenido; cada fichero es corto y operativo |
| **H3 Orquestador** | `SKILL.md` con F0–F11 y plantillas de artefactos | Una obra completa recorre todas las fases y deja sus artefactos |
| **H4 Crítico** | Subagente y rúbrica | Distingue una pieza de la línea base de una con skill de forma coherente |
| **H5 Checks avanzados** | Armonía con music21, paralelas, cadencias, repetición frente a novedad, curva de tensión | Los informes coinciden con un análisis manual en 2 piezas |
| **H6 Evaluación** | 3 o 4 piezas con skill frente a la línea base, escuchadas por ti a ciegas | Tus notas mejoran; lo que falle alimenta reglas nuevas |
| **H7 Referencias reales** | 4 obras de repertorio (del método Suzuki, vol. 5 en adelante) transcritas a LilyPond y renderizadas igual que las nuestras: Bach-Franko *Arioso*, Vivaldi-Nachéz *Largo* RV 356, Fauré *Sicilienne* y *Berceuse*. Escucha a ciegas mezcladas con piezas de la skill y crítico sobre las mismas | Medimos cuánto nos separa del repertorio en tu escucha y si el crítico ordena las piezas como tú |
| **H8 Estilo barroco: «un nuevo arioso»** | (1) Medir el *Arioso* y 2–3 movimientos lentos barrocos más con nuestras herramientas (ritmo armónico, bajo, figuras melódicas, longitud de frase, cadencias, secuencias, retardos) → perfil `estilos/barroco.md` con números. (2) Escritura por capas, como en el oficio de la época: bajo y armonía con reglas de bajo continuo (regla de la octava, cadenas de quintas) → esqueleto melódico de una nota por pulso en contrapunto estricto con el bajo → ornamentación (disminución: notas de paso, bordaduras, apoyaturas). (3) Forma propia: *Vordersatz–Fortspinnung–Epilog*, un solo afecto, tensión casi plana, sin las reglas románticas de clímax y sorpresas. (4) Comprobaciones nuevas: contrapunto del esqueleto, secuencias, dirección de la línea larga | Escucha a ciegas con el *Arioso* y la obra nueva mezclados, y crítico; sin copiar temas ni progresiones del modelo |
| **H9 Extensiones** | Más estilos y plantillas, mejor renderizado, obras más largas o en varios movimientos | — |

---

## 13. Decisiones abiertas (tuyas)

1. **Estilo inicial:** propongo **romántico** o **neoclásico contemporáneo** (lirismo,
   armonía rica, emoción directa, lo que más suele enganchar), con el clásico como escuela
   de oficio para la forma.
2. **Plantilla inicial:** propongo **violonchelo + piano** o **violín + piano**. Son lo
   bastante ricas para ser interesantes y lo bastante simples para depurar el flujo.
3. **Autonomía:** ¿modo colaborativo (pausas en concepto, tema y borrador) o autónomo?
4. **Duración típica** de las primeras piezas (propuesta: de 2 a 3 minutos).
5. **¿Hacemos H0 (línea base)?** Recomendado: cuesta poco y da una medida objetiva de lo que
   aporta la skill.

---

## 14. Riesgos y limitaciones

- **Claude no oye.** Lo compensan el análisis simbólico, la vista de la partitura, el crítico
  y tu escucha. Aun así, matices como el equilibrio sonoro real o el *rubato* solo los juzgas
  tú.
- **El sonido MIDI** puede hacer que una buena partitura parezca mediocre (§10).
- **Coste y tiempo:** una obra con todas las fases y 2 rondas de crítica es un proceso largo.
  El modo colaborativo permite cortar pronto si el concepto no convence.
- **Originalidad y derechos:** las referencias se usan solo como **técnica** (cómo resuelve
  un estilo un problema), nunca copiando temas ni pasajes de obras existentes.
- **Sobreajuste a reglas:** demasiadas reglas producen música correcta pero sosa. Por eso
  existen el registro de licencias, las sorpresas obligatorias y el límite de iteraciones.
