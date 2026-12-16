# Proceso: vals con music-composition-skills

**Encargo:** Tempo di valse para violín y piano, en la menor, 3/4, negra = 144.

**Resultado:** «Vals en la menor», de 46 compases (0:58), en `mcs-vals.ly`.

## Skills cargadas, en orden

Son las mismas que en lento-chelo, leídas enteras al empezar. Para este encargo se releyeron las secciones que tocaban:

1. `mc-workflow` (S0–S7 y las 20 comprobaciones).
2. `mc-form`: el contraste de B y la recapitulación reducida.
3. `mc-development`.
4. `mc-melody`: la escala de cierres y los saltos con impulso y caída.
5. `mc-harmony`: la cadencia rota y el reparto de dominantes secundarias.
6. `mc-modulation`: la técnica 05 y la nota común como voz superior.
7. `mc-counterpoint`.
8. `mc-arrangement-arch`: el gancho, las sustracciones y que la segunda vuelta no sea copia.
9. `mc-texture-layering`.
10. `mc-orchestration`: las cuerdas del violín y el piano.
11. `mc-symbolic-score`.
12. `mc-ai-tell-audit`.

## Fases

| Fase | Qué se hizo |
|---|---|
| S0 | Intención: «un vals que se inclina». Referentes: Chopin op. 34/2 (la apoyatura sobre la nota larga y el vals en el registro medio) y Chaikovski op. 51/6 (la sección central más baja y la hemiolia). |
| S1 | A 16 + B 16 (do mayor) + A2 10 + Outro 4 = 46. A2 es dinámica y reducida, con cadencia rota y extensión. |
| S2a | Motivo larga-corta mi5-re#5-mi5 con salto de 4.ª. B por inversión rítmica (corta-larga), con secuencia (c. 21-22 = c. 17-18). A2 sube el c. 2 una octava (mi5-mi6): la cima única, en c. 34 (0,74). |
| S2b | Armonía en grados y letras. En A, V7/V (B7). La entrada en do usa la técnica 05 (G7 = bVII7 = V de do). En B, C7 y Fm prestado. La vuelta va por nota común arriba (lab5 de Fm = sol#5 de E7), con E7 prolongado cuatro compases y hemiolia. |
| S3 | Curva 4-5-7-2. Sustracciones: la derecha calla siete compases en B y el violín calla en c. 32. Gancho: la escala de enlace del piano (c. 8, 24 y 32; la última vez, en octavas). |
| S5 | ABC con tres voces y matices. Comprobaciones en la hoja; exenciones 7, 10, 11, 13 y 20. |
| S6 | Verificación, `notas.json`, conversión y texto. |
| S7 | Auditoría: un rasgo, el n.º 8 (la rejilla). |

## Comprobaciones y resultados

**Primera verificación: 1 fallo.** La mano derecha tenía 49 compases en vez de 46: las escalas del gancho tenían 7 corcheas (c. 8, 24 y 32). Se corrigió a cuatro corcheas (do4-re#4, mi4-sol4, y en octavas).

**Segunda verificación: 0 fallos.**
- 46 compases en las tres partes;
- los 57 cifrados coinciden en letra y sitio;
- las letras coinciden con los grados;
- el violín va de mi4 a mi6.

`partitura_texto.py` da 46 compases, dentro de 40–48.

## Qué se revisó

- **Las escalas del gancho**, por la verificación (arriba).
- **La hemiolia de c. 29-30.** Estaba escrita con acordes ligados por encima de la barra, y music21 no lee ligaduras de acorde en ABC (ni `[..]-` ni `[^G-B-d-]`): la ligadura se perdía y el acorde se volvía a atacar. Se reescribió sin ligadura, con ataques cada dos partes y silencio en la parte 1 del c. 30, que cubre el violín.
- **El render MIDI de music21** fallaba con este ABC (una TimeSignature repetida en el conductor). El script escribe ahora el MIDI desde una copia de la partitura y, si falla, sigue: `notas.json` no depende de él.

## Problemas

- Los de la ruta, como en lento-chelo:
  - en ABC, voces numéricas y alteraciones nota a nota;
  - el conversor deletrea por número MIDI;
  - la salida está cuantizada.
- La segunda parte vienesa (adelantada) no se puede escribir.

## Tiempo

Unos 7 min (18:24–18:31), con las skills ya leídas.
