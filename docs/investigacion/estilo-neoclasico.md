# Estilo neoclásico: lecturas para la ficha de estilo (15-12-2026)

**Encargo.** Una ficha de estilo neoclásico (`.claude/skills/compositor/references/estilos/neoclasico.md`), con la
forma de `romantico.md`, para que el compositor pueda escribir la danza antigua con lenguaje posterior. El examen
tiene un encargo de este estilo: una gavota en re mayor para violín y piano (`examen/encargos.toml`, «neoclasico»).

**Qué es aquí «neoclásico».** La danza o la forma barroca o clásica (gavota, minueto, zarabanda, giga, rigodón,
*toccata*, suite) escrita a finales del XIX o en el XX: séptimas y novenas que no resuelven, modalidad,
cadencias que se tuercen, «notas equivocadas», desplazamientos de tónica; textura clara y seca, ritmo motor y sin
*rubato* romántico.

## 1. Fuentes: lo que había y lo que no

Solo dominio público en España (autor muerto antes de 1946, o hace más de 80 años si murió antes de 1987) y
licencias libres. Se buscó en el catálogo de Mutopia (refrescado para Ravel, Chaminade, Busoni, Grieg, Debussy,
Satie, Saint-Saëns, Reger, Fauré, Holst, Dukas, Bartók, Elgar, Chaikovski, Glazunov, Chabrier, Nielsen, y por
título: sarabande, rigaudon, passepied, bourrée, pavane, toccata, antique) y en los dos repositorios de OpenScore
en GitHub (`Lieder` y `StringQuartets`: no hay piano solo).

| Obra pedida | ¿Está? |
|---|---|
| Grieg, *Suite Holberg* | No (ni en Mutopia ni en OpenScore) |
| Ravel, *Le tombeau de Couperin*, *Menuet antique* | No (Mutopia no tiene a Ravel; OpenScore solo su cuarteto) |
| Fauré, *Masques et bergamasques* | No (de Fauré solo canciones y arreglos para guitarra) |
| Debussy, *Suite bergamasque*, *Pour le piano* | Solo *Clair de lune*, que no es danza. Se leyó en su lugar *Danseuses de Delphes* (*Préludes* I, n.º 1), la danza antigua de Debussy |
| Satie | Sí: *Gymnopédies*, *Gnossiennes*, *Croquis et agaceries*, *Chapitres tournés en tous sens* (no las *Sarabandes* ni la *Sonatine bureaucratique*) |
| Saint-Saëns | Solo dos piezas para trompa |
| Chaminade, Busoni («en estilo antiguo») | No (Busoni solo en cuartetos de OpenScore) |
| Reger | Sí: las sonatas para violín solo op. 42, a la manera de Bach |

**Excluidas por el examen** (`examen/referencias.toml`, encargo «neoclasico»): las gavotas de Prokófiev que son
referencia, el minueto de Ravel que es referencia, la gavota de la Suite francesa n.º 5 de Bach y las gavotas
pedagógicas. Prokófiev, Stravinski y Poulenc solo se citan como técnica (ya está `adn/prokofiev.md`).

## 2. Lo traído y lo leído

Tubería: `repertorio/corpus/estilos.py` (la de `tuberia.py` con otra lista, `estilos-lista.toml`, y otro manifiesto,
`repertorio/corpus-estilos.toml`, que las calibraciones no leen). Scheme revisado (`mutopia.py revisar`: solo
funciones de grabado; las de Reger usaban un par `#($vert . $horiz)` anterior a 2.18 que `estilos.py` reescribe como
`#(cons vert horiz)`). Python con `-I`. Ninguna está en `examen/referencias.toml` (`examen.py independencia`: limpia).

