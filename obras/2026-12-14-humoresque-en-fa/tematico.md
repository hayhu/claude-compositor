# Material temático: Humoresque en fa

> F5. Motivo, candidatos de tema, evaluación y elección (melodia-y-motivo.md §8).
> Los candidatos están escritos y compilados en `bocetos.ly` (10, uno por marca de ensayo, sobre la
> armonía de A1: `I | V65 | V43 | I6 | IV | V | vi | ii6 | V65/V | SC:V`). Informe de las
> herramientas: `cuaderno/cuaderno.md`.

## Motivo

- Ritmo: corchea con puntillo y semicorchea (el balanceo de la *Humoresque*), y dos corcheas ligadas.
- Intervalos: salto de 6.ª ascendente (Do4 → La4) y **bordadura cromática inferior** de la nota de
  llegada (Sol♯4–La4). La respuesta baja por grados en corcheas picadas (Si♭–La–Sol–Mi).
- Carácter (una frase): un salto tierno y un guiño de reojo, la nota de al lado que no toca, como
  quien canta y guiña un ojo a la vez.

## Candidatos

`python -m herramientas.cuaderno elegir bocetos.ly --plan plan.toml` (filtros duros: errores, arpegio,
células que no vuelven, escalera, copia, IC STM y cadencia que no cierra).

| # | Enfoque | Identidad rítmica | Perfil y culminante | Cantabilidad | Coherencia armónica | Desarrollo | Originalidad | Total | Filtros |
|---|---|---|---|---|---|---|---|---|---|
| c01 | salto de 6.ª y guiño cromático | 4/5 | 4/5 | 4/5 | 5/5 | 5/5 | 4/5 | **26/30** | pasa |
| c02 | notas repetidas | 3 | 3 | 5 | 4 | 3 | 2 | 20 | pasa (finalista) |
| c03 | lombardo | 5 | 4 | 3 | 4 | 4 | 4 | 24 | pasa (finalista) |
| c04 | picado saltarín | 4 | 3 | 3 | 3 | 3 | 3 | 19 | **no**: arpegio (37 % de 3.as) |
| c05 | síncopas | 3 | 3 | 4 | 3 | 3 | 3 | 19 | pasa |
| c06 | descenso desde lo alto | 2 | 3 | 4 | 4 | 3 | 2 | 18 | pasa |
| c07 | grupeto | 3 | 3 | 4 | 4 | 3 | 1 | 18 | **no**: copia (2 células de 6 notas del *Alla turca* de Mozart) |
| c08 | cuerda Sol, legato | 2 | 3 | 5 | 4 | 3 | 3 | 20 | pasa (finalista) |
| c09 | tresillos | 3 | 3 | 4 | 4 | 3 | 3 | 20 | pasa |
| c10 | pregunta con silencio | 3 | 2 | 3 | 3 | 3 | 3 | 17 | **no**: arpegio, IC STM z +1,45 y cadencia abierta |

Medidas de los que importan (del cuaderno):

| # | Notas | 3.as | Células que vuelven / exactas | IC STM (z) | Cadencia c. 10 (IC) | Ámbito |
|---|---:|---:|---:|---:|---|---|
| c01 | 36 | 6 % | 71 % / 35 % | 3,61 (−0,10) | Do4, 2,1 bits | Sol3–Re5 |
| c02 | 33 | 28 % | 61 % / 39 % | 3,22 (−1,04) | Do4, 4,7 | Si3–Si♭4 |
| c03 | 31 | 30 % | 46 % / 31 % | 3,94 (+0,26) | Do4, 3,2 | Sol3–Re5 |
| c08 | 27 | 15 % | 50 % / 18 % | 3,99 (+0,24) | Do4, 1,6 | Mi3–Fa4 |

Notas por candidato (qué funciona y qué no):
1. **c01**: la célula se reconoce por el ritmo y por el guiño cromático. Vuelve sin cambiar de
   identidad sobre la tónica, la dominante, el IV, el V y el vi (71 % de células que vuelven) y tiene
   la proporción de 3.as más baja de todos (6 %): es una melodía de grados y un salto, no de arpegio.
   La cadencia cierra (2,1 bits). Ya incluye la fragmentación lombarda (c. 7 del boceto) que hace
   fuerte a c03. Débil: los saltos hacia abajo entre eslabones (−9, −6, −7) son los picos de IC
   (`expectativa notas`): cada eslabón vuelve a empezar desde abajo. Se aceptan porque son el
   «volver a empezar» de la secuencia, y en el c. 4 la respuesta se cambia (ver abajo).
