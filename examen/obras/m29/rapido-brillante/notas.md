# Notas (F8) · «Allegro brillante», rondó breve para violín y piano (examen, rapido-brillante, m29)

La mayor, 2/4, ♩ = 132, 48 c. (0:44). Estribillo A1 (c. 1–16, 8 + 8) · copla en fa♯ menor B1 (c. 17–22) + B2
(c. 23–28) · retransición RT (c. 29–32) · estribillo A2 (c. 33–48: 8 + 4 + 1 de silencio general + 3).
Método 2.4 (`version_metodo = 2`) con P1–P5 (`references/concepcion.md`); modo autónomo; sin audio. Desde cero.
Artefactos: `encargo.md` (semillas: imagen 16, recurso 9), `investigacion.md` (andamio: Beethoven op. 79/III),
`tematico.md` (candidatos, potencial, ancla), `plan.toml`, `particella.ly` (= `particella-cz.ly`, la elegida),
`candidatos/` (generadores: `gen_temas.py`, `gen_potencial.py`, `gen_particellas.py`, `gen_obra.py`, que escribe
`rapido-brillante.ly` sección a sección desde la estructura de la plantilla `violin-piano`), `ancla/` (montaje,
kits, clave y respuestas), `particellas-juicios/`, `climax-juicios/`, `juicios.jsonl` (18 juicios J2, registro
local: nada en `evaluacion/`). **F9 pendiente**: listo para la crítica (`salida/examen-m29-rapido-brillante/`:
`rapido-brillante.texto.md` con `--plan`, PNG de 3 páginas, `informe-analisis.md`, `evaluador.txt`).

## Concepto

«Danza de sombras a la luz de una hoguera». La célula del estribillo —nota repetida y bordadura en semicorcheas
alrededor del Do♯5, con una chispa de 3.ª a contratiempo— baila en staccato; la copla, en fa♯ menor, es la sombra:
el violín canta notas largas que cruzan la barra y el piano chisporrotea debajo; en su segunda vuelta el piano toma el
canto y el violín cruza cuerdas en semicorcheas. La retransición deja la cabeza sola, sin bajo. El estribillo vuelve
con otro dúo en el punto donde pesa, sube en escalas contra una cuña cromática del bajo, se para en seco en la sexta
aumentada (calderón y silencio general: recurso firma) y estalla ff dos octavas arriba.
**Promesa:** el Sol♮ (♭7̂). En A1 está solo en el bajo, como 7.ª de V7/IV (c. 5, 13; la melodía la salta, a La5); es
la fundamental de la napolitana en la cadencia de la copla (c. 27, en el violín y el canto del piano); la melodía la
canta por fin en el regreso, Sol5 sobre Do♯3 (c. 37), y es el bajo de la cuña que abre el clímax (Sol♮2, c. 43),
que baja por semitonos hasta el Fa♮ de la sexta aumentada.

## Cómo entraron P1–P5 (y qué no encajó en lo rápido)

- **P1 (piano en tres planos).** Adaptado: a ♩ = 132 en 2/4 no caben tres planos con un centro corto por debajo de una
  línea. En A1 el bajo va en corcheas staccato o negras (oblicuo bajo la célula, c. 1–3) y la m.d. hace una línea a
  dos voces en negras que se mueve cuando el violín repite o tiene la negra (La–Sol♯–La, c. 1; Re–Do♯, c. 2; Fa♯–Si,
  c. 3; Mi–Re, c. 4…); en el consecuente la m.d. imita la célula una 8.ª abajo a medio compás (c. 9) y hace eco de la
  bajada (c. 12). En A2 los planos sí se separan: la m.i. lleva la capa de semicorcheas (bajo + acorde quebrado), y la
  m.d. un halo de notas tenidas y la línea de A1. Voz interior: 17 % (P10 de los maestros rápidos: 16 %); piano socio
  19 % (mínimo 15 %): c. 8–9, 13–14, 17–18, 40–41, 43.
- **P2 (la cuerda canta en B).** Encajó a medias. B1 sí: el violín canta (Do♯5 tenido dos compases, notas que cruzan la
  barra, retardo 4–3 Fa♯–Mi♯ sobre el V, c. 22) y el piano contesta con la chispa en menor en los huecos (c. 17–20).
  En B2 se invierte (el piano canta la copla en 8.as y el violín cruza cuerdas): el encargo pide brillo de violín y
  en 48 c. no hay otro sitio para el bariolage. Fricción anotada abajo.
- **P3 (tema como oración).** Encajó bien: presentación 2 + 2 (c. 1–2 sobre I–V65–I, c. 3–4 sobre ii6–V7), continuación
  que acelera a semicorcheas y fragmenta (c. 5–6: escala que sube y bajada por miembros de medio compás; el La5 cruza
  la barra c. 5→6, y el Sol5 c. 37→38), cadencial con el ♯4 cromático (Re–Re♯–Mi, c. 7–8). El consecuente repite la
  presentación en bloque y cambia la cadencia (c. 15–16).
- **P4 (clímax en la textura).** Cuña: el violín sube en escalas de semicorcheas (c. 43–44) mientras el bajo baja en
  8.as La–Sol♮–Fa♯–Fa♮; la m.d. crece de acorde en acorde; sexta aumentada italiana con el Re♯6 en calderón; silencio
  general (c. 45). Llegada: la cabeza del tema ff en Mi6 sobre el 6/4 (c. 46), que resuelve el Re♯6, y la cima La6 en
  el tiempo fuerte del c. 47, un pulso, retardo 4–3 sobre el V7; las semicorcheas siguen en las dos manos (c. 46–47).
  El predominante alargado solo lo da el calderón: en 48 c. fijos no hay más sitio.
