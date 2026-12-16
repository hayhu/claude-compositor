# «music-composition-skills»: análisis, prueba y comparación con nuestras references

## Ficha

| | |
|---|---|
| URL | https://github.com/jtydhr88/music-composition-skills |
| Licencia | MIT para lo original. Según su NOTICE, el MIT cubre la arquitectura, el esquema ARR-SPEC, las listas de comprobación y las tablas propias. **No cubre** las citas de los libros (Adler, Schoenberg, Sposobin, Levine, Yang Liqing, Yang Ruhuai…) ni sus traducciones al chino |
| Commit analizado | `e283141babb8806f2798d5fd2d9e833e75c1bd26` (30-10-2026) |
| Fecha del análisis | 15-12-2026 |
| Copia local | `tools/externos/music-composition-skills/` (fuera de git) |
| Tamaño | 52 ficheros de texto (1,4 MB, unas 20.800 líneas). Los cuerpos están en chino, con descripciones en inglés. **No hay ni un script**: 0 `.py` y 0 `.js` |
| Plugin | `.claude-plugin/marketplace.json` y `.agents/plugins/marketplace.json`, con la misma carpeta `plugins/music-composition/skills/` para Claude Code y para Codex. Versión 1.0.0 |
| Prueba propia | `tools/externos/mcs-salida/prueba-propia/`, con la verificación en `tools/externos/mcs-scripts/verificar_abc.py` y el entorno virtual en `tools/externos/mcs-venv` (music21 10.5.2). Todo se ejecutó con `-I` |

Cómo se leyó: las 29 skills, enteras. Las cuatro de ejecución (workflow, symbolic-score, render-compile y ai-tell-audit), con el README, el NOTICE, el esquema, la plantilla, `backends.yaml` y el contraejemplo, las leyó directamente el autor de este informe. Las otras 25 las leyeron cinco subagentes en paralelo, cada uno comparando contra nuestras references de su mismo terreno:
- melodía, armonía, progresiones y modulación;
- contrapunto, desarrollo, forma y ritmo;
- arreglo, textura y orquestación;
- base rítmica, sonido, voz, mezcla y casos;
- los 9 estilos.

Las ocho referencias secundarias de orquestación (orquesta china, percusión, metal y madera) se leyeron en diagonal. Las citas de este informe son traducciones breves, de menos de 15 palabras.

## 1. Qué ofrece

**Una máquina de decisiones de arreglo pop, en texto, que acaba en una hoja de especificación y no en notas.**

- El producto es la **ARR-SPEC** (YAML) con estos campos:
  - `intent`, con una sola idea y dos referencias, de cada una de las cuales se dice qué se toma;
  - `material`, el motivo y su desarrollo por sección;
  - `form`, con compases, cifrado doble en grados y en letras, registro y energía;
  - `arrangement`: plantilla de instrumentos con entradas y salidas, curva de energía, eventos de sustracción y gancho;
  - `groove`, `vocal` y `mix_intent`;
  - `render` para Suno, YuE2, MIDI, MusicXML o ChordPro.
- El **compilador** (`mc-render-compile`) convierte esa hoja en el *prompt* de Suno o en la entrada de YuE2. `backends.yaml` declara para cada motor qué campos respeta (`honors: exact | hint | none`).
- La **ruta simbólica** (`mc-symbolic-score`) es la única que da notas. Pero «un emisor» quiere decir que **el agente escribe el ABC a mano**: no hay código que lo genere. La hoja solo trae notas en el motivo (`motif_abc`) y en el gancho (`arrangement_hook.abc`), de 1–2 compases cada uno.
- **Disciplina de proceso**:
  - fases S0–S7 con compuertas;
  - 20 comprobaciones que se hacen a ojo (prohíben escribir un *lint*);
  - toda desviación lleva un motivo escrito en `checks.exemptions`;
  - una tabla de límites en cada skill («esto no es mío, es de X»);
  - propiedad por dimensión cuando se fusionan estilos.
- **Validación**: 14 «rasgos de IA» (`mc-ai-tell-audit`), sobre todo de producción. El **grado de cumplimiento** (cuánto respetó el motor la hoja, con un cero calibrado en 63–66) va separado del **número de rasgos**, y no se suman nunca.
- **Corpus** (`mc-case-studies`): 62 multipistas de Cambridge-MT medidas, con secciones, energía RMS, entradas y salidas y microtiempo. Con ellas suben o bajan de nivel las reglas de los manuales: regla firme si la cota inferior del IC 95 % es ≥ 80 %, tendencia, recurso, o en suspenso. **El corpus no viene en el repositorio**, solo los resúmenes.

Juicio global: es un repositorio **serio en método**. Cada regla lleva su condición de fallo y sus fuentes con página. Distingue la regla del recurso, deja escritas sus lagunas («la fuente no lo cubre») y documenta un error de medida propio: la regla «bajar antes del clímax» daba 22 % con el algoritmo y 5/7 con la verdad manual.

Pero es **pop** (J-pop, city pop, pop chino, EDM, rock, hip-hop) y de **producción**. Casi todo da por hecho el 4/4, la voz y un motor generativo. Para la cámara romántica sirven unas pocas técnicas sueltas de cuatro skills (development, counterpoint, orchestration y modulation) y algo de método, no el sistema.

## 2. Las 29 skills

Calidad y utilidad para nuestra música de cámara, de 1 a 5. «Produce» se refiere a lo que la skill deja escrito.

