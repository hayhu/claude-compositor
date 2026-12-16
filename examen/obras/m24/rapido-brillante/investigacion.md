# Investigación: Allegro brillante en la mayor (examen `rapido-brillante`, m24)

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`: dominantes secundarias (V7/IV, V/V), intercambio modal y mediantes
  cromáticas para cambiar de luz (aquí, ♭III en la copla), apoyaturas en las voces superiores, el salto amplio y
  escaso, la nota larga que se queda mientras la armonía cambia. «Romántico temprano»: el brillo de Weber, Hummel
  y el primer Mendelssohn (escalas, *spiccato*, cuerdas cruzadas) sobre una armonía todavía clásica.
- `references/caracteres.md` §3 (rondó): estribillo de 8–16 c., cuadrado y fácil de recordar; vuelve con la
  melodía literal y una capa nueva; la copla en V (mi mayor); retransición sobre V; *spiccato* en el estribillo y
  *cantabile* en la copla; el piano toma el estribillo una vez.

## Obra real de andamio (`obra-completa.md` §1, `proc.andamio`)

- Obra y fuente: Beethoven, Sonata op. 79, III. Vivace (sol mayor, 2/4, ♩ ≈ 138; `repertorio/corpus/beethoven-op79-vivace.ly`,
  Mutopia). Mismo género (rondó, primera página), mismo compás y tempo parecido. No es un ancla del F5.
- Esqueleto de su primera página: A (c. 1–8, 4 + 4, antecedente y consecuente que repite la cabeza y cambia la
  cadencia) con su repetición escrita de signo (9–16); segunda frase de A (17–24, sobre pedal de dominante) con su
  repetición (25–32); copla en mi menor (33–40, 8 c., semicorcheas en las dos manos, el pie cambia); retransición
  de **10 c.** (41–50: la cabeza sola, partida por silencios y desplazada de octava, el bajo calla y entra con un
  cromatismo hacia V); vuelta de A (51–58).
- Mapa de repeticiones: el estribillo vuelve con la melodía literal; debajo cambia **una nota del bajo** (c. 54: La2
  donde antes iba Re3) y la cadencia (c. 58); la copla no vuelve en esta página; la retransición es la única unidad
  no múltiplo de 4 y la que da la sorpresa de forma.
- Proporciones (primera página, 58 c.): A ≈ 55 % (con las repeticiones), copla 14 %, retransición 17 %, vuelta 14 %.
  Las nuestras, fijadas por el encargo (16 – 16 – 16), reparten la copla en 10 c. de copla y 6 de retransición,
  como en el andamio la copla es corta y la retransición larga en proporción.
- Su bajo: en A, negras que bajan por grados una octava a través de las inversiones (Sol–Fa♯–Mi–Re–Do–Si) mientras la
  melodía repite la célula; en la segunda frase, pedal de dominante; en la retransición, **calla**, y lo que se
  mueve es la cabeza de la melodía; en la copla, una línea en semicorcheas que dobla la figura.
- Lo que la m.d. hace cuando el canto pasa a la cuerda (el andamio es de piano solo): aquí la m.d. toma el canto
  del estribillo en el consecuente (A2) y el violín hace la capa brillante encima; en la copla, imitación en los
  huecos del violín.

## Tres rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Del bajo.** El bajo en negras que baja por grados a través de las inversiones mientras la melodía repite su célula, y en la vuelta del estribillo el bajo cambia **unas pocas notas** bajo la melodía literal (no toda la línea), más la figura (corcheas en octavas quebradas en lugar de negras) | Beethoven, op. 79, III, c. 1–4 y c. 51–54 | A1/A2 (bajo por grados con inversiones) y A3 (I6 y IV6 donde A1 tenía I y IV; octavas quebradas) |
| 2 | La retransición liquida la cabeza del tema sola, partida, sobre la dominante, con el bajo quieto o callado, en una unidad que no es múltiplo de 4 | Beethoven, op. 79, III, c. 41–50 | RT (c. 27–32, 6 c.): la cabeza en mi menor (la nube) y luego en mayor, sobre el pedal de Mi |
| 3 | El brillo del violín como **unidad de dos compases de escala en semicorcheas** (sube una 8.ª y baja en notas por pares) dicha dos veces, la segunda alterada, sobre un bajo que cambia una vez por compás o se queda: la armonía es lenta, el brillo es la superficie | Rieding, Concierto op. 35, III, c. 37–40 (corpus) | la preparación del clímax (RT, c. 31–32) y el clímax de la coda (c. 45–47), en el violín o en la m.d. (`sup.capa-rapida`) |

## Búsquedas adicionales

- Ninguna: el encargo no pide un compositor ni una danza concreta. Las anclas del F5 salen de
  `repertorio/corpus-anclas.toml` (grupo `anclas-rapido`).

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - repetición anidada (la misma unidad de 4 c. idéntica en todas las capas más de 3 veces en un rondó);
  - regreso quieto: el estribillo vuelve sin cambiar nada debajo;
  - bajo inquieto en las rápidas (camina por las inversiones con una nota nueva en cada pulso);
  - superficie pobre (nada más rápido que la negra, el bajo con 2–3 ritmos);
  - 8.as paralelas melodía–bajo cuando el bajo copia el salto del tema; acordes de la m.d. al unísono con la melodía;
  - *ff* antes de la cima; descarga del clímax en un compás; última nota aislada que evoca una cita célebre.
- De `memoria/perfil-gusto.md`: le gustan el Rondó (♩ = 132) y lo brillante con virtuosismo dosificado; el piano
  que canta; los cambios de sección preparados (la copla tiene que oírse venir); cierre que se oye como cierre;
  la repetición sin cambio le baja la nota.
