# Defectos que G1 repite en nuestras obras (m26–m28, lentos), 16-12-2026

**Pregunta.** G1 (Gemini, a ciegas frente a una obra real del corpus) ha criticado 10 veces nuestros lentos. ¿Qué
defectos repite? ¿En qué fase se deciden? ¿Los cubre el método? ¿Qué cambiar en F5–F6 para que la primera versión
salga mejor, y no solo corregirla después?

**Fuentes.** De cada crítica, solo la sección de nuestra pieza y la «Respuesta del compositor»:

| Clave | Fichero |
|---|---|
| m26-ch1, m26-ch2 | `examen/obras/m26/lento-chelo/critica-g1-1.md`, `critica-g1-2.md` |
| m26-vl1, m26-vl2 | `examen/obras/m26/lento-violin/critica-g1-1.md`, `critica-g1-2.md` |
| m27-ch, m27-vl | `examen/obras/m27/lento-chelo/critica-g1-1.md`, `examen/obras/m27/lento-violin/critica-g1-1.md` |
| m28-ch1, m28-ch2 | `examen/obras/m28/lento-chelo/critica-g1-1.md`, `critica-g1-2.md` |
| m28-vl1, m28-vl2 | `examen/obras/m28/lento-violin/critica-g1-1.md`, `critica-g1-2.md` |

**Cómo se cuenta.** Una crítica cuenta una vez por defecto, aunque lo cite en varios puntos. Los compases son los de
cada versión criticada. El recuento es a mano. G1 a veces cita mal: «Do♯5 contra Do3» (m26-ch2 y m27-ch) era falso
las dos veces.

## Resumen

- **Diez de diez críticas** nombran choques sin preparar y 7.as o sensibles sin resolver. Son de escritura. El
  analizador y las rondas de G1 ya los corrigen.
- **Lo que no corrigen las rondas es de concepción.** Hay cinco defectos que aparecen en 6–10 críticas:
  1. **el piano delgado**: fórmula, a 1–2 voces, con el centro vacío (C1 y C2 juntos: 10 de 10; las costuras
     bruscas, C7, 7 de 10, van con él);
  2. **la cuerda sin canto en la B**: notas largas, enterrada bajo la m.d. (9 de 10);
  3. **el clímax**: llega sin preparar y la textura se para o adelgaza en la cima (9 de 10);
  4. **el tema en bloques de un compás**: el mismo molde rítmico en toda la obra (8 de 10);
  5. **el regreso pegado**: la melodía literal sobre un bajo nuevo, sin rehacer el dúo (6 de 10).
- **Tres de esos cinco los empuja el propio método:**
  - `mel.contracanto` pide la línea «más lenta que la melodía», y eso da la cuerda en notas largas de la B;
  - `tex.figura` pide una figura sostenida por sección, y eso da la fórmula invariable;
  - `bajo.regreso` y `rep.regreso-literal` juntos piden un bajo nuevo bajo la melodía literal, y eso da el regreso
    pegado.
- **Los avisos que existen no los ven:**
  - `[línea larga]` cuenta la nota larga del final de compás como cambio de figura, así que la melodía en bloques
    pasa;
  - `[piano sin voz interior]` cuenta si hay una línea, no cuántas voces reales ni si el centro está lleno;
  - `[hueco grave]` solo mira el bajo y la nota siguiente, sin umbral.
- **Las correcciones locales traen defectos nuevos.** En m28-vl2, dos de los cinco puntos nacían de arreglos de la
  ronda 1. En m27-vl, G1 critica un vi64 que él mismo había pedido en m26. En m27-ch, el Mi4 de c. 4 venía de quitar
  unas 5.as en m27. Es otra razón para subir la primera versión.

## 1. Defectos de concepción

### 1.1 Recuento

