# Investigación: Minueto en re

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo leído

- `references/adn/bach.md` (la ficha del grupo; el Anh. 114 es hoy de Petzold, pero está en el Cuaderno de Anna
  Magdalena y en el mismo idioma). Lo que aplica a un minueto de 16 c. para dúo de cuerda:
  - §4 **un valor dominante por voz y el complementario en la otra**: corcheas arriba, blancas y negras abajo; cuando
    la melodía se para, el bajo se mueve (ritmo complementario);
  - §6 **binaria de danza**: A (I → I o V) ‖ B (V → … → I), con el material de la cabeza al principio de B; «un
    movimiento, un afecto, un material»; empieza directamente con el tema;
  - §1 y §5 **imitación** entre las voces (la cabeza que reaparece en el bajo) y **dos voces reales**, sin relleno;
  - §2 **melodía compuesta**: una sola línea que deja oír dos voces (nota aguda que se mueve sobre una nota que
    vuelve);
  - §3 cadencias: la compuesta con 4–3 sobre V en la final; nada de sexta aumentada; la armonía, diatónica con
    alguna dominante secundaria hacia V.
- `references/autenticidad.md`: delatores del pastiche que amenazan aquí: **plantilla rítmica del bajo** (la
  misma figura en cada compás), **puntuación uniforme** (cada cadencia igual), **catálogo** (más de 2 colores cada
  8 c.), **forma cuadrada con regreso simbólico**, **registro moderno** (el bajo por debajo de Do2). Señales de
  autenticidad que caben en 16 c.: **bassetto** (el bajo sube al tenor y vuelve de golpe al grave para la
  cadencia), **bloque transportado** (la cabeza entera en otra tonalidad o registro, lógica de ritornello),
  **ornamentación escrita irregular** (no igual de un compás a otro).
- `references/disminucion.md`: la nota estructural en su sitio y la disminución por grados (65 % de grados, 12 %
  de 3.as en el barroco cantable); la célula en ≤ 35 % de los compases con el mismo ritmo exacto; el regreso se
  adorna algo más que la primera vez (un adorno nuevo, no una capa entera).
- `references/caracteres.md` no tiene ficha de minueto barroco (la del scherzo dice que el scherzo sale del
  minueto, más rápido); vale el paquete de lo rápido con las cifras leídas a escala (16 c.).

## Obra real de andamio (`proc.andamio`)

- **Obra y fuente**: Minueto en sol, BWV Anh. 114 (Cuaderno de Anna Magdalena, 1725; C. Petzold), edición
  Bach-Gesellschaft de Mutopia: `repertorio/corpus/fuentes-convertidas/petzold-anh114/anna-magdalena-04.ly`
  (corpus pedagógico, `petzold-anh114`). Es la obra que el usuario acaba de oír (arreglo para violín y
  violonchelo, `docs/investigacion/memoria-bach/minueto-sol-violin-chelo.ly`). Mismo género, misma plantilla (dúo
  melodía–bajo, sin voces interiores), mismo compás. Duración: el doble (32 c. sin repeticiones); nuestras
  proporciones son las suyas a la mitad. **No se toma ni una nota.**
- **Esqueleto** (32 c.):
  - 1.ª parte, c. 1–16, período de 8 + 8 en sol: antecedente c. 1–8 a la semicadencia (V, c. 8, con apoyatura);
    consecuente c. 9–16 a la CAP en I (c. 16).
  - 2.ª parte, c. 17–32: c. 17–24, a la dominante (re), con la CAP en re en el c. 24 y el Do♮ del bajo que la
    convierte en V7 de sol; c. 25–32, de vuelta en sol: la cabeza reelaborada (melodía compuesta sobre una nota
    que vuelve, c. 25–26), 10.as paralelas que bajan (c. 27), escala que sube sobre pedal de 5 (c. 29) y CAP final
    con caída de 8.ª en el bajo (c. 31–32).
  - La cima del violín (sol5), en la 2.ª parte, c. 17 y c. 22, en la región de la dominante; ningún clímax
    romántico: el punto más alto es la entrada de la 2.ª parte.
- **Mapa de repeticiones**:
  - c. 9–14 = c. 1–6 en la melodía, **literal** (con los mordentes); debajo **cambia el bajo**: de notas largas
    (blancas con puntillo) a negras que caminan, y en el c. 12 el bajo toma la figura de corcheas que baja que la
    melodía tocará en el c. 13 (imitación anticipada). La cadencia cambia (c. 15–16, CAP en lugar de la
    semicadencia del c. 8). Es `rep.inmediata` con la capa del bajo animada, un caso del maestro barroco.
  - La cabeza no vuelve literal en la 2.ª parte: su **ritmo** (negra + cuatro corcheas) abre la 2.ª parte en la
    dominante (c. 17, 19) y una variante reelaborada (negra + dos corcheas + negra, sobre nota que vuelve) abre la
    vuelta a la tónica (c. 25–26).
  - Clases de compás (a mano; no hay `anatomia.py`): literal ~19 % (c. 9–14), transportado ~10 % (c. 6 de 5,
    c. 26 de 25, c. 19 ≈ 17), variado ~25 %, nuevo ~46 %. Lo nuestro debe quedar a < 15 puntos.
