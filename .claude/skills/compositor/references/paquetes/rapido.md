# Paquete de lectura: lo rápido

Para valses, scherzos, minuetos, rondós, tarantelas, danzas, humorescas y moto perpetuo: todo lo que va a unos 100
pulsos por minuto o más (el carácter «rápido» del analizador). Se lee **entero antes de F2**, junto con `SKILL.md`
y el plan modelo `artefactos/plan-rapido.toml`. La primera parte dice qué pide lo rápido, fase a fase; la segunda
es el bloque del canon con todas las reglas que tocan a lo rápido, con sus cifras (generado desde
`references/reglas.toml`: no se edita aquí).

## Lo rápido, fase a fase

**Qué pide lo rápido.** Casi todas las cifras del método se midieron en lo rápido (22 maestros frente a 20 menores
y 102 rápidos del corpus de forma). Los dos defectos que lo amenazan son opuestos: el **catálogo** (muchas ideas que
no vuelven, la matriz cambiada compás a compás, el piano con un papel nuevo cada poco) y la **superficie pobre**
(repetición anidada, regresos sin cambio debajo, bloques de 8 y nada más rápido que la negra). El maestro está en
medio: **pocos materiales que vuelven mucho, con una capa cambiada debajo y una superficie rica**.

### F1 · El andamio y el carácter
- El andamio, del mismo tipo (`proc.andamio`); las plantillas de género (`forma.plantillas`) y la ficha del
  carácter en `caracteres.md` (forma, compás, tempo, figura del piano, modelos).
- El tempo de las tablas de `caracteres.md` ya respeta el techo (`tempo.techo`).

### F2 · Arco y clímax
- Un tempo base durante casi toda la obra; como mucho una zona contrastante y un escalón de stretta
  (`tempo.base`). El brillo sale de la escritura.
- El clímax (`clim.sitio`): en lo lírico, hacia el final de B o el principio de A′; en lo brillante, en la coda; en
  el rondó, dos picos (el episodio central y la coda). El de la coda se gana con la capa rápida (`clim.ganar`).
- El tipo de clímax, distinto del de la última obra (`clim.tipo`).

### F3 · La forma
- **Materiales, no secciones** (`forma.materiales`): 3–4 materiales en unos 2 min y como mucho uno que no vuelva (el
  rondó, sus episodios). Dos tercios de la obra en secciones que ya sonaron (`forma.vuelve`).
- El tema entero, varias veces (`forma.tema-veces`); expuesto dos veces antes del contraste (`forma.tema-pronto`),
  cuadrado la primera vez (`forma.exposicion-cuadrada`).
- **Densidad** (`rep.densidad`): las cifras valen aquí. Nada de repetición anidada.
- Cada regreso interno, con una capa cambiada debajo (`rep.regreso`); el estribillo del rondó vuelve con la melodía
  literal y otra capa, y cada vuelta es más corta (`forma.regresos-menguan`).
- **B con su propio pie** (`forma.b-pie-rapido`): otra duración dominante (si A vive en blanca–negra, B en negras,
  en corcheas o en notas que cruzan la barra). Una anacrusa nueva por frase no basta.
- **La sorpresa, en la forma** (`sup.sorpresa-forma`): bloques irregulares, silencios, atascos, regresos con otra
  capa; una unidad no múltiplo de 4 por sección larga (`forma.asimetria`).
- La matriz, una fila por material y por sección (`rep.matriz`); entre A y B, el ritmo de superficie cambia siempre.

### F4 · El dúo
- Las bandas del bajo en el pulso para lo rápido están en `dos-voces.md` §5 (columna rápida); las del dúo en el pulso
  estructural, en §3. En 3/4 a uno y en 6/8 el pulso estructural es el compás; en 2/4, el compás o la parte.
- La armonía cambia casi cada compás (`sup.suelos-rapido`), sin contar los pedales declarados; el bajo, con varios
  ritmos y con inversiones (`bajo.inversiones`, `bajo.ritmo`). El bajo no camina por las inversiones con una nota
  nueva en cada pulso (`bajo.inquieto`) ni se queda clavado (`bajo.quietud`).
- Las cadencias, graduadas (`cad.formula`, `cad.jerarquia`).

### F5 · El tema
- El motivo se reconoce por el ritmo (`mel.motivo`); el tema nace rico: un acorde de color en su cadencia, una voz
  interior que se mueve, un giro rítmico propio y una figura más rápida que el pulso en alguna capa
  (`sup.riqueza-tema`).
- La prueba de potencial pesa más en lo rápido, porque el tema se fragmenta y se secuencia en los episodios y la
  coda (`tema.potencial`). El Scherzo del reloj eligió el tema con menos potencial por su bajo en 10.as.
- El ancla, con 2–3 temas reales del mismo carácter (`eleg.ancla`, `eleg.ancla-montaje`).

### F6 · La particella y el piano
- **Una figura por sección**, sostenida (`tex.figura`); ser socio es una decisión de sección (`piano.socio`), con
  material propio (contracanto, imitación, el tema) y poco «oom-pah».
- **Una capa más rápida que el pulso** en algún sitio, al menos en la preparación del clímax (`sup.capa-rapida`).
- Los suelos de vocabulario, por 16 compases (`sup.suelos-rapido`): se cuentan, no se exhiben en cada compás.
- El clímax conserva la figura del carácter (`clim.caracter`): en un vals, el bajo en el 1 y el acorde en el 2–3;
  en una tarantela, el motor de corcheas; en una marcha, el paso.
- La voz interior del piano también cuenta en lo rápido con cuerda, con un umbral más bajo (`piano.voz-interior`).

### F8–F9 · Avisos y crítica
- `[forma de catálogo]`: demasiados materiales que suenan una sola vez; se funden o se hacen volver.
- `[un solo ritmo]`: la célula del tema suena donde debería sonar otra cosa (B sin pie propio).
- `[piano cambiante]`, `[piano socio]`: la matriz leída por compás, o el piano de fórmula.
- `[tempo]`: tempo base, aceleración o techo.
- `[repetición rearmonizada]` dentro del tema es defecto; en un regreso con bajo nuevo, licencia con sus compases.
- El crítico comprueba la densidad, los regresos con capa cambiada y los suelos de vocabulario; sus mejoras que piden
  más movimiento se contrastan con los números (`proc.sesgo-critico`).

### Consulta (no se lee entera)
`caracteres.md` (la ficha de la danza), `dos-voces.md` §3 y §5 (bandas), `obra-completa.md` §13 (plantillas de
género), `melodia-y-motivo.md` (§10 enfoques de tema, §11 potencial), `elegir-versiones.md` (§4 panel, §7
particellas, §8 ancla), `composicion-global.md` §6 (las siete preguntas), `forma.md` §9 (lista de comprobación).

## Las reglas del canon para lo rápido

<!-- canon:inicio rapido (generado desde reglas.toml; no editar a mano) -->

#### Reglas que entran en F0 · Encargo

- `proc.artefacto` (obra, H) Cada fase deja su artefacto en obras/<fecha>-<slug>/; la fase siguiente y el crítico
  trabajan con el artefacto, no con la memoria del compositor.