| # | Defecto | Críticas | Obras | Ejemplos (c.) | Respuesta del compositor | Fase |
|---|---|---|---|---|---|---|
| C1 | **Piano delgado y de fórmula.** m.d. a una voz o «bicordio en el fuerte, nota suelta en el débil»; acordes repetidos machacones; el mismo patrón de m.i. durante 15–22 c.; m.d. que dobla el bajo a la 8.ª. G1 pide «tres o cuatro voces reales en el registro tenor-contralto» | 9/10 (todas menos m27-vl) | las 4 obras | m26-ch1 c. 3–4; m26-ch2 c. 34, 36; m26-vl1 c. 1–8, 25–31; m26-vl2 c. 20–22; m27-ch c. 11–18; m28-ch1 c. 18–25; m28-vl1 c. 1–15; m28-vl2 c. 1–16 | Aceptado en lo local: se añade una voz o se rehace la figura compás a compás. El patrón invariable se defiende con `rep.inmediata` (m28-vl1) | F6 |
| C2 | **Huecos de registro.** De una 13.ª a más de tres octavas vacías entre el bajo y la m.d., o entre el piano y la cuerda aguda | 9/10 (todas menos m28-vl2) | las 4 | m26-ch1 c. 29 (3 oct. sobre La1); m26-ch2 c. 8 (13.ª); m26-vl1 c. 2, 30, 32; m26-vl2 c. 22, 28; m27-ch c. 27; m27-vl c. 22 (hasta Fa6); m28-ch1 c. 18–23 y 35; m28-ch2 c. 20, 23; m28-vl1 c. 20 | Aceptado casi siempre. Rechazado bajar el canto del piano en la B (m28-ch1, ch2) | F6 |
| C3 | **La cuerda sin canto en la B.** Notas largas «de relleno» o «inertes»; enterrada bajo la m.d. o en su registro más opaco; o el piano compite con una línea aguda por encima | 9/10 (todas menos m26-vl2) | las 4 | m26-ch1 y ch2 c. 19–23; m26-vl1 c. 17–19; m27-ch c. 19–20 (y el contracanto de la m.d., c. 11–18); m27-vl c. 17–19; m28-ch1 y ch2 c. 18–24; m28-vl1 c. 17–20; m28-vl2 c. 17–21 | **Rechazado ocho veces**: «es la decisión de forma» (`forma.b-lento`, `piano.md` §8, técnica 4). Se arreglan las verticales. En m28-vl2 se acepta en parte: el violín responde con línea propia en c. 19–20. m26-vl2 pone el intercambio de c. 17–18 entre lo que hay que conservar: lo que falla es la línea de la cuerda, no el intercambio | F3 (quién canta), F6 (cómo) |
| C4 | **Clímax mal ganado.** Llegada sin pivote (el «volantazo» a re menor); cima inmóvil; la textura se para, adelgaza o baja de registro en la cima; cima del tema gastada antes (Do6 en c. 4, clímax un semitono más arriba) | 9/10 (todas menos m28-ch2) | las 4 | m26-ch1 c. 24–25; m26-ch2 c. 24–27; m26-vl1 c. 4 y 21–24; m26-vl2 c. 20–23; m27-ch c. 24–25; m27-vl c. 22–24; m28-ch1 c. 35–37; m28-vl1 c. 29–31; m28-vl2 c. 30–31 | En parte. Aceptados la cima que se mueve, la 6.ª aumentada al 6/4, la figura que sigue en la cima y la cima nueva (Fa6). **Rechazados tres veces** (m26-ch1, ch2 y m27-ch) el pivote antes de la cadencia rota («recurso firma») y subir la m.d. en el *ff* (`piano.md` §6) | F2 (sitio), F6 (textura del clímax) |
| C5 | **Tema en bloques de un compás; molde rítmico.** La misma célula llena el compás y se repite 9–20 veces; un molde de dos compases en 8 pares; «fragmenta el discurso en bloques de un compás en lugar de una melodía larga» | 8/10 (menos m26-ch1 y m26-vl2) | las 4 | m26-ch2 (`1½ · 1 · ½`, c. 3–18 y 31–38); m26-vl1 (`1 · ½ · ½ · 2`, 11 c.); m27-ch (9 c.); m27-vl (cabeza 7 veces); m28-ch1 (`1 · ½ · 1 · ½`, 12 veces); m28-ch2 (16 de 43 c.); m28-vl1 (`3 · ½ · ½ \| 1½ · ½ · 2`, 8 pares); m28-vl2 (20 de 36 c.) | Rechazado: «es la célula del tema» (`mel.motivo`, `rep.inmediata`) y el analizador no da `[ritmo]`. En m28 se varió el ritmo fuera del tema. El balance de m28 ya decía que es de F5 y que dos rondas no lo arreglan | **F5** |
| C6 | **Regreso pegado.** La melodía literal (o un giro de la introducción) sobre un bajo nuevo, sin rehacer el dúo ni las voces: choques, 6/4 sin preparar, «reharmonización forzada contra una melodía reciclada», compases copiados sobre otra armonía | 6/10 | las 4 | m26-ch1 c. 25 y 39; m26-ch2 c. 31–36; m26-vl2 c. 28; m27-ch c. 31–34; m27-vl c. 25–29; m28-vl2 c. 13 y 20 | Aceptado en los choques. Rechazado cambiar la armonía del plan, porque G1 había mandado conservar el bajo cromático | **F4** (dúo del regreso) |
| C7 | **Costuras bruscas.** La figura se corta en la cadencia o antes del regreso; una textura nueva entra de golpe; la m.d. calla medio compás | 7/10 | las 4 | m26-ch1 c. 30–31; m26-ch2 c. 34; m26-vl1 c. 15–16; m27-vl c. 17 y 22; m28-ch1 c. 29 y 33; m28-vl1 c. 16 y 22–23; m28-vl2 c. 22 y 33 | Aceptado, salvo «graduar el paso a la B» en m27-vl: la B contrasta por textura | F6 |
| C8 | **Repetición literal** del consecuente o del regreso | 6/10 | las 3 versiones | m26-ch1 y ch2 c. 11–16; m26-vl1 c. 1–4 = 9–12 = 25–28; m26-vl2 c. 9–14; m27-vl c. 9–12; m28-vl2 c. 4 = 12 = 28 = 33 | Rechazado (`rep.inmediata`). Desde m27 cambia la textura: G1 deja de llamarlo «copia» y elogia la a′ de m27-vl. Lo que queda es el molde de C5 | F3, F6 |
| C9 | **Retransición o semicadencia estática.** Pedal de V de 4 c. con la m.d. que oscila; dos compases parados en V7 | 6/10 (5 «estática» y 1 «precipitada») | las 4 | m26-ch1 y ch2 c. 27–30; m27-ch c. 27–30; m28-vl1 c. 7–8 y 23–24; m28-vl2 c. 7–8 y 23–24. Al revés, m28-ch1 c. 26–28 (3 c.) | Aceptado el movimiento interno. Rechazado acortarla (`forma.retransicion`, `bajo.quietud`) | F3 (largo), F6 (qué se mueve) |
| C10 | **Forma cuadrada.** Cuatro bloques de 8 + 2 de coda | 4/10 (las 4 del violín) | violín | m26-vl1 y vl2 punto 5; m27-vl «Por qué»; m28-vl2 punto 5 | Rechazado: el encargo fija 8 + 8 + 8 + 8. Las elisiones de m27 no se oyeron como forma: G1 las leyó como cadencias mal resueltas y saltos bruscos | F3 y F5 (agrupación dentro del 8) |
| C11 | **Cadencias planas.** Semicadencia sin 3.ª o sin 6/4; cierre de A débil; la sensible queda colgada en la semicadencia | 6/10 | las 4 | m26-ch2 c. 10 y 17; m27-vl c. 7–8; m28-ch1 c. 9; m28-ch2 c. 17; m28-vl1 c. 7–8; m28-vl2 c. 7 | Aceptada la conducción. Rechazados el 6/4 (`cad.formula`: como mucho 2), la CAI en 3̂ y la elisión («recurso firma») | F4 |

