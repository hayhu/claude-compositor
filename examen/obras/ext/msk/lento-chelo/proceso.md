# Proceso: lento-chelo con music-skill («Romanza de la barcaza»)

Sistema: music-skill 0.16.0 (commit 3c62360), configuración `msrt-config/local-config.studio.json` (doctor: PASS).
Carpeta de trabajo: `tools/externos/music-skill-salida/examen/lento-chelo/` (brief.md, revisions.md, association.json, compose.py, song.json,
decisions.md, r2/, final/, r1_r2.mp3).

## Resultado
- Violonchelo (`cello_bigcat 0:42`) y piano Steinway (`vcsl 0:0`, dos partes). Re menor, 6/8, negra con puntillo = 50
  (negra = 75 en la skill), **40 compases**: A c. 1-16, B c. 17-28 en fa mayor (relativa), A' c. 29-40. Sin introducción.
- Cima en c. 26: Re5 (la nota más aguda, reservada) por salto de sexta sobre sexta aumentada alemana, bajo en Si bemol 0-1.
  Napolitana (Mi bemol/Sol) en c. 37 con «ra-ti» por el 6/4 cadencial; bajo de lamento cromático c. 9-14.
- Render final: −19,9 LUFS (el pico verdadero limitó la ganancia), pico −1,2 dBTP, LRA 6,5 LU, `TECHNICAL_PASS_AUDITION_PENDING`.

## Pasos (los 10 de su SKILL.md)
0. `studio.py doctor`: PASS.
1. `brief.md` y `revisions.md`; estilo `orchestral/romantic`; guías leídas: SKILL.md, piano-and-chamber, orchestration
   (expresión de la cuerda), climax-and-melody, harmony, arrangement, development-and-groove, style-map-orchestral
   (Romantic), schema-plan, schema-performance, compose-helpers, soundbank-measurements.
2. `studio.py words`: archway, pour, wasabi, slouch, skid, salt, mango, moose, pounce, barge, howl, grip → escena (una
   barcaza bajo un arco, un alce que aúlla, la lluvia) que decidió forma, armonía (pedal de re, lamento, sexta aumentada,
   napolitana), melodía (salto de sexta, finales que caen, retardos) y texturas (corcheas mecidas, semicorcheas de lluvia).
   Título desde el todo. Se guarda en `association` del proyecto.
3. `studio.py vocabulary` (semilla del título): sexta aumentada y napolitana elegidas. `studio.py start` con solo
   violonchelo y mano izquierda; plan (identidad, cima, compromisos por sección) y armonía con `song.harmony`;
   **review_a** antes de la mano derecha; luego la mano derecha voceada con `voicing.voice_lead` (contra el violonchelo
   y la izquierda).
4. `validate`: sin avisos.
5. `expression.apply(drift='time', keep=...)`; violonchelo con legato por fundido (130 ms), portamento 80 ms,
   cambio de arco cada 4 s y curva `performance.dynamics` (modo take) desde `phrasing.dynamics`; velocidades con
   `phrasing.sing` por frase. Interpretación por defecto v2 (director de tempo, pedal) activa.
6. `studio.py effects --role …`: sala compartida (hall, envío −14 dB, c80 +1, dynamics wide, −18 LUFS), paso altos;
   anotado en decisions.md.
7. Rondas: review_a…review_e (partitura) + r1 + r2 (render, análisis, comparación).
8. Escucha: no hay usuario en el bucle; queda el clip antes/después `r1_r2.mp3` en la carpeta de trabajo.
9. `render --output final` y `clean --keep final --keep r2 --remove` (0,77 GB borrados).

## Revisión: qué preguntó y qué cambié
| Revisión | Preguntas | Respuesta |
|---|---|---|
| review_a (melodía, bajo, armonía) | `highpass:piano_izq` (25 Hz quitaba 1,9 dB a Si bemol 0); `plan.unwritten:piano_der` | paso alto a 18 Hz; se escribió la mano derecha |
| review_b | `vertical` (11 choques de 2.ª/9.ª menor, casi todos chelo-mano derecha); `stiffness:piano_der` (99 % en bloque) | acordes de la derecha a corchea; sin acordes donde el piano contesta; en B, dos voces tenidas y la superior que se mueve |
| review_c, review_d | `vertical` (3, luego 2: apoyaturas del chelo contra Si bemol/Fa de la derecha); `stiffness` (92 %) | la derecha evita el unísono con el chelo y omite la nota a semitono de la suya |
| review_e | `stiffness:piano_der` | decisión en decisions.md: acordes de barcarola a contratiempo (idioma) |
| r1 | 0 preguntas; análisis: en B el chelo a +3,5 dB pero percentil 10 −0,8; balance −2,6 dB/oct; cola de 3,3 s en silencio | r2: acordes de B 6 puntos más suaves, estante −2 dB desde 5 kHz en el chelo, cola 3 s |
| r2 | 0 preguntas; `compare`: solo cambió lo previsto; chelo en B +3,7 dB | explicado en decisions.md (balance tonal = espectro del dúo; densidad de B menor por plan) |

Rondas de render: **2** (r1, r2) + render final; 5 revisiones de partitura.

## Tiempo
Lectura de la skill y sus guías (común a las tres obras): ~15 min. Esta obra: ~12 min de reloj (18:01–18:13), con
renders de ~29 s.

## Problemas y notas
- La receta funcionó tal cual. `notas_a_ly.py --help` falla en la consola cp1252 (carácter «→»): se ejecutó con
  `PYTHONIOENCODING=utf-8`.
- `extraer_notas.py` no escribe «unidad»: añadida a mano (`"unidad": "4."`) junto con las dinámicas, con un guion
  propio en el scratchpad (no en el repositorio). Dinámicas por frase desde el plan de velocidades:
  p (c. 1), mp (c. 17), mf (c. 25), f (c. 26), mf (c. 27), p (c. 29), pp (c. 39).
- El .ly no lleva ligaduras de expresión ni articulaciones (el JSON no las tiene).
- Su comprobación de `clean` borra también las carpetas review_*; los textos de sus preguntas quedan en este informe y
  en decisions.md.
