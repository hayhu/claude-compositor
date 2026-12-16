# Perfil de estilo: neoclásico (≈ 1880–1940)

Cuándo leerlo: F1, si `estilo = "neoclasico"` (gavota, minueto, zarabanda, giga, rigodón, *toccata*, suite), y
como apoyo en F4–F7. Se lee **además** del paquete de su carácter: una gavota a ♩ = 104 es «rápido» para el
analizador (`paquetes/rapido.md`), una zarabanda lenta es «lento». Esta ficha cambia el lenguaje, no el método.
Referencias de **técnica** (nunca de material, `proc.no-copiar`): Satie, Debussy, Reger, Chaikovski (leídos, §9);
Grieg (*Suite Holberg*), Ravel (*Le tombeau de Couperin*), Fauré (*Masques et bergamasques*), Saint-Saëns,
Chaminade y Busoni (suites «en estilo antiguo»), sin partitura leída; Prokófiev y Stravinski solo como técnica
(`adn/prokofiev.md`: el desvío por semitono y la gavota neoclásica). Informe: `docs/investigacion/estilo-neoclasico.md`.

## 1. Rasgos esenciales

- **La danza antigua es el suelo**: su compás, su anacrusa, su forma binaria y sus cadencias se reconocen. El
  lenguaje nuevo se oye **contra** ese suelo; sin él, no hay desvío sino caos.
- **Pocos colores, fijos**: una o dos sonoridades de 7.ª o 9.ª que no resuelven y se repiten (`arm.neo-color`).
- **La cadencia que se tuerce y vuelve** (`cad.neo-torcida`), la **nota equivocada** que se corrige
  (`arm.neo-desvio`) y la **modalidad** (`mel.neo-modo`).
- **Claridad y sequedad**: dos o tres voces reales, articulación corta, pulso fijo (`tempo.neo-sin-rubato`). La
  ironía o la distancia sustituyen a la confesión romántica.

## 2. Armonía

- **Fondo de tríadas y bajo funcional**; sobre él, el color (`arm.color`). Las 7.as y 9.as de color se **cifran**
  en el plan (`I7`, `IV7`, `v7`, `V9`, `bII7`, `V+`): son notas del acorde, no ajenas, y así `mel.verticalidad` y
  `mel.apoyaturas` no las cuentan como apoyaturas sin resolver. El aviso «séptima» que quede, como licencia
  (`proc.licencia`) con `arm.neo-color`.
- **Color en vaivén**: el bajo oscila entre dos notas bajo dos acordes de 7.ª mayor con una nota común arriba
  (*Gymnopédie* n.º 1, c. 1–16: sol–re, Sol maj7–Re maj7, fa♯ común).
- **Cadencias torcidas**, solo al cerrar sección (`cad.neo-torcida`); las interiores, V–I limpias:
  - ♭II7 por V7, el desvío por semitono (*Tyrolienne turque*, c. 19–20 y 60–61: re♭7 → do); con
    `estilo = "neoclasico"` y el cifrado `bII7` en el plan, el analizador no avisa `[séptima]` cuando su 7.ª sube
    por semitono a la tónica (no hace falta licencia);
  - v menor sin sensible (*Gymnopédie*, c. 17–18: fa♯ m → si m; c. 38–39: la m7 → re);
  - tríadas paralelas hasta la tónica, sin 7.ª de dominante (*Danseuses de Delphes*, c. 5);
  - V aumentado que llega por una voz cromática (*Danseuses*, c. 1).
- **Desplazamiento de tónica**: un compás o dos en la región a un semitono (♭II, ♭VI) o por mediantes, y vuelta;
  como color, sin cambiar el plan tonal (`arm.regiones`).
- **Pedal con acordes que pasan encima**, aunque disuenen con ella (*Danseuses*, c. 11–14 y 18–20).
- **Nada de dominantes secundarias en cadena ni de sextas aumentadas de clímax**: eso es el romántico.

## 3. Melodía

- **Diatónica y modal**: eólico o dórico en menor (la 6.ª dórica: la giga de Reger op. 42/3, c. 2, sol♯ en si
  menor), mixolidio o lidio en mayor; la sensible, solo en la cadencia que cierra (`mel.neo-modo`).
- **Saltos amplios y limpios** dentro de la línea diatónica (8.ª, 7.ª), como gesto de danza, no de anhelo.
- **La nota equivocada**: la melodía cae a un semitono de la nota esperada y se corrige al compás siguiente, o el
  cromatismo va en la voz interior (*Tyrolienne*, c. 5, 9 y 10: sol♯, la♯, sol♯ como bordaduras inferiores en la
  m.i.). Una o dos por frase (`arm.neo-desvio`).
- **Cromatismo lineal**, como Reger: cada nota cromática pasa entre dos diatónicas, en 3.as o 6.as paralelas (op.
  42/3, II, c. 6: re/fa, re♯/fa♯, mi/sol). Nunca una alteración suelta.
- **Sin apoyaturas expresivas ni culminantes con *rubato***: la cima es un punto del dibujo, no un suspiro.

## 4. Ritmo y tempo

