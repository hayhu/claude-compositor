# Investigación (F1): Vals del último baile

## Estilo y memoria

- Estilo romántico; carácter «vals de concierto» (`caracteres.md` §5.2): melodía con notas largas que cruzan la barra,
  el chunda-chunda variado (el 3.er tiempo calla, la corchea anticipa), contracantos en el pulgar de la m.i.
- Perfil de gusto (`memoria/perfil-gusto.md`): el Rondó brillante es su favorito (violín, brillante, una célula que
  se transforma, la promesa del Fa♮); le gusta el piano cantando en tramos largos; los cambios bruscos de sección le
  pierden; el clímax «agudo y luego bajar» le suena a fórmula; finales cerrados; ~2 min; lo que vuelve debe volver con
  algo distinto (textura, registro, armonía o instrumento); nada de comienzos lentos y graves; ♩ ≤ 144.

## El andamio: Chopin, Vals op. 64 n.º 1 (re♭ mayor), `chopin-op64-1`

Esqueleto (`capas_m21.py matriz|bloques chopin-op64-1`), 140 compases a ♩ = 216 (aquí, a ♩ = 144):

| Bloque | Compases | Unidades | Qué vuelve y qué cambia debajo |
|---|---|---|---|
| Arranque | 1–4 | 4 | la figura perpetua sola (la m.d. gira en torno a La♭: Sol–La♭–Do–Si♭), sin bajo |
| A, período | 5–20 | 8 + 8 | el consecuente (13–19) repite 7 c. del antecedente literales y cambia la cadencia (c. 19–20): repetición inmediata con **un** cambio hacia la meta |
| A, continuación | 21–36 | 8 + 8 (con elisión en 36) | 29–31 ← 21–23 con **bajo, armonía y textura** cambiados (3 de 3 compases) |
| (repetición de signo) | 37–52 | 16 | 37–51 = 21–35 literal: es la repetición escrita de un `||: :||` (sin cambio, permitida) |
| Trío *sostenuto* | 53–88 | 8, 8, 8, 8, 4 | la melodía (La♭4 blanca y la nota del 3.er tiempo que sube por semitonos Mi♭–Mi♮–Fa) vuelve literal en 61, 69 y 77; **el bajo cambia en cada vuelta**: La♭2 (53) → Do3 (61, 69) → Do3 tenido como pedal y Do♭3 → Si♭2 cromático (77–80). La cadencia también cambia (64, 80) |
| Costura | 85–88 | 4 | un La♭4 tenido (trino) cuatro compases: un hilo de nota común lleva al regreso |
| Reexposición | 89–135 | da capo | 89–93 ← 3–7 con el bajo y la textura cambiados (el bajo entra antes); 101–135 = 13–47 literal (da capo) |
| Final | 136–140 | 5 | cadencia con escala que baja |

- Proporciones: A + continuación 52 (37 %); trío 36 (26 %); reexposición 52 (37 %). Clímax: no hay uno solo; el
  techo (Re♭6) cae en la continuación de A (c. 24) y vuelve con ella.
- Densidad: la unidad de 4 c. del período suena 2 veces en 32 (5–8 y 13–16); la sección de continuación entera se
  repite **solo** como repetición de signo. Asimetría: la continuación tiene la elisión de 36 y el trío cierra con 4
  (85–88); 3 de 10 unidades no son de 8.
- Lo que cambia en cada regreso interno: bajo (en 4 de 5), armonía (4 de 5), textura (4 de 5), dinámica. El portador
  no cambia nunca (es piano solo): en el dúo, el portador es la capa que el violín y el piano pueden añadir.
- Ritmo armónico: el bajo cambia en casi cada compás aunque el acorde dure dos o cuatro (Re♭–Fa–Re♭–Fa bajo I en
  5–8): la «armonía» del vals se mueve por el bajo.

**Lo que tomo:** el arranque con la figura sola; el período con consecuente que repite y cambia la cadencia; una
continuación que modula y cuyo regreso cambia el bajo; un trío lento *de escritura* (no de tempo) cuya melodía vuelve
literal sobre un bajo que cambia cada vez; la costura con una nota tenida; la reexposición con el bajo cambiado al
principio. **Lo que no tomo:** la repetición de signo de la continuación (con 2–3 minutos no hay sitio) ni el da capo
literal (la A′ se comprime y su bajo es otro); ni una nota.