| Id | Obra | Licencia | Compases |
|---|---|---|---|
| `estilo-satie-gymnopedie-1` | Satie, *Gymnopédie* n.º 1 (1888) | Dominio público | 78 |
| `estilo-satie-tyrolienne` | Satie, *Tyrolienne turque* (*Croquis et agaceries*, 1913) | CC BY-SA 4.0 | 61 |
| `estilo-debussy-danseuses` | Debussy, *Danseuses de Delphes* (*Préludes* I, 1910) | CC BY-SA 4.0 | 31 |
| `estilo-reger-op42-3-2` | Reger, Sonata para violín solo op. 42 n.º 3, II, *Andante semplice (Canon)* (1900) | CC BY 3.0 | 22 |
| `estilo-reger-op42-3-3` | Reger, op. 42 n.º 3, III, *Prestissimo (Gigue)* | CC BY 3.0 | 72 (con repeticiones) |
| `chaikovski-op39-16` | Chaikovski, *Vieja canción francesa* op. 39 n.º 16 (1878), ya en el corpus | Dominio público | 32 |

Lectura: `partitura_texto.py` de cada una (compases en su numeración).

### 2.1 Satie, *Gymnopédie* n.º 1: la danza antigua en dos acordes

- **Color fijo, sin resolver.** c. 1–16: el bajo oscila sol–re (sol2, re2) bajo `[si re fa♯]` y `[la do♯ fa♯]`: Sol
  maj7 y Re maj7 en vaivén, con el fa♯ común arriba. La 7.ª mayor no resuelve nunca: es el color de la pieza. c. 9–12:
  el canto se queda en fa♯4 cuatro compases mientras el vaivén sigue debajo.
- **Cadencias modales, sin sensible.** c. 17–18: fa♯ menor (v, sin la♯) → si menor. c. 38–39: la menor con 7.ª
  (`[la2 sol3]` + `[do mi la do]`, v7 de re, sin do♯) → Re mayor. Ninguna cadencia de la pieza (c. 17–18, 38–39,
  56–57, 77–78) lleva sensible: el do♯ suena en el acorde de color (Re maj7), nunca como V → I.
- **Acorde en el 2.º tiempo.** El bajo en el 1 y el acorde en el 2 (blanca): el apoyo de zarabanda, a 3/4 lento.
- **Frase irregular.** Introducción de 4 c., frase de 8 (5–12), 4 + 2 (13–18), 13 (19–31), 8 (32–39).
- **El regreso con un solo cambio, de modo.** La segunda estrofa (c. 40–78) es literal salvo el final: c. 71–78 frente
  a 32–39, con fa natural (c. 72 `[la re fa la]` sobre mi2, c. 76 fa4) y cierre en **re menor** (c. 78) donde la
  primera cerraba en re mayor (c. 39).

### 2.2 Satie, *Tyrolienne turque*: el modelo clásico citado y torcido

- **Marco clásico limpio.** Ländler en do mayor, 3/4: bajo en el 1 y acorde en el 2 y el 3; introducción de 4 c. sobre
  pedal de sol con V7 (c. 1–4); frase de 8 (5–12) que cierra con V7–I limpio (c. 11–12).
- **La cadencia que cierra se tuerce por semitono.** c. 19–20: re♭3 en el bajo con `[si fa]` y la♭ (Re♭7, la
  sustitución del V7 por ♭II7) → Do. Igual en c. 60–61, el final de la pieza. Las cadencias interiores (c. 11–12,
  52–53) y la del trío en sol (c. 39–41) son limpias: **2 torcidas de 5**, justo las que cierran las secciones de do.
- **Notas equivocadas lineales, en la voz interior.** c. 5 sol♯3 (bordadura cromática inferior de la, c. 6), c. 9 la♯3
  (de si), c. 10 sol♯3 (de la): en la voz interior de la m.i., nunca en la nota larga del canto.
- **Cita del tópico y desvío.** El trío (c. 21–39) cita lo «alla turca»: octavas de la en el bajo (c. 21–24) y octavas
  quebradas en la m.d. (c. 25–39); debajo, acordes de 7.ª que avanzan por semitonos y no funcionan (c. 28
  `[fa la si re♯]`, c. 30 `[la♭ do re]`, c. 31 `[mi♯ si do♯]`, c. 32 `[fa la♭ si]`), y la sección cierra en sol con
  V–I limpio (c. 39–41).