- **P5 (regreso como dúo nuevo).** Encajó tras corregirlo. El dúo nuevo «amplio» del plan (pedal de La c. 33–36 y una
  línea Do♯–Re–Si–Re♯–Mi) empató 1–1 con el bajo literal: un juez lo prefirió por la llegada a casa; el otro vio que
  la pedal borra la semicadencia del antecedente. El híbrido —la pregunta intacta (c. 33–36) y un solo cambio colocado
  en el portador de la promesa (Do♯3–Re3 en c. 37–38, donde la melodía canta el Sol♮ por primera vez)— ganó 2–0. La
  novedad del regreso la llevan, además, la textura (capa de semicorcheas) y el consecuente, que se desvía al clímax.

## Selección con J2 (todo en `juicios.jsonl`; cada juicio, un subagente nuevo; los dos órdenes)

- **Ancla del tema** (12 juicios; anclas Mozart K. 458/IV y K. 428/IV, del corpus de anclas): A gana 2–0 en válidos
  (3–1 en brutos), B 2–1, C 1–3. Se elige A, el único que no pierde con ninguna ancla. Descartados 2 juicios que
  nombraban una obra real y 1 de confianza 2. Detalle en `tematico.md`.
- **Particellas**: dúo nuevo (a) frente a bajo literal (b): 1–1. Híbrido (c) frente a b: 2–0 (confianza 2 los dos).
- **Clímax**: Z (cabeza en Mi6 que resuelve el Re♯6 y cima La6 en el c. 47, retardo 4–3) frente a X (La6 de golpe en el
  c. 46 y cascada de escala): Z 2–0 («la cima se gana con la célula del tema»). Por eso `[climax] compas = 47`.

## Analizador

`analizar.py --plan`: **0 errores, 0 avisos**, con 11 avisos cubiertos por licencias con `aviso` (registro en el plan):
- `[armonía]` en c. 4, 5, 12, 13, 36, 37, 38, 41, 42, 43: notas de paso de la célula o de la escala de semicorcheas
  sobre el 1.er tiempo (dos o más semicorcheas ajenas cuentan como «acorde que no suena»); en el c. 38, el Sol♮5 es un
  retardo 4–3 sobre el IV.
- `[cadencias]` en c. 5, 13, 16: el analizador cuenta la tonicización V42/IV → IV6 como cadencia y la iguala con la CAP
  del c. 16; se repite porque el consecuente repite en bloque la presentación (rep.inmediata).

Corregido por el analizador durante F7 (no licenciado): 8.as y 5.as paralelas (c. 8→9, 15→17, 21, 22→23, 24→26, 39→40,
42, 44), sensible y 7.ª mal resueltas en voces interiores (c. 4→5, 7→8, 15, 21, 22→23, 27, 36→37, 39→40, 47→48), sensible
duplicada (c. 30, 36, 40, 42, 43), registro relativo (la m.d. tapaba al violín en el 14 % de los pulsos), bajo inquieto
(más oblicuo: pedal de La en c. 41–42, Fa♯ y Si repetidos en la copla) y piano cambiante (la copla fija su figura: el
bajo en corcheas repetidas en B1 y B2). Detectores informativos de G1: choque de manos 0 %, roce largo 4 % (c. 22, 47:
el 4–3 de la copla y el retardo del clímax), hueco grave 6 % (c. 18–19, 40).
`validar_plan.py`: 0 errores, 1 aviso orientativo (clímax al 98 %; ver fricciones).
`evaluador.py` (diagnóstico): z = −2,72, dentro de P10–P90 de los maestros (−2,9 a +3,0) pero en el lado del menor en
los tres tramos; superficie y forma en banda; bajo hacia el menor y capas hacia el LLM (el acompañamiento abarca mucho:
del La1 a las semicorcheas de la m.i. en Do♯4–Mi4; seis disposiciones distintas).

## Fricciones del método en lo rápido

1. **Clímax al 98 %.** El validador espera el clímax de lo rápido al 60–75 %; el encargo fija 16 + 16 + 16 con el
   estribillo cerrando en la tónica, y en lo brillante el clímax va a la coda. Sin coda propia, la cola de A2 hace de
   coda y el clímax cae en el penúltimo compás. El aviso queda (es orientativo y no se licencia).
2. **P1 no cabe tal cual en 2/4 a 132**: los tres planos se funden en dos (bajo + línea a dos voces) en A1; solo la
   capa de semicorcheas de A2 separa un centro. La voz interior apenas pasa el P10 (17 %).
3. **P2 choca con el brillo del encargo**: si la cuerda canta toda la copla, el bariolage no tiene sitio; aquí canta
   la primera vuelta y figura en la segunda (portador nuevo, rep.inmediata).
4. **P5 «dúo nuevo» amplio estorba en un estribillo de rondó**: una pedal de 4 c. borra la pregunta del antecedente;
   lo que J2 premia es un cambio pequeño y colocado donde pesa (el portador de la promesa), más la textura.
5. **Analizador y la célula rápida**: las semicorcheas de paso en el 1.er tiempo (el idioma del estribillo rápido)
   cuentan como «notas ajenas» del acorde; 10 de las 11 licencias son eso. También cuenta como cadencia la
   tonicización de IV.
6. **J2 con kits reducidos**: en el ancla, la reducción a tres líneas no deja ver la textura (bien para el tema); en
   las particellas y el clímax no hay ficheros «-completa» y dos jueces lo señalaron; los juicios de particellas
   salieron con confianza 2–3.
7. **Promesa y doblajes**: el Sol♮ como 7.ª de V7/IV en el bajo y en la melodía a la vez daba la 7.ª doblada y 8.as;
   el ancla lo vio. La solución (la melodía salta el Sol♮ hasta el regreso) mejoró la promesa: sube del bajo a la
   melodía.
