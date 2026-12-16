# Investigación: Csárdás

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo y fichas leídas

- `references/estilos/romantico.md`: mediantes cromáticas «para cambiar de luz entre secciones»;
  pedales largos en introducciones y codas; ornamentación (grupetos, apoyaturas breves) en los
  regresos del tema; *rubato* en los culminantes.
- `references/caracteres.md` §0 y §5.3 (csárdás): *lassú* con puntillos, en la cuerda Sol, *portamento*
  y *rubato*; *friss* con *spiccato*; aceleración por bloques de tempo (Monti: siete bloques); los
  errores del género: «escala húngara en cada compás (caricatura); *lassú* sin *rubato*; *friss* sin
  frenazos». Monti, *Csárdás* (1904): re menor → re mayor (con armónicos en el *Meno, quasi lento*) →
  re menor → re mayor.
- `references/adn/liszt.md`: *lassan* declamatorio → *friska* que acelera; escala gitana con las dos
  2.as aumentadas (♭3̂–♯4̂ y ♭6̂–7̂); transformación temática (el mismo tema, lírico y luego de danza);
  `i | iv (con ♯4̂ en la melodía) | V7 | i`; «recitativo + tema»; apoteosis *ff* del tema transformado.
- `references/adn/bartok.md`: bordones y adornos del violín campesino; *parlando-rubato* (lento) frente
  a *tempo giusto* (rápido); centro tonal «por insistencia» (pedal, ostinato), con un acorde extraño
  (♭II) que resuelve por movimiento de voces.
- `references/adn/brahms.md` (Danzas húngaras): se miran solo el acento en la 2.ª parte y las paradas
  antes de cada bloque. Se evita su n.º 1, también en sol menor (ver `encargo.md`).

## Tres rasgos técnicos que emularemos

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | ***Rubato* escrito del verbunkos**: el ritmo lombardo (semicorchea + corchea con puntillo) en el ataque de la nota expresiva, puntillos dobles (♪.. ♬) en las notas de paso, grupos irregulares (5, 6 y 7 en un pulso) en las bajadas ornamentales y calderones breves sobre la nota que «se escucha». Los ornamentos van escritos (mordentes, grupetos, notas de adorno), nunca improvisados por el intérprete | Popper, *Rapsodia húngara* op. 68 (la introducción para violonchelo, *parlando*); Liszt, *Rapsodias húngaras* (el *lassan*, «Lento a capriccio»); Monti (el *Largo* inicial) | *Lassú* (c. 1–16): el tema en la cuerda Sol (c. 3–6), el ascenso rapsódico (c. 11–14) y la cadenza (c. 15–16) |
| 2 | **Aceleración por bloques, con frenazos**: cada oleada del *friss* tiene su tempo, su tonalidad y su técnica del violonchelo, y termina en una parada (calderón, *ritenuto* o silencio general) antes de la siguiente; la última pasa de *Tempo I* a *Presto* | Monti (siete bloques: *Allegro vivo*, *Molto meno*, *Meno, quasi lento*, *Allegro vivace*, *Molto più vivo*); Brahms, *Danzas húngaras* (paradas antes de cada bloque) | *Friss* (c. 17–116): oleada I (♩ 126 → 138), II (♩ 144), *Meno mosso* (♩ 84), III (♩ 138 → 160), *Presto* (♩ 176) |
| 3 | **El piano como *cimbalom***: en el *friss*, notas repetidas en semicorcheas (el golpe de las mazas), trémolo de bordón medido en la mano izquierda (5.ª vacía Sol–Re que alterna) y acordes cortos con apoyatura (`\acciaccatura`) en la parte débil. En el *lassú*, en cambio, acordes de «tárogató»: arpegiados lentos (`\arpeggio`) y respuestas ornamentales en los silencios del violonchelo, como el acompañante de un *primás* | Liszt, *Rapsodias húngaras* (los pasajes de *cimbalom*: notas repetidas y trémolos); Bartók, *Danzas populares rumanas* (bordones de 5.ª vacía) | Oleada I y III (*cimbalom* completo), *lassú* (tárogató). Cada sección tiene otra figura (matriz de `plan.toml`) |