| # | Skill | Capa | Propósito | Conocimiento clave | Produce | Comprobaciones | Calidad | Cámara |
|---|---|---|---|---|---|---|---|---|
| 1 | `mc-workflow` | L0 | Router y contrato | Fases S0–S7 con compuertas; tabla de límites de todo el repositorio; ARR-SPEC (esquema, plantilla, `backends.yaml`, 2 ejemplos y 1 contraejemplo); propiedad por dimensión en una fusión (§2.4); A/B con dos escuchas (§1.2) | ARR-SPEC | 20 comprobaciones a ojo (§3.0); exenciones con motivo; diagnóstico síntoma → skill (§4) | 4 | 2 (método) |
| 2 | `mc-melody` | L1 | Línea cantable y no previsible | Límites de salto (§3.1); recursos del salto (§3.3); clímax a 2/3–3/4 (§7.4); 6 causas de segmentación (§7.2); **escala de 8 grados de apertura del final de frase** (ref. §5); «distorsión + respuesta» (§8.3); pentatónicas | Texto | 10 puntos (§11); diagnóstico (§9) | 3 | 2 |
| 3 | `mc-harmony` | L1 | Armonizar y después colorear | Tres funciones; cadencias (Kachulis); procedimiento compás a compás; **9 pasos de rearmonización con regla de parada** (§7, §7.1); tensiones y notas a evitar (Levine); **Schoenberg sobre secundarias y dim7** (ref. §7) | Cifrado doble | 8 puntos; regla de parada | 3 (SKILL pop) / 4 (ref.) | 2 |
| 4 | `mc-progressions` | L1 | Biblioteca de progresiones | 122 progresiones de J-pop por emoción; 8 «famosas»; **lista de las que un modelo usa por defecto** (§3) | Cifrado | 6 puntos; justificar si se usa una de la lista | 2 | 1 |
| 5 | `mc-modulation` | L1 | Que la costura suene intencionada | Distancia tonal cuantificada (Huang); **acorde colchón y escala de anuncio** (§3.2); **4 pasos de la modulación completa y la nota característica** (§5.1); **9 técnicas clásicas**, entre ellas la **modulación monódica** (§3.5); regreso planificado; 50 técnicas pop (Umegaki) | Texto y cifrado | 7 puntos; «si no sabes escribir por qué, no modules» | 3 (parte de Huang: 4) | 3 |
| 6 | `mc-rhythm-groove` | L1 | El ritmo como material | Tempo y subdivisión independientes; síncopa frente a anticipación (con pulso ya establecido); hemiolia como repetición desplazada; **acortar lo repetido** (たたみかける, §7); contraste corto frente a largo | `groove`, `meter` | 9 puntos | 2 | 2 |
| 7 | `mc-form` | L1 | Forma de canción | Plantillas de J-pop; **contraste en 6 ejes, con al menos 2 distintos** (§4); **invertir el rasgo del arranque anterior** (ref. §1.1–1.2); Li Jiti (exposición y reexposición); sonata según Wu Zuqiang (ref. §4.2) | `form[]` | 8 puntos | 3 | 2 |
| 8 | `mc-counterpoint` | L1 | Segunda línea con carácter | **4 ejes de complementariedad, con al menos 2**; **cimas escalonadas**; no sincopar las dos a la vez; tiempo fuerte nunca vacío; entradas escalonadas (§3, §5.4); contrapunto invertible para variar un regreso (§6, Beethoven, Novena II); especies como grados de actividad | Texto | 9 puntos (§9) | 4 | 3 |
| 9 | `mc-development` | L1 | Del motivo a la obra | **10 operaciones cerradas** (repeat, sequence, extend, contract, fragment, vary, augment, counterpoint, new, recap) con criterio y coste; **recorte progresivo y liquidación** (§3.5, §4.4); **溯型 frente a secuencia** (§5.1); extensión frente a complemento y 4 solapamientos (§5.3–5.4); variación (§6); distancia de derivación (Schoenberg) | `material`, `form[].development` | 9 puntos; `new` ≤ 1/2; al menos un `recap` | **4–5** | **4** |
| 10 | `mc-arrangement-arch` | L2 | Forma del arreglo en el tiempo | Curva de energía que baja (62/62); sustracción planificada; entradas a mitad y salidas tempranas; gancho no vocal; «grande ≠ complejo» (Yang); **niveles de evidencia con IC 95 %** | `energy_curve`, `subtraction_events`, `roster`, `hooks` | 9 puntos; cada regla con su condición de fallo | 4 (método) / 2 (contenido) | 2 |
| 11 | `mc-orchestration` | L2 | Quién lleva cada línea y con qué timbre | Fundir frente a separar (§1.1); mezclas por unísono, octava y color; **relevo con solape o corte, silencio antes del color nuevo, el que recibe no más débil que el que entrega** (§3.6, §4.2, ref. §3.1); arcos, pizz., sordina en *f*, cuerda Sol del chelo (Adler, ref. §2); disposiciones (hueca, cima ancha); piano: una corda, sostenuto, `senza Ped.`; *crescendo* por calidad; orquesta china | Texto, `roster` | 8 + 8 puntos | 4 | 3 |
| 12 | `mc-texture-layering` | L2 | El arreglo como presupuesto de espacio | 3 planos; el oído pone delante lo agudo, lo fuerte, lo rápido y lo que cambia: **el protagonista gana en al menos 2 de esas 4** (§3); 6 medios de separar capas; **enmascaramiento asimétrico hacia arriba, banda crítica (ERB) y 100–200 ms** (§4, ref. §1.2, §4.1); el fondo cambia menos que el frente (§5) | `depth_map`, `spectrum_budget` | 4 previos y 8 finales | 4 | 3 |
| 13 | `mc-rhythm-section` | L2 | Batería, bajo y armonía como una unidad | Decisión del patrón en 5 pasos; cuantización por instrumento; adelantos y retrasos en ms; notas fantasma; bombo–bajo; tablas de unos 80 estilos; **figuración del acompañamiento: 4 mandos (duración, separación, notas extrañas, enlace ≤ 4.ª), voz superior que enlaza por notas comunes** (ref. §5.1–5.4) | `groove`, `tempo` | 15 puntos; reglas #10 y #11 | 3 | 2 |
| 14 | `mc-sound-design` | L2 | Timbre de sintetizador | 4 preguntas antes de tocar nada; partir de un sonido a cero; el ataque da la identidad (violín, ataque de unos 160 ms y vibrato tras unos 250 ms); capa rápida sobre capa lenta (Yang); 99 recetas de Nozaki | `roster[]` | 8 puntos | 3 | 1 |
| 15 | `mc-vocal-direction` | L2 | Cómo se canta | Pedir «más brillo» y no «más fuerte»; **afinación expresiva deliberada, salvo con acompañamiento denso** (§4); segundas voces; avisos a Suno y YuE | `vocal` | 11 puntos; reglas #15 y #16 | 3 | 1 |
| 16 | `mc-mix-intent` | L2 | Intención de mezcla, no parámetros | 5 dominios; carácter > equilibrio > definición > interés; **profundidad coherente por grupo** (§4.2); **foco por sección y desequilibrio como suceso** (§3.3, §4.3); **enmascaramiento temporal en cada entrada del protagonista** (§5); igualar sonoridad al comparar | `mix_intent` | 12 puntos | 4 | 2 |
| 17 | `mc-style-jpop` | L3 | J-pop | Todo al servicio del estribillo; botiquín para el estribillo que no despega; *ochi-sabi*; **huecos en el acompañamiento donde la melodía baja** (§3.3); puente por defecto no | ARR-SPEC | Tabla de trasplante | 3 | 2 |
| 18 | `mc-style-citypop-rnb` | L3 | City pop y R&B | Armonía de jazz con gramática pop; bajo adelantado frente a batería; separar registros escribiendo | ARR-SPEC | Trasplante | 2 (su «medida» de −12 ms es circular: sale de su propio ejemplo) | 1 |
| 19 | `mc-style-jazz` | L3 | Jazz | Escala por acorde; nota a evitar = no pararse en ella; menor melódica; blues compás a compás; notas guía (§4.1) | ARR-SPEC | Trasplante con criterio | 4 | 2 |
| 20 | `mc-style-latin` | L3 | Latino (3 familias) | Clave son/rumba y 2-3/3-2; *tumbao*, *montuno* y cáscara; ligereza de la bossa; **cuanto más densa la plantilla, menos escribe cada uno**; lagunas explícitas | ARR-SPEC | Trasplante; lagunas | 4 | 1 (no trae vals, habanera ni joropo) |
| 21 | `mc-style-chinese-pop` | L3 | Pop chino y cantonés | Tono de la sílaba frente a dirección melódica (Chao); diferencias de época | ARR-SPEC | Trasplante; «no inventar» | 3 | 1 |
| 22 | `mc-style-edm` | L3 | EDM | La forma como suma y resta de capas; subida y caída; escala de Shepard; cuantización con exenciones | ARR-SPEC | Trasplante | 3 | 2 |
| 23 | `mc-style-rock-band` | L3 | Rock en vivo | Plantilla como restricción; 30 tipos de *riff* (Rooksby); **esquema 3+1 (a1 a1 a1 a2) y cada reaparición declara en qué difiere** (§6.3–6.6) | ARR-SPEC | Trasplante; 3 autocomprobaciones | 4 | 2 |
| 24 | `mc-style-cinematic` | L3 | Orquesta e híbrido | Capas de timbre puro o mezclado; **«unísono que no es unísono»: relevo dentro de la frase, dispersión de entradas (Berg) y heterofonía rítmica (Shchedrin)** (§4.2–4.4); armonía no funcional; maquetas MIDI | ARR-SPEC | Trasplante; etiquetar cada capa | 3 | 3 |
| 25 | `mc-style-hiphop` | L3 | Hip-hop | Tercera sensación de tiempo (*Dilla*); *swing* de Linn; 808; ética del muestreo; *flow*; **tabla de propiedad en fusión** (§8) | ARR-SPEC | Trasplante; regla #17 | 4 | 1 |
| 26 | `mc-render-compile` | L4 | Hoja → motores | Orden de compilación; *style prompt*; etiquetas de sección; contrato `honors` («none» no puntúa); degradación; semillas | `render.*` | 11 puntos | 3 | 1 |
| 27 | `mc-symbolic-score` | L4 | Hoja → ABC, MusicXML, MIDI | Correspondencia de campos; grados → letras con comprobación cruzada; qué lleva cada formato (§6); CC7 frente a CC11; dialecto ABC de YuE2 medido (§6b); **verificación en 3 pasos: sintaxis, coherencia con la hoja (suma de compases y grados) y render mínimo** (§8) | ABC, MIDI, MusicXML **escritos por el agente** | 9 puntos | 3 | 3 (es la única vía para tener notas) |
| 28 | `mc-ai-tell-audit` | L4 | Rasgos de máquina en el audio | 14 rasgos (8 de arreglo y producción, 5 de voz, 1 de duración); grado de cumplimiento ≠ rasgos; cero calibrado en 63–66; «la regla se trató como condición, no como elección» | Recuento | 8 puntos | 4 (método) | 2 |
| 29 | `mc-case-studies` | L5 | Que las grabaciones testifiquen | 62 multipistas (Cambridge-MT) con secciones, compases, tempo, energía RMS 0–10, entradas y salidas y microtiempo; acordes por croma; 931 canciones de cancioneros; verdad manual en 7; **subida o bajada de nivel de las reglas, `unusable_here`, sospechar primero del criterio** (§4–5) | Resúmenes (el corpus no está) | Niveles de evidencia | 4 (método) / 2 (datos para nosotros) | 2 |