#### Reglas que entran en F1 · Investigación

- `proc.no-copiar` (frase, H) Se emulan técnicas; nunca temas, progresiones firmadas ni pasajes de obras existentes.
  Si un juez toma un candidato por una obra concreta, es un parecido: se cambia su ritmo o su intervalo
  característico. *Aviso:* no_copia.py (modo modelo).
- `proc.andamio` (obra, S) Antes de planificar se elige una obra real del mismo género y duración parecida como
  andamio: su forma y proporciones, su plan tonal, dónde caen clímax y coda y su mapa de repeticiones (qué vuelve
  literal y qué capa cambia debajo en cada regreso). No se toma ni una nota. Si el andamio es de piano solo y la
  obra un dúo, se anota qué hará la m.d. cuando el canto pase a la cuerda. **Cifra:** las clases de compás de la
  obra (literal, transportado, variado, nuevo) a < 15 puntos de las del modelo. *Aviso:* anatomia.py (a mano).
- `proc.rasgos` (obra, H) La investigación anota rasgos técnicos concretos y aplicables de obras reales del banco de
  repertorio, con la obra de la que salen y dónde se emularán; uno de ellos, del bajo (cómo se mueve y dónde se
  queda). **Cifra:** 3 rasgos.
- `forma.plantillas` (obra, H) Plantillas de género (lírica de salón, brillante, danza, rapsódica, rondó, scherzo):
  son el punto de partida; el andamio real manda. La tabla está en obra-completa.md §13 y los caracteres rápidos en
  caracteres.md. **Cifra:** tabla de obra-completa.md §13.

#### Reglas que entran en F2 · Concepto

- `proc.arriba-abajo` (obra, S) De arriba abajo: idea germinal, forma con su mapa de repeticiones, particella de
  toda la obra y, al final, el detalle. El detalle lo vigila el analizador; no se gasta esfuerzo en él mientras la
  obra entera no esté construida.
- `proc.version` (obra, H) En plan.toml, [obra] version_metodo = 2: el validador solo admite enteros; las versiones
  2.1–2.4 no añaden campos obligatorios. **Cifra:** version_metodo = 2. *Aviso:* validar_plan.py.
- `forma.compases` (obra, S) Compases totales = duración (min) × tempo (pulsos por minuto, la unidad del metrónomo)
  ÷ pulsos por compás. **Cifra:** fórmula; el validador da error con > 25 % de desvío y aviso con > 10 %. *Aviso:*
  validar_plan.py.
- `forma.economia` (obra, S) Pocas ideas que duran: toda idea que suena una sola vez y dura poco se elimina o se
  deriva de otra. Si la obra varía mucho (poco literal), un solo motor rítmico cubre la mayoría de los pulsos.
  **Cifra:** ≤ 2 ideas nuevas por minuto (ideal 1–1,5), cada una ≥ 40 s en total; la idea única de < 20 s se
  elimina; con < 15 % literal, un motor en ≥ 75 % de los pulsos. *Aviso:* [ideas por minuto].
- `tema.germinal` (frase, H) La idea germinal: una célula con ritmo, intervalo y gesto armónico propios, de la que
  salen los temas (tabla «de dónde sale cada tema»). Se prueba por fecundidad antes de adoptarla. **Cifra:** 3–5
  notas; ≥ 3 ideas derivadas (para B, la retransición y la coda).
- `tema.promesa` (obra, H) La promesa: una nota o giro extraño al principio que la obra reinterpreta y resuelve; va
  en [concepto] con sus apariciones en los puntos estructurales. **Cifra:** 3–4 apariciones (presentación,
  transición, regreso, coda).
- `mel.cima` (obra, S) La cima del tema no se gasta pronto ni se ronda su zona sin el tema; puede volver con el
  tema. La cima reservada es una opción lírica, no una ley. Si [cima reservada] salta en compases del tema, no es
  defecto. **Cifra:** mediana del corpus: 2 ataques a la cima; > 3 c. en la zona de la cima antes del clímax, aviso.
  *Aviso:* [cima reservada]. *Mala lectura:* convertir el aviso en una escalera de cimas que corona.
- `arm.regiones` (obra, S) Pocas regiones tonales; el contraste en el otro modo o en una tonalidad vecina; la tónica
  domina; lo que se oyó fuera de la tónica vuelve en la tónica (principio de sonata: B en la reexposición o en la
  coda; en lo brillante, en la coda). Una modulación existe si se confirma con una cadencia. **Cifra:** 2–3
  regiones; tónica ≥ 50 % de la duración, lo lejano 15–30 %; ninguna tonalidad nueva tras el 80 % (salvo un acorde
  de color que no se tonaliza).
- `clim.sitio` (obra, S) Dónde va el clímax, por carácter: en lo lírico hacia el final de B o el principio de A′; en
  lo brillante, en la coda; en el rondó, dos picos (C y la coda); en lo lento, en B o en el regreso del tema, con
  una coda que lo descarga. El aviso del validador es orientativo: no se mueve el clímax para entrar en él.
  **Cifra:** lírico 60–80 %; lento: en B ~40–60 % o en el regreso ~68–85 % con coda ≥ 10 %. *Aviso:* validar_plan.py
  ([climax]). *Mala lectura:* adelantar el clímax de un lento para entrar en el rango del validador.
- `clim.ganar` (seccion, S) El clímax se construye con el tema o su cabeza y se gana con una línea que sube durante
  varios compases (en lo rápido, con la capa rápida), con el tema transportado, o por sorpresa; suma varios ejes
  (abanico de registro, dinámica máxima, la primera novedad armónica de su tipo). No corona con todo a la vez en una
  nota, ni por una escalera de compases iguales; nada del acompañamiento por encima de la cima; no se gana con
  compases de pedal y una melodía que baja. **Cifra:** subida ≥ 15 s o ≥ 2 frases. *Aviso:* [clímax].
- `clim.tipo` (obra, H) El tipo de clímax (registral agudo, grave y oscuro, armónico, textural, rítmico, de ruptura)
  es distinto del de la última obra del catálogo.
- `clim.registro` (obra, S) La obra se abre al abanico de registro solo en el clímax; el techo de cada sección cae
  en un punto formal, a menudo con la cima del tema en otra octava, no un grado más por sección. *Aviso:* [cima
  reservada].
- `tempo.base` (obra, S) Un tempo base durante casi toda la obra; como mucho una zona contrastante y un escalón
  final de stretta. El brillo sale de la escritura (densidad, articulación, registro), no del metrónomo. **Cifra:**
  tempo base ≥ 75 % del tiempo; una zona contrastante ≤ 25 %; ninguna aceleración de más de +15 % sobre el base; ≤ 6
  marcas de metrónomo. *Aviso:* [tempo].
- `tempo.techo` (obra, H, rapido) Techo de tempo (escucha del usuario): lo rápido no pasa de este pulso, también en
  las tablas de caracteres.md. El vértigo sale de la escritura. **Cifra:** ≤ 144 pulsos por minuto (♩ en 2/4, ♩. en
  6/8). *Aviso:* [tempo].
