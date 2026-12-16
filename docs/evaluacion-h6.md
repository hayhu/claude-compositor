# H6: evaluación a ciegas

> Objetivo (diseño, §hitos): «3 o 4 piezas con skill frente a la línea base, escuchadas por ti
> a ciegas. Tus notas mejoran; lo que falle alimenta reglas nuevas».

## Método

1. **Dos obras nuevas en modo autónomo** (`compositor`, F0–F10 sin pausas), para que el usuario
   no las oiga antes de la prueba. Encargo abierto, decidido con las semillas:
   - **«El camino alto»**, lamento en re menor → re mayor, 6/8, violín y piano, 48 compases.
   - **«En vela»**, romanza en la menor, 3/4, violín y piano, 50 compases. Es pareja exacta de
     lb02 (violín, la menor, 3/4).
2. **Kit a ciegas** con `herramientas/evaluacion_ciegas.py montar h6 …`, con cinco piezas:
   - lb01 y lb02 (línea base H0, sin skill);
   - «Primera luz» (obra 1, ya escuchada por el usuario: se espera que la reconozca, y el
     cuestionario lo pregunta);
   - las dos obras nuevas.

   Para cada pieza, el kit compila, normaliza el volumen (`loudnorm` a −18 LUFS) y quita los
   metadatos. Las piezas quedan como `pieza-A.mp3`…`pieza-E.mp3`, en orden aleatorio. La clave
   queda codificada en `docs/evaluacion-h6/clave.b64`, para no verla sin querer.
3. **El usuario escucha y rellena** `docs/evaluacion-h6/cuestionario.md`:
   - las 5 preguntas de `escucha.md` (1–5);
   - «¿línea base o skill?» y «¿la reconoces?»;
   - el momento favorito y el más flojo.
4. `evaluacion_ciegas.py revelar h6` calcula:
   - la media por pieza y por grupo;
   - la diferencia skill − línea base;
   - los aciertos al adivinar el grupo.

   Las lecciones van a `memoria/` (F11).

## Lo que la crítica encontró y ahora es regla

| Hallazgo | Dónde | Regla nueva |
|---|---|---|
| 8.as paralelas entre el violín y el bajo en el salto del motivo: el bajo salta raíz → 5.ª en el mismo pulso. El analizador no las veía porque su bajo «con pedal» mantenía la raíz todo el compás | «El camino alto», c. 3, 6, 8 (crítica 1) | `analisis_musical.linea_bajo`: si la nota grave duró al menos un pulso, ya terminó y entra otra en un pulso, sola o en octava, el bajo se mueve de verdad. Un acorde (el «pa» de un vals) o un arpegio de notas cortas no cuentan. Prueba: `herramientas/pruebas/bajo-que-se-mueve.ly` |
| Con esa regla, 5.as reales en la plantilla `violonchelo-piano` (c. 1→2: Mi3/La2 → Re3/Sol1) | plantilla | Corregida (violonchelo `d2( f4 a)`) |
| Once errores de oficio repetibles: clímax, descarga, 6.ª alemana, 7.as ausentes, escalera mecánica, cita involuntaria… | críticas de las dos obras | `memoria/errores-frecuentes.md`, sección H6 |

## Crítica de las obras nuevas

| Obra | Ronda 1 | Ronda 2 | Cambios principales |
|---|---|---|---|
| «El camino alto» | 3,1 | 3,5 (compuerta) | 8.as del motivo; cima nueva en Mi♭6 con subida y bajada cantadas; 6.ª hacia una apoyatura (c. 8); coda liquidada |
| «En vela» | 3,1 | 3,25 (no llega; dos rondas hechas, se entrega así) | Al6 → Cad64 → V; cima sostenida y descarga; hemiolia y disminución en la retransición; violín que contesta en A2; final sin la célula de *Para Elisa*; tras la ronda 2, el c. 31 sin la oscilación Mi–Re♯ (que la propia ronda 1 había creado) y la ruptura de B con otro ritmo y otra textura |

## Resultados de la escucha (13-12-2026)

El usuario respondió con palabras («no soy músico; considéralo con mucha cautela»). La
conversión a la escala 1–5 es del compositor: `docs/evaluacion-h6/cuestionario.md` guarda las
dos cosas. Detalle en `docs/evaluacion-h6/resultados.md`.

| Pieza | Obra | Grupo | Media de escucha | Crítico (última ronda) |
|---|---|---|---:|---:|
| C | «En vela» | skill | **4,0** | 3,25 |
| D | lb02 | línea base | 2,8 | — |
| A | «Primera luz» | skill | 2,6 | 3,5 |
| E | «El camino alto» | skill | 2,6 | 3,5 |
| B | lb01 | línea base | 2,0 | 2,0 (calibración H4) |

- **Skill frente a línea base:** 3,07 frente a 2,40 (**+0,67**). Las tres obras de la skill
  quedan por encima de lb01, pero solo una supera a lb02 (la canción breve de 1:17).
- **Grupo adivinado:** 5 de 5. Las obras de la skill se distinguen de oído.
- **«Primera luz», ya escuchada antes, no fue reconocida.** El tema no se recuerda: es un dato
  de memorabilidad.
- **El crítico y el oyente no coinciden en las obras nuevas.** Su favorita es la que el
  crítico puntuó más bajo, y las dos que el crítico aprobó (3,5) se quedan en 2,6. El crítico
  penaliza lo «genérico» y lo que suena conocido (memorabilidad, originalidad), y el oyente lo
  premia. La rúbrica no mide «cantable / parece una canción» ni lo claro de las transiciones.
  Con un solo oyente y cinco piezas no basta para recalibrar, pero es la señal más clara de H6.

## Lo que la escucha alimenta

| Señal del oyente | Dónde | Destino |
|---|---|---|
| Prefiere lo cantable y familiar; le gusta el piano cantando | C, A | `memoria/perfil-gusto.md` |
| Cambios de sección que no se entienden | A, E (c. 21) | `memoria/perfil-gusto.md`; propuesta de regla en `forma.md` (transiciones preparadas) |
| El clímax «agudo y bajar», repetido entre obras | C, E | `memoria/perfil-gusto.md`; propuesta en `enganche.md` (variar el tipo de clímax) |
| El final abierto suena a «no supo terminar» | C | `memoria/perfil-gusto.md`; propuesta en `forma.md` (cierre audible) |
| 2:55 se hace larga; ~2:10 no | A | `memoria/perfil-gusto.md` |
| El crítico y el oyente divergen | todas | propuesta: que la rúbrica del crítico valore lo cantable y la claridad de las transiciones, y que «suena conocido» no penalice si no es una cita |

Las propuestas para las referencias y la rúbrica quedan pendientes de la aprobación del usuario
(SKILL.md, F11.3).