## 3. Calidad del conocimiento: ejemplos y errores

**Lo mejor** es teoría clásica bien destilada, a menudo de fuentes chinas que nosotros no leemos:
- **mc-development** (Yang Ruhuai, Schoenberg, Li Jiti):
  - el criterio para separar desarrollar de amontonar es «si el oyente reconoce de dónde viene» (§2);
  - en el recorte progresivo, «el fragmento se vuelve a recortar, cada vez más corto» (§3.5);
  - para correspondencia, «溯型»: se conserva el ritmo y cambian los intervalos; para empuje, la secuencia (§5.1);
  - la extensión va antes de la cadencia; el complemento, después (§5.3).
- **mc-counterpoint**: si las dos líneas llevan el mismo ritmo, «se oirán como una» (§3). Las cimas van escalonadas y nunca sincopan las dos a la vez (§5.4).
- **mc-modulation** (Huang Huwei): sin la **nota característica**, el oyente no sabe que se ha modulado (§5.1). Trae la modulación monódica y el acorde colchón con su escala de anuncio.
- **mc-harmony**, referencia §7 (Schoenberg): un presupuesto de secundarias, «dos seguidas se oyen como modulación», y la dim7 como «panacea poco artística».
- **mc-orchestration** (Adler y Yang Liqing):
  - «antes del color nuevo, coloca un silencio» (ref. §3.1);
  - la cuerda Sol del chelo es la menos penetrante (ref. §2.2.2);
  - el *crescendo* puede hacerse por calidad de sonido y no por número de instrumentos (yang-tutti §2.1).
- **mc-texture-layering** (Howard & Angus): «lo grave tapa lo agudo», con un enmascaramiento asimétrico y la banda crítica más ancha en el grave. La fórmula ERB se ha comprobado: unos 46 Hz a 200 Hz.

**De manual o solo pop:**
- melodía y clímax: «más agudo, más largo, más fuerte» y el salto rellenado por grados;
- 122 progresiones por emoción, 50 modulaciones de Umegaki, la rearmonización en 9 pasos;
- tablas de batería, notas fantasma, presets de sintetizador y cadenas de efectos.