- `eng.sorpresas` (obra, H) Las sorpresas, dosificadas, preparadas por un fondo regular y con sentido retrospectivo.
  **Cifra:** ≤ 1 por sección; 2–3 en toda la obra. *Aviso:* validar_plan.py (sin sorpresa).

#### Reglas que entran en F3 · Forma

- `proc.compuerta` (obra, H) Fase a fase, con su compuerta: no se escriben notas (F7) sin un plan validado (F2–F6)
  ni se entrega (F10) con errores del analizador. **Cifra:** 0 errores de validar_plan.py y de analizar.py. *Aviso:*
  validar_plan.py; analizar.py (errores).
- `forma.funciones` (seccion, S) Cada sección cumple una función (inicio, medio o final) con al menos tres señales
  de ella, y tiene su laxitud: el tema es lo más apretado; lo suelto va entre medias. La tónica se establece pronto.
  **Cifra:** laxitud 1–5: A 1–2, TR 3–4, B 2–4, RT 4, A′ 1–2, coda 3; tónica antes del 15 %.
- `forma.proporciones` (obra, H) Reparto orientativo de una ternaria (el andamio real manda). **Cifra:**
  introducción 0–8 %, A 30–35 %, B 25–35 %, A′ 20–30 %, coda 10–20 %.
- `forma.materiales` (obra, S) Materiales, no secciones: la matriz cuenta materiales (A, B…), no secciones del plan.
  Pocos materiales y como mucho uno que no vuelva (en un rondó, sus episodios). Lo que separa al maestro es cuánto
  vuelve, no cuántas secciones tiene. **Cifra:** en ~2 min: 3–4 materiales en lo rápido, 2–3 en lo lento; ≤ 1 que no
  vuelva (rondó: 2). *Aviso:* [forma de catálogo]. *Mala lectura:* una fila nueva de la matriz en cada sección del
  plan, que multiplica los materiales.
- `forma.vuelve` (obra, S) Buena parte de la obra está en secciones que ya sonaron. **Cifra:** ≥ 1/2 de la obra (≥
  2/3 en lo rápido).
- `forma.tema-veces` (obra, S) El tema suena entero varias veces y ocupa, con sus regresos parciales, una parte
  grande de la obra; el regreso inmediato con otro portador cuenta una vez. Su cabeza vuelve a menudo. **Cifra:**
  tema entero ≥ 2 veces (≥ 3 en lo rápido de más de 3 min); con sus regresos parciales, 25–30 % de la obra y nunca <
  20 %; la cabeza ≥ 8 veces. *Aviso:* [regreso literal] (tema_pct).
- `forma.tema-pronto` (obra, S) El tema se expone dos veces antes del contraste (la segunda, repetición o
  consecuente); su primera repetición llega pronto y nunca pasa mucho tiempo sin su cabeza. **Cifra:** 1.ª
  repetición antes del 25 % de la duración; nunca > 90 s sin la cabeza.
- `forma.exposicion-cuadrada` (frase, S) La primera exposición del tema es cuadrada; en lo lento, suele ser el
  período 8 + 8. Sin una regularidad previa, la irregularidad no se oye. **Cifra:** 4 + 4 u 8 + 8.
- `forma.asimetria` (seccion, S) En cada sección larga, al menos una unidad que no sea múltiplo de 4 (atasco,
  compresión, extensión cadencial, expansión interna, elisión, frase de 3, 5 o 6), sin contar la primera exposición
  del tema. La irregularidad va en la transición, B, los regresos y la coda; como mucho una dentro del tema.
  **Cifra:** ≥ 1 por sección de ≥ 16 c.. *Mala lectura:* romper la primera exposición del tema, o partir el período
  8 + 8 del lento para cumplir la regla.
- `forma.frontera` (seccion, S) Cada cambio de sección se prepara en sus últimos compases (anticipar la figura
  siguiente, puente de dinámica o agógica, nota común o pivote, liquidar) y un hilo continúa; nunca cambia todo a la
  vez tras una doble barra. Una sola cesura media en toda la obra. **Cifra:** cambian 2–4 rasgos; preparación en los
  últimos 1–2 c.; 1 cesura media.
- `forma.retransicion` (seccion, S) La retransición liquida la cabeza del tema sobre V y es proporcional a la
  distancia de la sección que cierra: la más larga contiene a la corta. **Cifra:** ≥ 2 c. sobre V; ≥ 4 tras la
  sección más lejana; 3–7 % de la obra.
- `forma.regresos-menguan` (obra, S) Los regresos menguan respecto a la exposición; se comprime quitando frases
  enteras (la repetición, el consecuente), no reescribiendo la melodía. El primer regreso del tema llega a mitad de
  obra. **Cifra:** 1.er regreso 75–100 %, 2.º 50–75 %, último 25–60 % de la exposición; el 1.er regreso entre el 35
  y el 60 % de la obra, tras 40–90 s.
- `forma.b-contraste` (seccion, S) La sección B contrasta en al menos dos dimensiones (tonalidad, carácter, textura,
  registro, compás); nunca solo de tonalidad. B y la coda derivan en parte del material de A (ritmo, intervalo
  característico o su inversión). **Cifra:** ≥ 2 dimensiones.
- `forma.b-pie-rapido` (seccion, S, rapido) En lo rápido, B tiene su propio pie rítmico: la célula del tema casi no
  suena fuera del tema y el perfil de duraciones de B se aleja del de A. Una anacrusa nueva por frase no basta.
  **Cifra:** célula del tema en ≤ 10 % de los compases fuera del tema; perfil de duraciones de B a ≥ 0,4 del de A.
  *Aviso:* [un solo ritmo].
- `forma.final` (seccion, S) El final se oye como cierre: CAP en la tónica con la melodía en la tónica (o plagal
  tras la CAP) y ralentización escrita. Un final abierto solo si el encargo lo pide; si la imagen pide algo sin
  resolver, va en la penúltima frase. *Aviso:* validar_plan.py (final).
- `rep.inmediata` (frase, S) Repetición inmediata dentro del tema (el consecuente, la segunda vuelta del período):
  el bloque vuelve con su bajo y su armonía y cambia una sola cosa, colocada hacia la meta (una nota del bajo, la
  cadencia, una nota de la melodía en el sitio conocido). Si la melodía repite, el bajo y el cifrado repiten. En
  solista con piano, el cambio de portador ya es el cambio. Nunca copia nota por nota de todo el pentagrama: si
  melodía, bajo y armonía repiten, el acompañamiento cambia de textura (contracanto de la m.d., otra figuración u
  otro registro); m27 ganó a m26 4–0 con G1 por eso (docs/investigacion/examen-m24-linea-base.md). **Cifra:** 1
  cambio colocado; el aviso salta si se rearmoniza más de 0,60 de los pasajes repetidos en lo lento y de 0,50 en lo
  rápido (bajo pulso a pulso y notas de acorde: maestros 18 %, pastiches 60 %). *Aviso:* [repetición rearmonizada].
  *Mala lectura:* leerla en cada regreso de la obra: el regreso sí cambia una capa (rep.regreso).
