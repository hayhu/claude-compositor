# Material temático: Campanas en la nieve

> F5 y F6. Candidatos en `candidatos/tema-{a,b,c}.ly` (generados con `candidatos/gen_temas.py`: el dúo de 16 c.,
> a + a′, con una voz interior mínima calculada desde el cifrado). Juicios en el registro **local**
> `juicios.jsonl` (el común, `evaluacion/`, está fuera del alcance de este examen); respuestas completas en
> `ancla/respuestas/`, `directa/respuestas/` y `particellas-j2/respuestas/`.

## Motivo

- Ritmo: negra negra | blanca negra negra (la anacrusa de medio compás de la gavota es la cabeza).
- Intervalos: nota repetida y salto de 8.ª a la blanca del tiempo fuerte (la4 la4 | la5), que baja por grados
  (la5–sol5–fa♯5–mi5). La «campana»: dos golpes y el tañido arriba.
- Carácter: una danza seca, que repica y se repone.

## Línea de fondo y miembros (P3: el tema como oración)

- Presentación 2 + 2: idea básica (c. 0–2: la la | la5 sol fa♯ | mi5) y su repetición un grado abajo (c. 2–4:
  sol sol | sol5 fa♯ mi | re5). La blanca de cada compás es la línea de fondo: la5–mi5–sol5–re5.
- Continuación (c. 4–6), que **cambia de ritmo**: la célula se fragmenta a medio compás (si4 si4 si5 · la4 la4 la5) y
  se acelera a corcheas (c. 4–5), sube a la cima del tema (Si5, c. 4) y liquida en negras sueltas con el color (Fa♮5
  sobre Si♭, c. 6) hasta la semicadencia (c. 8, con la apoyatura fa♯5–mi5 sobre V).
- La nota que «cruza la barra» de P3 la hace aquí la anacrusa de la danza: cada miembro empieza a mitad del compás
  anterior, así que el compás nunca cierra solo (fricción, ver `notas.md`).
- Repetición y cambio: a′ (c. 9–16) repite c. 1–6 en todas las capas y cambia la cadencia (♭II7–I, c. 15–16).
- La cima: Si5 en el c. 4 (y su repetición, c. 12); la de la obra, Mi6, guardada para el c. 23.

## Candidatos (cada uno, como dúo)

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos | Dúo | Descartado por |
|---|---|---|---|---|---|---|
| A «campana» | célula de nota repetida + 8.ª, en secuencia descendente; fragmentación a medio compás | mixto: re–do♯–si–sol (c. 1), si♭–la (c. 6) → la; a′ sol–mi♭–re | sí (la célula) | 8.ª de la célula, a nota larga solo en la cabeza | 10.as en c. 1; oblicuo bajo las blancas | — (elegido) |
| B «subida con la 7.ª en blanca» | subida por grados en negras hacia la cima Si5, 7.ª en blanca | caminante en negras (re mi fa♯ re…) | a medias | por grados | paralelo en la subida | pierde una vez con Bach (plantilla de bajo repetida, color «de superficie») |
| C «giro y séptimas» | giro de corcheas y 7.as | por blancas (re–la, si–la…) | no (giro genérico) | 6.ª y 7.ª en c. 4–5 | fundamentales en c. 1–4 | pierde con A en directo (2–0) |

## Potencial de desarrollo (`tema.potencial`)

| # | Alturas distintas de la cabeza | Cambios de dirección | Fragmentación (4 c.) | Secuencia (2 eslabones) | Modo o registro | ¿Riesgo? |
|---|---|---|---|---|---|---|
| A | 5 (la4, la5, sol5, fa♯5, mi5) | 2 | sí: la célula sola (la la \| la5) ya es el material de la retransición | sí: c. 0–2 y 2–4 | la célula en Si♭ (c. 25) y el final en iv | no |
| B | 6 | 1 | débil (la subida no se parte) | sí | sí | no |
| C | 5 | 3 | débil | no | sí | no |

## Ancla (`eleg.ancla`; montaje: `ancla/experimento.toml`, `montar_ancla2.py`, kits ciegos en `salida/k7q2`)

Temas reales: **Bach, Partita BWV 1006, Gavota en rondó** (la única gavota del corpus: estribillo y primera copla,
sin repetición de signo) y **Dvořák, *Piezas románticas* op. 75 n.º 1** (a + a′; el moderato en 4/4 mayor más
cercano, a falta de otra gavota fuera del examen). Los dos están citados en la skill, así que no son referencias del
examen; transportados a re mayor por la herramienta.

| Candidato | Bach: orden 1 · orden 2 | Dvořák: orden 1 · orden 2 | Juicios válidos ganados | ¿Pierde con todos? |
|---|---|---|---|---|
| A | gana (4) · gana (4) | gana (4) · gana (4) | 4 de 4 | no |
| B | gana (4) · pierde (3) | gana (3) · gana (4) | 3 de 4 | no |
| C | gana (3) · gana (3) | gana (4) · gana (4) | 4 de 4 | no |