**Errores encontrados:**
- **mc-melody**, referencia §5: pone como ejemplo la tónica sobre IIIm7, cuando do no es nota de mi–sol–si–re.
- **mc-harmony**, referencia §7.2: lee mal a Schoenberg. Dice «no hay secundaria sobre IV en mayor», y V7/IV es la más común; la propia skill la usa.
- **mc-modulation**, §2: cuenta el homónimo menor entre los seis tonos vecinos, contra su propia tabla de §2.1 y contra Sposobin.
- **mc-progressions** y **mc-modulation** dan dos versiones distintas del Canon.
- **mc-style-cinematic**: sitúa el *crescendo* de *Wozzeck* en la «escena 3».
- **mc-style-latin**: dice que la clave es «la tecla del piano».
- **mc-texture-layering**: llama apagado al oboe.
- **mc-sound-design**: llama «sonido diferencial» a la fundamental ausente.
- Numeraciones rotas: jazz salta de §3.4 a §3.9; hay dos §4.3 en el pop chino; arrangement-arch no tiene §5 en su referencia.

**Una regla dañina para nosotros** (mc-rhythm-groove §2.2): el bajo pone la fundamental en el tiempo fuerte de cada cambio. Es la receta de nuestro defecto n.º 5, el bajo en rejilla.

## 4. Prueba realizada (en su terreno)

**Encargo inventado:** un instrumental de *city pop* de unos 1:45 para saxo alto, Rhodes y bajo *fretless*, sin voz ni batería, entregado en ABC, MIDI y MusicXML. Se eligió *city pop* porque es el estilo de su ejemplo resuelto.

Seguí sus skills como ellas piden, en este orden:
1. `mc-workflow`: S0 `intent`, con la regla de la idea única y las dos referencias, diciendo qué se toma de cada una.
2. `mc-style-citypop-rnb`.
3. `mc-development`: S2a `material` y operación por sección.
4. `mc-melody`, `mc-form` y `mc-harmony`: S2b, con cifrado doble y al menos un acorde fuera del tono.
5. `mc-arrangement-arch`, `mc-texture-layering` y `mc-orchestration`: S3, curva de energía con bajada, sustracción, salida temprana y gancho.
6. `mc-mix-intent`: S4.
7. Las 20 comprobaciones del §3.0 y dos exenciones con motivo (sin batería, sin Suno).
8. `mc-render-compile` y `mc-symbolic-score`: S5, ABC escrito a mano.
9. Verificación del §8: music21, compases = Σ `bars`, letras = cifrado de la hoja.
10. Render mínimo: FluidSynth con GeneralUser.
11. `mc-ai-tell-audit`: S7.

**Lo que salió**, en `tools/externos/mcs-salida/prueba-propia/`:

| Fichero | Qué es |
|---|---|
| `ARR-SPEC.yaml` | La hoja completa, con `checks.self_audit` (las 20) y `exemptions` |
| `ultima-linea.abc` | La partitura en ABC: 41 compases y 3 voces (saxo, Rhodes y bajo), escrita por mí siguiendo la hoja |
| `ultima-linea-intercalado.abc` | La misma, con las voces intercaladas `[V:n]` por secciones (ver problemas) |
| `verificacion.txt` | Resultado del §8: 41 = 4+8+6+8+4+8+3; 45 acordes iguales a la hoja |
| `ultima-linea.mid`, `.musicxml`, `.mp3` | Exportados con music21. El MIDI lleva el bajo adelantado 12 ms (`push_pull`); el MP3 dura 1:45 |
| `notas.json` | Altura MIDI, inicio y duración (en negras) por instrumento |
| `ultima-linea.ly` y sus PNG | Conversión a nuestro LilyPond con `herramientas/notas_a_ly.py`, como prueba de la receta |
| `ultima-linea-abc2ly.ly` y su PDF | Conversión con el `abc2ly` de LilyPond, como prueba de la receta |
| `auditoria-ai-tell.txt` | Auditoría de los 14 rasgos |

**La salida final de sus skills es una hoja de especificación.** Las notas concretas solo existen si el agente las escribe en ABC (o en MusicXML o MIDI) en la fase S5. Las skills dicen **qué decidir** sobre la forma, el arreglo y la producción. **No dicen cómo escribir las notas**: el bajo, los *voicings*, la figura del acompañamiento y la melodía nota a nota los puse yo con conocimiento general. Por tanto, cualquier comparación con nosotros es **«Claude + sus skills escribiendo notas»**.

**Resultado de su auditoría:**
- Grado de cumplimiento: unos 85. Todo, salvo la curva de energía, que nadie traduce a velocidad ni a CC11.
- 1 rasgo de IA: el #7, dinámica plana.

Lo importante es lo que **no ve**. Con nuestros criterios, la pieza tiene:
- el Rhodes con la **misma figura 3+3+2 en 35 de 41 compases** (nuestro defecto n.º 7, plantilla);
- un **bajo con el mismo patrón** en todos los compases (n.º 5, bajo en rejilla);
- un motivo escalonado en A1 (roza el n.º 13, escalera).

**Las 20 comprobaciones y los 14 rasgos se pasan igual, porque miran la hoja y la producción, no las notas.** Ninguna de sus 29 skills tiene una comprobación sobre las notas escritas, salvo contar compases y comparar el cifrado.

**Problemas técnicos encontrados en la prueba:**
1. **music21 no entiende las voces ABC intercaladas `[V:n]`.** Las funde en una sola parte de 123 compases. Hay que escribir cada voz en un bloque: `V:1` y toda su música, luego `V:2`… Tampoco lee `name="..."` del `V:`. La skill dice que su dialecto pasa por music21 «sin avisos», pero su dialecto es de una o dos voces.
2. **La comprobación cruzada letras ↔ grados no puede delegarse en music21.** `romanNumeralFromChord` etiqueta A7sus4 como ii7 4/2 y Gm6 como ii°6/5♭3. Hace falta una tabla propia de raíz → grado.
3. **La curva de energía no se lleva sola a la dinámica.** Hay que escribir los matices en el ABC (`!p!`, `!f!`) o mapear la energía a velocidad o CC11 en el script.
4. **En `notas_a_ly.py` (MIDI → nuestro .ly) la ortografía falla.** En re mayor escribe si♭ como la♯, do como si♯ y fa como mi♯ (c. 14), y parte los valores en ligaduras de fusa (`a8.~ a16.~ a32~ a16`). Las alturas y las duraciones sí son correctas. `abc2ly` (viene con LilyPond 2.24.4) conserva la ortografía (`bes`, `c''`) y compila, aunque no da nuestro formato.

## 5. Receta: un vals para violín y piano con sus skills

Encargo de ejemplo: «Vals para violín y piano, la menor, 3/4, ♩ = 144, 40–48 compases, A (16) – B (16, en do mayor) – A′ (16)».

