# Investigación: Allegro brillante (examen `rapido-brillante`, m29)

> F1. Técnicas concretas y de dónde vienen. Se emulan técnicas; no se toma ni una nota de ninguna obra.

## Perfil de estilo leído

- `references/estilos/romantico.md`: dominantes secundarias (V7/IV, V/V), intercambio modal, la napolitana y la
  sexta aumentada **en el momento culminante**, retardos en las voces superiores, cromatismo en las voces
  interiores; en la cuerda, el registro expresivo (cuerdas Re y La para cantar, la Sol para la intensidad); dúo con
  diálogo real (el tema pasa al piano y vuelve). Romántico **temprano**: la frase clásica (oración, período) manda;
  el color va en la armonía de paso, no en el plan tonal.
- `references/caracteres.md` §3 (rondó) y §0 (no sonar a organillo): estribillo cuadrado y cerrado; los episodios
  contrastan de tonalidad **y** de textura; el estribillo vuelve con la melodía literal y una capa nueva; el «chunda»
  bien hecho (bajo como línea, acordes cortos por debajo de la melodía, la figura se interrumpe en las cadencias).
- `references/paquetes/rapido.md`: pocos materiales que vuelven mucho, con una capa cambiada debajo y una
  superficie rica; B con su propio pie; la sorpresa en la forma.

## Obra real de andamio (`proc.andamio`)

- **Beethoven, Sonata para piano op. 79, III. Vivace** (sol mayor, 2/4, ♩ ≈ 138), leída en
  `references/lecturas/beethoven-op79-vivace.md` (corpus `beethoven-op79-vivace`). Es un rondó ligero en 2/4 y al
  mismo tempo; su primera página (A – B – retransición – A′) es justo lo que pide el encargo. No se toma ninguna
  nota: solo el esqueleto, las proporciones y el mapa de repeticiones.
- **Esqueleto de su primera página** (c. 1–66, con las repeticiones desplegadas): A = a a b b (32 c., período que
  abre: a cadencia en I y luego en V) · B en el relativo menor (8 c., la célula imitada entre las manos, bajo en
  semicorcheas, semicadencia en V de mi) · retransición (10 c., la célula sola en la m.d., **el bajo calla**) · A′ =
  a b (16 c., la melodía idéntica; la m.i. en tresillos). Proporciones: A 48 %, B + RT 27 %, A′ 24 %. El encargo
  impone 16 + 16 + 16: la forma del andamio se conserva, comprimida (A sin la repetición escrita, B + RT más largos).
- **Mapa de repeticiones**: a vuelve **nota por nota** en c. 51 (y 88); debajo cambia una capa cada vez, siempre la
  m.i., que sube un grado de subdivisión (negras → tresillos → semicorcheas). La repetición inmediata (c. 9–16) es
  literal; la de b cambia solo el último compás (el bajo hace la célula para salir).
- **Su bajo**: en a, una escala que baja por grados en díadas (sol–fa♯–mi–re–do–si, c. 1–3), es decir, la melodía
  cae despacio sobre un bajo que camina; en B, semicorcheas «de tambor» sobre pocas notas (34–36); en la
  retransición, **ningún bajo** (c. 45–50): la célula de la m.d. sostiene sola el V7 y el bajo vuelve con el tema
  (c. 51), de modo que su entrada es parte del regreso.
- **Es de piano solo y la obra es un dúo**: cuando el canto pasa al violín, la m.d. no tiene melodía; hará una línea
  propia (contracanto por grados o la voz interior, `piano.voz-interior`, P1) y, en la segunda frase de la copla,
  tomará ella el canto mientras el violín hace la figuración brillante (P2, `piano.portador`).

## Rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **(Bajo)** En la retransición **el bajo calla**: la célula del tema, sola en el violín (y luego en la m.d.), sostiene el V7 dos o tres compases sin bajo, y el bajo vuelve con el primer compás del tema; la puerta es el primer compás del tema con una nota cambiada que resuelve en él | Beethoven op. 79/III, c. 41–51 (lectura §5 y §9.2) | RT, c. 29–32 → c. 33 |
| 2 | **El estribillo vuelve con la melodía literal y la capa de debajo acelera** un grado de subdivisión (la m.i. pasa de corcheas a semicorcheas), y además **el bajo cambia bajo la misma melodía** (en el andamio, el bajo de Rieding op. 35, c. 7: «el consecuente cambia el bajo, no la melodía»: una línea que baja por grados en lugar de i–V–i) | Beethoven op. 79/III, c. 51 y 88 (lectura §4, §9.1); Rieding op. 35/III, c. 5–8 (lectura §3) | A′, c. 33–40 (P5) |
| 3 | **La cima del tema es la primera alteración** y empuja a la cadencia (en op. 79, c. 6: sol5 se vuelve 7.ª de La7 al cambiar una nota del bajo); aquí, el Sol♮ (♭7̂) de la promesa como 7.ª de V7/IV en la continuación del tema, que en la vuelta final baja al bajo y abre la cuña del clímax | Beethoven op. 79/III, c. 6 (lectura §3, §12) | tema, c. 5 y 13; clímax, c. 43–44 |
| 4 | **Escalas «2 + 2»** del violín (dos compases de escala que suben y se contestan) sobre un bajo cromático, como zona brillante antes de la llegada | Rieding op. 35/III, c. 33–40 (lectura §2) | subida al clímax, c. 43–44; RT |

## Búsquedas adicionales

- No hacen falta: el carácter (rondó) está en `caracteres.md` §3 y el andamio en la biblioteca de lecturas. No se
  consulta la web. La biblioteca de ADN (`references/adn/`) no se usa: el encargo no pide un compositor como modelo.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - el **bajo inquieto** de nuestras rápidas (Tarantela, Rondó): camina por inversiones y cambia en cada pulso. Dúo
    primero, con oblicuo, notas repetidas y algún pedal con su capa que se mueve;
  - **rearmonizar cada repetición**: la repetición inmediata dentro del estribillo repite el bloque; el regreso
    (A′) cambia el bajo una vez, con un tipo y una meta;
  - el **salto de manual** (3.ª–4.ª en tiempo fuerte rellenada): el salto, a contratiempo, a nota breve y de vuelta;
  - la **misma bajada por grados** del bajo en cada frase (`[plantilla de bajo]`);
  - **superficie pobre** en lo rápido (nada más rápido que la negra, el bajo con 2–3 ritmos): suelos por 16 c.;
  - **B con el molde rítmico de A**: la copla vive en otra duración (blancas y negras que cruzan la barra);
  - la **sensible doblada** en las dominantes secundarias y las **8.as paralelas** melodía–bajo;
  - `pianoDin` con compases de más y `\tempoOculto` mal colocado.
- De `memoria/perfil-gusto.md`:
  - le gustan lo **cantable** y que el **piano cante** en algún tramo largo (aquí, la segunda frase de la copla);
  - los **cambios bruscos** de sección le pierden: la entrada de la copla y la vuelta del estribillo se preparan;
  - quiere un **final que cierre** (CAP en la tónica, con la melodía en 1̂);
  - **techo de tempo**: nada por encima de ♩ ≈ 144; aquí, un solo tempo (♩ = 132) con un *poco rit.* y el calderón;
  - lo que vuelve, vuelve con algo distinto (textura, registro, armonía o instrumento).