Además (de `composicion-global.md` §7, modelado formal, sin notas): el esqueleto de Monti, reducido a
tres minutos: un lento declamatorio, un rápido en el menor, un episodio en el mayor con armónicos, la
vuelta del menor y el final en el mayor. Me aparto de él a propósito en dos cosas: el episodio de los
armónicos no está en el mayor homónimo, sino en el V mayor (Re), alcanzado por mediante cromática
desde Si♭, y el clímax trae el tema del *lassú* dentro del *friss* (Liszt), que Monti no hace.

## Búsquedas adicionales

- **Escala gitana y su resolución.** Sol menor gitana: Sol La Si♭ Do♯ Re Mi♭ Fa♯. Las dos 2.as
  aumentadas suben a la nota siguiente por semitono: Do♯ → Re (♯4̂ → 5̂) y Fa♯ → Sol (7̂ → 1̂). Bajadas,
  el Do♯ y el Fa♯ solo caen por la 2.ª aumentada en la melodía (Do♯ → Si♭, Fa♯ → Mi♭) cuando no son
  sensibles de un V: así lo hacen los modelos, y así no se cruza la regla de la sensible del
  analizador. **Nunca la escala en cada compás**: la 2.ª aumentada vive en la célula y en sus
  transformaciones; las frases de respuesta son diatónicas (menor natural o dórica).
- **Cadencias del género.** Modal eólica (♭VII–i, sin sensible); frigia (iv6–V, el bajo Mi♭ → Re);
  semicadencia «húngara» sobre el ♯iv°7 (Do♯ Mi Sol Si♭ → Re); la auténtica, una sola vez en menor;
  cadencia rota hacia una mediante cromática. Fórmula rítmica de cierre del verbunkos: el *bokázó*
  («taconazo»), dos notas breves y una larga acentuada.
- **Armónicos naturales del violonchelo** (`cuerdas.md` §3): cuerda Sol: Sol3 Re4 Sol4 **Si4** Re5;
  Re: Re4 La4 Re5 Fa♯5; Do: Do3 Sol3 Do4 Mi4 Sol4. El Si4 es el 5.º parcial de la cuerda Sol (nodo
  cerca de la 3.ª mayor pisada, en primera posición): fácil y seguro. Es el recurso firma.
- ***Pizzicato* de mano izquierda**: solo sobre cuerdas al aire (se pulsa con un dedo libre de la
  mano izquierda) y entre notas de arco, nunca a la vez que una nota pisada de la misma cuerda. Se
  escribe con «+» (`\stopped`).

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - el clímax en una nota que ya ha sonado o a un semitono de una anterior: la cima (Mi♭5) se reserva;
    antes de la oleada III nada pasa del Si♮4 (que solo es el armónico) y, en notas pisadas, del Si♭4;
  - *ff* antes de la cima; descarga en un compás; *crescendo* de un compás;
  - la misma figura de acompañamiento 15 compases seguidos; la sección de contraste con el ritmo de
    la anterior;
  - «rit.» en texto plano (la agógica va como `\markup` y `\tempoOculto`, y se vuelve al tempo);
  - 7.ª y sensible duplicadas; acordes con 7.ª que suenan sin ella;
  - `pianoDin` y `pianoPedal` con compases de más: sumar por línea;
  - **la huella del método** (H8): que no suene «hecha igual» que el Rondó. Aquí no hay estribillo que
    vuelva, ni Alberti, ni Cad64 en cada cadencia, ni la alemana al V.
- De `memoria/perfil-gusto.md`:
  - prefiere lo cantable y que vuelva: el tema del *lassú* es una canción y vuelve dos veces (en el
    piano y en el clímax);
  - le gusta el piano cantando: el piano canta el tema en el *lassú* (c. 7–10) y en el *Meno mosso*;
  - los cambios bruscos le pierden: cada oleada se anuncia con su frenazo, y el paso de *lassú* a
    *friss* se oye venir (la cadenza acelera la célula hasta el motor del *friss*);
  - el clímax «agudo y luego bajar» le suena a fórmula: aquí el clímax es temático (vuelve el *lassú*)
    y lo que sigue no baja, acelera (*Presto*);
  - los finales abiertos le suenan a no saber terminar: final cerrado, *ff*, en Sol mayor;
  - le aburre lo lento sin contraste: el *lassú* dura ≈ 65 s y cambia de figura cada 4 compases.