### 5.1 Qué skills cargar y en qué orden

| Paso | Skill | Qué deja | Ajustes obligados para nuestro encargo |
|---|---|---|---|
| S0 | `mc-workflow` §1 y plantilla | `intent`: idea única, dos referencias (p. ej., Chaikovski op. 39 n.º 8 para la figura del vals; Chopin op. 69/2 para la melodía), situación del oyente, arco emocional con un giro | `style_layer: none`: no hay estilo L3 de vals ni romántico |
| S1 | `mc-form` + `mc-arrangement-arch` §4 | `meta` (`key: "A minor"`, `meter: "3/4"`, `tempo: 144`, `target_duration` de unos 60 s) y `form` | **Exención de la #3** (el encargo fija 16+16+16, múltiplos de 8) y de la #20 (sus nombres de sección son pop: A, B y A′ se escriben `Verse`, `Bridge` y `Verse`, con la letra en el `id`) |
| S2a | **`mc-development`** (obligatorio antes de rellenar) | `material.motif` y su `motif_abc` (1–2 compases de 3/4); `development`: A = new (afirmación), B = new, A′ = recap+vary | La #18 pide que `new` no pase de la mitad. Con B en contraste, conviene que B derive (`fragment+vary`). Para cada operación, su criterio del §3 |
| S2b | `mc-melody`, `mc-harmony` (sobre todo la ref. §7, Schoenberg), `mc-modulation` §3.2, §5.1 y §3.5, `mc-counterpoint` §3 y §5.4 | `form[].harmony` y `harmony_letters`; modulación a do mayor con acorde pivote, nota característica (si♮ y fa♮ frente a sol♯) y regreso planificado; segunda línea (el bajo de la mano izquierda) complementaria en al menos 2 de 4 ejes | Ignorar sus límites de salto y la colocación del clímax (pop). Ninguna skill trata el 3/4 ni el vals: la figura bajo–acorde–acorde y su variación las pone el agente |
| S3 | `mc-arrangement-arch`, `mc-texture-layering` §3–5, `mc-orchestration` (ref. §2 cuerda y keyboard-harp §3 piano) | `roster`: violín (GM 41), piano m.d. y m.i. (GM 1); `energy_curve` con bajada en B; una sustracción (p. ej., B con el piano sin bajo los 4 primeros compases); gancho del piano; `depth_map` | El violín debe ganar en al menos 2 de las 4 claves de primer plano; el piano no sube por encima de él |
| S4 | `mc-mix-intent` (opcional) | `mood`, `width_map`, `dynamics.notes` | No aplica a nuestra cadena (sala y mezcla propias) |
| S5 | `mc-render-compile` §3 (paso 6) + **`mc-symbolic-score`** | El ABC completo: es aquí donde se escriben las notas | Ver 5.2 |
| S5′ | `mc-symbolic-score` §8 | Verificación: sintaxis, Σ `bars` = compases, letras = grados | Con el script de 5.3 |
| S7 | `mc-ai-tell-audit` | Rasgos 1–9 (los de la voz no aplican) | Después, **nuestras** comprobaciones (`analizar.py`), que sí miran las notas |

### 5.2 Formato de salida

**ABC**, porque es lo más fiel a su diseño:
- `motif_abc` y `arrangement_hook.abc` ya están en ABC;
- llaman al ABC «la lengua materna del modelo» y la única entrada que YuE2 ejecuta;
- de un solo emisor salen MusicXML y MIDI.

Con estas reglas, aprendidas en la prueba:

```
X:1
T:Vals en la menor
M:3/4
L:1/8
Q:1/4=144
K:Am
V:1 clef=treble name="violin"
% A (16 c.)
... 16 compases, cada uno de 6 corcheas ...
% B (16 c., do mayor)
[K:C] ...
% A' (16 c.)
[K:Am] ...
V:2 clef=treble name="piano-der"
...
V:3 clef=bass name="piano-izq"
...
```

- Las voces van **en bloques**, no intercaladas.
- Las alteraciones de la sección B, con cambio de armadura en línea (`[K:C]`), y las accidentales escritas en cada compás.
- Los matices, en el ABC (`!p!`, `!mf!`, `!<(!`). Si no, la curva de energía no llega a las notas.
- Los cifrados `"Am"`, `"E7/G#"`, entre comillas, no suenan. Sirven para comprobar contra `harmony_letters`.
- MusicXML sería la segunda opción, la única que lleva arcos y articulaciones según su §6, pero un LLM lo escribe peor a mano. MIDI pierde la ortografía.

### 5.3 De su ABC a nuestro LilyPond

1. **Alturas, inicios y duraciones por instrumento.**
   - Comando: `tools/externos/mcs-venv/Scripts/python.exe -I tools/externos/mcs-scripts/verificar_abc.py <abc> <ARR-SPEC.yaml> <dir>`.
   - Parsea con music21, comprueba los compases y el cifrado, y escribe `notas.json` con `{parte: [[midi, inicio_en_negras, duración_en_negras], …]}`, más el MIDI y el MusicXML.
   - En el vals hay que ajustar dos cosas: la tabla de raíz → grado (en lugar de music21) y la anacrusa, si la hay. music21 la trata como compás incompleto, y `notas_a_ly.py` tiene el campo `anacrusa`.
2. **Conversión a nuestro formato** (`\fixed`, un compás por línea con `% c. N`, pentagramas `violin`, `piano-der` y `piano-izq`).
   - Comando: `python herramientas/notas_a_ly.py notas-ly.json -o vals.ly`, con `{"plantilla": "violin-piano", "tonalidad": "la menor", "compas": "3/4", "tempo": 144, "partes": {"violin": …, "piano-der": …, "piano-izq": …}}`.
   - **Antes hay que corregir su ortografía**: deletrear por la armadura de cada sección y por el contexto del acorde, o aceptar los nombres de nota del ABC en lugar del número MIDI. En este vals saldrían mal el si♭ de una napolitana y cualquier do♮ o fa♮ escritos sobre la armadura de la menor.
   - Alternativa que conserva la ortografía: `abc2ly` (de LilyPond) y después reformatear a nuestra plantilla. Es más trabajo de formato y menos de ortografía.
3. **Nuestras compuertas**: `python build.py obras/…/vals.ly --sin-audio` y `analizar.py` con el plan traducido de la hoja (cifrado y secciones). A partir de aquí, la obra se juzga como cualquier otra nuestra: crítico, J2 y el examen fijo.

## 6. Comparación con nuestras references

