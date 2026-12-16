# Método: melodía y bajo a la vez, como contrapunto de dos voces

*Borrador de referencia (15-12-2026), estudio `docs/investigacion/bajo-como-linea.md`. Todavía no está en la
skill. Las bandas salen de los 168 maestros del corpus (`datos/anatomia-resumen.json`): el **objetivo** es su
p25–p75, y el **suelo** y el **techo**, su p10 y su p90. El maestro está en medio: el menor humano se queda
por un lado y el pastiche de LLM, por el otro.*

## La idea

No se cifra primero para sacar el bajo después. Se escribe primero un **dúo**: la melodía y el bajo, nota
contra nota en el **pulso estructural** (medio compás en 4/4 y 2/2; un compás en 3/4, 6/8 y 3/2). La armonía
se **lee** en el dúo, como en el partimento: el bajo y su grado deciden el acorde (la regla de la octava). Solo
después se escriben las voces interiores y la figuración.

## Paso 1. El plan del bajo en cada frase (antes de las notas)

Para cada frase de 4 compases (o su equivalente), decide tres cosas y escríbelas en una línea:
1. **De dónde sale y adónde llega.**
   - Sale de 1, de 3 (I6) o de un pedal de 1.
   - El antecedente llega a 5 (semicadencia), por grado: 4–5, ♯4–5 o ♭6–5.
   - El consecuente llega a 1 por 4–5–1, 2–5–1 (ii6) o 1–5–1 con el 6/4 cadencial.
   - El 5 se toma como mucho **una vez por período con cromatismo** (♯4 o ♭6). El pastiche lo hace en el 22 % de
     sus cadencias y el maestro en el 8 %.
2. **Qué tipo de línea es.** Uno por frase, y que cambie de una frase a la siguiente:

   | Tipo | Bajo (grados) | Melodía típica encima | Ejemplo del corpus |
   |---|---|---|---|
   | pedal (quiescenza) | 1 tenido 1,5–4 compases | se mueve; la armonía cambia encima | Händel HWV 370/1, c. 1–2 |
   | bajada por grados (romanesca por grados, regla de la octava que baja, lamento) | 1–7–6–5(–4–3–2–1) | notas tenidas que forman retardos, o 10.as y 6.as alternas | Bach BWV 1017/1, c. 1–4; Dvořák op. 75/1, c. 1–6 |
   | Prinner | 4–3–2–1 | 6–5–4–3, en 10.as | — |
   | subida por grados (regla de la octava que sube, Do-Re-Mi) | 1–2–3–4–5 o 1–7–1 | contraria, o 10.as | Bach BWV 1017/1, c. 41–44 |
   | terceras que bajan | 1–6–4–(2)–5 | tenida: movimiento oblicuo | Schubert D 899/3, c. 1–4 |
   | secuencia (Monte 4–5 \| 5–6; Fonte ii–I \| i–V en menor) | por modelo y copia | la misma célula, transportada | — |
   | cromática | 1–♯7–♮7–6–♭6–5 (o por semitonos) | quieta | Chopin op. 28/4 |
3. **Dónde está su punto más grave.** El ámbito por período va de 9 a 17 semitonos. El del menor es de 8,5:
   demasiado estrecho. Lo normal es llegar a la nota más grave en la cadencia, no al principio.

## Paso 2. El dúo en el pulso estructural (nota contra nota)

Escribe una nota de melodía (la estructural: la del tiempo, o la resolución de su apoyatura) y una de bajo en
cada pulso estructural. Comprueba:

| Medida (pulso estructural) | Suelo | Objetivo | Techo | El menor | El pastiche |
|---|---:|---:|---:|---:|---:|
| bajo que repite nota (`e_repite`) | 0,05 | 0,10–0,35 | 0,50 | 0,30 | **0,07** |
| bajo por grado, de los cambios (`e_grado`) | 0,10 | 0,20–0,45 | 0,60 | 0,34 | 0,38 |
| 3.as, 6.as y 10.as (`e_imperfecta`) | 0,15 | 0,25–0,45 | 0,57 | 0,40 | 0,33 |
| 8.as y 5.as (`e_perfecta`) | — | 0,25–0,50 | 0,62 | 0,35 | 0,39 |
| movimiento contrario (`e_contrario`) | 0,10 | 0,20–0,43 | 0,53 | 0,30 | **0,44** |
| movimiento oblicuo (`e_oblicuo`) | 0,07 | 0,16–0,46 | 0,64 | 0,30 | **0,16** |

Reglas (Fux, y Aldwell y Schachter para las voces externas):
- Sin 5.as ni 8.as paralelas, y sin directas con salto en la melodía.
- Las 8.as y 5.as, sobre todo al empezar y en la cadencia.
- **Disonancia en el pulso estructural solo como retardo preparado** (4–3, 7–6, 9–8 arriba; 2–3 en el bajo):
  la melodía tiene la nota y el bajo baja por grado debajo (la cuarta especie de Fux). Así se hace la cadena de
  retardos de BWV 1017.