### 1.2 ¿Lo cubre el método?

| # | Regla o aviso que lo trata | Estado |
|---|---|---|
| C1 | `piano.voz-interior` / `[piano sin voz interior]` (fracción de compases con línea ≥ 0,27); `tex.figura` / `[piano cambiante]` `[acompañamiento]`; `bajo.ritmo` (> 18 c. con el mismo ritmo) | **Existe pero no basta.** Nuestras obras dan el 41–55 % de compases con línea y pasan, pero G1 sigue viendo un piano delgado: el aviso cuenta si hay una línea, no cuántas voces reales hay ni si el registro medio está lleno. **`tex.figura` empuja hacia la fórmula**: una figura sostenida por sección, sin decir que se adapte en la cadencia |
| C2 | `[hueco grave]` (umbral `None`: solo nombra sitios, porque es la textura del vals); `bajo.grave` / `[registro]` (el bajo a ≤ 10.ª de la voz siguiente); `piano.registro` | **No existe para el hueco medio y agudo.** Nada mide el vacío entre la m.d. y la cuerda, ni entre capas del piano. El del bajo no avisa en lo lento |
| C3 | `forma.b-lento` (la B con segunda línea: «el tema en el piano y la cuerda en contrapunto»); `piano.portador`; `mel.contracanto`; `piano.md` §6 y §8 | **Choca.** `mel.contracanto` define la línea secundaria como «más lenta que la melodía», y en la cuerda eso son notas largas. El método elige la opción 3 en las cuatro obras. **Choca también con el encargo**: «el violonchelo canta», «el violín canta». Ningún aviso mide si la cuerda canta en la B |
| C4 | `clim.ganar` (subida de ≥ 2 frases; «no se gana con compases de pedal»); `clim.caracter` (la figura sigue); `tex.curva` (la textura más densa en el clímax; sin aviso, solidez H); `[clímax]` (solo la duración de la cima y la dinámica); `mel.cima` / `[cima reservada]`; `eng.sorpresas` (sorpresas preparadas) | **Existe pero no basta.** `tex.curva` no se mide. **Choca con `piano.registro` y `piano.md` §6** («en *f* el piano tapa al violonchelo»): el compositor adelgaza o baja la m.d. en la cima para no tapar. La cadencia rota sin pivote cumple el «recurso firma», pero G1 la oye sin preparar tres veces, contra `eng.sorpresas` |
| C5 | `mel.motivo` («ritmo fijo, altura móvil»; célula en el 45–68 % de los compases); `[ritmo]` (un ritmo de compás ≤ 35 %, los tres primeros ≤ 65 %); `mel.olas` / `[línea larga]`; `mel.miembros` (miembros de 3,3–3,5 c., sin aviso) | **Existe pero no basta, y `mel.motivo` empuja.** `[ritmo]` mide compases sueltos: un molde de dos compases reparte sus dos ritmos y pasa (m28-vl). `[línea larga]` da por buena la frase si hay una nota larga, y el bloque de un compás termina siempre en una. Nada pide que la continuación cambie de ritmo |
| C6 | `rep.regreso` (en el regreso cambia una capa, el bajo primero); `bajo.regreso` (el bajo cambia en el 75 % de los regresos del maestro); `rep.regreso-literal` (≥ 1 regreso literal de ≥ 8 c.); `arm.disonancia-suelta` (su enunciado ya dice «al cambiar una capa, se revisan las otras») | **Las reglas, juntas, lo producen.** Piden la melodía literal y el bajo nuevo, pero no piden escribir el dúo del regreso en F4. `[disonancia suelta]` mide la tasa de toda la obra (≤ 4,1 %), y el regreso queda diluido |
| C7 | `forma.frontera` (preparar el cambio en los últimos 1–2 c.; sin aviso); `tex.figura` | **Existe sin aviso.** No se comprueba |
| C8 | `rep.inmediata` (desde m27: con melodía, bajo y armonía iguales, cambia la textura) | **Cubierto.** Lo que queda es C5 |
| C9 | `forma.retransicion` (liquidar la cabeza sobre V; ≥ 2 c., ≥ 4 tras la sección más lejana); `bajo.quietud` | **Existe.** Falla la realización: la m.d. oscila en lugar de liquidar. G1 pide además acortarla, y eso choca con la cifra de la regla |
| C10 | `forma.exposicion-cuadrada` (la primera exposición, 8 + 8); `forma.asimetria` (≥ 1 unidad irregular por sección, sin aviso; «como mucho una dentro del tema») | **Choca en parte:** el encargo y la regla piden 8 + 8. La irregularidad tiene que ir dentro del 8 (agrupación de la melodía), no en la forma |
| C11 | `cad.formula` (Cad64 y 6.ª aumentada ≤ 2 por obra); `cad.jerarquia`; `bajo.cadencias` | **Choca:** G1 pide el 6/4 en las semicadencias. Conviene mantener el tope y conseguir el peso con un retardo 4–3 sobre V, o con la 3.ª presente desde el primer tiempo |