Juicios descartados: ninguno. Nadie reconoce una obra; tres jueces dicen que el bajo del Dvořák «recuerda al canon
de Pachelbel» pero que no es esa obra, y dos que A «suena a gavota del tipo Gossec» sin identificar ninguna: no es un
parecido con una obra concreta (`proc.no-copiar`).
Lo que los jueces nombran a favor de los reales: el bajo de Bach con dirección en la segunda mitad y su desvío en
el regreso (frente a la plantilla de bajo de B); dos jueces sin contexto neoclásico leen el ♭II7 de la cadencia de
a′ como «6.ª aumentada fuera de estilo» (el encargo del ancla no decía «neoclásico»: es lo que se pide aquí).

## Comparaciones

| Par | J2 A/B | J2 B/A | Gana |
|---|---|---|---|
| A frente a C (`directa/`, kit `salida/k7q2/kits/p07`) | A (3) | A (2) | **A, 2–0** |

El evaluador no distingue temas (`eleg.evaluador`): no se usó aquí.

Notas por candidato:
1. A: la célula se recuerda y vuelve; lo flojo, el vaivén del bajo en c. 2–3 y el salto mi2–si♭2 (c. 5–6): el bajo
   del c. 5 pasa a re–sol y el del c. 4 a fa♯–sol (sin la cadencia V7–I del c. 4, que el analizador contaba dos
   veces con la del c. 12).
2. B: la mejor subida a la cima, pero la plantilla de bajo se repite y el color queda en superficie.
3. C: el mejor bajo en c. 5–7, pero un tema anónimo.

## Elección

- Tema elegido: **A**.
- Por qué: es el único que gana los 4 juicios del ancla con confianza 4 y gana a C en directo en los dos órdenes; su
  potencial es el mayor para lo que pide la forma (una célula que se parte y se liquida en la retransición).
- Tres técnicas de desarrollo y dónde:
  1. **liquidación de la célula** en la retransición (c. 24–26): re4 re4 | re5, mi4 mi4 | mi5 y el tercer eslabón
     roto, la4 la4, que ya es la anacrusa de A′;
  2. **la melodía literal sobre un bajo nuevo** (P5) en A′ (c. 27–31): el bajo sube por grados donde en A bajaba;
  3. **la línea de fondo que baja por grados**, vuelta melodía de la musette (sol5–fa♯5–mi5–re5–do5–si4, c. 17), con
     otro pie (corcheas ligadas).

## Particellas (F6, `particella-a-gavota.ly` y `particella-b-gavota.ly`; la elegida, `particella.ly`)

| Particella | Mapa de repetición | Asimetrías | Qué capa cambia en cada regreso | Densidad (unidad de 4 en 34 c.) |
|---|---|---|---|---|
| a | a, a′ (cadencia torcida); musette ×2 (la 2.ª en el piano, en diálogo con el violín, P2), RT, A′ abreviado | musette 4 + 4 + 2 (RT) | musette 2.ª: portador (piano) y la gaita del violín; A′: el bajo (sube) y la voz interior (P5) | c. 1–4 idéntica en todas las capas 2 veces |
| b | a, a′; musette ×2, las dos en el violín (la 2.ª dos octavas arriba) sobre el bordón entero; RT; A′ con el bajo de A | igual | musette 2.ª: registro; A′: solo la voz interior (en 3.as) | c. 1–5: 3 veces con el mismo bajo |

| Par | J2 A/B | J2 B/A | Gana |
|---|---|---|---|
| a frente a b (kit `salida/k7q3`) | a (3) | a (4) | **a, 2–0** |

- Elegida: **a**. Los dos jueces dicen lo mismo: la cima de a se gana (dos compases de contención en la gaita y el
  Mi6 cuando el bajo rompe el bordón) y su regreso pone un bajo que sube bajo la melodía literal; b gasta la cima con
  un salto de dos octavas sobre el bordón quieto y repite por tercera vez el bajo del c. 1.

## Clímax (F6, v3; `clim.caracter`)

Los dos candidatos de clímax fueron las dos musettes de las particellas, que difieren justo en cómo se densifica la
textura: **a** (la gaita contenida, después el violín sube en corcheas sobre acordes abiertos de tres voces y el bajo
en 8.as que baja: cuña, P4) frente a **b** (el violín canta arriba sobre el bordón quieto, sin cuña). Las dos
conservan la figura de corcheas de la musette. Elegido **a**, con los mismos dos juicios (2–0): ninguno de los dos
jueces nombra otra cosa que el clímax y el regreso como lo que decide. No se montó un tercer par solo de clímax.