2. **c02**: es el que más se reaprovecha (z −1,04), como el c10 del piloto, que fue el que más se le
   quedó al usuario. Pero tiene las anomalías de lo simplón (grados conjuntos y entropía de
   intervalos en el percentil 4) y su ritmo de compás cubre el 70 % de los compases: es exactamente
   el «organillo» que el usuario rechaza.
3. **c03**: el lombardo da gracia y un giro checo, pero en todos los compases se vuelve un tic.
   Mejor como fragmentación puntual, que es lo que hace c01 en la continuación.
4. **c04**: el picado con silencios es gracioso, pero sale de arpegio (filtro).
5. **c05**: las síncopas quitan el balanceo, que es la firma de la *Humoresque*.
6. **c06**: correcto y cantable, sin identidad: podría ser cualquier tema.
7. **c07**: el grupeto La–Sol♯–La–Do es el del *Alla turca*: copia (filtro). Lección: la bordadura
   Sol♯–La, seguida de un salto de 3.ª ascendente, ya es Mozart; en c01 la bordadura **acaba** la
   célula y la respuesta va por grado.
8. **c08**: precioso en la cuerda Sol, pero lento y sin humor: sirve de modelo para el tema de B
   (arcos largos), no para A.
9. **c09**: los tresillos hacen escala; poca identidad.
10. **c10**: los silencios son buena idea para el diálogo con el piano, pero la melodía sola es un
    arpegio que no cierra (filtro). La idea pasa a la textura: el piano contesta en los huecos de c01
    (c. 6, 12, 24).

## Elección

- **Tema elegido: c01**, con dos cambios tomados de los otros candidatos y del análisis:
  - la respuesta del 4.º compás **sube** (Fa–Sol–La y silencio) en lugar de bajar. El analizador
    avisaba de que la sensible del c. 3 (Mi4) saltaba a La4; ahora resuelve en Fa4, y la frase
    termina en un «¿eh?» que deja el hueco para que conteste el piano (idea de c10);
  - el lombardo de c03, solo en el 3.er eslabón de la secuencia (c. 9 de la obra): fragmenta la
    célula y le da la vuelta al ritmo (semicorchea y corchea con puntillo).
- Por qué no los finalistas de la herramienta (c02, c08 y c03, elegidos por diversidad e IC STM):
  la herramienta no puntúa el enganche, y el usuario ya dijo que el tema que más se le quedaba
  (notas repetidas) era «simplón». c01 se reaprovecha a sí mismo con la célula transformada (71 % de
  células que vuelven, más que los tres finalistas) y tiene más potencial de desarrollo. No hay
  escucha a ciegas de bocetos: el encargo es autónomo y la escucha es solo de la obra entera.
- **Técnicas de desarrollo** (melodia-y-motivo.md §6), y dónde:
  1. **Fragmentación y desplazamiento rítmico**: en la continuación de A1 (c. 9), la célula se reduce
     a su salto en ritmo lombardo; en A'1 (c. 66), lo mismo en el piano; en la coda (c. 79–81), la
     liquidación deja solo la bordadura (Sol♯–La).
  2. **Aumentación y cambio de modo**: el tema de B (c. 27–28) es la célula al doble de valor y en re
     menor (Re3 → Si♭3 en negra con puntillo y corchea; La–Sol♯–La–Do). En el clímax (c. 52–53) suena
     en lo más grave (Re2–Si♭2 sobre la 6.ª alemana, c. 52) y sigue con la bordadura cromática en Re3 (Re–Do♯–Re, c. 53); el Sol♯ de la 6.ª alemana (trémolo del piano) sube a La en el Cad64.
  3. **Reharmonización con una nota cambiada**: en el puente (c. 25–26), el piano toca la célula y
     cambia el Do por Do♯ (fa mayor → La mayor). En A'2 (c. 69–73), la primera nota de cada compás
     sube y baja por semitonos (Do–Do♯–Re–Re♭–Do) y la armonía cambia debajo (I, I+, ii6, iv6, Cad64).
  4. **Inversión**: la respuesta del piano a la cadencia rota (c. 19) es la célula invertida (baja una
     6.ª, Fa6 → La5, y la bordadura queda abajo, Sol5–La5, contra el vc que sube por grados).
- Elección del usuario (modo colaborativo): no aplica (modo autónomo).

## Escritura y verificación (F7–F8)

Decisiones tomadas al escribir, con su motivo:

- **Escritura**: la obra se escribió entera desde el diseño detallado y luego se corrigió aviso por
  aviso. La primera pasada dio 0 errores y 31 avisos. Tras corregir quedan 0 errores y 1 aviso, el
  registro del fa5, que tiene licencia; otros 3 avisos musicales caen en compases con licencia.
