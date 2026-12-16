# Investigación: Romanza «Tras la tormenta»

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca** se copian temas ni
> pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`: intercambio modal (iv y ♭VI en mayor; iv–I en los finales), apoyaturas y
  retardos en las voces superiores con cromatismo en las interiores, un solo clímax preparado por oleadas y seguido
  de un descenso a una coda íntima, diálogo real en el dúo (el tema pasa al piano), *dolce/espressivo/con anima*.
- Paquete `references/paquetes/lento.md` (entero) y plan modelo `artefactos/plan-lento.toml`.

## Obra real de andamio (`proc.andamio`)

- **Dvořák, *Cavatina* op. 75 n.º 1** (*Romantische Stücke*), violín y piano, si♭ mayor, 4/4
  (`repertorio/corpus/dvorak-op75-1.ly`, leída con `montar_ancla2.py ver` y `partitura_texto.py`). Mismo género
  (romanza lírica de violín y piano), mismo compás, mayor, y comprobado que no está en el examen (la misma función
  `en_examen` que usa `critico_g1.py`). No se toma ninguna nota.
- **Esqueleto** (80 c.):
  - A, c. 1–16 (8 + 8): tema en el violín, cadencia en la tónica en c. 15–16. Se repite entero en c. 17–32.
  - B, c. 33–44 (12): sale hacia sol menor y fa; c. 40–44, pedal de dominante (Fa1) con el **♭6 como bordadura del
    bajo** (Mi♭–Fa–Sol♭–Fa) y el violín en Sol♭5–Fa5 (el ♭6–5 del lamento): el pico de tensión, ~51 %.
  - A′, c. 45–52 (8): el consecuente del tema, melodía casi literal, y debajo **el bajo con notas de paso
    cromáticas en la segunda mitad de cada compás** (La3–La♭3, Sol3–Sol♭3, Fa3–Mi3) y un Do♯ de color en c. 49.
  - B y A′ se repiten literales (c. 53–72): repetición de signo.
  - Coda, c. 73–80 (8, 10 %): **♭VI (Sol♭) como color** sobre un bajo Re–Sol♭, V, y pedal de tónica.
- **Mapa de repeticiones**: A vuelve literal (repetición de signo, sin cambio debajo); dentro de A, la segunda frase
  (c. 9–14) repite la cabeza con **el bajo y el tenor una octava más arriba** (capa: registro); en A′ cambia el bajo
  (cromático); en la coda, el color ♭VI. Unidades: 8, 8, 12, 8, 8.
- **Su bajo**: c. 1–6, **bajada por grados de una nota por compás** (Si♭–La–Sol–Fa–Mi♭–Re) bajo notas largas del
  violín (3 tiempos): oblicuo en el pulso, 10.as y 6.as alternas. En B, pedal con la bordadura ♭6. En A′, la misma
  bajada con cromatismo de paso. Cuando el bajo se queda, se mueve la figura de la m.d. y un **tenor de la m.i.**
  que dobla el bajo a la 10.ª o la 8.ª (Si♭3–La3–Sol3–Fa3, c. 1–4).
- **Qué hace la m.d. cuando canta el violín**: nunca calla (`piano.md` §8: 0 % muda); una figura quebrada de
  corchea y semicorcheas cuya nota superior traza la armonía, por debajo del violín.
- **Qué tomamos y qué no**: la proporción de la canción (unidades de 8, B corto con pedal de dominante, A′ con otro
  bajo y coda con ♭VI); **no** la repetición de signo de A ni de B + A′ (el encargo pide 32–36 c.), ni la figura de
  semicorcheas, ni la bajada de una nota por compás (sería la plantilla de bajo).

## Rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Del bajo.** En el regreso, la misma melodía sobre un bajo **de otro tipo**: donde la exposición tenía pedal de tónica y subdominante, el regreso pone una **subida por grados** (Mi♭–Fa–Sol–La♭–La♮–Si♭) que tensa en contrario con la melodía, que se queda o baja; la armonía cambia solo porque cambia el bajo | Dvořák op. 75/1, A′ c. 45–48 (mismo canto, bajo cromático) | a″, c. 25–28 |
| 2 | **Pedal de dominante con el ♭6 como bordadura del bajo** (Si♭–Do♭–Si♭) y la cabeza del tema liquidada encima: la retransición oscura que pide el regreso | Dvořák op. 75/1, c. 40–44 (Fa–Sol♭–Fa) | final de b, c. 23–24 |
| 3 | **La nota de la figura de la m.d. que canta**: cuando el violín sostiene, la voz interior de la m.d. se mueve por grados (y lleva el semitono de color: Do→Do♭ del IV→iv); cuando el violín se mueve, se queda | Mozart K. 379, Adagio, c. 13–17 (cumbres de arpegio que resuelven); Chopin op. 27/2, c. 29 (semitono dentro de la figura) | a y a′ (en a′ la voz pasa a contracanto en los huecos) |
| 4 | **El tema de b en la m.d. del piano y el violín en contrapunto por debajo**, una línea propia que sube por grados *sul G* en contrario | Fauré, *Sicilienne* op. 78, c. 51–53; Schumann op. 28/2, B (la melodía sube a la voz superior de la m.d.) | b, c. 17–22 |
| 5 | **♭VI como color de la parte final** | Dvořák op. 75/1, coda c. 73–76 | aquí, en el clímax (c. 30), una sola vez: el color firma |

## Búsquedas adicionales

- No hacen falta: el encargo no pide un compositor ni una danza (`references/adn/` no aplica). Los temas reales del
  ancla se eligen en F5 (`repertorio/corpus-anclas.toml` y `corpus.toml`).

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - **bajo clavado en lo lento** (pedal sin línea, I–V): el pedal de a dura 1,5 c. como mucho y la voz interior se
    mueve encima;
  - **piano sin voz interior** (el Nocturno: muda en 39 de 64 c.): cada sección dice qué hace la m.d.;
  - **rearmonizar la repetición**: a′ repite el bloque de a con su bajo y su armonía; cambia solo la cadencia
    (y la textura de la m.d., porque melodía, bajo y armonía repiten);
  - **la sensible doblada** en los V/x y la **7.ª que no baja en la misma voz**; acordes de la m.d. que tocan al
    unísono la nota del violín;
  - **clímax en una nota inmóvil o a un semitono de lo ya oído**: la cima Do♭6 queda una 3.ª menor por encima del
    techo del tema (La♭5) y se gana por grados;
  - ***ff* antes de la cima**; **descarga en un compás**;
  - **escalera de compases iguales** hacia el clímax;
  - **gesto final que evoca una obra célebre**.
- De `memoria/perfil-gusto.md`:
  - los cambios bruscos de sección le pierden: la entrada de b se prepara (nota común, figura anticipada);
  - el clímax «agudo y luego bajar» ya le suena a fórmula: aquí la cima de registro se toca de paso, en tiempo
    débil, y lo que pesa es la armonía (♭VI) y la dinámica, que llega un poco antes; la bajada es la cabeza del
    tema, no una escala;
  - los finales abiertos le suenan a «no saber terminar»: CAP con el violín en la tónica y plagal después;
  - le gusta el piano cantando: en b, el piano lleva el tema;
  - la repetición sin cambio le baja la nota: cada vuelta cambia una capa.