## 2. Defectos de escritura (los corrigen las rondas)

| # | Defecto | Críticas | Ejemplos (c.) | Respuesta | Fase | Aviso | Estado |
|---|---|---|---|---|---|---|---|
| E1 | Disonancia sin preparar en el tiempo fuerte (9.ª menor, tritono, 7.ª M) | 10/10 | m26-ch1 c. 5; m26-vl1 c. 3, 15; m27-ch c. 3, 11, 21; m28-ch1 c. 7, 15; m28-vl1 c. 1, 3, 20, 25 | Aceptado casi siempre; las bordaduras del motivo se defienden (licencia) | F7 | `[disonancia suelta]` (4,1 %), `[roce largo]` (sin umbral), `mel.verticalidad` | Existe. El roce largo, que es el que más separa, va solo en la tabla |
| E2 | 7.ª o sensible sin resolver o resuelta antes de tiempo | 10/10 | m26-ch1 c. 29; m26-vl1 c. 12–13; m27-ch c. 20; m27-vl c. 2; m28-ch2 c. 9–10, 41; m28-vl1 c. 7, 28; m28-vl2 c. 8, 33 | Aceptado | F7 | `[séptima]`, `[séptima abandonada]` (sin umbral: no separa de los maestros) | Existe |
| E3 | 5.as u 8.as paralelas | 5/10 | m26-ch1 c. 3–4, 24–25; m27-ch c. 9, 34; m28-ch1 c. 37–38; m28-vl2 c. 28–29 | Aceptado | F7 | `[paralelas]` | **No basta**: no ve las paralelas separadas por una corchea de paso (m27-ch c. 34), y una licencia silencia todo el compás |
| E4 | Duplicación (sensible, 3.ª triplicada, 7.ª, 3.ª del bajo) | 6/10 | m26-ch2 c. 22; m27-ch c. 34; m27-vl c. 8, 29; m28-ch1 c. 13; m28-vl1 c. 30 | Aceptado, salvo la 3.ª del I6 tras el V43 (de manual) | F7 | `[duplicación]` | Existe |
| E5 | Falsa relación | 6/10 | m26-ch2 c. 24; m26-vl1 c. 5, 25; m27-ch c. 24; m28-ch1 c. 42; m28-vl2 c. 13–14 | En parte: falsa dos veces (la misma voz por cromatismo) | F7 | — | **No existe** |
| E6 | Bajo o arpegio de la m.i. anguloso (cae por debajo del bajo, salto de 10.ª, anticipación sobre la barra) | 6/10 | m26-ch1 c. 20–22; m27-ch c. 19; m27-vl c. 23–24; m28-ch2 c. 8, 32 | Aceptado | F6–F7 | `[bajo saltarín]` (solo el bajo estructural) | En parte |
| E7 | Enlace roto: retrogresión V7 → N6 o V7 → ii°6; 6.ª aumentada directa a V o invertida | 5/10 | m26-ch1 c. 4–5, 36–37; m26-ch2 c. 26–27; m26-vl1 c. 21–23; m28-vl2 c. 30–31 | Aceptado | F4 | `validar_plan.py` (no ve la inversión ni la retrogresión) | En parte |
| E8 | Choque o unísono entre manos, o la m.i. pisa a la cuerda; cruce | 4/10 | m26-ch1 c. 18, 38; m28-ch2 c. 18; m28-vl1 c. 19; m28-vl2 c. 28 | Aceptado | F7 | `[choque de manos]`, `[grave cerrado]` | **No basta**: el unísono de la m.i. con la cuerda no se mide |
| E9 | Tríada aumentada suelta | 3/10 | m26-ch1 c. 39; m28-ch2 c. 5, 13, 32; m28-vl1 c. 6, 17 | Aceptado | F7 | `[aumentada suelta]` (sin umbral) | Existe |