- **El pie de la danza, exacto**: gavota en 4/4 con anacrusa de medio compás y cadencias en el 3.er tiempo
  (`caracteres.md` §5.5); minueto y zarabanda en 3/4 (la zarabanda, con el apoyo en el 2.º tiempo: *Gymnopédie*,
  bajo en el 1 y acorde en el 2); giga en 6/8 con motor de corcheas (Reger op. 42/3, III).
- **Ritmo motor**: una figura por sección, sin interrupción (`tex.figura`); la sorpresa, en la frase irregular
  (`forma.asimetria`: la giga de Reger abre con 13 c., 5 + 8; la *Gymnopédie* con 4 + 8 + 6).
- **Sin *rubato*** (`tempo.neo-sin-rubato`): pulso fijo; ni `\tempoOculto` de retención en las frases ni
  reguladores de oleada; el único ritardando, en la cadencia final.

## 5. Textura y escritura instrumental

- **Piano seco**: el bajo en el tiempo y el acorde corto en el contratiempo (el bajo en negras que camina, en la
  gavota), o dos voces en contrapunto; sin pedal salvo en el bordón; registro medio; nada de arpegios amplios ni
  octavas de clímax.
- **Musette**: bordón de tónica, o tónica y 5.ª, durante 4–8 c. (`bajo.neo-bordon`; Chaikovski op. 39/16, c. 1–6),
  con una voz interior que se mueve encima. En re, el violín tiene el bordón en sus cuerdas al aire re–la.
- **Violín**: *détaché* corto y *spiccato* en la danza, *portato* en la musette; dobles cuerdas en 3.as y 6.as
  paralelas (la giga de Reger, c. 7–12); sin *portamento* ni vibrato de *espressivo*.
- **Dúo como contrapunto**: el canon a un tiempo entre las dos voces (Reger op. 42/3, II, c. 1–2, en dobles
  cuerdas de un solo violín) es el modelo de diálogo; el piano no es colchón (`piano.socio`).

## 6. Dinámica y expresión

- **Terrazas**: *p* y *f* por bloques (la frase entera a un nivel), eco en la repetición; pocos reguladores.
- **Indicaciones secas o irónicas**: *non legato*, *secco*, *leggiero*, *semplice*, *marcato*, *grazioso*; Satie
  escribe indicaciones de carácter en francés (*Lent et douloureux*). Nada de *appassionato* ni *con anima*.

## 7. Formas típicas

- **Gavota con musette** (o con segunda gavota): binaria de 8 + 8 con la repetición escrita y un cambio
  (`rep.regreso`); musette sobre bordón, en el otro modo o en la subdominante; gavota abreviada al final
  (`forma.regresos-menguan`). La cadencia torcida, al final de la gavota y en el final de la obra; la de la musette,
  modal.
- **La estrofa que vuelve con un cambio de modo**: la *Gymnopédie* repite 39 c. casi literales y solo cambia el
  final, que cierra en re menor (c. 78) donde la primera cerraba en re mayor (c. 39).
- **ABA con da capo y el modelo citado**: la *Tyrolienne* cita lo «alla turca» en el trío (octavas de la en el
  bajo, c. 21–24; octavas quebradas arriba, c. 25–39) y lo tuerce por debajo con 7.as que avanzan por semitonos
  (c. 28–32); vuelve a cerrar con V–I limpio en la dominante (c. 39–41).
- **Canon y giga** a la manera de Bach con cromatismo lineal (Reger), reexposición literal y más corta.

## 8. Errores de estilo que hay que evitar

- **Pastiche de Bach con disonancias al azar**: una 7.ª, una 9.ª o una alteración nueva en cada compás, sin
  repetirse y sin volver. El maestro elige 2–3 colores y los repite (`arm.neo-color`); la nota equivocada vuelve
  (`arm.neo-desvio`).
- **Todo torcido**: si todas las cadencias se desvían, no hay fondo clásico y el desvío no se oye
  (`cad.neo-torcida`).
- **Planismo impresionista continuo**: los acordes paralelos de Debussy, en una cadencia; no en toda la frase.
- **Romanticismo infiltrado**: *rubato*, reguladores de oleada, apoyaturas de suspiro, pedal generoso, arpegios de
  más de una 8.ª, dominantes secundarias en cadena, clímax con octavas.
- **Motor sin frase**: corcheas mecánicas que no llegan a ninguna cadencia; la frase y la cadencia de la danza
  mandan.
- **El acorde «de jazz» al final como guiño**: la 9.ª o la 13.ª aisladas en el último acorde, sin haber sido el
  color de la obra.
- **Musette sin bordón** y **gavota sin anacrusa** (`caracteres.md` §5.5).

## 9. Lecturas (`repertorio/corpus-estilos.toml`)

Para leer con `partitura_texto.py`: `estilo-satie-gymnopedie-1` (color fijo, cadencias modales, regreso con cambio
de modo), `estilo-satie-tyrolienne` (marco clásico, ♭II7 al cerrar, notas equivocadas en la voz interior, cita del
tópico), `estilo-debussy-danseuses` (V aumentado, pedal con tríadas paralelas, desplazamientos de tónica),
`estilo-reger-op42-3-2` (canon y cromatismo lineal en 3.as), `estilo-reger-op42-3-3` (giga dórica, frase de 13 c.) y,
en el corpus, `chaikovski-op39-16` (musette eólica sobre bordón).