- `rep.regreso` (regreso, S) Regla 9: en cada regreso interno (un bloque de ≥ 4 c. que vuelve a ≤ 40 c.) la melodía
  se reconoce y debajo cambia al menos una capa: el bajo o la textura primero; después el portador, el registro o el
  transporte. La armonía cambia solo porque cambia el bajo, nunca «por variar». **Cifra:** ≥ 1 capa por regreso,
  unas 2 de media; ≥ 0,6 de los regresos con alguna capa cambiada. *Mala lectura:* aplicarla a la repetición del
  consecuente: es la rearmonización del pastiche.
- `rep.sin-cambio` (regreso, S) El regreso sin ningún cambio debajo solo como repetición de signo, da capo o
  reexposición lejana, y nunca dos seguidos. Ninguna sección entera de más de 30 s se repite seguida con todas sus
  capas. **Cifra:** ≤ 0,2 de los regresos internos sin cambio; nunca dos seguidos; nada > 30 s repetido seguido
  igual.
- `rep.densidad` (obra, S, rapido) Techo de densidad: la misma unidad, idéntica en todas las capas, no suena más de
  lo que da el tipo; nada de repetición anidada (el período repetido dentro de sí y la sección entera repetida
  enseguida). En lo lento las cifras son orientativas: vale el principio. **Cifra:** unidad de 4 c. ≤ 2 veces en 32
  c. (scherzo, minueto), ≤ 3 en un rondó; unidad de 8 c. ≤ 2 veces en 64 c.. *Mala lectura:* «repite el bloque»
  leído en todas las escalas: repetición anidada (el Scherzo: 4 veces en 32).
- `rep.regreso-literal` (obra, S) La melodía se reconoce: al menos un regreso con la melodía literal, en el
  instrumento original y en la tónica. Si en un regreso cambia la mayoría de los compases de la melodía, ya no es un
  regreso. **Cifra:** ≥ 1 regreso literal de ≥ 8 compases; ≥ 50 % de los regresos del tema literales; un regreso que
  cambia > 70 % de la melodía ya no lo es. *Aviso:* [regreso literal].
- `rep.proporciones` (obra, S) Proporciones de repetición por compás, medidas en obras reales (anatomia.py): mucho
  literal, poco variado, lo «ya oído» domina, y pocos compases nuevos en la recta del clímax. **Cifra:** 25–50 % de
  compases literales, ≤ 40 % variados; «ya oído» ≥ 60 %; ≥ 35 % de compases de nota idéntica; ≤ 20 % de compases
  nuevos en el tramo del 60–80 %. *Aviso:* [reexposición nueva].
- `rep.matriz` (seccion, S) La matriz de contraste va por material y por sección: una fila por material (A, B…), que
  no cambia dentro de la sección; A1, A2 y A′ comparten la fila de A y cambian una columna colocada. Entre A y B
  cambian varias columnas (en lo rápido, el ritmo de superficie siempre). La coda o el regreso final combinan rasgos
  de al menos dos personajes. *Aviso:* [piano cambiante]. *Mala lectura:* cambiar de fila dentro de la sección,
  compás a compás: un catálogo (el Vals v2).
- `bajo.regreso` (regreso, S) En el regreso interno, el bajo es la primera capa que cambia (otro tipo de línea, el
  bajo en el t. 3, una bajada en contrario bajo la misma melodía). Calcar el bajo bajo otra melodía es la plantilla
  de nuestras obras. **Cifra:** el bajo cambia en el 75 % de los regresos del maestro. *Aviso:* [regreso].
- `cad.jerarquia` (obra, S) Jerarquía de llegadas: CAP en la tónica solo al cerrar secciones principales; la llegada
  más fuerte es la última antes de la coda; ninguna cadencia anterior iguala el índice de cierre de la final. Cada
  cadencia del plan lleva su fuerza. **Cifra:** ≥ 3 CAP igual de fuertes en la tónica antes de la coda, aviso;
  índice de cierre final ≥ 5 de 6. *Aviso:* validar_plan.py (CAP seguidas).
- `piano.portador` (obra, S) La melodía cambia de instrumento al menos una vez (salvo piano solo); el piano toma el
  tema al menos una vez, a menudo en el 2.º regreso, con la cuerda en contracanto. **Cifra:** ≥ 1 cambio de
  portador. *Aviso:* validar_plan.py (mismo instrumento).
- `sup.sorpresa-forma` (obra, S, rapido) En lo rápido la sorpresa va en la forma (bloques irregulares, silencios,
  atascos, regresos con otra capa), no en la nota: los maestros rápidos son menos sorprendentes nota a nota que los
  menores. **Cifra:** entropía nota a nota: maestros 2,10 frente a menores 2,69.
- `coda.duracion` (seccion, S) La coda dura lo que en las obras reales y tiene su propia forma (inicio, medio y
  final): un personaje, no una cola. **Cifra:** 10–20 % de la obra (mediana del corpus 16 %).
- `coda.sin-novedades` (seccion, S) La coda no trae nada nuevo: ni material, ni tonalidad, ni tempo; se hace con lo
  oído (liquidar la cabeza, pedal de tónica, recordar B en la tónica, el descenso 2̂–1̂ guardado para aquí). Una
  pausa Adagio o una cadenza cuentan como un rit.: como mucho una, antes de la coda. **Cifra:** cambios de tempo y
  de tonalidad tras el 80 % de la obra: ≤ 1 cada uno; en lo brillante, un solo escalón de stretta de +8–15 %.

#### Reglas que entran en F4 · Armonía y bajo (el dúo)

- `mel.linea-fondo` (frase, S) La línea de fondo: 1–3 notas estables por frase, sobre todo de la tríada, prolongadas
  (repetidas, bordadas, en otra octava). La primera frase gira en un ámbito estrecho; el ámbito se abre entre
  frases. La nota repetida es estructura. **Cifra:** primera frase en una 5.ª–6.ª; el tema completo, una 10.ª–12.ª.
- `mel.miembros` (frase, H) Miembros cortos y emparejados: la melodía respira cada pocos compases y un miembro se
  contesta con otro de la misma longitud. La frase no siempre cierra en la tónica: la tónica de la melodía se guarda
  para la última cadencia. **Cifra:** respira cada 2–4 c.; miembros de 3,3–3,5 c. emparejados.
- `mel.secuencia` (frase, S) Secuencia: como mucho dos eslabones idénticos; el tercero se rompe y sale con un gesto
  distinto, a menudo la cadencia. La cadena completa de quintas, solo hacia una cadencia importante y con licencia.
  Tampoco tiradas largas de compases transportados (escalera). **Cifra:** 2–3 eslabones (el 3.º roto); ≤ 4 c.
  seguidos transportados. *Aviso:* [escalera].