Los huecos de E3, E5 y E8 son de herramienta, no de concepción. Quedan apuntados aquí; no son objeto de este informe.

## 3. Lo que G1 manda conservar (no tocarlo al subir la base)

- El marco de la introducción y la coda sobre pedal, con la Picardía o el plagal mayor-menor: 10 de 10.
- La 6.ª aumentada como color firma del clímax, como intención: 5 de 10 (las cinco del violonchelo).
- Rehacer el regreso con otro bajo, como idea (el cromático que baja y el que sube): 6 de 10.
- La textura nueva de la a′ (contracanto de la m.d.) en m27 y m28: es lo que ganó m27 a m26.
- La célula de nota repetida y salto de 6.ª (m28-ch1), «si se desarrolla con mayor variedad rítmica y fraseo más
  largo».

## 4. Propuestas para F5–F6 (los cinco defectos de concepción)

Criterio: técnicas de oficio del repertorio, no reglas para agradar a G1. Ninguna entra en el canon sin pasar el
examen fijo (`examen/`), con la escala y los jueces de siempre.

### P1. El piano en tres planos, con el centro lleno (C1, C2 y C7) · F6

**Qué hace el compositor.** En `textura`, cada sección declara tres planos con su registro, no solo la figura:
- el bajo, como línea;
- el relleno armónico en el registro medio (Do3–Do5), con voces reales que conducen: notas comunes tenidas y
  semitonos;