- **Forma.** ABA con da capo escrito (c. 42–61 = c. 1–20) y el último compás llevado dos octavas arriba (c. 60–61).

### 2.3 Debussy, *Danseuses de Delphes*: la zarabanda antigua con acordes paralelos

- **V aumentado.** c. 1: voz interior cromática si♭–si–do–do♯ sobre el bajo si♭–la–fa: el c. cierra en `[fa la do♯]`,
  la dominante aumentada; no hay V7–I en toda la pieza.
- **Cadencia de tríadas paralelas.** c. 5 (y 10): do–re menor–si♭–do–fa en tríadas en estado fundamental, en
  corcheas: llega a fa sin 7.ª de dominante.
- **Pedal con escalas de tríadas encima.** c. 11–14: fa1 sostenido y, arriba, tríadas diatónicas paralelas (do m, re m,
  mi♭; mi♭, fa, sol m, la m, si♭, do m): fa mixolidio. c. 18–20: pedal de do con la♭–sol m–fa en acordes paralelos.
- **Quintas y cuartas desnudas** en el *forte* (c. 15–17: `[do re]`, `[sol la]`): sonoridad arcaica.
- **Desplazamiento de tónica.** c. 21–22: si♭, re♭, la♭, do♭, mi♭ en el bajo, por mediantes; c. 27–28, acorde de
  tonos enteros `[sol do♯ fa]` sobre si♭ antes del si♭ mayor final (c. 29–31).
- **Forma.** 10 + 10 + 4 + 7 = 31 c., irregular. **Advertencia:** el paralelismo continuo es color impresionista; en
  una danza neoclásica de marco clásico se usa en la cadencia, no en toda la frase.

### 2.4 Reger, op. 42 n.º 3: Bach con cromatismo, y por qué no suena a azar

- **Canon en dobles cuerdas** (II, c. 1–2): la voz grave entra en el 1 (re5 do5 si4 do5) y la aguda la imita un tiempo
  después, una 4.ª arriba (sol5 fa♯5 mi5 fa♯5), con el mismo ritmo (negra con puntillo–corchea, negras).
- **Cromatismo lineal en 3.as paralelas** (II, c. 6): re/fa, re♯/fa♯, mi/sol: cada nota cromática va de paso entre dos
  diatónicas, en las dos voces a la vez. Igual la bajada en tresillos de c. 11. Ninguna alteración queda suelta.
- **Reexposición literal y más corta** (II, c. 19–22 = c. 1–3 y cierre en sol).
- **Giga dórica** (III, c. 1–2): si menor con sol♯ (6.ª dórica, la de la menor melódica) en la cabeza del tema; motor
  de corcheas continuo en 6/8; 3.as y 6.as paralelas en dobles cuerdas (c. 7–12).
- **Frase asimétrica**: la primera parte dura 13 c. (5 + 8) y va de si menor a re mayor (c. 13).
- Las cadencias son funcionales, con sensible (c. 5 la♯, c. 36 mi♯ y la♯): Reger es neobarroco, no neoclásico a la
  francesa.

### 2.5 Chaikovski, *Vieja canción francesa*: el XIX «en estilo antiguo», la musette

- **Bordón.** c. 1–6: sol3 ligado en el bajo durante seis compases bajo una voz interior que se mueve (si♭ do re do).
- **Melodía eólica**: sin fa♯ en el canto; el fa♯ solo en el bajo de la cadencia (c. 7, 15, 31: re–fa♯ → sol).
- **Frase cuadrada**: A A B A, 8 + 8 + 8 + 8; B (c. 17–24) en do menor con arpegios, semicadencia en c. 24.
- Es el ancla por abajo del estilo: lo antiguo por el bordón y el modo, sin ningún desvío. Sirve de modelo de
  *musette*, no de gavota neoclásica.

## 3. Lo que se intentó medir y no separa