- `duo.primero` (compas, S) Dúo primero: la melodía y el bajo se escriben juntos, nota contra nota en el pulso
  estructural, antes que la armonía y la textura. El cifrado se lee en el dúo con la regla de la octava; si un
  cifrado da un bajo que no canta, se cambia el bajo, no se maquilla el cifrado. **Cifra:** pulso estructural: medio
  compás en 4/4 y 2/2; un compás en 3/4, 6/8 y 3/2.
- `duo.bandas` (compas, S) Las medidas del dúo en el pulso estructural y del bajo en el pulso caen dentro de la
  banda de los maestros (objetivo p25–p75; suelo p10 y techo p90); las que salen del objetivo se justifican. La
  tabla única está en dos-voces.md §3 y §5. **Cifra:** tabla de dos-voces.md §3 y §5 (168 maestros). *Aviso:* [bajo
  inquieto] [bajo clavado] [bajo saltarín].
- `duo.oblicuo` (compas, S) Contrario u oblicuo, sin preferir el contrario: el contrario por sistema es la marca del
  pastiche. Una voz se queda mientras la otra se mueve; 10.as paralelas en tiradas cortas; disonancia en el pulso
  estructural solo como retardo preparado; sin 5.as ni 8.as paralelas ni directas con salto en la voz superior,
  tampoco de pulso a pulso con una nota de paso entre medias. **Cifra:** una voz se queda 1 de cada 3–4 pulsos
  estructurales; 10.as en tiradas de 2–4 notas. *Aviso:* [paralelas].
- `bajo.plan` (seccion, S) Cada sección declara su bajo en [secciones.bajo] (salida, meta, grave, tipo, duo y, si
  repite, repite_de). El tipo de línea cambia de una sección a la siguiente; la misma bajada por grados en cada
  frase es la plantilla. **Cifra:** ámbito del bajo de 9 a 17 semitonos por período. *Aviso:* [plantilla de bajo];
  validar_plan.py (mismo tipo).
- `bajo.cadencias` (frase, S) El 5 de la cadencia se prepara sobre todo desde la tónica (6/4 cadencial o I–V–I), o
  desde ii o IV; por cromatismo (♭6 o ♯4), muy poco. La primera cadencia, débil; la fuerte, la última. Nada de
  llegar al 5 «desde otro sitio» con saltos de 3.ª o 7.ª. **Cifra:** el 5 cromático como mucho una vez por período.
- `bajo.quietud` (frase, S) La quietud del bajo se justifica: donde el bajo se queda (pedal, nota repetida, bajo que
  calla), la textura dice qué capa se mueve (voz interior por grados, figura, contracanto o la melodía que gira). El
  tipo declarado exime del aviso, no de la banda. **Cifra:** pedales: ≤ 1 cada 8 c., de 1,5 a 4 c.; en 1 al empezar
  o en la coda, en 5 antes de una vuelta o de la cadencia. *Aviso:* [bajo clavado].
- `bajo.inquieto` (compas, S) El bajo no camina por las inversiones con una nota nueva en cada pulso: repite cuando
  la melodía repite y se queda en los pedales con medida. **Cifra:** banda de dos-voces.md §5 (b_cambia_pc,
  b_repite). *Aviso:* [bajo inquieto].
- `bajo.saltarin` (compas, S) Pocos tritonos, 6.as, 7.as o intervalos compuestos en el bajo (la 8.ª no cuenta); tras
  un salto de 4.ª o más, vuelve por grado en dirección contraria, salvo el 5–1 de la cadencia. No cuentan las
  secciones con tipo «saltos» o «arpegio». **Cifra:** iv_otro: techo 0,23 en lento (lento-canto 0,29; rápido 0,25).
  *Aviso:* [bajo saltarín].
- `bajo.figura` (seccion, S) Si el bajo tiene ritmo propio, una figura por bloque, que vuelve; no una figura nueva
  cada compás. El bajo de Alberti no es un bajo: su nota grave sí, y hace una línea. *Aviso:* [bajo] ritmo.
- `bajo.inversiones` (obra, S) Acordes invertidos suficientes en el plan: el bajo-metrónomo de fundamentales es del
  menor. **Cifra:** ≥ 30 % de los acordes del plan invertidos (barroco ≥ 20 %); en lo rápido, ac_inversiones ≥ 0,2.
  *Aviso:* [bajo] inversiones.
- `arm.color` (obra, H) El color armónico funciona por contraste con un fondo diatónico funcional; cada recurso
  fuerte (N6, sexta aumentada, mediante cromática) va donde la curva lo pide. El cromatismo, con función: dominantes
  secundarias, una línea cromática en el bajo o en una voz interior; nada de colores sueltos. **Cifra:** ≥ 60 % de
  los compases diatónicos funcionales; cada color fuerte 1–3 veces; vocabulario cromático por 16 c. dentro de la
  banda del estilo. *Aviso:* [diatonismo plano] [cromatismo de catálogo] [catálogo].
- `cad.formula` (obra, S) Las llegadas se gradúan: no todas por la misma fórmula; el 6/4 cadencial y la sexta
  aumentada, para las fuertes. **Cifra:** Cad64 y 6.ª aumentada ≤ 2 por obra, en las cadencias fuertes. *Aviso:*
  [cadencia de fórmula] [cadencias] [fórmulas]. *Mala lectura:* seis cadencias por Cad64–V7 (el Vals).
- `mod.estilo` (obra, H) Modo modelo: el perfil de estilo cerca del grupo del corpus, sin copia, y sin la «misma
  mano» frente a las imitaciones anteriores; un procedimiento central y pocos colores; el bajo con vida propia
  (pedal con función, caminar, bassetto, inversiones, silencios). **Cifra:** perfil_estilo: distancia ≤ 0,15;
  huella: ninguna desviación compartida de |z| > 1; ~40 % de acordes invertidos en el romántico. *Aviso:*
  perfil_estilo.py; no_copia.py; huella.py.

#### Reglas que entran en F5 · Tema y candidatos

- `eleg.no-pulir` (obra, S) Elegir entre versiones, no pulir: dos versiones distintas y escoger valen más que cinco
  retoques. Ninguna herramienta puntúa una obra entera: solo escoge.
- `eleg.candidatos` (frase, H) Para cada frase clave (tema, consecuente, costura del regreso) se escriben candidatos
  con enfoques distintos, cada uno como dúo; para el clímax, menos, con la textura de verdad desde la subida hasta
  la descarga. **Cifra:** 3–5 candidatos por frase clave; 2–3 para el clímax.
- `eleg.ancla` (frase, H) El tema se ancla en temas reales del mismo carácter (tipo, compás, modo y tempo
  parecidos), fuera de la prueba apartada y que el juez no reconozca. El candidato que pierde con todos los reales
  no se elige aunque gane a sus hermanos; entre los que quedan, decide la puntuación del ancla. **Cifra:** 2–3
  reales (en lo lento, 3 o 16 c.); como mucho dos tandas de candidatos.
- `eleg.ancla-montaje` (frase, H) El ancla nunca se monta en la tonalidad, el compás y la figura del andamio a la
  vez: se transportan los dos lados a otra tonalidad y se reducen a melodía, bajo y armonía (montar_ancla2.py). El
  real va transportado a la tonalidad y al registro del candidato. **Cifra:** 16 compases por lado.