- la línea: la voz interior o el halo.

Técnicas con nombre:
- la textura en tres planos de la canción sin palabras: canto, figura quebrada en el centro y bajo;
- la disposición abierta, con la 10.ª en la m.i. (Schumann, Brahms);
- las notas tenidas en las voces interiores mientras la figura se mueve.

Y la regla de oficio que falta en `tex.figura`: **la figura llega a la cadencia y cambia en la costura, no antes.** La
cadencia se escribe dentro de la figura, que se ensancha. No pasa a negras y blancas. Es `forma.frontera` llevada al
compás.

**Cómo se comprueba.**
- Un detector nuevo, «hueco medio»: más de dos octavas vacías entre la voz superior del piano y la cuerda, o entre dos
  capas del piano, durante un pulso o más. Umbral: el P90 de los lentos de cuerda y piano del corpus, por carácter
  (no el vals, donde el hueco es el género).
- «Voces reales»: la mediana de alturas distintas que suenan por pulso entre Do3 y Do5.
- «Figura cortada»: compases de cadencia en los que la m.i. deja la figura por valores de blanca o más.

Las tres se miden con los eventos de `salida/` y se calibran con `calibrar_escritura.py` o un primo suyo.

**Riesgos.**
- `piano.registro` y `piano.md` §6, que piden no tapar a la cuerda. El relleno va **por debajo** del violín y **en
  disposición abierta, sin la octava del solista** con el violonchelo.
- `[grave cerrado]`: el relleno no baja de Do3 con terceras.
- La sobrecarga: tres planos no son cuatro voces en cada pulso; la mediana del maestro manda.

### P2. La cuerda también canta en la B (C3) · F3–F6

**Qué hace el compositor.** El encargo dice «la cuerda canta». Cuando la B da el tema al piano (`forma.b-lento`,
opción 3), la cuerda no hace notas largas. Hay tres maneras, todas del dúo romántico:
1. **Diálogo por miembros:** el piano canta un miembro de 2 c. y la cuerda responde con el siguiente (pregunta y
   respuesta).
2. **Imitación:** la cuerda entra con la cabeza del tema de la B a la 8.ª o a la 10.ª, a un compás de distancia; en
   la segunda frase se cambian los papeles (*Stimmtausch*).
3. **Contracanto cantabile:**
   - en el registro de canto de la cuerda: violonchelo Re3–La4; violín en las cuerdas Re y La, no la Sol tenida;
   - con un gesto del tema por frase;
   - se mueve cuando el piano se queda.

La otra salida es la de los dúos reales: la cuerda canta el tema de la B y el piano toma el canto en el regreso, que
`piano.portador` ya prevé («a menudo en el 2.º regreso»).