| Tema | Ellas | Nosotros | Mejor |
|---|---|---|---|
| Proceso y compuertas | S0–S7; 20 comprobaciones a ojo; exenciones con motivo; tabla de límites; propiedad en fusión | F0–F11, `plan.toml` y `validar_plan.py`; canon de 119 reglas con escala; analizador | **Nosotros**: automatizado y calibrado con el corpus. Ellas, en la disciplina de la **exención escrita** y en la propiedad por eje |
| Comprobación de las notas | Ninguna, salvo contar compases y comparar el cifrado | `analizar.py` (paralelas, sensible, 7.ª, bajo, plantilla, piano que tapa…), umbrales P10 de maestros | **Nosotros**, de lejos |
| Melodía (salto y clímax) | Saltos rellenados; clímax a 2/3–3/4, «más agudo, más largo, más fuerte» | `mel.salto` medido en 38 pares; `clim.sitio` por carácter (mediana del 52 % en lo lento); «no corona con todo a la vez» | **Nosotros**: lo suyo es la receta del pastiche según nuestros datos |
| Fuerza del final de frase | **Escala de apertura de 8 grados** (nota, acorde, tiempo) | `cad.jerarquia` a escala de obra; `mel.miembros` sin graduar | **Ellas**, a escala de frase |
| Armonía funcional y cadencias | Pop; Schoenberg en la referencia | Aldwell–Schachter, Caplin, regla de la octava, esquemas | **Nosotros**; de ellas, los **límites de Schoenberg a las secundarias** |
| Modulación | Escala de anuncio, 4 pasos, nota característica, modulación monódica, regreso | `armonia.md` §5: 4 métodos y confirmación; `arm.regiones` | **Ellas**, en el oficio de la costura |
| Dúo melodía–bajo y conducción | Especies; «≤ 2 terceras paralelas» | `dos-voces.md`: bandas medidas en 168 maestros; conducción automatizada | **Nosotros** |
| Segunda línea (contracanto, voz interior) | 4 ejes, cimas escalonadas, síncopas alternas, entradas escalonadas; heterofonía rítmica (cinematic) | `mel.contracanto`, `piano.voz-escritura`, 4 técnicas de voz interior leídas en partituras reales | **Ellas** en la receta, **nosotros** en la medida |
| Desarrollo motívico | 10 operaciones con criterio; recorte progresivo; liquidación; 溯型 frente a secuencia; extensión frente a complemento; variación | `melodia-y-motivo.md` §8 (una línea por técnica); `tema.potencial` (ρ +0,73); P8 «ritmo fijo, altura móvil» | **Ellas**, en la finura de los criterios; nosotros, en los datos |
| Repetición y regreso | «El estribillo cambia en cada vuelta» (regla #16); 3+1 de rock; diferencia declarada | `rep.regreso`: melodía literal y cambio de una capa (el bajo cambia en el 75 %, 2,35 capas) | **Nosotros**. Su #16 contradice nuestro corpus (el tema vuelve literal en el 71 %) |
| Contraste de B | 6 ejes con al menos 2; **invertir el rasgo del arranque**; «movimiento distinto, mismo carácter = continuidad» | Matriz de contraste, `forma.b-contraste`, `b-pie-rapido`, `b-lento` | **Nosotros** en la medida; **ellas** en la receta de diseño |
| Fraseo irregular | Múltiplos de 8 rotos una vez (pop); taxonomía de extensiones y solapamientos | `forma.asimetria` medida; 7 recursos en `forma.md` §7 | **Nosotros**; de ellas, la taxonomía |
| Coda y liquidación | Cómo: fragmentos cada vez más cortos | `coda.sin-novedades` (solo qué no hacer) | **Ellas** |
| Textura y planos | 3 planos; protagonista en al menos 2 de 4 claves; el fondo cambia menos | `piano.registro`, `tex.figura` medido (lento, 4 compases por figura) | Complementario. Su «en lo lento, cambiar más el timbre» (Yang) contradice nuestro dato |
| Enmascaramiento | Asimétrico hacia arriba, banda crítica, 100–200 ms | `FRANJA` simétrica de ±3 semitonos, que no separa (Dvořák llega al 82 %) | **Ellas**, en el modelo |
| Idiomatismo de cuerda | Arcos, pizz. ↔ arco, sordina en *f*, cuerda Sol, disposición hueca | Armónicos por cuerda, segundos por ligadura, dobles cuerdas verificadas | **Nosotros** en lo medible; ellas aportan 5–6 datos |
| Relevo y costura entre secciones | Solape o corte, silencio antes del color, el que recibe no más débil; relevo dentro de la frase | `piano.portador` (que el tema pase); ninguna técnica de relevo | **Ellas** |
| Curva global y sustracción | Energía que baja (62/62) y sustracción declarada | `tex.curva` (hipótesis), `clim.*` | **Ellas**, en hacerlo declarable y comprobable |
| Estilo y modelos | Tabla de trasplante con un criterio; propiedad por dimensión en una fusión | `estilos/`, `adn/` con recetas en el cifrado del plan, medidas esperables y «firmas que no copiar» | **Nosotros** en lo operativo; **ellas** en el trasplante y la propiedad por eje |
| Sonido | Foco por sección; enmascaramiento temporal; afinación expresiva; profundidad por grupo | Intérprete por forma, microtiempo con fuentes, sala por convolución, SWAM | **Nosotros**; de ellas, 3 ideas |
| Validación de reglas | Nivel según acierto (IC 95 %), `unusable_here`, sospechar del criterio, verdad manual | P10 de maestros, solidez S/H/P, banda maestro–menor–LLM, jueces, examen fijo | **Nosotros** en discriminación; ellas en la tabla k/n por regla |

## 7. Propuestas de adopción, por prioridad

Todas entran como **[H]** y pasan el **examen fijo** antes de ser regla (CLAUDE.md, revisión experta).

Las ideas se reescriben con nuestras palabras y llevan atribución en el campo `fuente` de `reglas.toml`, del tipo: «idea de music-composition-skills (MIT), `mc-development` §3.5, que sigue a Schoenberg, *Fundamentals*». Nada de copiar sus citas de libros: el NOTICE las excluye del MIT.

| # | Qué | Dónde está en su repo | Qué defecto nuestro ataca | Dónde entra | Coste | Riesgo |
|---|---|---|---|---|---|---|
| **1** | **Liquidación progresiva**: recorte en cadena (cada fragmento sale del anterior y es más corto), liquidación de Schoenberg junto a la cadencia, acortar lo repetido, coda con fragmentos cada vez más cortos | `mc-development` §3.5, §4.4 y §5.4; ref. §2.3; `mc-rhythm-groove` §7 | n.º 15 (la coda repite en vez de liquidar), n.º 20 (el clímax dura un tiempo: el recorte acumula durante compases) | `melodia-y-motivo.md` §8; `obra-completa.md` §10; aviso nuevo en `analisis_oficio.py` («≥ 3 células idénticas seguidas sin acortarse») | 2 h de texto y 4–5 h del aviso calibrado con las codas del corpus | Bajo; tolerar los pedales cadenciales repetidos, que son de maestro |
| **2** | **Oficio de la costura**: relevo con solape de 1–2 notas o con silencio de al menos un pulso; el que recibe no más débil; una voz que no cambia tapa la junta; relevo **dentro** de la frase. En la modulación: escala de anuncio (V < V7 < viiø7 < sexta aumentada), 4 pasos, **nota característica** antes de la cadencia que confirma, **modulación monódica** (el violonchelo solo como puente) | `mc-orchestration` §3.6, §4.2 y ref. §3.1; yang-tutti §3.3; `mc-style-cinematic` §4.3; `mc-modulation` §3.2, §3.5 y §5.1 | n.º 26 (transiciones bruscas; hoy nada lo comprueba), n.º 25 (el plan promete una modulación que las notas no tienen) | `piano.md` §6 (apartado «Relevo») y regla `piano.relevo`; `armonia.md` §5 (5.º método y nota característica); aviso: cambio de portador sin silencio ni solape; en cada región del plan, la nota característica antes de la cadencia | 5–8 h | Bajo; quitar ♭II7 e IV/V, que son jazz |
| **3** | **Reglas de la segunda línea**: cimas escalonadas respecto a la melodía; síncopas alternas (si una liga, la otra ataca); entradas desfasadas; al menos 2 de 4 ejes complementarios. Más la **heterofonía rítmica**: el piano que dobla lleva otro detalle rítmico y deja huecos donde la melodía baja | `mc-counterpoint` §3, §5.4 y §9; `mc-style-cinematic` §4.4; `mc-style-jpop` §3.3 | n.º 8 (el piano dobla al solista), el B lento sin segunda línea, `piano.voz-escritura` | `melodia-y-motivo.md` §9; `conduccion-voces.md` §4; `piano.md` §8; opcional, un aviso de coincidencia de cimas y de ataques solista–m.d. | 2 h de texto y unas 5 h del aviso | Medio. `dos-voces.md` enseña que la regla de manual delata al pastiche: el «≥ 2 de 4» hay que calibrarlo antes |
| **4** | **Escala de apertura del final de frase**, adaptada a CAP, CAI, SC y CR: nota final 1̂ / 3̂–5̂ / 2̂–7̂; acorde I / vi u otro / V; llegada en tiempo fuerte o débil. Frases interiores abiertas o semiabiertas; cierres de sección 1–4; solo la final 1 | `mc-melody` ref. §5 (con el error de IIIm7 corregido) | n.º 11 (forma cuadrada, cadencias plenas cada pocos compases), la mitad «por frase» de `cad.jerarquia` | `obra-completa.md` §8, `armonia.md` §3; aviso en `validar_plan.py` sobre las cadencias del plan y después en `analizar.py` desde las notas | 7–8 h con la calibración | Bajo-medio |
| **5** | **Retoques idiomáticos baratos**: tiempo o arco arriba antes del pizz.; acordes en pizz. arpegiados por defecto; sordina también en *f*; cuerda Sol del chelo poco penetrante bajo un piano en *f* (subir a Re o La); *crescendo* por calidad (el chelo pasa a la cuerda La); piano con una corda para el *pp*, sostenuto para el pedal grave y `senza Ped.` explícito; disposición hueca con el chelo en el registro de tenor | `mc-orchestration` ref. §2.1, §2.2.2 y §2.3.6; keyboard-harp §3.3; yang-tutti §2.1 | n.º 28 (idiomatismo de cuerda), n.º 8 | `cuerdas.md` §3 y §6; `piano.md` §4 y §6 | 1–2 h | Bajo (solo partitura: ni el SF2 ni SWAM hacen una corda) |
| 6 | **Enmascaramiento asimétrico y prueba del protagonista**: pesar más el piano **por debajo** del solista dentro de una banda crítica que se ensancha en el grave (más aún bajo las cuerdas Do y Sol del chelo y en *f*); el solista gana en al menos 2 de las 3 claves medibles (agudo, cambio, sonoridad); el fondo cambia menos que el frente | `mc-texture-layering` §3–§5, ref. §1.2, §4.1 y §7 | n.º 8; la `FRANJA` simétrica, que no separa maestros de los nuestros | `herramientas/analisis_piano.py`; `reglas.toml` (`piano.registro`, `tex.planos`) | 6–8 h | Medio: puede no discriminar tampoco; en ese caso, solo diagnóstico |
| 7 | **Límites de Schoenberg a las secundarias**: unas 3–4 cada 10–15 acordes; dos mayores seguidas fuera de una secuencia declarada = modulación; equilibrar el lado de la dominante y el de la subdominante; dim7 como «panacea» | `mc-harmony` ref. §7.2–7.3 | n.º 14 (catálogo); `arm.regiones` | `armonia.md` §4; la `cifra` de `arm.color`; `anticliches.md`; un recuento en el analizador | 4–5 h | Eximir el círculo de quintas con V7/x declarado; calibrar con Dvořák y Schubert |
| 8 | **溯型 frente a secuencia**: conservar el ritmo del miembro y mover libremente intervalos y dirección, con los finales en correspondencia, como alternativa a la escalera; la secuencia, para continuación y subida, con el último eslabón ajustado | `mc-development` §5.1; ref. §1.3 | n.º 13 (escalera), n.º 16 (tic rítmico) | `reglas.toml` (`mel.secuencia`: lectura errónea y alternativa); `melodia-y-motivo.md` §8 | 1–2 h | Bajo; encaja con P8 «ritmo fijo, altura móvil» |
| 9 | **Extensión, complemento y solapamiento**: extensión interna antes de la cadencia, tras cadencia rota, compacta, o prefijo; complemento tras la cadencia (afianzar, disipar, sostener); la figura de la sección nueva entra 1–2 compases antes que su tema | `mc-development` §3.3, §5.3 y §5.4; ref. §2.1 y §7 | n.º 11, n.º 26 | `forma.md` §5 y §7; asimetría declarada con un tipo de lista cerrada en el plan, que `validar_plan.py` pueda exigir | 2–3 h | Bajo |
| 10 | **Receta del contraste de B**: invertir el rasgo más característico del arranque de A (anacrusa ↔ tético, nota repetida ↔ salto, registro estrecho ↔ amplio); el contraste más legible es grupo corto frente a largo | `mc-form` ref. §1.1–1.2 y §4; `mc-rhythm-groove` §7 | n.º 10 (B no contrasta) | `composicion-global.md` §5 (matriz); `forma.md` §9 | 1–2 h | Bajo, si B sigue derivando de A (`tema.germinal`) |
| 11 | **Sustracción y diferencia declaradas en el plan**: columna de densidad por sección que no sea siempre creciente; al menos un evento de sustracción con compás y motivo; en cada regreso, un campo «qué difiere» | `mc-arrangement-arch` §1, §2.2, §3.3 y §11; `mc-style-rock-band` §6.3–6.6 | n.º 10, n.º 20, n.º 12 (regreso calcado); da comprobación a `tex.curva` | `plan.toml` modelo; `validar_plan.py`; `composicion-global.md` §5 | 3–4 h | Burocracia: contrastarlo con la densidad medida en las notas |
| 12 | **Propiedad por eje cuando se combinan estilo, ADN y modelo**: `[estilo]` en `plan.toml` con una base, una capa y un dueño por eje (armonía, cadencias, forma, bajo, textura del piano, melodía), más una nota de costura; y una **tabla de trasplante** con un criterio en cada ficha `adn/` | `mc-workflow` §2.4; `mc-style-hiphop` §8; trasplante de `mc-style-cinematic` §2 | n.º 14; el «estilo medio que no es nadie» de `adn/README.md` | `plan.toml`, `validar_plan.py`, SKILL F1; `adn/*.md` (§ nueva) | Medio (24 fichas, delegable) | Burocracia: obligatorio solo cuando hay capa |
| 13 | **Sonido**: (a) **foco por sección**: ganancia de la cuerda por tramo según el campo `melodia` del plan, con rampas de 1–2 s; (b) **enmascaramiento temporal**: sonoridad del piano y de la cola de sala en los 200 ms antes de cada entrada del solista; (c) **afinación expresiva**: sensible y cima +5–10 cents, solo en textura clara | `mc-mix-intent` §3.3, §4.3 y §5; `mc-vocal-direction` §4 | El protagonista que no cambia cuando la melodía pasa al piano; entradas tapadas (n.º 8); «organillo» | `herramientas/mezcla.py`, `medir_sonido.py`, `interpretar.py` | 4–6 h cada una | Bombeo; desafinar contra el piano temperado: probar con kit A/B |
| 14 | **Tabla de corroboración por regla**: `acierto_maestros = "k/n"`, `acierto_nuestras` y `evidencia = ok|no_medible` en `reglas.toml`, recalculados en cada versión del canon; un acierto bajo hace sospechar primero del criterio | `mc-case-studies` §4–5; `mc-arrangement-arch` (IC 95 %) | El riesgo de reglas aprendidas de una sola obra (revisión experta) | `reglas.toml` y un script en `herramientas/` | 6–8 h | Bajo |

Aparte, para la receta de la §5: si se van a importar obras de otros sistemas, hay que corregir la **ortografía** de `herramientas/notas_a_ly.py` (deletrear por armadura y contexto, o aceptar nombres de nota) y su partición de valores en ligaduras de fusa.

## 8. Lo que NO conviene adoptar

- **La hoja de especificación como sustituto de escribir notas**, y sus 20 comprobaciones y 14 rasgos como control de calidad. Miran la producción y la hoja, no las notas: la prueba pasó con plantilla, bajo en rejilla y escalera.
- **Reglas que contradicen nuestros datos de corpus:**
  - saltos rellenados por grados y clímax «más agudo, más largo, más fuerte» (`mc-melody` §3 y §7.4);
  - «el estribillo cambia en cada vuelta» y quitar repeticiones (regla #16, `mc-melody` §8.2);
  - «el bajo pone la fundamental en el tiempo fuerte» y «el bajo salta mejor que por grados» (`mc-rhythm-groove` §2.2, `mc-rhythm-section` §7.2);
  - «en lo lento, cambiar más el timbre» (Yang, contra `tex.figura`);
  - «la secuencia nunca en la presentación», tomado en literal (contra Caplin y `forma.md` §2);
  - «proceso, no regreso» (`mc-form` ref. §5.1, contra `arm.regiones`).
- **El vocabulario pop y de jazz:**
  - las 122 progresiones por emoción y la rearmonización en 9 pasos;
  - tensiones 9/11/13, tritono, *sus*/*add9*, F/G;
  - las 50 modulaciones de Umegaki y el medio tono final;
  - bucles de 4 acordes y armonía no funcional como norma.
  Todo esto lleva a nuestros defectos n.º 14 (catálogo) y `rep.inmediata`.
- **Las especies en literal** («≤ 2 terceras paralelas», estilo coral) y los catálogos de canon. Nuestras bandas del maestro los superan: el contrario sistemático da 44 % frente al 30 % del maestro.
- **Las cifras de Cambridge-MT** (59/59 entradas, 8 % en la apertura, 22–38 instrumentos): cuentan pistas de multipista y no tienen sentido para un dúo. Tampoco su evidencia de *city pop* (circular).
- **Método de DAW** («llenar en 20 s y esculpir», densidad máxima): lo contrario de «dúo primero y particella».
- **Lo de motores, voz y producción**: Suno, YuE2, ARR-SPEC tal cual, *prompts*, notas fantasma, cuantización, presets, cadenas de efectos, segundas voces, prueba del altavoz del móvil, *Dilla time*, clave, *comping*, *power chords*.
- **Sus errores**: el homónimo como tono vecino, «no hay secundaria sobre IV», la tónica sobre IIIm7. No deben entrar ni como cita.

## 9. Conclusión

Como **sistema de composición**, no nos supera: no escribe notas, no las comprueba, y su conocimiento musical es mayoritariamente pop.

Como **cantera**, sí tiene valor en cuatro sitios:
- `mc-development`: liquidación, 溯型, extensión y complemento;
- `mc-counterpoint`: la segunda línea;
- `mc-orchestration` y `mc-texture-layering`: relevo, enmascaramiento e idiomatismo;
- `mc-modulation`: la costura y la nota característica.

Además, cuatro rasgos de método: exención escrita, propiedad por eje, tabla de trasplante y corroboración k/n.

Las propuestas 1, 2 y 5 son baratas y atacan defectos del inventario que hoy nadie comprueba (n.º 15, 20, 26 y 28).
