# Proceso: rapido-brillante con music-skill («Rondó de la cosecha»)

Sistema: music-skill 0.16.0, misma configuración (doctor: PASS). Carpeta de trabajo: `tools/externos/music-skill-salida/examen/rapido-brillante/`.

## Resultado
- Violín en dos partes por articulación, como pide su guía (arrangement.md: lo corto a un preset de spiccato, lo largo
  al sostenido, en partes separadas): `violin` = Iowa `iowa_strings 0:40` (notas tenidas y ligadas, legato) y
  `violin_spicc` = VSCO `vsco 1:40` (corcheas sueltas y cuerdas cruzadas); nunca suenan juntas y se juntan en el
  pentagrama `violin` al extraer (`--mapa violin_spicc=violin`). Piano Steinway (`vcsl 0:0`, dos partes).
- La mayor, 2/4, negra = 132, **48 compases**: estribillo c. 1-16 (período; «tirón» de corchea con puntillo y
  semicorchea, grupeto en la cadencia), copla c. 17-32 en fa# menor (canto grave en el violín; c. 25-28 el piano toma el
  tema y el violín cruza cuerdas en spiccato; pedal de dominante con escalas c. 29-32), vuelta c. 33-48 (bajo en
  octavas; el consecuente sube en arpegio a La6 sobre Fa mayor, VI bemol, c. 43, y cierra con arpegios).
- Render final: −18,0 LUFS, pico −2,2 dBTP, LRA 10,4 LU, `TECHNICAL_PASS_AUDITION_PENDING`.

## Pasos
Los 10 pasos de su SKILL.md: brief.md; `words` (chin, pickle, curl, tomato, mesh, nest, gravel, harvest, dumpling,
lukewarm, onion, tug → un día de cosecha), que decidió la forma, el tirón y el rizo de la melodía, las cuerdas cruzadas
(«malla», «grava»), el pedal («nido»), la mixtura de la cima («tomate») y las capas de la vuelta («cebolla»);
`start` con las dos partes del violín y la mano izquierda; plan y armonía; review_a; mano derecha con `voice_lead`;
`expression.apply`; legato por fundido 70 ms (línea rápida) y round robin en el spiccato; sala (c80 +5, figuras
rápidas); rondas; render; `clean`.

## Revisión: qué preguntó y qué cambié
| Revisión | Preguntas | Respuesta |
|---|---|---|
| review_a | `melody_durations:violin_spicc`; `parallels` (3 octavas violín-mano izquierda en la copla); `plan.unwritten:piano_der` | decisión (la parte de spiccato solo tiene lo corto, por diseño); figura de la izquierda en movimiento contrario; mano derecha escrita |
| review_b, review_c | `sections_alike:a+b` (densidad 12,2 frente a 12,9; velocidad media 66,9 frente a 68,7); `stiffness:piano_der` (100 %) | copla más suave al empezar; en la copla la derecha sostiene la voz grave y mueve la aguda; después, decisiones razonadas para las dos (la copla cambia por tonalidad, registro, textura y crescendo interno; acordes a contratiempo del Allegro como idioma) |
| r1 | 0 preguntas; análisis: aviso de brillo (−0,9 dB/oct), violín en B solo +3,0 dB sobre la izquierda; `melody_groups` propone bajar el spiccato 3,4 dB | r2: estante −3 dB desde 2,5 kHz y +1 dB en las dos partes del violín; corcheas de la izquierda en c. 17-24, 8 puntos más suaves; la sugerencia del spiccato, rechazada con razón (es la misma línea) |
| r2 | 0 preguntas; `compare`: solo lo previsto; violín en B +3,4 dB (mediana +5,5); sigue el aviso de brillo (−1,1 dB/oct) | frente a la referencia «orchestral», 4 y 8 kHz ya dentro de 1 dB; la diferencia está bajo 500 Hz (sin violonchelos ni contrabajos) y en 2 kHz: explicado y aceptado |

Rondas de render: **2** (r1, r2) + final; 3 revisiones de partitura.

## Tiempo
~6 min de reloj (18:18–18:24), renders de ~17 s.

## Problemas y notas
- El encargo pide «romántico temprano»: el mapa de estilos no tiene esa entrada; se usó `orchestral/romantic`.
- El staccato y el spiccato no llegan al .ly (el JSON no tiene articulaciones): las corcheas sueltas salen sin punto.
- Dinámicas por frase desde el plan de velocidades: mf (c. 1), p (c. 17), mp (c. 25), mf (c. 29), f (c. 33),
  ff (c. 43), f (c. 44).
- La sala y la grabación de los dos violines difieren (Iowa anecoico, VSCO en sala): con un solo envío de sala.
