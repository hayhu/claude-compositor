# Notas del compositor: «La carta sin enviar» (m29, encargo danza-compuesta)

Tarantela en sol menor para violín y piano, 6/8, ♩. = 112, con anacrusa; 42 compases (≈ 45 s). Método 2.4
(`version_metodo = 2`) desde cero, con P1–P5 (`references/concepcion.md`). F0–F8 hechas; **F9 pendiente** (sin
crítico): la obra queda lista para la crítica, con la partitura en texto
(`salida/examen-m29-danza-compuesta/danza-compuesta.texto.md`, con el plan), las PNG, el PDF y el informe del
analizador en la misma carpeta.

## Concepto

Semilla de imagen (2.ª tirada): «Una carta que no se llegó a enviar». Recurso firma (tirada 12): un ostinato rítmico
del piano que se transforma en cada sección. La pluma corre y se atasca en una palabra: el tema gira sobre el Re
(Mi♭–Re–Do♯–Re) y cae; en si♭ mayor, la frase tierna a quien va dirigida (el giro aumentado al triple); al repetirla
se nubla (el Re♭: la palabra tachada), sube en cuña y la palabra tachada se reescribe Do♯ (6.ª alemana) hasta el
grito del clímax (Mi♭6 tenido sobre el 6/4); la duda sobre la dominante y la carta se dobla: el tema con otro bajo,
la cadencia rota y rehecha, Do♯–Re–Sol.

**Promesa:** el Do♯ de la anacrusa (♯4̂): en el giro del tema, como Re♭ en B (c. 25–28), como 6.ª alemana en el
clímax (c. 29) y en la última cadencia (Do → Do♯ → Re → Sol, c. 40–42).

## Forma (42 c.)

| Sección | Compases | Qué pasa |
|---|---|---|
| A1 | 0–8 | el tema como oración (P3): idea (c. 1–2) sobre el Sol tenido con su iv64 vecino, la idea sobre V (c. 3–4), continuación en secuencia hasta Do6 (c. 5–6), cadencial y SC |
| A2 | 9–16 | el piano canta el tema; el violín, motor en spiccato; la m.i. al galope; cambia un acorde (c. 12) y la cadencia (CAI) |
| B | 17–28 | si♭ mayor, su propio pie (♩.): el giro aumentado; 6 + 6; la 2.ª frase se nubla en el c. 25 y sube en cuña |
| RT | 29–32 | 6.ª alemana (c. 29), clímax en el 6/4 (c. 30, 71 %), la idea del tema en la cima sobre V (c. 31), pedal de Re |
| A3 (A′) | 33–42 | melodía literal sobre un bajo nuevo que baja por grados (P5), cadencia rota (c. 40), 6.ª aumentada y CAP |

Encargo: A 16 (8 + 8) ✓; B 12 en si♭ ✓ (más 4 de RT: el plan cuenta la RT aparte); A′ 10, cierra en la tónica ✓.

## Cómo entraron P1–P5

- **P1 (el piano en tres planos; la figura llega a la cadencia).** Entró, adaptado: en lo rápido el tercer plano no es
  una voz interior lírica sino el contracanto de la m.d. (A1) y, en B, el galope hecho línea en ♩♪ (O3), que se mueve
  cuando el violín tiene la nota larga. Piano socio 19 % (mínimo 15 %), «oom-pah» 2 %.
- **P2 (la cuerda canta en B).** Se cumple por construcción: el violín canta B. No hubo que forzar nada.
- **P3 (el tema como oración).** Entró entero: 2 + 2 + 4, con la idea sobre i y sobre V; la continuación sube por
  secuencia (el giro en Sol5 y La5 hasta Do6).
- **P4 (el clímax escrito en la textura).** Entró: la cuña (bajo que baja, violín que sube, c. 25–30), la capa de
  semicorcheas (c. 27–29), el predominante alargado (Mi♭7 → 6.ª alemana, c. 28–29), el abanico del piano en el 6/4 y
  el motor que sigue (clim.caracter). La forma del clímax la decidió J2 (ver abajo).
- **P5 (el regreso como dúo nuevo).** Entró: en A3 la melodía es literal y el bajo es otro, una escala que baja
  Sol3–Fa3–Mi♭3–Do3–Si♭2–La2–Sol2 (iv6, 7.ª disminuida sobre V con el Do♯ del giro arriba, V64 de paso). J2 lo
  premió en las particellas («cambia el bajo, no la melodía»).

## Elección con J2 (juicios en `juicios.jsonl`; respuestas en cada `kit/*/respuesta.md`)

