# Ejemplos resueltos de los dos lados (para el evaluador compuesto v2)

Complementan los cinco de `docs/calibracion-discriminacion/exp3/ejemplos-resueltos.md`, que solo enseñan contra
la imitación de LLM («atrévete a repetir, gana la cima por grados»). Estos enseñan **dónde está la calidad de una
pieza llana**: en la relación entre las capas, no en el número de sucesos.

Las partituras en texto están en `docs/investigacion/sencillez-justa/textos/<id>.md` (completas) y `<id>.red.md`
(melodía y bajo). Las notas van en nombres españoles con su octava (do4 = do central), en la tonalidad original.

**Obras apartadas** (no usarlas como prueba del evaluador v2): Schubert D 899 n.º 1 (y su pastiche AC07),
Schumann op. 124 n.º 16 y Kuhlau op. 20 n.º 1, II (par P07), Schumann op. 68 n.º 1 y Burgmüller op. 100 n.º 1
(P01), Mozart K. 379, tema, y Laub op. 7 (P05).

## Primero: la regla que corrigen

Repetir, sostener y no rellenar es del maestro **frente al LLM**. Frente a un compositor humano menor que repite
todavía más, la pregunta es otra: **¿cada capa es una línea con dirección, o una de ellas está clavada mientras otra
se agita?** El menor suele tener la superficie activa (figuración, adornos, cromatismo de bordadura, modulación) y la
estructura quieta (un acorde por compás, el bajo en la fundamental o en pedal). El maestro llano, al revés: la
superficie quieta y la estructura activa.

## Par SJ1 (do menor, 4/4; maestro frente a LLM): el original es Schubert, D 899 n.º 1, c. 1–8

- **El maestro deja sola la melodía.** Tras el sol en octavas del c. 1, los c. 2–4 son la melodía sin acompañar
  (re5 re5 re5 · mi♭5 re5 do5 · si4 la4 si4 do5). La respuesta (c. 5–8) se armoniza sobre un pedal de sol.
- **El LLM la armoniza toda.** Pone dos acordes por compás desde el c. 1, con un arpegio en el bajo que cambia cada
  dos pulsos (do – sol – mi♭ – la♭ – fa…).
- **Qué enseña.** El maestro elige cuándo no hay armonía. Más acordes no es más riqueza: la del LLM es la mitad
  de la banda que sobra (medida `estructura`: el pastiche cambia de bajo y de acorde más que el maestro en 21 de
  29 pares).

## Par SJ2 (mi♭ mayor, 6/8; maestro llano frente a menor): el original es Schumann, op. 124 n.º 16

- **Una sola caída.** La melodía toca sol5 en el segundo pulso y baja por grados una décima en ocho compases
  (sol fa mi♭ · re do · si♭ · la♭ sol · fa · mi♭). El menor (Kuhlau) gira alrededor de do5 con notas repetidas y pone
  sus cimas en adornos de anacrusa.
- **El bajo es una línea.** Mi♭ re · do si♭ · la♭ **la♮** · si♭ (c. 5–8): baja por grados y sube cromático a la
  dominante. El bajo del menor repite do3 seis veces y luego hace un pedal de cuatro compases.
- **El cromatismo pertenece a una línea.** El mi♮ del canto (c. 6) sube a fa y el la♮ del bajo (c. 7) a si♭. Los
  cromatismos de Kuhlau son bordaduras (sol♯, c. 4) y una escala cromática de adorno (c. 15).
- **La repetición se desvía en la primera nota.** En c. 13, bajo la misma melodía, el bajo pone re♭ en vez de re y
  la frase cierra en la tónica. Kuhlau repite el c. 1 tal cual en el c. 13.
- **Trampa.** Kuhlau tiene «más armonía» a primera vista (séptima disminuida, escala cromática). Es color sobre una
  estructura quieta.

## Par SJ3 (do mayor, 4/4; maestro llano frente a menor): el original es Schumann, op. 68 n.º 1, c. 1–8

- **Dos voces en décimas.** El canto baja mi5 re5 do5 si4 y la voz de abajo de la m. i. (do4 fa4 mi4 do4, con el sol4
  intercalado como pedal) va en décimas y en contrario. El menor (Burgmüller, «La candeur») pone un acorde de redonda
  por compás bajo una figura de corcheas que se repite tal cual.
- **La cima se gana.** Los arranques de c. 5–7 suben por terceras: re5 → fa5 → la5. Burgmüller gasta su cima, do6, en
  el c. 2, y la repite.
- **La célula se reserva.** Las corcheas de Schumann solo aparecen en las cadencias (c. 2, 4, 8); el resto son negras.
  En Burgmüller, todo son corcheas.
- **Qué enseña.** Contrafáctico E2: invertir la subida de los arranques (la5 → fa5 → re5) divide a los jueces; en
  Burgmüller, reservar el do6 y ganarlo en c. 7 hace que los dos jueces prefieran la versión corregida.

## Par SJ4 (sol mayor, 2/4, violín y piano; maestro llano frente a menor): el original es Mozart, K. 379, tema

- **El bajo hace la armonía.** Sol fa♯ · mi re · do … do♯ · re (c. 1–4), en décimas con el canto (si la · sol fa♯ · mi):
  de una escala de cinco notas salen I–V6–vi–I6/4–IV–V/V. El menor (Laub) pone un bajo por compás en la fundamental
  y el mismo tresillo durante 24 compases.
- **El registro nuevo se guarda.** El violín no pasa de re5 en la primera parte; la5 llega en la segunda (c. 10) con un
  salto de octava a la apoyatura, en secuencia. Laub llega a la5 en el c. 6 y vuelve a él dos veces.
- **Trampa.** Laub modula al relativo menor, pone mi♯ y si♯ y una secuencia cromática: «más expresivo» en el papel. Con
  el bajo de Mozart pasado a fundamentales (contrafáctico E1), los dos jueces prefieren el original con confianza 4: el
  juez sí ve el bajo como línea cuando la comparación no le ofrece sucesos.

## Cómo usarlos

- No premies los sucesos (modulación, cromatismo, séptima disminuida, cima alta) por sí mismos: pregunta **de qué
  línea forman parte**.
- Lee el bajo como una melodía: ¿tiene dirección y meta, o da la fundamental de cada compás?
- Pregunta qué capa se mueve cuando la melodía se repite o se sostiene, y cuál está quieta cuando la superficie se agita.
- La sencillez del maestro es **la superficie** quieta. La del menor es **la estructura** quieta.
