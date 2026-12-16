# Proceso: vals con music-skill («Vals de la marioneta»)

Sistema: music-skill 0.16.0, misma configuración (doctor: PASS). Carpeta de trabajo: `tools/externos/music-skill-salida/examen/vals/`.
Vals nuevo, compuesto desde cero (no se reutilizó el de la prueba del analista).

## Resultado
- Violín (`iowa_strings 0:40`) y piano Steinway (`vcsl 0:0`, dos partes). La menor, 3/4, negra = 144, **48 compases**:
  A c. 1-16 (período, hemiolia cadencial c. 14-15), B c. 17-32 en do mayor (pedal de do, acordes quebrados en
  corcheas, secuencia de quintas c. 25-30, escala del «trineo» y pedal de mi c. 31-32), A' c. 33-48 (antecedente
  como A, consecuente nuevo: salto de décima a Fa6 sobre la napolitana Si bemol en c. 44, hemiolia c. 45-46, cierre).
- Render final: −18,0 LUFS, pico −3,3 dBTP, LRA 8,5 LU, `TECHNICAL_PASS_AUDITION_PENDING`.

## Pasos
Los mismos 10 pasos que en lento-chelo: brief.md; `words` (sled, puppet, snore, glue, taxi, slither, maple, suitcase,
pelican, shoulder, bamboo, lattice → un titiritero dormido y su marioneta que baila sola), que decidió la forma, la
apoyatura cromática Re#-Mi, la hemiolia («el hombro»), la secuencia («la celosía»), la cima («el pelícano») y los
acordes secos del vals («el bambú»); `start` con violín y mano izquierda; plan y armonía; review_a; mano derecha con
`voice_lead` bajo el violín (techos una 3.ª menor bajo su nota más grave de cada compás); `expression.apply`,
legato por fundido 100 ms, portamento 60 ms, curva de dinámica en modo take; sala compartida (c80 +3); rondas; render;
`clean` (0,49 GB).

## Revisión: qué preguntó y qué cambié
| Revisión | Preguntas | Respuesta |
|---|---|---|
| review_a | `highpass:piano_izq`; `plan:a2` (el violín no es más agudo en A' que en B: mediana Mi5 en las dos); `plan.unwritten:piano_der` | paso alto 18 Hz; el plan se cambió antes de r1 y se explicó (el ascenso es de la cima, no de la sección); mano derecha escrita |
| review_b | `sections_alike:a+b`; `stiffness:piano_der` (100 % en bloque); `plan:b` (B no más suave que A: 59 y 59) | B más suave (violín y piano); en A' la voz superior de la derecha se sostiene en blanca sobre los tiempos 2-3 mientras las de abajo atacan |
| review_c | ninguna | — |
| r1 | 0 preguntas; análisis: aviso de brillo (−1,2 dB/oct; +3 a +4 dB entre 2 y 8 kHz frente a la referencia «orchestral»), violín en A con percentil 10 −1,4 dB | r2: estante −3 dB desde 2,5 kHz en el violín; mano derecha −1 dB |
| r2 | 0 preguntas; `compare`: solo los dos cambios de mezcla; el estante bajó el violín 1,07 dB en conjunto | r3: violín +1 dB |
| r3 | 0 preguntas; violín en A +5,2 dB; sin aviso de brillo (−1,3 dB/oct) | explicado y aceptado en decisions.md |

Rondas de render: **3** (r1, r2, r3) + final; 3 revisiones de partitura.

## Tiempo
~5 min de reloj (18:13–18:18), renders de ~20 s.

## Problemas y notas
- Dinámicas por frase desde el plan de velocidades: mp (c. 1), p (c. 17), mp (c. 25), mf (c. 31), mp (c. 33),
  mf (c. 41), f (c. 44), mp (c. 47).
- La interpretación por defecto no tiene perfil de vals (ni 1.º apoyado ni 2.º anticipado), como ya vio el analista.
- Los acordes «secos» (gate 0,55) son interpretación: en el .ly salen como negras sin staccato.