- **Ancla del tema** (`ancla/`, 12 juicios, ninguno descartado): A 1 de 4, **B 2 de 4** (2–0 frente a Schumann
  op. 68/36), C 1 de 4; los tres pierden con Chaikovski op. 37/8 (0–2). Lo que los jueces premian del real: el pedal
  con voces interiores que se mueven, el martilleo de una nota mientras el bajo camina, la repetición que se desvía
  al final. Se llevó a F7 lo que cabe sin copiar notas: el Sol tenido bajo el iv64 vecino (c. 1–2 y 9–10), el
  contracanto de la m.d. y la repetición que cambia un acorde y la cadencia.
- **Particellas** (2): b (el mapa del plan) gana en los dos órdenes, con confianza 4.
- **Clímax** (3): a y b empatan 1–1 (sesgo de posición: cada juez eligió la segunda); c, que junta la conducción de a
  (alemana → 6/4 → V, sin 5.as) y la línea de b (célula agitada, Mi♭6 tenido en ff), gana 4–0.

## Analizador, licencias y evaluador

- `analizar.py --plan`: **0 errores y 0 avisos**, con 10 licencias `[armonía]` (`aviso = "armonía"`, una por
  compás: c. 1, 2, 3, 9, 10, 11, 31, 33, 34, 35): la nota ajena en el 1.er tiempo es el giro del tema
  (Mi♭–Re–Do♯–Re) o su caída de paso (Do–Si♭–La), y vuelve con el tema. 51 de 61 acordes del plan coinciden.
  Fórmulas de catálogo 4 (Cad64 2, 6.ª aum. 2: 5,3 por minuto, umbral 7,2).
- Avisos que se corrigieron en F8 (de 63 a 0): paralelas (14), sensibles duplicadas y sin resolver, 7.as, apoyaturas
  con su resolución a la vez, choque de manos, fórmulas (había 5 Cad64: la cadencial del tema pasó a VI–V),
  `[bajo inquieto]` (el Sol tenido de c. 1–2 y 9–10 dio el oblicuo que faltaba), `[piano socio]` y
  `[piano sin voz interior]` (el contracanto en ♩♪ de B), `[reexposición nueva]` (el c. 31 recupera la idea del tema
  en la cima), `[salto de manual]` y `[ritmo]` (tres compases de B y dos de A3 con otro ritmo).
- `evaluador.py` (diagnóstico, `salida/examen-m29-danza-compuesta/evaluador.txt`): todas z = −2,94 (en el borde del
  P10 de los maestros); superficie y capas hacia el LLM (el motor de corcheas, las bordaduras del giro, el piano
  lejos del bajo), bajo hacia el menor en A1–A2 (ninguna perfecta en tiempo fuerte), forma en banda (+0,84).

## Fricciones del método en este carácter

- **El ancla del tema premia lo que el dúo no ve.** Los tres candidatos perdieron con el real por el pedal y las voces
  interiores cromáticas, que la reducción a melodía + bajo + armonía deja ver pero que el dúo de F4–F5 no pide. En lo
  rápido, el tema se juzga con su ostinato: el dúo solo no basta.
- **Licencias `[armonía]` por construcción.** El giro cromático del tema pone dos notas ajenas en el 1.er tiempo cada
  vez que suena (10 compases); la comprobación no distingue la bordadura acentuada del motivo de un error.
- **Juez de posición en el clímax.** a frente a b dio 1–1 con cada juez eligiendo la segunda; el desempate del panel
  (juez de audio) no se puede usar en el examen. Escribir un tercer candidato que junta lo que cada juez premió y
  volver a juzgar (4–0) funcionó, pero sale del protocolo (§7: elegir, no pulir).
- **`[reexposición nueva]` frente a P4.** La cuña y la cima del clímax (c. 28–30) caen en el 60–80 % de la obra y el
  aviso las cuenta como material nuevo; hubo que meter la idea del tema en la cima (c. 31) para bajar del 32 %.
- **P1 en lo rápido.** El tercer plano no puede ser una voz interior larga sin romper el motor; aquí es el galope
  hecho línea. El canon de lo rápido (oom-pah ≤ 15 %, socio ≥ 15 %) y P1 empujan en la misma dirección.
- **B 12 + RT 4 frente a «B 12–16».** El encargo cuenta B entero; el plan separa la RT (clímax), así que B mide 12 y
  la RT 4: dentro del encargo sumadas (16), pero el plan las valida aparte.
- **`forma.vuelve`** queda por debajo de los 2/3 de lo rápido en sentido estricto (55 %; 83 % si se cuenta B como
  derivado del giro): en 45 s no cabe más regreso.
- **Proceso.** Se analizó tras cada cambio, pero sobre la obra entera generada por `candidatos/obra.py`, no sección a
  sección (el constructor escribe las 42 c. de una vez). La anacrusa obligó a corregir el constructor (`lyb.py`): el
  analizador cuenta la anacrusa en el c. 1, así que va en la línea del c. 1.