- `eleg.j2` (obra, S) J2 a ciegas, en los dos órdenes, un subagente nuevo por juicio, con la partitura en texto SIN
  --plan, con la pregunta de capas obligatoria (instrucciones-J2.md). J2 decide bien cuando las versiones difieren
  en una sola clase de cambio; la grafía se iguala antes. **Cifra:** 2 órdenes por par.
- `eleg.kit-ciego` (obra, S) El kit es ciego de verdad: sin títulos de sección, cifrados, títulos, tempos con nombre
  ni nombres de fichero; carpetas con nombres anónimos (p01/o1), nunca el nombre de la obra ni del rival; la clave,
  fuera de la carpeta del juez. Antes de lanzar, la búsqueda de etiquetas sale vacía. **Cifra:** carpetas pNN/oN.
  *Mala lectura:* una carpeta «frente-brahms-op39-15»: los dos jueces reconocieron a Brahms y se perdieron los
  juicios.
- `eleg.registro` (obra, S) OBLIGATORIO: cada juicio se anota en el registro común en cuanto se lee (python -m
  herramientas.juicios anotar …), con los ids de pieza <obra>@<versión>[:<parte>] para lo nuestro y real:<id> para
  las reales. *Aviso:* juicios.py validar.
- `eleg.veredicto` (obra, S) «A es mejor que B» solo si el intervalo al 95 % de la escala Bradley–Terry
  (escala_bt.py frente … --estricto) excluye el 0; si depende del prior, es «frágil». Con 2 juicios por par ningún
  veredicto de obra entera es firme: «gana 2–0» es una señal, no una prueba. **Cifra:** IC 95 % sin el 0; ~17
  juicios independientes para P = 0,75 (~9 para P = 0,9). *Aviso:* escala_bt.py frente.
- `eleg.empate` (obra, S) Un 1–1 en los dos órdenes es «no se distinguen», un dato y no un fallo: no se desempata
  con una tercera respuesta del mismo juez (menos aún de confianza ≤ 3). La confianza de J2 está calibrada; uno de
  cada cinco pares cambia al invertir el orden. **Cifra:** coherencia entre órdenes 79 %; confianza 4–5: 88 %
  coherente; 1–3: 71 %. *Mala lectura:* la respuesta-3 de J2 que «rompe» empates que la escala no da por rotos
  (Nocturno v1).
- `eleg.panel` (obra, S) Panel para decisiones baratas y reversibles (qué particella, qué clímax, qué costura):
  decide J2 si gana la misma versión en los dos órdenes; si sale 1–1, es empate (eleg.empate) y decide el juez de
  audio solo si oye la diferencia; si no, la que cumple techos y suelos y, si los cumplen las dos, la más sencilla.
  El evaluador no vota si difieren en el clímax, los regresos o el bajo. Afirmar que una obra gana a otra (o a una
  real) exige eleg.veredicto.
- `eleg.banco` (obra, S) Todo juez nuevo pasa antes el banco FLIP/STAY (banco_flip_stay.py): acierta los FLIP y da
  «iguales» en los STAY. *Aviso:* banco_flip_stay.py.
- `eleg.validez` (obra, S) Se descarta el juicio que nombra bien una obra real; el que atribuye un nombre de obra a
  una pieza que no lo es queda en el registro, pero fuera con --estricto (ancla y obra entera). Si un real se
  reconoce en los dos órdenes, se sustituye.
- `eleg.evaluador` (obra, S) evaluador.py es diagnóstico, no objetivo: fiable contra el pastiche de LLM, débil
  contra el menor; no ordena obras distintas, sí particellas de la misma obra (familia «forma»); entre candidatos
  locales no distingue. No se cambian notas para subir su z. **Cifra:** Δ «todas» ≥ 2: clara; 0,75–2: leve; < 0,75:
  empate. *Aviso:* evaluador.py.
- `eleg.no-usuario` (obra, H) No se piden escuchas al usuario para validar: su escucha es el juez final de la obra,
  no la herramienta de cada paso. Tampoco se pide al crítico que elija entre candidatos.
- `tema.perfil` (frase, S) Perfil del tema: pocas clases de altura, ámbito contenido, el gancho al principio; cierra
  en 1̂ al menos una vez, en su última aparición. **Cifra:** ≤ 9 clases de altura; ámbito ≤ 22 semitonos; gancho en
  los c. 1–3.
- `tema.potencial` (frase, H) Prueba de potencial: con cada candidato, 4 c. de fragmentación, una secuencia de 2
  eslabones y un cambio de modo o registro. Es aviso de riesgo, no filtro de calidad: la cabeza pobre obliga a
  descartar el tema o a cambiar una capa debajo en cada regreso. Si dos candidatos empatan, gana el de más
  potencial. **Cifra:** riesgo si la cabeza tiene < 4 alturas distintas y ningún cambio de dirección (alturas
  distintas ~ potencial, ρ +0,73). *Mala lectura:* elegir el tema solo por lo bueno que es como dúo de 16 compases
  (el Scherzo eligió el 10.º de 12).
- `mel.motivo` (frase, S) El motivo es la firma: se reconoce antes por el ritmo que por las alturas; ritmo fijo,
  altura móvil. La célula rítmica en buena parte de los compases es normal; el vicio es el compás repetido igual sin
  cambiar altura ni armonía. **Cifra:** 2–6 notas, de medio compás a 2 c.; la célula en el 45–68 % de los compases.
  *Aviso:* [melodía] células.
- `mel.grados` (obra, S) Proporción melódica: domina el grado conjunto, con saltos escasos y algo de nota repetida.
  Solo por grados es anodina; solo por saltos, incoherente. **Cifra:** ≈ 55 % de grados, 30 % de saltos y 10 % de
  notas repetidas.
- `mel.duracion` (nota, S) La duración es la expresión: la nota que importa se queda mientras la armonía cambia
  debajo (oblicuo), no el salto a la nota aguda.
- `mel.salto` (nota, S) El salto del maestro: amplio (5.ª–8.ª), a contratiempo, a nota breve, a menudo desde una
  nota repetida y de vuelta al centro del ámbito. El de 3.ª–6.ª al tiempo fuerte, a nota larga y rellenado bajando
  por grados es el del pastiche. **Cifra:** uno por frase, más o menos. *Aviso:* [salto de manual]. *Mala lectura:*
  el mismo salto convertido en la firma de cada frase (el Vals: 17 veces en 100 c.).
- `mel.arpegio` (frase, S) El arpegio en la melodía, una vez y con un oficio (el nombre del tema, una disonancia
  deletreada, la cadencia, escondido); nunca el acorde que ya suena, arpegiado en cada compás. **Cifra:** 3.as ≤ 25
  % de los intervalos de la melodía. *Aviso:* [melodía] 3.as.
- `mel.olas` (frase, S) Pocas olas: una dirección larga hacia la meta o una línea que gira en torno a una nota, no
  un arco por compás. La figura cambia al menos una vez antes de la cadencia (aceleración, nota larga o silencio).
  *Aviso:* [línea larga].