- **Paralelas**, todas corregidas sin tocar la línea del vc salvo en dos sitios:
  - c. 15→16 y 71→72 (8.as con el bajo cromático): el c. 16 empieza ahora en Si♭4 (Si♭–Re♭–Do–Si♭) y el bajo del c. 72 baja de octava;
  - c. 19→20: la célula invertida del piano termina con la bordadura inferior;
  - c. 42→43: el contracanto baja Fa–Mi–Re;
  - c. 50→51: la m.d. sube a la cima con la sensible en lo alto (Do♯6 → Re6);
  - c. 66→67, 83→84 y 86→87: se mueve el bajo o la voz superior.
- **Armonía frente al plan**: concuerdan 89 de 91 acordes. Se rehicieron el 1.er tiempo de los c. 14, 17, 18, 28, 30, 39 y 44, de modo que solo haya una nota ajena por tiempo fuerte. Por eso la cabeza de B dice ahora «La–Sol–Mi» (c. 30, y en el piano en el c. 39) y no «Sol–Fa–Mi».
  Con licencia quedan el c. 37 (la bordadura Sol♯ del tema de B, doblada en octavas) y el c. 60 (la escala de paso de la retransición).
- **Sensibles y séptimas**: resueltas. La excepción es la sensible del c. 55, con licencia: es el chiste de la salida en falso.
  - La sensible del piano en el c. 12 resuelve ahora en Fa5, el 1.er tiempo del c. 13; la imitación entra en el 2.º.
  - La 7.ª del ii65 de la coda (c. 84) va arriba, en la m.d. (Fa5 → Mi5).
  - La 7.ª del V65/iv (c. 41) va solo en la melodía en octavas del piano; se quitó el Do de la m.i.
- **Clímax y curva de tensión**: correlación 0,86. El compás más tenso medido es el c. 49, a 3 del clímax del plan (c. 52); entra en la tolerancia.
  B2 bajó a mf y B3 empieza mf y llega a f en el c. 49, para que la cumbre de densidad y registro (c. 49–51) desemboque en el ff grave del c. 52, el único ff.
- **Bajo en rejilla** (13 compases de negra-negra en c. 73–85): roto con corcheas en los c. 76 y 83 y con un silencio en el c. 79.
- **A'2**: la m.d. doblaba a la octava, a contratiempo, las cabezas cromáticas del vc (Do–Do♯–Re–Re♭). Ahora baja (La5–Fa5–Sol5–Fa5) mientras el vc sube: es movimiento contrario, no un doblaje.
- **Lectura de la partitura en texto** (`salida/…/humoresque-en-fa.texto.md`): no hay 8.as directas entre las voces externas en las cadencias. Las voces interiores del piano son de 2 o 3 notas, sin saltos raros.
  El regreso de A es transformado: el tema pasa al piano y sube una octava, el vc lo acompaña en pizz. y A'2 reharmoniza la cabeza.
- **PNG**:
  - se quitó el «appassionato» duplicado del c. 27;
  - en el c. 61, «Tempo I» pasa a ser «a tempo», porque chocaba con la marca de ensayo y el pizz.;
  - quedan 4 páginas, la última corta.
- **Listas**:
  - `forma.md` §9: B contrasta en tonalidad, tempo, textura y registro. A' es distinta y más corta, 16 compases frente a 22. Hay irregularidades: A1 de 10 compases, la cadencia rota del c. 19 con extensión, y la rota a ♭VI del c. 75 con «una vez más». Las cadencias varían (SC, CR, CAP, PL), la coda tiene material y el final es plagal tras la CAP.
  - `conduccion-voces.md` §5: el marco melodía-bajo se escribió primero y las licencias están anotadas.

- **Ronda 1 de crítica** (media 3,6): los cambios por compás y su motivo están en `critica-1.md`.
- **Ronda 2 de crítica** (media 3,6, pasa el umbral; última ronda): `critica-2.md`.
  - El clímax se rehízo: Re5 tenido con cesura, trémolos de octava y descarga en c. 53–54. Ahora el pico medido cae en el c. 52.
  - En B2, el bajo va en octavas graves para que se oiga el contracanto.
  - En A'2 vuelve la 6.ª en los c. 71–72, el Fa5 se tiene toda la blanca y la m.i. pasa a negra con puntillo y corchea.
  - Se corrigieron errores puntuales en los c. 25–27, 29, 42 y 63.
  - El analizador da 0 errores; queda 1 aviso, con licencia.
