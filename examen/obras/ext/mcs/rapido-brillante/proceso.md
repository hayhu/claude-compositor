# Proceso: rapido-brillante con music-composition-skills

**Encargo:** Allegro brillante para violín y piano, en la mayor, 2/4, negra = 132. Es la primera página de un rondó.

**Resultado:** «Rondó en la mayor», de 48 compases (0:44), en `mcs-rapido-brillante.ly`.

## Skills cargadas, en orden

Son las mismas que en los otros dos encargos, leídas enteras al empezar. Para este se releyeron las secciones que tocaban:

1. `mc-workflow`.
2. `mc-form`: el rondó y los elementos de contraste.
3. `mc-development`: la aumentación, la fragmentación y nada de secuencia en la exposición.
4. `mc-melody`: los saltos y la cima.
5. `mc-harmony`.
6. `mc-modulation`: el cojín V7 y la nota característica de la vuelta.
7. `mc-counterpoint`.
8. `mc-arrangement-arch`.
9. `mc-texture-layering`.
10. `mc-orchestration`: las cuerdas del violín, los cruces y el arpegio de cuatro cuerdas.
11. `mc-symbolic-score`.
12. `mc-ai-tell-audit`.

## Fases

| Fase | Qué se hizo |
|---|---|
| S0 | Intención: «un estribillo que salta como una pelota». Referentes: Weber y Hummel (estribillo en corcheas con piano a contratiempo, período de 8 + 8) y el finale de Mendelssohn op. 64 (cruces de cuerda y arpegio antes de la vuelta). |
| S1 | R1 16 + E1 12 (mi mayor) + T 4 (vuelta) + R2 16 = 48. El episodio del encargo son E1 + T, 16 compases. |
| S2a | Motivo mi-do#-la-do#-mi en corcheas. Exposición y repetición con variación: la cabeza va invertida en c. 9 y los c. 11-14 son cruces de cuerda. El episodio aumenta la cabeza (negras) y fragmenta. R2 es una recapitulación dinámica. |
| S2b | Grados y letras. En R1, V7/V. El cojín B7 (V de mi) va en c. 16. En E1, F#7. La vuelta pasa por el re natural (nota característica de la mayor) sobre E7. |
| S3 | Curva 5-4-8-7. Sustracciones: el Alberti se corta en c. 25 y el piano calla en c. 32. Gancho: cuatro semicorcheas que suben (c. 4, 24 y 36; la última vez, en octavas). Textura de R2 distinta de la de R1. |
| S5 | ABC con `L:1/16`, tres voces y matices de p a ff. Comprobaciones y exenciones (7, 10, 11, 13 y 20). |
| S6 | Verificación, `notas.json`, conversión y texto. |
| S7 | Auditoría: un rasgo, el n.º 8 (rejilla y sin articulación). |

## Comprobaciones y resultados

La verificación da **0 fallos** a la primera:
- 48 compases en las tres partes;
- los 55 cifrados coinciden en letra y sitio;
- las letras coinciden con los grados;
- el violín va de mi4 a mi6.

`partitura_texto.py` da 48 compases, dentro de 40–48 (en el límite).

## Qué se revisó

Antes de escribir, con `mc-melody` y `mc-development`:
- **Tres saltos.** Mi5 → re6 entre c. 4 y 5 (7.ª) pasó a fa#5. Re5 → mi4 entre c. 29 y 30 (7.ª) pasó a sol#4. Mi5 → la#5 en c. 22-23 (5.ª disminuida) pasó a sol#5.
- **El mínimo del violín.** Re#4 (c. 20) se quitó para no pasar de 2 octavas.
- **La repetición.** La cabeza del consecuente (c. 9-10) se varió para que la frase de c. 1-2 no sonara literal tres veces.

## Problemas

- **El staccato que pide el encargo no llega a la partitura.** Ni la lectura de ABC con music21 ni la conversión llevan articulaciones: queda escrito como corcheas.
- **Grafía.** El conversor deletrea por número MIDI (aquí apenas afecta).
- **Matices sobre silencio.** Los matices escritos sobre un silencio al principio de compás en la mano derecha no aparecen en el texto del conversor (c. 29).
- **Lo común a los tres encargos:** en ABC, voces numéricas y alteraciones nota a nota; salida cuantizada.

## Tiempo

Unos 5 min (18:31–18:36), con las skills ya leídas.