- `mel.repetir-cambiar` (frase, S) Se repite casi todo; cambia una sola cosa, en el sitio que la repetición ha
  preparado, hacia la meta. Una sorpresa por tema, preparada. No se planifican «notas decisivas»: se planifica qué
  se repite y dónde cambia. **Cifra:** 1 cambio colocado; 1 sorpresa por tema.
- `mel.apoyaturas` (nota, S) Nota larga y de tiempo fuerte: del acorde, o retardo o apoyatura que resuelve por
  grado. La apoyatura larga expresiva se guarda para los momentos clave, no para cada frase. **Cifra:** la apoyatura
  larga en 2–3 momentos de la obra. *Aviso:* [sin apoyaturas]. *Mala lectura:* la apoyatura larga expresiva en cada
  frase.
- `sup.capa-rapida` (obra, S, rapido) Una capa más rápida que el pulso escrito en algún sitio (en 3/4, corcheas o
  tresillos; en 2/4, semicorcheas), al menos en la preparación del clímax. **Cifra:** ≥ 1 tramo; al menos antes del
  clímax.
- `sup.riqueza-tema` (frase, H) La riqueza va en el material y después se repite: el tema nace con un acorde de
  color en su cadencia, una voz interior que se mueve, un giro rítmico propio y, en lo rápido, una figura más rápida
  que el pulso en alguna capa. No se compensa un tema simple variándolo todo.
- `eng.claridad` (frase, H) Claridad primero: el motivo se capta en los primeros compases, en primer plano y sin
  competencia de texturas densas.

#### Reglas que entran en F6 · Particella y textura

- `proc.particellas` (obra, S) La elección que más pesa: entre particellas enteras (el dúo de toda la obra, coda
  incluida) con el mismo material y mapas distintos de repetición, de asimetrías y de qué capa cambia en cada
  regreso. A esa escala el evaluador y J2 coinciden. **Cifra:** 2–3 particellas.
- `proc.pasadas` (obra, H) La particella elegida se trabaja en pasadas: v1 toda la obra de un tirón; v2 proporciones
  y costuras; v3 el clímax y el final. Entre pasadas, una lectura en frío. Lo que falle en la particella se arregla
  en la particella: la textura no la salvará. **Cifra:** ~35 % del esfuerzo en la particella y su revisión.
- `proc.brahms` (obra, H) Prueba de Brahms: con solo la melodía y el bajo se oyen la forma, el tema que vuelve y el
  clímax; las ideas por minuto y el mapa de repetición se cumplen.
- `proc.siete-preguntas` (obra, H) La particella pasa las siete preguntas de composicion-global.md §6 (línea de
  fondo y cima, promesa, regresos y densidad, frase con dirección, matriz por sección, economía y coda, bajo que
  canta) antes de la textura. **Cifra:** 7 preguntas.
- `proc.revision-global` (obra, H) La revisión es global antes que local: las mejoras van primero a la forma, el
  tema y la repetición. El esfuerzo va donde se oye: el tema reconocible en dos segundos, sus regresos, las
  costuras, el comienzo y el final; lo sutil, al final.
- `eleg.juez-audio` (obra, S) El juez de audio (juez_audio.py, otra familia) solo desempata cuando oye una
  diferencia: un «iguales» suyo no informa. Solo si las versiones difieren en forma, regresos, contraste o clímax,
  con la misma producción en las dos; no oye el bajo ni el acompañamiento. **Cifra:** ve el 34 % de los cambios del
  banco; decide con ≥ 3 de 4 juicios.
- `mel.contracanto` (frase, S) El contracanto: línea secundaria con perfil propio, en otro registro; se mueve cuando
  la melodía sostiene (oblicuo y complementario, no contrario por sistema). Cuando la cuerda pasa el canto al piano
  (la B de lo lento), su contracanto canta: diálogo por miembros, intercambio de voces o un gesto del tema en su
  registro de canto, no notas largas de relleno (`concepcion.md` P2).
- `bajo.grave` (nota, S) El bajo no baja del suelo del corpus; textura compacta: el bajo cerca de la voz siguiente,
  mejor el registro medio que el bajo profundo con un relleno lejano. **Cifra:** no por debajo de Re1 (MIDI 26); el
  bajo a ≤ una 10.ª de la voz siguiente (maestro 8,5 semitonos). *Aviso:* [registro].
- `bajo.ritmo` (obra, S) El ritmo del bajo tiene vocabulario: la figura vuelve, pero no un solo ritmo en toda la
  obra, ni el mismo ritmo de bajo muchos compases seguidos. **Cifra:** aviso con el mismo ritmo de bajo > 18 c.
  seguidos en lento (28 en rápido) o en > 85 % de los compases (rápido 70 %). *Aviso:* [bajo] ritmo.
- `tex.figura` (seccion, S) Una figura de acompañamiento por sección (como mucho dos), sostenida; el cambio va en
  las costuras y en los regresos. Ser socio es una decisión de sección, no un papel nuevo en cada compás. Sostenida
  no es invariable: la figura va en tres planos (bajo, centro con voces reales, línea) y llega a la cadencia
  (`concepcion.md` P1). **Cifra:** cada figura ≥ 2,5 c. (en lo lento ≥ 4); ≤ 15 figuras en toda la obra. *Aviso:*
  [piano cambiante] [acompañamiento]. *Mala lectura:* el piano socio leído como un papel nuevo en cada compás (el
  Vals: cada 1,6 c.).
- `tex.curva` (seccion, H) La textura sigue la curva de tensión: la más densa en el clímax (sin perder el carácter)
  y la más clara en la coda. Trémolo y octavas, reservados para el clímax.
- `piano.socio` (obra, S, rapido) En lo rápido el piano es socio (contracanto, imitación, el tema) en una parte de
  los compases y el «oom-pah» es poco; en lo lento no hay mínimo de socio, pero sí la voz interior
  (piano.voz-interior). **Cifra:** piano socio ≥ 25 % de los compases; «oom-pah» ≤ 10 %. *Aviso:* [piano socio].
- `piano.registro` (compas, S) Los registros de la melodía y del acompañamiento no se pisan: el piano no dobla la
  melodía de la cuerda a la misma altura (a la 8.ª, puntual, en un clímax) ni la tapa con la m.d. en su franja; en
  f, cuidado con la m.i. en el registro medio-grave bajo el violonchelo. **Cifra:** m.d. tapando al solista en ≤ 10
  % de los pulsos. *Aviso:* [piano] tapa; [piano socio] doblaje.
- `sup.suelos-rapido` (obra, S, rapido) Vocabulario rico dentro de su banda, por cada 16 compases de lo rápido: el
  bajo con varios ritmos, la armonía que cambia casi cada compás (sin contar los pedales declarados), ninguna figura
  que domine, inversiones, una melodía con ámbito. La forma no arregla el vocabulario: hay que escribirlo (F6–F7).
  En lo lento no está medido: vale el principio, no los números. **Cifra:** ritmos distintos del bajo ≥ 3,5; ritmos
  de todas las voces ≥ 5; compases con cambio de armonía ≥ 80 %; tramos dominados por una figura ≤ 60 %;
  ac_inversiones ≥ 0,2; ámbito de la melodía ≥ 20 semitonos en la obra. *Aviso:* evaluador.py (familia
  «superficie»); a mano. *Mala lectura:* cambiar de figura en cada compás para «tener vocabulario»: se cuenta por 16
  c., no se exhibe en cada uno.