- **Su bajo**:
  - c. 1–6: notas largas que bajan por grados (si–do–si–la–sol), **oblicuo** bajo las corcheas de la melodía;
  - c. 7: negras que deletrean el acorde; c. 8: **el bajo contesta en corcheas** mientras la melodía se para en la
    blanca con puntillo de la semicadencia (ritmo complementario);
  - c. 9–15: negras que caminan y la imitación de corcheas (c. 12);
  - 2.ª parte: saltos de 8.ª en las llegadas (c. 20, 24), acordes sincopados (c. 25–26), 10.as paralelas con la
    melodía (c. 27), un silencio (c. 28), pedal de 5 bajo la escala (c. 29), caída 1–5–1 al final (c. 32).
  - Ámbito: sol1–re3 (19 semitonos). Cuando se queda (c. 1–6, c. 29), se mueve la melodía en corcheas.

Otras piezas del grupo leídas para el idioma (no son andamio): Bach, BWV 817, Menuet (mi mayor; la 1.ª parte en 8 c.
que van a la dominante, con un compás de corcheas y uno de negras en acordes alternados) y Petzold, Anh. 115 (sol
menor). La primera será **real del ancla** (F5), no modelo de tema.

**Proporciones a la mitad** (nuestros 16 c.): 1.ª parte c. 1–8 (antecedente 1–4 a la semicadencia, consecuente
5–8 a la CAP en I); 2.ª parte c. 9–12 a la dominante (CAP en la, c. 12, que el Sol♮ vuelve V7 de re) y c. 13–16
de vuelta en re con la cabeza y la CAP final.

## Rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **(Bajo)** Ritmo complementario en la llegada: cuando el violín se para en la nota larga de la semicadencia, el violonchelo baja (o sube) en corcheas por grados hasta la nota del compás siguiente; el resto del tiempo, el bajo va en blancas y negras bajo las corcheas del violín (oblicuo). | Anh. 114, c. 8 (y c. 1–6 para el oblicuo); `adn/bach.md` §4 | c. 4 (semicadencia) y c. 12 (llegada a la dominante, el recurso firma) |
| 2 | **(Bajo)** En el regreso, el bajo cambia de registro y de paso: sube al registro de tenor (*bassetto*) y camina en negras bajo la cabeza literal, y vuelve de golpe al grave para la cadencia final con el salto de 8.ª. | Anh. 114, c. 9–15 (el bajo que se anima bajo la melodía literal); `autenticidad.md` §2 (*bassetto*) | c. 13–16 |
| 3 | **(Melodía e imitación)** La cabeza vuelve entera en otra tonalidad y en otra voz al abrir la 2.ª parte (lógica de ritornello): el violonchelo la canta en la dominante mientras el violín se queda en una nota larga y luego le contesta. Una secuencia de 2 eslabones con la célula, el 3.º roto hacia la cadencia. | Anh. 114, c. 17–21 (el ritmo de la cabeza en la dominante); `adn/bach.md` §1 y §5 (imitación, la cabeza en el bajo) | c. 9–11 |
| 4 | **Adornos escritos, pocos y en su sitio**: mordente en la negra del tiempo fuerte (una vez por parte, no en cada aparición de la cabeza), apoyatura breve antes de la semicadencia; nada de trinos en serie. | Anh. 114, c. 3, 5, 8 (mordentes y apoyatura); escucha del usuario de m32 | c. 4 (apoyatura), un mordente en la 1.ª parte y otro distinto en la 2.ª |

## Búsquedas adicionales

- ¿Hay otros minuetos del Cuaderno o de Bach en el corpus? → `repertorio/corpus-pedagogico.toml`: Petzold Anh.
  114 y 115 (grupo `pedagogico-menor`: el corpus pedagógico pone a Petzold entre los menores), Bach BWV 817 y BWV
  814 Menuet; Mozart K. 2, Beethoven WoO 82 (en la prueba apartada: no se usa), Haydn Hob. XVI:28/II. →
  conclusión: el andamio es «menor» según el corpus; el método pide la banda del maestro, así que el tema se ancla
  frente a Bach (BWV 817) y Mozart (K. 2), no frente al Anh. 114.
- ¿Grupo de estilo para `perfil_estilo.py`? → no hay grupo «minueto barroco»; se compara con las obras sueltas
  (`petzold-anh114`, `bach-bwv817-menuet`) si la herramienta lo admite, y con `ampliado-cuerda-sola` (Bach, suites
  para violonchelo, minuetos incluidos).

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - **La huella del método** (H8): escribir desde el plan armónico, un acorde por compás y la melodía encima →
    aquí, la línea primero: el dúo nota contra nota, y la armonía se lee en él.
  - **Bajo inquieto** en las rápidas (nota nueva en cada pulso) → el bajo en blancas con puntillo mientras el
    violín corre, y que camine solo donde lo dice el plan.
  - **Rearmonizar la repetición** del consecuente → si la melodía repite, el bajo repite sus notas.
  - **Salto de manual** (3.ª–6.ª en tiempo fuerte, rellenada enseguida) → el salto amplio, a contratiempo.
  - **8.as paralelas** al copiar en el bajo un salto de la melodía; **sensible doblada** (aquí no hay tercera voz,
    pero el violonchelo y el violín no deben llegar juntos a la sensible).
  - **Repetición anidada** (la misma unidad de 4 c. idéntica en todas las capas) → con 16 c., ninguna unidad de 4
    c. idéntica dos veces.
  - **Gesto final que evoca una obra célebre** → revisar la cadencia final frente al Anh. 114.
- De `memoria/perfil-gusto.md`:
  - prefiere lo cantable y familiar, y que lo que vuelve **vuelva con algo distinto** (aquí: el bajo cambia en cada
    regreso de la cabeza);
  - los finales abiertos le suenan a «no saber terminar» → CAP final clara;
  - le sobraban adornos «parecidos a trinos» en m32 → mordentes contados, sin trinos;
  - no le gusta el violonchelo muy grave y lento → el violonchelo en Re2–Re4, el grave solo en las cadencias.