`docs/investigacion/estilo-neoclasico/medir.py` cuenta, en las 6 lecturas frente a danzas barrocas (Bach, 4),
minuetos clásicos (3) y piezas breves románticas (4): disonancia sostenida (≥ negra con puntillo) en la primera
parte del compás, cuántas de esas resuelven por grado, compases sobre la misma nota grave que el anterior (pedal) y
pulsos con ataque en la voz aguda (motor).

| Grupo | Disonancia sostenida en el 1 | Sin resolver | Pedal | Motor |
|---|---|---|---|---|
| Neoclásico y antiguo (6) | 0 % (Gymnopédie 14 %) | — | 42 % | 97 % |
| Barroco (4) | 0 % | — | 26 % | 96 % |
| Clásico (3) | 1 % | 58 % | 41 % | 93 % |
| Romántico (4) | 6 % | 0 % | 53 % | 95 % |

(medianas por grupo). **Ninguna cifra separa los grupos.** El rasgo neoclásico no es una densidad: está en sitios
concretos (la cadencia que cierra la sección, el acorde de color repetido, la bordadura de la voz interior), y con 6
piezas de tipos distintos ni siquiera hay grupo. Por eso las reglas del canon llevan cifras **contadas a mano** en
las lecturas, con solidez H, y ninguna tiene aviso automático.

## 4. Reglas que salen (canon, estilo «neoclasico»)

Van a `references/reglas.toml` con `estilo = "neoclasico"`: no entran en los paquetes lento y rápido (no cambian
el método romántico) y las cita la ficha. La prueba `test_canon` comprueba que la ficha existe y las cita.

| Id | Qué dice | De dónde sale |
|---|---|---|
| `arm.neo-color` | La 7.ª y la 9.ª, color del acorde: cifradas, sostenidas, sin resolver; pocas y repetidas | Gymnopédie c. 1–16; Tyrolienne c. 1–4 |
| `cad.neo-torcida` | La cadencia que cierra cada sección se tuerce y la tónica llega; las interiores, limpias | Tyrolienne c. 19–20, 60–61 (2 de 5); Gymnopédie c. 17–18, 38–39 |
| `arm.neo-desvio` | La nota equivocada, lineal y en la voz interior, corregida en ≤ 1 c. | Tyrolienne c. 5, 9, 10; Reger II c. 6 |
| `mel.neo-modo` | Sin sensible fuera de las cadencias de cierre; el modo cambia como capa del regreso | Gymnopédie c. 39 frente a 78; Chaikovski c. 1–7; Reger III c. 2 |
| `bajo.neo-bordon` | La musette, sobre bordón de 4–8 c.; la gavota, con el bajo que camina | Chaikovski c. 1–6; Tyrolienne c. 1–4, 21–24; Debussy c. 11–14 |
| `tempo.neo-sin-rubato` | Pulso fijo; la expresión, en la articulación y en dinámicas por bloques | todas (ninguna cambia de tempo dentro de una sección) |

## 5. Límites y lo que falta

- **Seis piezas, cuatro autores y ninguna gavota.** Ni la *Suite Holberg*, ni Ravel, ni Fauré, ni las suites «en
  estilo antiguo» de Chaminade o Busoni están en Mutopia ni en OpenScore. La gavota neoclásica sale de la *Tyrolienne*
  (marco clásico torcido) y de la ficha del carácter (`caracteres.md` §5.5). Para subir de H a S haría falta un corpus
  de ≥ 30 danzas neoclásicas: IMSLP (escaneos) con OMR, o transcribirlas.
- **El intérprete no conoce el estilo.** `interpretar.py` reduce el *rubato* a la mitad y no inventa pedal cuando
  `estilo` contiene «barroc»; con «neoclasico» aplica el perfil de danza si el carácter es «gavota» (pulso firme), pero
  sí inventa pedal. Cambio propuesto (no hecho aquí): tratar «neoclas» como «barroc» en `Interprete.__init__`.
- **El analizador avisará** de las 7.as que no bajan (aviso «séptima») en los acordes de color: se anotan como
  licencias con `arm.neo-color` (`proc.licencia`).