- `clim.caracter` (seccion, H) La textura del clímax conserva la figura del carácter (en un vals, el bajo en el 1 y
  el acorde en el 2–3; en una tarantela, el motor de corcheas; en una marcha, el paso; en una barcarola, el
  balanceo): se dobla, se abre el registro, se añade una voz, pero no se pasa a bloques que borran la danza.
  **Cifra:** 2–3 candidatos de clímax. *Mala lectura:* la apoteosis en bloques de blancas que borró el vals (c.
  77–88).
- `eng.renovacion` (obra, H) Renovación de la atención: algo cambia (textura, registro, dinámica, portador, armonía)
  cada poco; ningún pasaje largo sin cambios. Es una heurística de escucha, no una norma rígida. **Cifra:** cada
  15–30 s; ningún pasaje de > 30 s sin cambios.
- `piano.grave-cerrado` (nota, H) Respetar el límite grave de los intervalos: en la m.d., 3.as y acordes cerrados no
  bajan de la zona de Do3–Do4 sobre un bajo cercano. Un acorde cerrado y grave embarra el sonido. No se licencia: se
  corrige. **Cifra:** ≤ 8 % de los compases en lento, ≤ 4 % en rápido (P95 de los maestros). *Aviso:* [grave
  cerrado].

#### Reglas que entran en F7 · Escritura

- `proc.licencia` (compas, H) Romper una regla es legítimo si se anota en [[licencias]] con los compases, la regla,
  la escala y el aviso que licencia (`aviso = "sensible duplicada"`, el nombre entre corchetes del informe, o
  [sensible] en la regla): solo tapa ese aviso en sus compases. Sin aviso, la licencia tapa todo su compás y el
  informe lo anota. Una licencia genérica para toda la obra no vale si el aviso cuenta compases de otra escala: se
  separan los compases. *Aviso:* [licencias]. *Mala lectura:* licencia en bloque («es la regla 9») que tapa también
  los consecuentes rearmonizados, o licencia sin aviso que tapa todo el compás (las 5.as del c. 9 de lento-violin
  m29 bajo una licencia de [repetición rearmonizada]).
- `mel.verticalidad` (nota, S) Regla de verticalidad: en tiempo fuerte, una nota ajena al acorde es apoyatura,
  retardo, o nota de paso o bordadura acentuada que resuelve por grado. Regla de la nota de resolución: mientras
  suena una apoyatura o un retardo, ninguna otra voz toca su resolución (salvo el bajo en el 9–8). **Cifra:** notas
  ≥ corchea en tempo lento, ≥ negra en rápido. *Aviso:* [armonía] [apoyatura].
- `piano.tocabilidad` (nota, H) Límites del piano: abertura cómoda hasta la 8.ª (la 9.ª avisa; la 10.ª, arpegiada o
  repartida); notas por mano limitadas; en el grave, acordes abiertos según los límites graves de los intervalos
  (piano.md §1); octavas rápidas, solo en los clímax; el piano no hace crescendo sobre una nota tenida. **Cifra:** ≤
  5 notas por mano (3–4 en pasajes rápidos). *Aviso:* analizar.py (tocabilidad, instrumentos.py).
- `piano.choque-manos` (nota, H) Las dos manos del piano no tocan la misma tecla a la vez por debajo de Do4 ni se
  cruzan en el grave: suena turbio y delata la escritura por capas sin mirar el teclado. No se licencia: se corrige.
  **Cifra:** ≤ 2,5 % de los compases en lento, ≤ 2,0 % en rápido (P95 de los maestros), con al menos 2 compases para
  el aviso. *Aviso:* [choque de manos].
- `arm.disonancia-suelta` (compas, H) Toda disonancia larga (un pulso o más) entre la melodía y el acompañamiento es
  nota de paso, bordadura, apoyatura o retardo, preparada o resuelta. Superponer materiales (la cabeza del tema
  sobre los acordes de la introducción, un bajo cromático nuevo bajo las voces de antes) sin reescribir las voces
  interiores produce choques sueltos: al cambiar una capa, se revisan las otras. **Cifra:** ≤ 4,1 % de los compases
  (P95 de los maestros). *Aviso:* [disonancia suelta]. *Mala lectura:* quitar toda disonancia: el roce preparado y
  resuelto es de maestro (el roce largo va solo en la tabla).

#### Reglas que entran en F8 · Análisis

- `mod.falsificador` (obra, H) Modo modelo («a la manera de»): antes de F9, el falsificador con extractos de igual
  longitud y sin final; la obra propia, transportada a la tonalidad de cada auténtica; un juez nuevo por par. Lo que
  los jueces nombran como delator se corrige y se anota en autenticidad.md. **Cifra:** acierto ≤ 60 % en ≥ 5 pares
  no reconocidos. *Aviso:* falsificador.py.

#### Reglas que entran en F9 · Crítica y revisión

- `proc.critica` (obra, H) Crítica independiente de un juez que no es Claude: el crítico G1 (Gemini,
  `docs/investigacion/juez-gemini/critico_g1.py`) lee el borrador a ciegas frente a una obra real del corpus del
  mismo carácter que no esté en el examen y nombra los pasajes flojos de cada pieza y qué conservar. Cada punto se
  comprueba en la partitura en texto (acierta ~4 de 5) y se corrige con cambios locales, sin quitar material. El
  agente critico-musical (Claude) queda como complemento opcional: comparte el gusto del compositor. El crítico
  sirve para encontrar defectos, no para medir el nivel (su veredicto no se mueve entre rondas). **Cifra:** 2
  rondas, cada una frente a una obra distinta del corpus; como mucho 2 rondas.
- `proc.sesgo-critico` (obra, S) Las mejoras del crítico que piden más movimiento (bajo «clavado», regreso «sin
  transformar») se aceptan solo si las medidas del bajo y del evaluador le dan la razón; las que señalan un regreso
  sin cambio debajo, repetición anidada o superficie por debajo de los suelos se comprueban con los números, no se
  descartan como sesgo.
- `eleg.compuerta-revision` (frase, H) Revisar es elegir: cada mejora aceptada es una versión nueva del pasaje, con
  un diff acotado a uno o dos defectos con nombre, y pasa tres comparaciones a ciegas (A/B, B/A y una tercera con
  jueces nuevos). Si toca el regreso o la cima, control de lesiones (degradar.py). Cada juicio, al registro.
  **Cifra:** diff ≤ 1/3 de los compases; se acepta con 3 de 3, o 2 de 3 con confianza ≥ 3 en órdenes distintos.
  *Aviso:* degradar.py.

<!-- canon:fin -->