- **El contrario no es la regla por defecto.** El maestro usa tanto el oblicuo y el directo como el contrario.
  El LLM aplica el «prefiere el movimiento contrario» del manual, y es su rasgo.
- **Una de cada tres o cuatro veces, que una voz se quede mientras la otra se mueve.** La melodía tenida sobre un
  bajo que baja, o el bajo tenido bajo una melodía que se mueve.
- Las 10.as paralelas, en tiradas de 2–4 notas, y después rompe con un contrario o un oblicuo.
- Tras un salto de 4.ª o más en el bajo, vuelve por grado en dirección contraria, salvo el 5–1 de la cadencia.

## Paso 3. La armonía, leída en el dúo

Cada nota del bajo con su grado da el acorde, como en la regla de la octava (Fenaroli, en la versión de
Open Music Theory):
- 1 y 5: 5/3;
- 3 y 6 (si baja): 6;
- 2: 6/4/3 si sube y 6 si baja;
- 4: 6/5 si sube y 4/2 si baja;
- 7: 6/5.

La melodía decide entre los acordes que caben. El bajo tenido o repetido con la armonía que cambia encima
(pedal, nota común) es el caso del maestro: no le pongas un bajo nuevo a cada acorde.
- **Si la melodía repite, el bajo repite.** Rearmonizar es una decisión, no lo normal.
- Que la nota de la melodía no esté siempre en el acorde de debajo (retardos y apoyaturas sobre el bajo).

## Paso 4. El bajo en el pulso (la disminución)

Rellena el dúo con el ritmo del bajo. Bandas en el pulso:

| Medida (pulso) | Suelo | Objetivo | Techo | El menor | El pastiche |
|---|---:|---:|---:|---:|---:|
| repite la nota del pulso anterior (`b_repite`) | 0,05 | 0,16–0,48 | 0,60 | 0,39 | **0,13** |
| cambia de clase de altura (`b_cambia_pc`) | 0,31 | 0,47–0,77 | 0,89 | 0,56 | **0,83** |
| por grado, de los cambios (`iv_grado`) | 0,10 | 0,24–0,48 | 0,60 | 0,31 | 0,26 |
| saltos de tritono, 6.ª, 7.ª o compuestos (`iv_otro`) | — | 0,05–0,15 | 0,23 | 0,07 | **0,19** |
| movimiento directo con la melodía (`m_directo`) | 0,12 | 0,16–0,35 | 0,47 | **0,20** | 0,32 |
| oblicuo con la melodía (`m_oblicuo`) | 0,14 | 0,25–0,53 | 0,68 | **0,50** | 0,31 |
| 8.as y 5.as con la melodía (`v_perfecta`) | — | 0,24–0,41 | 0,58 | 0,36 | 0,41 |

- **La figura del bajo vuelve.** Si el bajo tiene ritmo propio (corcheas, bajo de marcha, nota repetida), usa
  una sola figura por bloque y repítela. No cambies de figura cada compás (`motivo_propio`: el maestro, 0,52; el
  pastiche, 0,20; nuestras obras, 0,12).
- **Sin bajo de Alberti como bajo.** La nota grave del Alberti es el bajo, y esa nota tiene que hacer una línea.

## Paso 5. Pedales: con medida

- Como mucho **un pedal por cada 8 compases** (techo, p90: 1 cada 8). Dura 1,5–4 compases, con la armonía que
  cambia encima.
- En 1 al empezar o en la coda; en 5 antes de una vuelta o de la cadencia. El menor pone un pedal de tónica en el
  primer compás de cada frase, y ese es su defecto.
- El pastiche no hace ninguno (14 de 15 pares) y ese es el suyo.

## Paso 6. Lista de comprobación del dúo

- [ ] Cada frase tiene su línea de plan (salida, meta, tipo, punto grave), y el tipo cambia entre frases.
- [ ] Las seis medidas estructurales y las siete del pulso están dentro de suelo–techo; las que salen del
      objetivo se justifican.
- [ ] El dúo, solo, se canta: el bajo tiene una dirección que se puede decir con una frase («baja una octava
      en cuatro compases»; «se queda en 1 y luego sube a 5 por grados»).
- [ ] Hay al menos un retardo preparado o una nota tenida sobre un bajo que se mueve.
- [ ] La cadencia del antecedente y la del consecuente se preparan distinto.

## Fuentes

Ver `bajo-como-linea.md` §1 y `teoria/fuentes.md`.

## Lo que falta (tras la prueba del 15-12-2026)

- **La quietud se justifica en la textura.** Cuando el bajo se queda (pedal, nota repetida, bajo que calla), otra capa se
  mueve: una voz interior por grados, la figura o un contracanto. Sin esa capa, el dúo del maestro también pierde ante el
  juez (§3 del informe).
- **Las bandas no sustituyen a la conducción.** Antes de contar medidas, revisa las 5.as y 8.as entre el bajo y cada voz, y
  las falsas relaciones con la sensible de la melodía.
- **No lo valides con el juez LLM sin la pregunta de capas**: premia el bajo que se mueve.
