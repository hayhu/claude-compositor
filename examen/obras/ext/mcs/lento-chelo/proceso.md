# Proceso: lento-chelo con music-composition-skills

**Encargo:** Lento cantabile para violonchelo y piano, en re menor, 6/8, negra con puntillo = 50.

**Resultado:** «Romanza en re menor», de 42 compases (1:41), en `mcs-lento-chelo.ly`.

## Skills cargadas, en orden

1. `mc-workflow` (SKILL, ARR-SPEC.template.yaml y ARR-SPEC.schema.md), para la tabla S0–S7 y las 20 comprobaciones.
2. `mc-form` (SKILL y reference), para la ternaria, los seis elementos de contraste y las cinco formas de recapitulación.
3. `mc-development` (SKILL): el material, las diez operaciones y el «entrar en corte, salir por un rodeo».
4. `mc-melody` (SKILL y reference §5, sobre la escala de cierres).
5. `mc-harmony` (SKILL y reference §7, Schoenberg).
6. `mc-modulation` (SKILL y reference §2.8–2.10): la técnica 05 (relativo) y la vuelta planificada.
7. `mc-counterpoint` (SKILL).
8. `mc-arrangement-arch` (SKILL).
9. `mc-texture-layering` (SKILL).
10. `mc-orchestration` (SKILL, reference §2.1–2.3 de cuerda y reference-keyboard-harp §3 de piano).
11. `mc-symbolic-score` (SKILL y reference §1); de `mc-render-compile`, la §3, y de `mc-progressions`, la §3.
12. `mc-ai-tell-audit` (SKILL), para S7.

Las skills se leyeron enteras antes de componer. Los cuerpos están en chino.

## Fases

| Fase | Qué se hizo |
|---|---|
| S0 | Intención en una frase, dos referentes con lo que se toma de cada uno, situación de escucha y arco con giro. Los referentes son la *Élégie* de Fauré y una romanza o nocturno de Chaikovski. |
| S1 | Forma: Intro 2 + A 16 + B 12 (fa mayor) + A2 8 + Outro 4 = 42. A2 es una recapitulación dinámica y reducida. |
| S2a | El motivo en ABC: larga-media-corta, con subida de 4.ª y suspiro. Operaciones por sección: exposición + repetición con variación; contraste por inversión rítmica + secuencia + fragmento; recapitulación dinámica + contrapunto; aumentación. |
| S2b | Armonía con doble notación, grados y letras. En A, la napolitana, V7/iv, V7/V y una cadencia rota con V en estado fundamental. En B, F7/Eb, Bbm7 (mixtura) y D7. La modulación usa la técnica 05: C7 = bVII de re = V de fa. La vuelta va por IV de fa = bVI de re → ii–V. |
| S3 | Reparto de papeles, mapa de profundidad y presupuesto de espectro. Curva de energía 2-3-7-4-2, dos sustracciones y un gancho del piano en los huecos de fin de frase (c. 10, 18, 30 y 38; la última vez, cambiado). |
| S4 | No aplica: la obra es instrumental. |
| S5 | ABC completo, con tres voces en bloques y matices `!p!` a `!f!`. Las 20 comprobaciones están en `checks.self_audit` y las exenciones (7, 10, 11, 13 y 20) en `checks.exemptions`. |
| S6 | `verificar_abc_ext.py` produce `notas.json`, MIDI y MusicXML. Después, `notas_a_ly.py` y `partitura_texto.py`. |
| S7 | `auditoria-ai-tell.txt`: un rasgo, el n.º 8 (todo en la rejilla), que es estructural de la ruta simbólica. |

## Comprobaciones y resultados

Las 20 comprobaciones de la hoja salen OK, con cinco exenciones razonadas. La salida temprana de un instrumento no cabe en un dúo, así que la hace un papel: el arpegio se retira y la derecha calla. Los nombres pop se usan forzados: A = Verse y B = Bridge.

La verificación da **0 fallos**:
- 42 compases, que suman lo mismo que `form`;
- todos los compases miden 6/8;
- los 71 cifrados coinciden en letra y sitio;
- las letras coinciden con los grados;
- el violonchelo va de re3 a re5.

`partitura_texto.py` compila y da 42 compases, dentro de 36–44.

## Qué se revisó

- **Contrapunto.** En B, el violonchelo entra a contratiempo y la mano derecha latía también a contratiempo. `mc-counterpoint` pide no sincopar las dos líneas a la vez, así que la derecha pasó a negra-corchea en el pulso.
- **Melodía**, revisada antes de escribir con los criterios de `mc-melody`:
  - c. 14→15: do#4 → fa4 era una 4.ª disminuida; el c. 15 pasó a empezar en re4.
  - El ámbito se dejó en 2 octavas (re3–re5): la cima, re5, va en el c. 28 (0,67 de la obra) y no en mi5.

## Problemas

- **Voces en ABC.** music21 solo separa voces con identificador numérico: con `V:cello` o `V:piano-der`, las fundía en una sola parte de 126 compases. Se usó `V:1`, `V:2`, `V:3` con `name=`, y el script lee las voces por orden.
- **Dos fallos de music21 al leer ABC.** No aplica los cambios de armadura en línea (`[K:F]`) y no mantiene una alteración en el resto del compás. Se escribió cada alteración en su nota.
- **Script de verificación.** `verificar_abc.py` está fijado a la prueba anterior (re mayor, 4/4, saxo, Rhodes y bajo). Se generalizó en `tools/externos/mcs-scripts/verificar_abc_ext.py`: tonalidad, compás, partes y matices llevados a `notas.json`.
- **Grafía del conversor.** `notas_a_ly.py` deletrea por número MIDI: en el c. 24 sale sol#/do# en vez de lab/reb (Bbm7). Suena igual; se lee peor.
- **Lo que no se lleva.** Ni el pedal del piano ni el rubato ni las articulaciones pasan a la partitura.
- **Escucha.** Claude no oye: la obra se revisó leyendo.

## Tiempo

- Lectura de las skills: la mayor parte, antes de componer.
- Composición, verificación y conversión: unos 22 min (18:02–18:24).