## Tres rasgos técnicos que emularé

1. **El bajo, la capa que cambia en el regreso** (Chopin op. 64/1, trío, c. 53 → 61 → 77). La melodía de B vuelve
   literal tres veces; debajo, el bajo pasa de la fundamental (La♭) a la 3.ª (Do) y, la última vez, a un pedal con
   un Do♭ cromático que baja a Si♭. *Dónde*: B (mi mayor) — b1 con el bajo en la fundamental, b1′ con el bajo en la
   3.ª y bajada por grados (y el canto en el piano), y su regreso en la coda (do mayor) con un pedal de tónica y la
   línea cromática del bajo.
2. **Motor y nota larga** (Chopin op. 64/1, c. 5–9; y el vals de concierto, `caracteres.md` §5.2). La figura de
   corcheas que gira en torno a una nota durante cuatro compases desemboca en una nota larga con puntillo en el agudo
   que baja por grados. *Dónde*: el tema de A, cuya célula gira en torno a Sol (Sol–La♭–Sol–Fa♯) antes de saltar
   fuera del pulso a la nota larga; y la preparación del clímax, donde el motor de corcheas pasa al violín y sube.
3. **La nota común como costura** (Chopin op. 64/1, c. 85–88; Schubert, el giro por mediante). Un La♭ tenido cuatro
   compases cose el trío con el regreso. *Dónde*: la entrada de B, el recurso firma: el violín sostiene el Si (3.ª de
   la dominante Sol) mientras el piano desliza el acorde de Sol mayor a Mi mayor; y el regreso, por el Mi♮ (la
   promesa), que pasa de tónica de B a 3.ª de Do7 (V7/iv) en la retransición.

## La obra real para el J2 final (que no es el andamio)

Chopin, Vals op. 69 n.º 2 (si menor), `chopin-op69-2`, vals con un trío en mayor (lirismo) y A en menor. Si el juez
lo reconoce, se descarta el juicio. (Alternativa: Brahms op. 39 n.º 10, del corpus pedagógico, más breve.)

## Errores frecuentes que amenazan a esta obra (`memoria/errores-frecuentes.md`)

| Riesgo | Por qué aquí | Cómo se evita |
|---|---|---|
| «Oom-pah» y organillo: acompañamiento idéntico en todos los compases | es un vals | el bajo y el acorde, en la m.i.; la m.d., socio (contracanto, el tema, imitación); una figura por sección, interrumpida en las cadencias; el 3.er tiempo a veces calla |
| Repetición anidada y regreso quieto (Scherzo del reloj) | el vals repite períodos | el consecuente cambia la cadencia; ningún bloque de 4 c. idéntico más de 2 veces en 32; cada regreso cambia el bajo y otra capa |
| Superficie pobre (nada más rápido que la negra; bajo con un ritmo) | un vals tiende al bajo en el 1.er tiempo | la célula ya lleva corcheas; el bajo con ≥ 3,5 ritmos por 16 c. (negra, blanca con puntillo, negra con puntillo + corchea, corcheas de paso, silencio en el 1); armonía que cambia en ≥ 80 % de compases |
| Bloques todos de 8 | idem | una unidad no múltiplo de 4 en cada sección de ≥ 16 c.: extensión cadencial en A2, compresión en A′, la costura de 3 c. |
| Clímax coronado y no ganado | coda brillante | línea que sube con el motor de corcheas; nada del piano por encima de la cima; la cima vuelve (bordadura) |
| Cambio de sección brusco | la mediante cromática | nota común tenida (Si) y la dominante prolongada antes; la vuelta por el Mi♮ preparado |
| 8.as entre voces del piano y el violín; sensible doblada; 7.ª que sube | errores de H6 y del Rondó | tras cada sección, `analizar.py`; la voz superior del piano por debajo de la melodía o en 3.as/6.as |
| Tempo excesivo; comienzo lento y grave | gusto | ♩ = 144 fijo; el arranque es *f* y en el registro medio |
| Final que suena a «no supo terminar» | — | cadencia perfecta en do mayor, con la 3.ª (Mi♮) arriba, sin final abierto |