**Corrección del canon.** `mel.contracanto` dice «más lenta que la melodía». Para la cuerda en la B debería decir:
«más lenta de media, pero con perfil: al menos un gesto del tema por frase, y nunca un compás entero de nota tenida
dos veces seguidas».

**Cómo se comprueba.** En las secciones con `melodia = piano`, la cuerda:
- % de pulsos con ataque;
- % de notas de blanca o más;
- registro mediano frente a su tesitura de canto;
- complemento: ataca cuando el piano se queda.

Se calibra con los dúos lentos del corpus donde canta el piano. `validar_plan.py` podría pedir licencia si el encargo
dice que canta la cuerda y la B entera va en el piano.

**Riesgos.**
- Perder el contraste de textura de la B (`forma.b-lento`). m25 lo perdió al «arreglarlo»: la segunda línea se queda,
  pero con perfil.
- Que la cuerda y la m.d. se pisen (`piano.registro`): el diálogo por miembros lo evita por construcción.

### P3. El tema como oración, no como cadena de compases (C5, C10 y lo que queda de C8) · F5

**Qué hace el compositor.** La célula manda en la **presentación** (idea básica de 2 c. y su repetición) y en los
regresos. La **continuación cambia de ritmo**:
- fragmentación 1 + 1 → ½ + ½;
- aceleración del ritmo armónico y de superficie;
- liquidación hacia la cadencia;
- la cadencia, con su propia figura.

Además:
- al menos una nota de la melodía cruza la barra cada dos compases (retardo, síncopa o nota tenida), para que el
  compás no cierre;
- la anacrusa enlaza los miembros;
- dentro del 8 fijo, miembros desiguales (2 + 2 + 4, 3 + 5) y, si hace falta alargar, la cadencia evitada y repetida
  («one more time»). La elisión de m27 no se oyó como forma: si se usa, la cabeza del tema entra en el mismo compás de
  llegada, con la cadencia completa.

Técnicas: la oración de Caplin (`esquemas-de-frase.md` §3), la *Fortspinnung* para la continuación, la liquidación,
el retardo sobre la barra y la frase que se expande (§4.3). En F5, cada candidato se escribe con su continuación, y
`tematico.md` dice qué cambia en el ritmo de los c. 3–4 y 7–8. El ancla de m28 ya lo dijo del candidato C: «el bloque
de 4 c. suena 4 veces sin crecer».

**Cómo se comprueba.**
- **«Molde por posición»**: la fracción de frases cuya segunda mitad repite el ritmo de la primera. Es la ventana de
  2 compases que le falta a `[ritmo]`.
- **«Cierre por compás»**: la fracción de compases en que la melodía acaba en su nota más larga y el siguiente
  empieza con un ataque nuevo, sin ligadura ni retardo que cruce la barra.
- Las dos se calibran con la voz melódica de los 75 lentos del corpus y se miden en m24–m28, que deberían salir fuera
  de la banda.
- `[línea larga]` debería dejar de contar como «cambio de figura» la nota larga que cierra cada compás.

**Riesgos.**
- `mel.motivo` («ritmo fijo»; célula en el 45–68 % de los compases): no choca si la célula vive en la presentación y
  los regresos (unos 50 % de los compases). No hay que bajarla del 45 %.
- `rep.inmediata`: no choca. Se repite el bloque, pero el bloque ya contiene su contraste.
- `forma.exposicion-cuadrada`: el 8 + 8 se queda; solo cambia la agrupación de dentro. Su `mala_lectura` ya prohíbe
  partir el período.
- El pastiche (el LLM lo varía todo): el cambio va en un sitio fijo, la continuación (`mel.repetir-cambiar`), no en
  cada compás.

### P4. El clímax se escribe en la textura (C4) · F2 y F6 (pasada v3)

**Qué hace el compositor.** Los candidatos de clímax de F6 cumplen cuatro cosas:
1. **Abanico de registro en cuña**: el bajo baja mientras la melodía sube.
2. **Más voces en el centro, no menos**: m.i. en 8.as y acordes abiertos de la m.d. por debajo del solista. Así se
   cumple `piano.registro` sin adelgazar.
3. **La figura sigue** en la cima (`clim.caracter`).
4. **Una llegada preparada por un predominante alargado**: iv6 o ii°7 de dos tiempos, y la 6.ª aumentada que resuelve
   al 6/4.

La cima del tema no se gasta en el c. 4: `[cima reservada]` ya lo vigila. La cadencia rota del «recurso firma» lleva
**un** acorde pivote. Basta uno para que se oiga como sorpresa preparada (`eng.sorpresas`) y no como «volantazo», que
es lo que G1 oyó tres veces.

**Cómo se comprueba.**
- La densidad del piano en el clímax ±2 c. (alturas distintas por pulso y ámbito total con la cuerda) ≥ P75 de la
  obra, y no menor que la de la frase anterior. Hoy `tex.curva` no se mide.
- Sin «hueco medio» (P1) en esos compases.
- Se añade al `[clímax]` de `analisis_oficio.py`.

**Riesgos.**
- `piano.md` §6 (en *f* el piano tapa al violonchelo): la densidad va en la m.i. y bajo la cima del solista; con el
  violonchelo, la m.d. no entra en su octava.
- `clim.caracter` (nada de bloques que borran la figura).
- El recurso firma: un pivote no lo borra, lo hace oír.

### P5. El regreso se compone como dúo nuevo (C6) · F4

**Qué hace el compositor.** Si el regreso cambia el bajo bajo la melodía literal (`bajo.regreso` y
`rep.regreso-literal`), F4 escribe **el dúo del regreso nota contra nota**, como el de A (`duo.primero`):
- cada nota estructural de la melodía es consonante con el bajo nuevo o es un retardo preparado;
- la armonía se lee de ese dúo con la regla de la octava;
- las voces interiores se rehacen, no se copian de A.

Es el «canto dado» de la armonía de escuela: armonizar una melodía fija con otro bajo. Si el bajo nuevo no deja
cantar la melodía, se cambia el bajo, no la melodía. A menudo basta cambiarlo desde el 3.er compás del regreso. Un bajo
diatónico por grados pide menos acordes cromáticos que un lamento cromático entero, y respeta `arm.color` (el color
firma, una vez). G1 conservó las dos veces el bajo que sube por grados.

**Cómo se comprueba.**
- `[disonancia suelta]` y `[roce largo]` **por sección**: la tasa del regreso no supera la de A.
- `duo.bandas` medido en el regreso.
- Un recuento nuevo: notas estructurales de la melodía disonantes con el bajo en el pulso estructural, sin preparar,
  en el regreso frente a A.

**Riesgos.**
- Ninguno con `rep.regreso` ni con `bajo.regreso`: la regla no cambia, se añade cómo cumplirla.
- Si el dúo del regreso se escribe con prisa, sale el pastiche que rearmoniza «por variar» (`rep.regreso`: «nunca
  “por variar”»). El bajo nuevo tiene un tipo y una meta (`bajo.plan`).

### Secundarias

- **Retransición (C9).** `forma.retransicion` ya dice «liquida la cabeza». La realización falló: la m.d. oscilaba. En
  F6, `textura` de la RT nombra los eslabones de la liquidación (2 y el 3.º roto, `mel.secuencia`) y un vecino
  armónico sobre la pedal (vii°7/V–V o 6/4–5/3). No se acorta por debajo de la cifra.
- **Cadencias (C11).** El tope de `cad.formula` se queda. Las semicadencias ganan peso con la 3.ª presente desde el
  primer tiempo y un retardo 4–3, no con un 6/4 más.

## 5. Qué hacer con esto

1. Las tres correcciones del canon que piden menos trabajo:
   - `mel.contracanto` (P2);
   - `tex.figura`: la figura llega a la cadencia (P1);
   - F4: el dúo del regreso (P5).
   Son de redacción y de procedimiento.
2. Los cuatro medidores nuevos: «hueco medio», «voces reales», «molde por posición» y «cierre por compás». Primero se
   calibran con el corpus lento y se miden en m24–m28; solo si separan, se convierten en avisos.
3. La prueba: una m29 de base (como m28: obra nueva y sin rondas) con P1–P5, juzgada en el examen frente a m28 y m27.
   Si sube de base, entra en el método. Si no, se queda aquí como hipótesis.
