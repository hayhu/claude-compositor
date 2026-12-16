# Sonido: instrumentos virtuales que se podrían probar o comprar (15-12-2026)

Encargo: buscar en la web (fuentes de diciembre de 2026) instrumentos virtuales que mejoren el sonido
del render automático de música de cámara (violín, viola y violonchelo solistas, y piano). Primero lo
gratuito y lo de 10–20 €, luego hasta unos 50 € y, al final, lo caro (Pianoteq, SWAM) como referencia.
De cada opción se busca cómo **probarla y oírla antes de pagar**.

Punto de partida (ver `interpretacion-y-sonido.md`, secciones 6–10):
- piano: FluidSynth con el Salamander Grand en SF2 (sin muestras de *release*, sin ruido de pedal ni medio pedal);
- cuerda: sfizz (`sfizz_render.exe`) con Sonatina 4.0 en SFZ: una sola capa de dinámica (el p y el f
  tienen el mismo timbre), legato por fundido y vibrato del violín sintético (LFO, CC21);
- sala por convolución (Jack Lyons) y mezcla por pistas.

Condición técnica: render sin pantalla, desde Python, en Windows 10. Valen un ejecutable de línea de
órdenes, un formato abierto (SFZ, SF2, Decent Sampler) o un *plugin* VST3/CLAP alojado sin pantalla
(DawDreamer, `pedalboard` de Spotify, Carla) o en REAPER por línea de órdenes.

Método: solo lectura de páginas web (fabricantes, KVR, Sound On Sound, foros oficiales, GitHub). No se
ha descargado, instalado ni comprado nada. Lo que no se ha podido comprobar va marcado **«sin comprobar»**.
Los precios en dólares son los de la página del fabricante; en euros suelen ser parecidos con el IVA.

## 1. Lo que cambia respecto al informe anterior

1. **Hay un piano libre mucho mejor que el que usamos, y va con el motor que ya tenemos.**
   *Accurate-Salamander* 6.3 (9-12-2026, CC BY): el mismo Yamaha C5, remasterizado nota a nota, con
   *release* muestreado (CC20), ruido de macillos (CC21) y de pedal (CC22), resonancia de pedal
   simulada (CC23), duración del *release* (CC72) y **medio pedal** con el CC64 (0–22 sin pedal,
   23–63 medio, 64–127 pedal). Sus autores recomiendan sforzando y **sfizz**. Corrige justo lo que
   le falta a nuestro piano en SF2.
2. **Los Decent Sampler de Pianobook sí se pueden usar sin pantalla:** *ConvertWithMoss* (gratuito)
   y `ds2sfz` convierten `.dspreset` a SFZ, y luego los toca `sfizz_render`. El informe anterior los
   descartaba por «sin render por línea de órdenes».
3. **Pianoteq tiene línea de órdenes oficial:**
   `Pianoteq --headless --preset "…" --midi entrada.mid --wav salida.wav` (más `--rate`,
   `--normalize`, `--fxp`). Su versión de prueba **silencia 8 teclas** (F♯1, G♯1, A♯1, C♯5, D♯5, F♯5,
   G♯5, A♯5) y hay que reiniciarla cada 20 minutos.
4. **SWAM v3 ya no cuesta 150–300 € por instrumento:** Violín, Viola y Violonchelo v3 salen a
   **99 $ cada uno** (el lote Solo Strings 3, con el contrabajo, a 339 $). Tiene **15 días de prueba
   completa, sin límites y sin tarjeta**. Es lo más fácil de probar a ciegas de todo lo de pago.
5. **Muse Sounds se puede renderizar por línea de órdenes**
   (`MuseScore4.exe partitura.mscz -o salida.mp3 --sound-profile "Muse Sounds"`), pero tiene dos pegas:
   - **no hace caso de la velocidad MIDI**: lee las dinámicas escritas, así que hay que darle MusicXML
     con dinámicas y reguladores, no nuestro MIDI interpretado;
   - en Windows la orden puede volver antes de que el fichero esté escrito (MP3 de 0 KB): hay que
     esperar a que termine el proceso.
6. **Spitfire LABS ya no existe como tal:** ahora es *Splice INSTRUMENT* (VST3 gratuito, con cuenta de
   Splice). Sus pianos gratuitos siguen, pero **no hay cuerda solista gratuita**. El violonchelo solista
   barato de Spitfire es *Originals Emotional Cello* (29 £), dentro de INSTRUMENT.
7. **BBC SO Discover queda descartado del todo:** su manual dice que solo tiene secciones (16 violines
   primeros, 10 violonchelos…) y **una sola capa de dinámica**.
8. **Kontakt es el camino más frágil para el render sin pantalla:** en el GitHub de DawDreamer hay un
   fallo abierto (n.º 180, Kontakt 7.6 no abre; según un usuario, a `pedalboard` le pasa lo mismo).
   Ese usuario sí lo renderizó con REAPER (`reapy`). Las librerías de «Kontakt completo» funcionan en
   el Kontakt Player gratuito en **modo demo, 15 minutos por carga**: sirve para probarlas, no para producir.
9. Comprobado con la API de GitHub: `sfztools/sfizz` **no está archivado** (hay *commits* de hoy).
   La última versión publicada sigue siendo la 1.2.3 (14-01-2024). Un resultado de búsqueda decía lo contrario.

## 2. Tabla comparativa

Abreviaturas:
- **Din.:** capas de dinámica.
- **Leg.:** legato (grabado = transiciones muestreadas; fundido = sin transición).
- **Vib.:** vibrato controlable.
- **Sin pantalla:** cómo se renderizaría, y si hay pruebas de que funciona.
- **Realismo para cámara:** mi valoración para cuerda solista expuesta, de 1 a 5. Sale de reseñas,
  especificaciones y demos descritas. **Nadie la ha oído**: es una hipótesis para la prueba a ciegas.

### 2.1 Gratis

| Opción (fabricante) | Instr. | Formato y motor | Din. / Leg. / Vib. / artic. | Sin pantalla | Licencia del audio | Prueba y dónde oírla | Realismo cámara |
|---|---|---|---|---|---|---|---|
| **Accurate-Salamander 6.3** (C. Yamauchi, sobre A. Holm) | Piano | SFZ con extensiones ARIA; 1,6 GB (WAV 48/24) o 0,8 GB (FLAC) | 16 capas; *release* muestreado; ruido de macillos y de pedal; resonancia simulada; medio pedal | **Sí**: `sfizz_render` (recomendado por el autor). Sin comprobar qué códigos ARIA ignora sfizz: lo dice al cargar | CC BY (como el original) | Gratis. Comparaciones de escalas frente al original en la página: https://www.ir.isas.jaxa.jp/~cyamauch/AccurateSalamander/ | 3,5 (piano). La mejora más barata y segura |
| **Salamander V3 en SFZ** (A. Holm) | Piano | SFZ, 1,18 GB (48/24) | 16 capas; *release* de cuerda (3 capas) y de macillo | Sí: sfizz | CC BY 3.0 | https://sfzinstruments.github.io/pianos/salamander | 3 (ya estaba en el informe anterior, como opción 5) |
| **Piano in 162** (Ivy Audio) | Piano (Steinway B) | SFZ, 4,9 GB | 5 dinámicas; 2 *round robin*; **muestras con y sin pedal**; 2 micrófonos | Sí: sfizz (SFZ sencillo) | Gratis para uso personal y comercial (prensa); la página de SFZ no da licencia: comprobar | https://sfzinstruments.github.io/pianos/in_162 | 3,5 (otro timbre: Steinway, más íntimo) |
| Splendid Grand / Maestro Concert Grand | Piano | SFZ (77 MB / 268 MB) | Pocas capas | Sí: sfizz | Dominio público / propia | https://sfzinstruments.github.io/pianos/ | 2–2,5 |
| **Muse Sounds: Muse Strings y Muse Keys** (Muse Group) | Violín 1 y 2, viola y violonchelo **solistas**; piano | Motor propio (MuseSampler) dentro de MuseScore Studio; por Muse Hub | Sigue las dinámicas, articulaciones y ligaduras **escritas**; **ignora la velocidad MIDI** | **Sí, con matices**: `-o x.mp3 --sound-profile "Muse Sounds"`. Funciona con la partitura completa (foro, 4.4.4, Windows 11). Hace falta un puente de LilyPond a MusicXML (sin comprobar) | EULA: permitido dentro de composiciones o grabaciones (citado en el foro) | Gratis. Opiniones mixtas en Muse Hub: «el violín solista hace glissandos de más», «la viola suena *sul ponticello*» | 2,5–3: expresivo pero irregular; no usa nuestro intérprete |
| **Sound Magic Violin One** | Violín | VST3 Windows; **modelado físico** y de comportamiento; MIDI 2.0 y MPE | Continuo por modelado (sin detalles publicados) | Probable con DawDreamer o `pedalboard` (sin comprobar) | Sin comprobar | Gratis: https://www.kvraudio.com/product/violin-one-by-sound-magic | ? (nadie lo ha reseñado a fondo). Vale la pena por ser gratis |
| **Iowa MIS 2012** (U. de Iowa) | Violín, viola, violonchelo, contrabajo | WAV/AIFF sueltos (escalas por cuerda), 24/96 | **pp, mf y ff reales**, arco y pizzicato, cámara anecoica | Sí, tras escribir nuestro SFZ (trabajo alto) | «Sin restricciones» (página oficial) | https://theremin.music.uiowa.edu/MIS.html | 3 si se hace bien; es lo único libre con capas reales |
| **Pianobook (Decent Sampler)**: *Imperfect Viola*, *Fragile Violins Free*, etc. | Viola, violín (más texturas que solistas) | Decent Sampler (XML + WAV) | *Imperfect Viola*: capas de pp saltado, sin vibrato y con vibrato. *Fragile*: una articulación, con CC1 | Sí, tras pasarlos a SFZ (*ConvertWithMoss*, `ds2sfz`; sin comprobar en estos packs) | Uso en música permitido; prohibido redistribuir las muestras (normas de Pianobook; comprobar en cada pack) | Gratis con cuenta: https://www.pianobook.co.uk | 1,5–2,5: pensadas para texturas de cine, no para cámara |
| VPO 3 / VSCO 2 CE | Violín y violonchelo (VPO); violín (VSCO) | SFZ | Una capa (VPO); dos capas con salto (VSCO); sin legato | Sí: sfizz | Mixta / CC0 | Ya analizados en `interpretacion-y-sonido.md` 8.2 | 2 |
| *Berlin Free Orchestra* (Orchestral Tools) | «20 solistas» (sin comprobar si hay violín o violonchelo) | SINE Player (VST3 propio, con cuenta) | Sin comprobar | Sin comprobar | EULA de OT | https://www.orchestraltools.com/berlin-free-orchestra | ? |
| Pianos de *Splice INSTRUMENT* (antes LABS): *Soft Piano*, *Autograph Grand* | Piano | VST3 propio, con cuenta de Splice (30 días sin conexión) | Sin dinámica fina (LABS) | Sin comprobar (necesita sesión iniciada) | Términos de Splice | https://splice.com/instrument/labs-instrument | 2 (piano de ambiente, no de concierto) |
| Piano Uno (Kontakt 8 Player gratuito) | Piano | Kontakt Player | Sin comprobar | Frágil (Kontakt en DawDreamer, fallo n.º 180) | EULA de NI | https://www.native-instruments.com/products/komplete/samplers/kontakt-8-player/ | ? |
| BBC SO Discover | — | — | Solo secciones y **1 capa** | — | — | Manual oficial | Descartado |

### 2.2 De 10 a 20 €, o pruebas temporales

| Opción | Instr. | Precio | Formato | Din. / Leg. / Vib. | Sin pantalla | Prueba | Realismo cámara |
|---|---|---|---|---|---|---|---|
| **MuseSounds Pro** (Muse Group, 20-1-2026) | Sonidos de VSL, Spitfire y Audio Imperia; piano; «solistas líricos» (sin comprobar si hay cuerda solista de VSL) | 19,99 $/mes o 199 $/año | Solo MuseScore Studio | Como Muse Sounds | Como Muse Sounds (`--sound-profile`); sin comprobar con los sonidos Pro | Un mes por 20 $. Ficha: https://www.musehub.com/subscription/musesounds-pro | ? Interesa solo si trae la cuerda solista de VSL |
| **Splice INSTRUMENT, plan de pago** | Todo *Originals*, incluido *Emotional Cello* | 12,99 $/mes, con **14 días gratis** | VST3 propio | Ver *Emotional Cello* (2.3) | Sin comprobar | 14 días: https://splice.com/instrument | — |
| Embertone Tiny Grand | Piano | 25 $ | Kontakt (sin comprobar si es Player) | — | Frágil (Kontakt) | — | 2,5 |

### 2.3 Hasta unos 50 € (y algo más, para situarlo)

| Opción | Instr. | Precio | Formato | Din. / Leg. / Vib. / artic. | Sin pantalla | Licencia del audio | Prueba y demos | Realismo cámara |
|---|---|---|---|---|---|---|---|---|
| **Spitfire Originals Emotional Cello** | Violonchelo | 29 £/$/€ (o dentro del plan de Splice) | VST3 *Splice INSTRUMENT*, 3 señales (Close, Mix, Vintage), 10 presets | Sin comprobar (los Originals suelen ser sencillos: pocas articulaciones) | Sin comprobar (sesión de Splice; guardar el estado del *plugin*) | Habitual de Spitfire: uso libre en producciones | Demos en la ficha: https://www.spitfireaudio.com/products/originals-emotional-cello ; 14 días con el plan de Splice | 3 (sonido bonito, poco control) |
| **8Dio Deep Solo Strings** (lote) | Violín, viola, violonchelo, contrabajo | **49 $** (antes 99 $) en 8dio.com; el violín solo, en NI, a 59,40 $ | **Kontakt completo** 5.8.1 (la edición de NI del violín: Kontakt Player 7.7) | «Muestreo profundo» (sin comprobar las capas) | Frágil: Kontakt. Con Kontakt Player solo hay modo demo de 15 min | Habitual: uso libre | Demos en https://8dio.com/products/deep-solo-strings | 3 (sin comprobar) |
| **Sound Magic Cadenza Solo Strings** | Violín, viola, violonchelo | 89 $ de lista; visto a 49 $/€ en rebajas | VST3 propio, «modelado híbrido» | Sin comprobar | Probable con DawDreamer (sin comprobar) | Sin comprobar | Demos del fabricante; un usuario de KVR las llama «decepcionantes» | 2–2,5 |
| **Soundiron Hyperion Strings Solo Violins / Solo Cello** | Violín, violonchelo (sin viola solista) | 99 $ cada uno; **59 $ en rebajas** frecuentes | Kontakt Player | Legato grabado (*true legato*); sostenidos con vibrato de varias velocidades, grabados en p y f | Frágil: Kontakt | Habitual | Demos en soundiron.com | 3–3,5 |
| Embertone Walker 1955 Concert D **Lite** | Piano (Steinway D) | 39 $ | Kontakt Player | 12 velocidades; con y sin pedal; medio pedal desde la 1.1 | Frágil: Kontakt | Habitual | https://embertone.com/instruments/concertD.php | 3,5 (piano), pero por Kontakt |
| Garritan Abbey Road CFX Lite | Piano | 79,95 $ | ARIA Player (VST/AU/AAX; VST3 sin comprobar) | 1 micrófono | Sin comprobar | Habitual | — | 3 |

### 2.4 Unos 100 € por instrumento

| Opción | Instr. | Precio | Formato | Din. / Leg. / Vib. | Sin pantalla | Prueba y demos | Realismo cámara |
|---|---|---|---|---|---|---|---|
| **SWAM v3** (Audio Modeling) | Violín, viola, violonchelo (y contrabajo) | **99 $ cada uno**; Solo Strings 3: 339 $; lote de cuerda: 699 $ | **Modelado** (VST, VST3, AAX y autónomo; sin CLAP) | Continuo: velocidad, presión y posición del arco, legato fluido, vibrato por controlador. **Exige un controlador continuo (CC11 por defecto)** | Probable con DawDreamer o `pedalboard` (VST3 de instrumento; sin comprobar). Encaja con las curvas de CC de `interpretar.py` | **15 días de prueba completa, sin límites ni tarjeta** (https://audiomodeling.com/free-trial). Demos en cada ficha («Play demo») | 3,5–4 en manos expertas. Timbre algo «sintético» según quién; a cambio, la mejor expresividad continua |
| Embertone Friedlander Violin / Fischer Viola / Blakus Cello | Violín, viola, violonchelo | 99 $ cada uno (rebajas de hasta el 50 % en campañas pasadas) | Kontakt Player (Blakus confirmado; Friedlander, según SOS) | Legato grabado; vibrato y dinámica controlables | Frágil: Kontakt | Demos y vídeos en embertone.com; reseñas de SOS (Friedlander, 2016) | 3,5 (según SOS, la «solución barata» de referencia para violín solista) |
| Orchestral Tools Tableau Solo Strings | Violín, viola, violonchelo | 119 € el lote (59,50 € en una rebaja de 2024); se venden por instrumento y por micrófono | SINE Player (VST3 propio) | Legato y glissandi con transiciones largas; vibrato y non vibrato (con ataques distintos: SOS lo señala como problema) | Sin comprobar (SINE en DawDreamer) | SOS 4/5 (2020); demos en la ficha | 3,5 |
| Garritan Personal Orchestra 5 | 3 violines solistas (Stradivari, Guarneri, Gagliano), viola, violonchelo | 149,95 $ (visto a 119 $ y 125 €) | ARIA Player (motor SFZ, librería cifrada) | Dinámica por fundido con la rueda de modulación | Sin comprobar | Reseñas de 2016 | 2,5 (antiguo) |

### 2.5 Caras, como referencia

| Opción | Instr. | Precio | Formato | Sin pantalla | Prueba | Valoración |
|---|---|---|---|---|---|---|
| **Pianoteq 9** (Modartt) | Piano (modelado físico) | Stage 139 €, Standard 269 €, Pro 399 € (SOS). Las rebajas suelen ser de un 20 % en Standard y casi nunca en Stage | VST3/AU/AAX y autónomo | **Sí, oficial**: `--headless --midi … --wav …` (más `--preset`, `--fxp`, `--rate`, `--normalize`) | **Prueba gratuita**: 8 teclas mudas (F♯1, G♯1, A♯1, C♯5, D♯5, F♯5, G♯5, A♯5) y reinicio cada 20 min. Demos en https://www.modartt.com/pianoteq | 4: pedal, resonancias y medio pedal modelados. La mejor relación entre render automático y realismo de piano |
| Spectrasonics Keyscape | Muchos teclados, incluido un piano de cola | 399 $ (379 $ en tiendas) | Plugin propio | Sin comprobar | **Sin prueba** (solo demos de audio en spectrasonics.net) | Caro e innecesario para un solo piano de cola |
| VSL Synchron Solo Violin / Cello | Violín, violonchelo | Desde 220 € (Standard) | Synchron Player | Sin comprobar | — | 4 |
| Spitfire Solo Strings; OT Berlin Solo Strings (399 €) | Violín, viola, violonchelo | Altos | Plugin propio / SINE | Sin comprobar | — | 4 |

## 3. Cómo se alojaría cada formato sin pantalla

| Formato | Camino | Estado |
|---|---|---|
| SFZ (Accurate-Salamander, Piano in 162, Iowa, Pianobook convertido) | `sfizz_render` (ya lo usamos) | **Probado** en el proyecto. Solo falta ver qué códigos ARIA no entiende sfizz: los avisa al cargar |
| Decent Sampler | Pasar a SFZ con *ConvertWithMoss* o `ds2sfz` (una vez), luego sfizz | Sin comprobar. En el foro de KVR avisan de rutas con `\` y de muestras que deben ir en subcarpetas |
| Pianoteq | Su propio ejecutable: `--headless --midi --wav` | Documentado por usuarios en el foro de Modartt (ayuda de la versión de 2023) |
| MuseScore / Muse Sounds | `MuseScore4.exe in.mscz/in.musicxml -o out.mp3 --sound-profile "Muse Sounds"` | Documentado. Hay que esperar a que termine y darle **dinámicas escritas** (ignora la velocidad) |
| VST3 de instrumento (SWAM, Violin One, Cadenza, SINE, Splice INSTRUMENT) | DawDreamer (`make_plugin_processor`, MIDI y CC, `render`) o `pedalboard` (≥ 0.7.4: el instrumento recibe MIDI) | Sin comprobar con estos *plugins*. Truco: abrir una vez el editor (`open_editor`), configurar, guardar el estado y cargarlo luego sin pantalla. En una prueba de DAFx 2026 (Linux), DawDreamer cargó 74 de 95 VST3 y `pedalboard` 56 de 96 |
| Kontakt / Kontakt Player | DawDreamer o `pedalboard`, o REAPER | **Frágil**: fallo abierto n.º 180 de DawDreamer. REAPER con `reapy` sí renderizó según un usuario. REAPER: 60 $ (licencia reducida), 60 días de evaluación; su opción `-renderproject` hay que confirmarla con `reaper.exe -h` |

## 4. Recomendaciones: qué probar primero

1. **Accurate-Salamander 6.3 con sfizz** (gratis, sin cambiar de motor).
   - **Por qué:** arregla lo que más se nota en el piano: finales de nota sin *release*, pedal sin ruido
     ni resonancia, y el medio pedal que el intérprete podría usar. Es el mismo piano, así que el
     equilibrio con la cuerda apenas cambia.
   - **Cómo:** `sfz_daw/` con CC20 = 100, CC21 y CC22 bajos (−12 dB), CC23 = 127, polifonía ≥ 128.
     Mandar el pedal como CC64 continuo.
   - **Qué escuchar:** las notas soltadas en p, los cambios de pedal (¿hay «golpe»?) y la cola de un
     acorde con pedal.
   - **Alternativa:** *Piano in 162*, otro timbre (Steinway B, muestras con pedal), igual de barato.
2. **SWAM Violín, Viola y Violonchelo v3: 15 días de prueba completa** (luego 99 $ cada uno).
   - **Por qué:** es la única opción que ataca las tres pegas de Sonatina a la vez: el timbre cambia con
     la dinámica, el legato es real y el vibrato es controlable. Y se mueve con curvas de CC, como las
     que ya escribe `interpretar.py`.
   - **Cómo:** VST3 en DawDreamer. Primero, comprobar que carga y que pasan el CC11 (expresión),
     el CC1 y la rueda de tono. Hacerlo dentro de los 15 días: el usuario crea la cuenta e inicia la
     prueba en su *Software Center*.
   - **Qué escuchar:** un crescendo largo en una nota (¿cambia el color o solo el volumen?), una frase
     ligada lenta (¿transiciones creíbles o «de goma»?), el vibrato tardío en notas largas y el ataque
     de los *détaché*. Es el punto débil conocido de los modelados: un timbre algo sintético en el agudo.
3. **Muse Sounds (Muse Strings y Muse Keys) por la línea de órdenes de MuseScore** (gratis).
   - **Por qué:** es la referencia de «sonido de notación» con más usuarios y no cuesta nada. Trae
     violín, viola y violonchelo solistas con dinámica de timbre.
   - **Cómo:** hace falta un puente de LilyPond a MusicXML con dinámicas y reguladores. Puede ser un
     exportador propio desde `eventos.ly`, o `python-ly`, sin comprobar.
   - **Coste añadido:** no usa nuestro intérprete; la agógica la pone MuseScore.
   - **Qué escuchar:** glissandos indeseados en el violín solista y la viola «de puente» de las reseñas.
     Y si la falta de nuestra agógica pesa más que el mejor timbre.
4. **Sound Magic Violin One** (gratis, VST3 Windows).
   - **Por qué:** violín por modelado físico, gratis. Si suena digno, es un rival directo de SWAM para
     el violín sin pagar nada.
   - **Cómo:** igual que SWAM, en DawDreamer.
   - **Qué escuchar:** lo mismo que en SWAM.
5. **Pianoteq 9, en versión de prueba**, como techo del piano.
   - **Por qué:** tiene línea de órdenes oficial; si gana con claridad a Accurate-Salamander, Stage (139 €)
     es la compra de piano que se justifica.
   - **Cómo:** la prueba silencia F♯, G♯ y A♯ en la octava 1 y C♯, D♯, F♯, G♯ y A♯ en la octava 5
     (comprobar si Modartt llama C4 al do central). Para comparar, usar fragmentos **sin teclas negras
     en esas dos octavas** (por ejemplo, en do mayor o la menor). Si no, la prueba se delata sola.
   - **Qué escuchar:** el pedal y la resonancia simpática, el p muy suave y la sensación de «metálico» que
     algunos achacan al modelado.

Para el violonchelo, si SWAM no convence, lo siguiente por precio es *Spitfire Originals Emotional Cello*
(29 £, o 14 días del plan de Splice). Luego vienen Soundiron Hyperion Solo Cello (59 $ en rebajas) y
Embertone Blakus Cello (99 $). Estos dos van en Kontakt, el camino más frágil sin pantalla: solo si el
oído lo pide.

## 5. Propuesta de prueba a ciegas barata (0 €, o 20 € como mucho)

**Qué renderizar** (todo desde el mismo MIDI interpretado, con la misma sala y mezcla, y −18 LUFS):
1. *Violonchelo lento* (30–45 s): un fragmento cantabile del «Nocturno de las dos orillas», con
   una nota larga en crescendo y diminuendo.
2. *Violín cantabile* (30–45 s): un fragmento del Vals del último baile v4 o de la Romanza en sol.
3. *Pasaje rápido* (20–30 s): del Rondó brillante o la Tarantela (*détaché*, *spiccato*, cambios de
   cuerda).
4. *Piano solo* (30 s), con pedal y un p muy suave, **sin teclas negras en las octavas 1 y 5**, para que
   valga también para la prueba de Pianoteq.
5. Una prueba técnica, no musical: una nota larga de pp a ff a pp en cada instrumento, para medir el
   brillo con `medir_sonido.py` (¿sube el centroide espectral con la dinámica?).

**Cadenas que se comparan** (cambia un solo elemento cada vez):
- Cuerda: Sonatina 4.0 en sfizz (actual) frente a SWAM (prueba), Violin One (gratis), Muse Sounds
  (gratis) y, si se paga, Emotional Cello.
- Piano: Salamander SF2 en FluidSynth (actual) frente a Accurate-Salamander en sfizz, Piano in 162 y
  Pianoteq (prueba).

**Cómo comparar:**
- `evaluacion_ciegas.py montar sonido-2027 …`: MP3 anónimos con la sonoridad igualada.
- Un cuestionario por pares (A/B): «¿cuál suena más a un músico real?», de 1 a 5, con un comentario libre.
- Usar el MIDI interpretado tal cual en todas las cadenas, salvo en Muse Sounds, que necesita MusicXML.
  Muse Sounds va en un par aparte: así se ve qué pesa más, el timbre o nuestra agógica.
- Antes, como filtro automático:
  - **Audiobox** (`medir_audiobox.py --frente-a`) y `medir_sonido.py`, para descartar defectos gruesos
    (ruido, recortes, desequilibrio entre melodía y piano);
  - el **juez de audio** del panel (`juez_audio.py`), pasado antes por el banco FLIP/STAY.
  El usuario solo escucha lo que pasa el filtro.
- Opcional, como ancla de techo: la misma prueba con una obra de dominio público, por ejemplo «El
  cisne» de Saint-Saëns, frente a una grabación real con licencia libre (Musopen). Sin comprobar que
  haya una grabación libre adecuada.

**Regla de decisión** (la de la revisión experta, 5.7): solo se compra lo que gane **con claridad** a
ciegas, en al menos 2 de los 3 fragmentos de su instrumento y sin defectos en Audiobox. Si ganan las
opciones gratuitas (Accurate-Salamander o Violin One), se adoptan sin gastar nada. Las pruebas de SWAM
(15 días) y Splice (14 días) obligan a renderizar todo en dos semanas: preparar antes el alojamiento en
DawDreamer con un *plugin* gratuito (Violin One) para no gastar días de prueba en fontanería.

**Lo que tiene que hacer el usuario** (Claude no crea cuentas ni descarga): crear las cuentas de
Audio Modeling, Splice o Muse Hub, iniciar las pruebas, instalar y aceptar las licencias.

## 6. Fuentes

- Accurate-Salamander: https://www.ir.isas.jaxa.jp/~cyamauch/AccurateSalamander/
- Pianos SFZ: https://sfzinstruments.github.io/pianos/ ; https://sfzinstruments.github.io/pianos/salamander ;
  https://sfzinstruments.github.io/pianos/in_162 ; Ivy Audio (prensa): https://rekkerd.org/ivy-audio-releases-piano-162-sample-library/
- sfizz: https://github.com/sfztools/sfizz (estado por la API de GitHub, 15-12-2026)
- MuseScore, línea de órdenes: https://handbook.musescore.org/appendix/command-line-usage ;
  foro (exportar partes, 4.4.4): https://musescore.org/en/node/375155 ; velocidad ignorada:
  https://musescore.org/en/node/338611 , https://musescore.org/en/node/373626 ; EULA citada:
  https://musescore.org/en/node/344132
- Muse Strings: https://musehub.com/muse-sounds/muse-strings y su PDF
  https://musescore.org/sites/musescore.org/files/2024-12/Muse%20Sounds%20-%20Muse%20Strings.pdf ;
  MuseSounds Pro: https://www.mu.se/posts/musesounds-pro-combines-leading-sound-libraries-in-one-subscription ;
  https://www.kvraudio.com/news/muse-group-launches-musesounds-pro-notation-focused-sound-subscription-65943
- Pianoteq: prueba https://www.modartt.com/try ; ediciones https://www.modartt.com/pianoteq_overview ;
  precios https://www.soundonsound.com/news/modartt-release-pianoteq-9 ; línea de órdenes
  https://forum.modartt.com/viewtopic.php?id=11200 , https://forum.modartt.com/viewtopic.php?id=9387 ;
  rebajas https://forum.modartt.com/viewtopic.php?id=11656
- SWAM: https://audiomodeling.com/strings/swam-violin , https://audiomodeling.com/strings/swam-viola ,
  https://audiomodeling.com/free-trial ; CC11 obligatorio: https://www.ilio.com/faq-audio-modeling ;
  Sweetwater (lote): https://www.sweetwater.com/store/detail/SWAMSoStrBun--audio-modeling-swam-solo-strings-bundle
- Splice INSTRUMENT y LABS: https://splice.com/instrument/labs-instrument ;
  https://www.kvraudio.com/news/spitfire-audio-labs-evolves---introducing-splice-instrument-free-vst3-au-and-aax-64929 ;
  sin conexión: https://support.splice.com/en/articles/12451366-how-does-offline-mode-work-in-splice-instrument
- Emotional Cello: https://www.spitfireaudio.com/products/originals-emotional-cello ;
  https://www.soundonsound.com/news/spitfire-audio-expand-low-cost-originals-range
- BBC SO Discover: manual https://www.spitfireaudio.com/cdn/shop/files/BBC_Symphony_Orchestra_Discover_User_Manual.pdf ;
  https://www.soundonsound.com/reviews/spitfire-audio-bbc-symphony-orchestra-discover
- Orchestral Tools: https://www.orchestraltools.com/berlin-free-orchestra ; https://www.orchestraltools.com/tableau-solo-strings ;
  https://www.soundonsound.com/reviews/orchestral-tools-tableau-solo-strings
- Embertone: https://embertone.com/instruments/ ; https://embertone.com/instruments/blakuscello.php ;
  https://embertone.com/instruments/intstrings-lite.php ; https://www.soundonsound.com/reviews/embertone-friedlander-violin-fischer-viola ;
  https://embertone.com/instruments/concertD.php
- 8Dio: https://8dio.com/products/deep-solo-strings ; https://www.native-instruments.com/products/deep-solo-violin
- Soundiron: https://soundiron.com/products/hyperion-strings-solo-violins ; https://soundiron.com/products/hyperion-strings-solo-cello
- Sound Magic: https://www.kvraudio.com/news/sound-magic-releases-free-violin-one-physical-modeling-violin-plugin-for-windows-vst3-63590 ;
  https://kvraudio.com/product/cadenza-solo-strings-by-sound-magic
- Garritan: https://www.garritan.com/products/cfx-concert-grand-virtual-piano-lite/ ;
  https://www.soundonsound.com/reviews/garritan-personal-orchestra-5
- Keyscape: https://www.sweetwater.com/store/detail/Keyscape
- VSL: https://www.soundonsound.com/reviews/vienna-symphonic-library-synchron-solo-violin-solo-cello
- Pianobook: https://www.pianobook.co.uk/packs/lo-fragile-violins-free/ ; https://www.pianobook.co.uk/?p=5512 ;
  normas: https://www.pianobook.co.uk/?p=4987
- Conversores: https://github.com/eodowd/ds2sfz ; ConvertWithMoss: https://www.kvraudio.com/forum/viewtopic.php?p=9172628
- Iowa MIS: https://theremin.music.uiowa.edu/MIS.html
- Virtual Playing Orchestra: http://virtualplaying.com/virtual-playing-orchestra/
- DawDreamer: https://github.com/DBraun/DawDreamer ; fallo de Kontakt https://github.com/DBraun/DawDreamer/issues/180 ;
  `pedalboard`: https://spotify.github.io/pedalboard/faq.html ; compatibilidad VST3 en Linux (DAFx 2026):
  https://www.dafx.de/paper-archive/2026/papers/DAFx26_paper_56.pdf (citado por un buscador; el PDF no se pudo abrir)
- Kontakt Player, modo demo: https://www.native-instruments.com/products/komplete/samplers/kontakt-8-player/faq/
- REAPER: https://www.reaper.fm/purchase.php

## 7. Segunda ronda, solo cuerda (15-12-2026, tras la escucha del usuario)

**Lo que dice el usuario:** la cuerda es lo que peor suena; «suena muy MIDI, no se parece a cuerda». No es un detalle: es el timbre entero.

**Diagnóstico.** Con muestras sueltas, la nota es una grabación fija que empieza y acaba sin arco que la una a la siguiente. La dinámica solo cambia el volumen, no el color, y las notas repetidas suenan idénticas. Más muestras o mejor recortadas no lo arreglan del todo. De ahí el orden:

1. **Modelado: SWAM v3, violín y violonchelo.** Lo primero que se prueba.
   - Prueba de 15 días completa y sin tarjeta.
   - Necesita una cuenta en my.audiomodeling.com y el Software Center (los crea el usuario), y se activa en línea.
   - Hay que mandar un CC11 continuo, o no suena.
   - Si gana a ciegas: 99 $ por instrumento, o 339 $ el lote de cuerda solista.
2. **Anfitrión sin pantalla: `pedalboard` de Spotify** (PyPI, 0.9.26, GPLv3, rueda de 3,7 MB para Python 3.12).
   - Carga instrumentos VST3 en Windows desde la 0.7.4.
   - Recibe los CC y el pitch bend como bytes MIDI.
   - El estado del plugin se fija con `raw_state` o con un `.vstpreset`.
   - Va en su propio entorno virtual, como Audiobox.
3. **Comprobar la tubería antes de gastar la prueba**, con Surge XT 1.3.4. Es software libre (GPLv3): el zip «pluginsonly» de 49 MB de las releases oficiales de GitHub. No suena a cuerda; solo sirve para ver que pasan las notas, el CC11, el pitch bend y los tiempos.

**Descartadas por ahora:**
- **Sound Magic Violin One.**
  - Su página tiene una verificación antibot.
  - La descarga, según los foros, va por SendGB con contraseña, y no se puede comprobar el origen del binario.
  - Hay usuarios a los que no carga en Reaper ni en Cakewalk.
  - Si el usuario lo quiere, lo descarga él de la página oficial.
- **Muestras libres:**
  - Iowa MIS 2012: CC sin restricciones; violonchelo y violín en pp, mf y ff, en escalas que habría que segmentar; arco de 233 y 151 MB a 16/44,1.
  - VSCO 2 CE: violín solista en p y f, CC0, 135 MB; sin violonchelo solista.
  - Philharmonia: notas de 1,5 s como máximo y en MP3.
  - Aportarían color real de pp a ff, pero siguen siendo notas sueltas sin legato. Lo probable es que también «suenen a MIDI».
- **No existe un violonchelo modelado gratuito.**

**Fuentes:**
- https://audiomodeling.com/free-trial ; https://kb.audiomodeling.com/support/solutions/articles/206000050964-warning-expression-controller-non-received
- https://spotify.github.io/pedalboard/reference/pedalboard.html ; https://pypi.org/project/pedalboard
- https://github.com/surge-synthesizer/releases-xt/releases/tag/1.3.4
- https://www.kvraudio.com/product/violin-one-by-sound-magic ; https://www.kvraudio.com/forum/viewtopic.php?p=9264717
- https://theremin.music.uiowa.edu/MIS.html ; https://github.com/sgossner/VSCO-2-CE ; https://philharmonia.co.uk/audio-sound-samples/

### 7.1 La tubería, comprobada (15-12-2026)

Lo instalado, con permiso del usuario:
- `pedalboard` 0.9.26, con `mido` y `numpy`, en su propio entorno: `python -m venv tools/vst/venv` y luego `tools/vst/venv/Scripts/python.exe -m pip install pedalboard==0.9.26 mido numpy`.
- Surge XT 1.3.4: del zip «pluginsonly» oficial (49,1 MB, en `tools/descargas/surge/`) se extrajo solo `Surge XT.vst3`, a `tools/surge/`.

`herramientas/vst_render.py` renderiza un MIDI con cualquier instrumento VST3, sin pantalla. Se lanza con el Python de su entorno y siempre con `-I`. En Windows, pedalboard no escanea la carpeta del paquete: hay que darle el binario de `Contents/x86_64-win/`, y el script lo busca solo.

Comprobado con Surge XT y un MIDI de prueba:
- **Silencios:** limpios antes y después de cada nota.
- **Alturas:** la3 = 219,9 Hz.
- **Pitch bend:** +2 semitonos da 246,8 Hz (esperado: 246,9).
- **CC64:** la nota soltada con el pedal pisado sigue sonando, y se apaga al levantarlo. Los CC llegan.
- **Ataques:** con menos de 1,5 ms de error.

Los MIDI interpretados de las obras ya traen lo que pide un instrumento modelado:
- CC11 continuo, que es la expresión: sin ella SWAM no suena;
- CC1 y CC21 para el vibrato;
- CC102, la articulación del intérprete;
- pitch bend para el portamento.

Falta que el usuario active la prueba de SWAM. Después: el mapa de CC de SWAM, la extracción de los fragmentos y el kit a ciegas.

### 7.2 SWAM en la prueba y el kit a ciegas (15-12-2026)

El usuario activó la prueba de 15 días de SWAM Violin 3 y SWAM Cello 3. Los dos cargan en pedalboard sin pantalla, con 141 parámetros cada uno.

**Lo medido** (`herramientas/vst_render.py`, función `a_swam`):
- **Expresión.** El CC11 da nivel y color. Entre CC11 = 8 y 127 hay 37 dB en el violonchelo y 37 en el violín. La curva está en `herramientas/swam_curva.json`. En el violonchelo se forzó a creciente, porque baja 2 dB entre 80 y 96.
- **Vibrato.** Lo da el CC1: con CC1 = 127, ±43 cents. Le llega el CC21 del intérprete (0–100), que es el vibrato que este calcula para las muestras sin vibrato. El CC21, el CC19 y el CC102 no lo mueven.
- **Dinámica.** En nuestro MIDI va sobre todo en la velocidad, de 49 a 127, mientras que el CC11 solo se mueve entre 88 y 127. Por eso, el nivel que tendría la nota con muestras, 40·log10(vel/127) + 40·log10(cc11/127), se convierte en el CC11 que da ese mismo nivel en SWAM.
- **Rango.** `prueba_cuerda.py` calibra en dos pasadas un factor de rango para que la pista de SWAM tenga el mismo rango de sonoridad (p95 − p10) que la de Sonatina. Factores: 1,12 en el Nocturno, 1,30 en el Vals y 1,05 en el Rondó.
- **Retraso.** El arco de SWAM tarda en sonar más que una muestra: llega 25 ms tarde en el Vals, 15 en el Rondó y 0 en el Nocturno, según la correlación de las envolventes. Se compensa con el `adelanto_ms` del puesto, como el retraso del piano Salamander.
- **Lo que no cambia** (`herramientas/prueba_cuerda.py`): el piano, el puesto, la sala, el equilibrio con el piano y los −18 LUFS. A la pista de SWAM se le quita la reverberación propia y la ecualización del SFZ.

**Audiobox (PQ)** no da un ganador:

| Fragmento | Sonatina | SWAM |
|---|---:|---:|
| Nocturno 1 | 7,72 | 7,89 |
| Nocturno 2 | 7,76 | 7,82 |
| Vals 1 | 8,25 | 8,02 |
| Vals 2 | 7,97 | 7,90 |
| Rondó 1 | 8,20 | 7,86 |
| Rondó 2 | 7,78 | 7,29 |

No mide si algo suena a cuerda real (`audiobox.md`).

**El kit.** `herramientas/kit_pares.py montar cuerda` deja 6 pares en `salida/kit-cuerda/`: dos fragmentos de 30–40 s por obra, con el orden al azar en cada par y la sonoridad igualada. La pregunta es: «¿cuál suena más a cuerda de verdad?». Al revelarlo, las respuestas se anotan en el registro de juicios, con juez «usuario» y pregunta «sonido».

### 7.3 Resultado de la escucha (15-12-2026)

El usuario escuchó los 6 pares a ciegas, con la pregunta «¿cuál suena más a cuerda de verdad?»:

- **SWAM gana 5 de 5 pares decididos**: los dos del Nocturno (violonchelo), los dos del Vals (violín) y el segundo fragmento del Rondó.
- **En el primer fragmento del Rondó**, un pasaje rápido de violín, «juraría que son iguales».
- **Significación:** con 5 de 5, la probabilidad de acertar al azar es 1/32 ≈ 0,03 (prueba binomial unilateral).

**Audiobox se equivoca aquí.** Prefería Sonatina en los dos fragmentos del Vals y en los dos del Rondó; en el segundo del Rondó, por mucho (7,78 frente a 7,29), y el usuario eligió SWAM. Confirma lo que ya decía `audiobox.md`: sirve para detectar defectos gruesos, no para juzgar el realismo de la cuerda.

Las respuestas están en el registro común (`evaluacion/juicios.jsonl`, kit `kit-cuerda`, juez «usuario»).

### 7.4 SWAM en la compilación (15-12-2026)

El usuario pidió que las obras suenen con SWAM mientras dure la prueba.

**Módulo `herramientas/cuerda_swam.py`.** La pista de SWAM se rinde a la vez que el piano y la de sfizz. Después se iguala a la de sfizz:
- sonoridad integrada;
- rango de dinámica: si se aparta más de 2 dB, se hace una segunda pasada con el factor corregido;
- adelanto.

Así el equilibrio con el piano y la sala, calibrados con sfizz, no cambian. Si SWAM falla o falta, suena sfizz, con un aviso. `MUSICA_SIN_SWAM=1` (o `--sin-swam`) lo apaga.

**El adelanto se mide nota a nota** (`herramientas/medir_ataques.py`).
- Para cada nota separada, se mide el instante en que la envolvente cruza −20 y −10 dB del pico. A −20 dB, SWAM y sfizz empiezan a la vez (mediana 0 ms en las tres obras), así que el plugin no tiene un retraso fijo.
- A −10 dB, cuando la nota ya se oye, el arco de SWAM coge cuerpo 50 ms después en el Vals, por sus ataques suaves, y a la vez en el Nocturno y el Rondó.
- Se adelanta esa mediana a −10 dB, limitada a 0–30 ms: Nocturno 0, Vals 30, Rondó 0. En el kit se usó la correlación de envolventes: 0, 25 y 15 ms, que confundía la forma del ataque con un retraso.

**Coste.** Unos 45 s de SWAM por cada 2,5 minutos de música, en paralelo con el piano. Una pasada de compilación sube de ~35 s a ~60 s por audio (Nocturno v2: 61 s), o más si hace falta la segunda pasada.

**Pruebas:** `python -m herramientas.pruebas.test_cuerda_swam`. Las de render se saltan sin SWAM.

### 7.5 En marcha en `compilar.py` (15-12-2026)

Desde hoy, el violín y el violonchelo suenan con SWAM en todas las compilaciones, si está instalado. Lo pidió el usuario y lo acordaron las dos sesiones. El cambio va en `_renderizar_sala`: la orden de SWAM entra en el mismo lote en paralelo que sfizz y FluidSynth, y la pista de sfizz queda como referencia de nivel y de tiempo.

**Respaldo automático.** La cuerda vuelve a sfizz, con un aviso en el resumen, en estos casos:
- SWAM no está instalado, o se pide `--sin-swam` / `MUSICA_SIN_SWAM=1`;
- el render falla o tarda demasiado: `vst_render.py --limite` lo aborta con el código 124 pasados 120 s más el doble de la música, por si el plugin con la licencia caducada se queda esperando una ventana;
- la pista no pasa `cuerda_swam.comprobar`: está muda (pico < 0,001); no sigue a sfizz (correlación de envolventes < 0,2; en las obras buenas, 0,44–0,68); o suena donde sfizz calla (p90 > −40 dB bajo su pico; en las buenas, ≤ −63), lo que delataría una marca de prueba. Una marca dentro de una obra sin silencios no se puede detectar así.

**Portamento.** La partición en dos voces (`sfz.partir_portamentos`) es solo para sfizz. SWAM recibe la línea en una voz, con su pitch bend: en el Nocturno v2 hay como mucho 2 notas a la vez (el legato) y ninguna nota repetida encima de otra. Lo barroco y lo neoclásico van sin portamento desde el intérprete.

**Licencia.** El EULA de Audio Modeling (v4, 16-9-2025, parte III) permite usar los instrumentos en producciones musicales, comerciales o no, sin pedir permiso. Prohíbe hacer con ellos bibliotecas de sonidos o distribuir muestras sueltas. No dice nada específico de la licencia de prueba. Nuestros MP3 son producciones musicales y llevan el crédito de SWAM.

**Tiempo.** `build.py` del Vals v4 (crudo + interpretado, con LilyPond): 1 min 44 s, frente a ~35 s antes. SWAM tarda ~37 s por audio, en paralelo con el piano. Para las compilaciones intermedias que no se escuchan: `--sin-audio` (sin MP3) o `--sin-swam`.

**Pruebas:** `test_mezcla`, `test_sfz`, `test_interpretar` y `test_cuerda_swam` pasan. La última incluye las pistas muda, con pitidos y de ruido, y el respaldo.

### 7.6 Escucha de obras completas con SWAM (15-12-2026)

El usuario escuchó tres obras enteras con SWAM: el Vals v4 (violín, compilación normal), el Nocturno v2 (violonchelo) y el Rondó brillante (violín), estos dos de la prueba A/B. No fue a ciegas.

- Veredicto: «creo que están muy bien».
- **El violín le suena mejor que el violonchelo.** El violonchelo de SWAM también ganó a Sonatina en los dos pares del Nocturno (§7.3), así que la diferencia es entre los dos instrumentos de SWAM, no frente a la cadena anterior.
- Le gustó especialmente el Rondó (`salida/prueba-cuerda/rondo/B.mp3`), con violín en pasajes rápidos.

**Para la compra.** Si hay que elegir uno, el violín es el más seguro. El violonchelo puede mejorar con sus parámetros (vibrato, presión y posición del arco, transición del legato). Hoy usa la misma traducción que el violín, cambiando solo la curva de expresión y el rango.

### 7.7 El violonchelo sonaba una octava grave; variantes y kit (15-12-2026)

**El fallo.** El programa de fábrica de SWAM Cello 3 trae `Transpose = −12`; el del violín, 0. Todas las pistas de violonchelo con SWAM sonaron una octava más grave de lo escrito, también las del kit `cuerda` (que aun así ganaron a Sonatina) y las compilaciones con SWAM desde `72d7ae9`.

Se midió en el espectro. Con el la escrito (MIDI 57), el fundamental sale a 110 Hz; con `transpose = 0`, a 220 Hz. En la pista del Nocturno, el centroide espectral es de 373 Hz con el SWAM de antes, 952 Hz con el corregido y 932 Hz con sfizz.

**El arreglo.**
- `transpose=0` entra en los parámetros fijos de `cuerda_swam.py` y de `prueba_cuerda.py`, con una prueba en `test_cuerda_swam`.
- La curva de expresión del violonchelo se ha vuelto a medir afinada (`swam_curva.json`). Sale creciente, de −50,1 a −13,9 dB, y ya no hace falta forzarla.
- `vst_render.py --parametro` acepta los valores de lista sin el espacio inicial con que los escribe SWAM (`instrument_body=FIRENZE V3`).

**Variantes.** Cuatro violonchelos afinados, con el mismo MIDI, la misma sala y el mismo nivel. Los parámetros de V1–V3 son los de los programas de fábrica de Audio Modeling, sin su sala:

| Variante | Programa de fábrica | Cuerpo | Lo que cambia |
|---|---|---|---|
| V0 «afinado» | Cello | Trieste | — (rango ×1,45 para igualar a sfizz) |
| V1 «saint-saens» | Saint-Saëns | Firenze V3 | arco más hacia el diapasón (0,08), menos ruido de arco, ecualizador +2 dB graves y −2 dB agudos |
| V2 «bach» | Bach | Cremona | presión 0,45, arco 0,08, más resina, ecualizador −3,5 dB medios y +1 dB agudos |
| V3 «shostakovich» | Shostakovich | Roma V3 | vibrato a 6,5 Hz, presión 0,56, arco 0,12, ecualizador −3,2 dB a 2,4 kHz |

Las cuatro pasan `cuerda_swam.comprobar`. Con el cuerpo Trieste (V0), el rango de sonoridad queda más comprimido: necesita ×1,45 frente a ×1,15 de las otras tres. El factor de partida del perfil (×1,12) se ajustará cuando se elija variante; mientras tanto, la segunda pasada lo corrige.

**El kit `cello`.** Seis pares, todos contra todos, alternando los dos fragmentos del Nocturno v2 (0–40 s y 100–140 s). Cada variante suena en tres pares. La pregunta es: «¿en cuál te gusta más el violonchelo (más real y más bonito)?». `kit_pares.py` admite ahora cadenas propias en cada par (`--par "etiqueta|a|b|cadena-a|cadena-b"`), y `revelar` cuenta las victorias por cadena y por enfrentamiento.

Para repetirlo: `prueba_cuerda.py <mid> <salida> --instrumento Cello --remezclar --nombre V1 --parametro instrument_body=FIRENZE V3 …`

### 7.8 Resultado del kit `cello`: gana «Saint-Saëns» (15-12-2026)

El usuario escuchó los 6 pares a ciegas y decidió 4. En los otros dos, «no distingo diferencia» (afinado – bach) y «no he notado diferencia» (saint-saens – shostakovich).

| Variante | Gana | Pierde |
|---|---:|---:|
| «saint-saens» | 2 | 0 |
| «bach» | 1 | 1 |
| «shostakovich» | 1 | 1 |
| afinado (el de fábrica) | 0 | 2 |

**El orden es coherente, sin ciclos:** saint-saens > bach > shostakovich > afinado. Con 4 pares decididos no es una prueba fuerte. Pero el de fábrica no gana nunca, y «saint-saens» es la única variante que no pierde ningún par.

**Lo que queda.** Las diferencias de timbre entre las variantes afinadas son pequeñas: en un tercio de los pares no se oye ninguna. Lo que más cambió el violonchelo fue la octava (§7.7).

**Aplicado.** El perfil del violonchelo de `cuerda_swam.py` lleva el timbre «Saint-Saëns» (`VIOLONCHELO_SAINT_SAENS`: cuerpo Firenze V3, arco a 0,08, ruido de arco 0,3, ecualizador +2 dB graves y −2 dB agudos), después de los parámetros fijos. Su rango de partida es ×1,14. El violín sigue con su timbre de fábrica.

Las respuestas están en el registro común (`evaluacion/juicios.jsonl`, kit `kit-cello`, juez «usuario», pregunta «sonido»).

### 7.9 Control nota a nota: octava, notas mudas y deriva (15-12-2026)

La propuso la sesión «Análisis de repositorios musicales» (P2 de `docs/investigacion/repos-externos/music-skill.md`, inspirada en el `vst3 check` de music-skill): comprobar en el audio que cada nota suena en su octava. El `Transpose −12` del violonchelo (§7.7) no lo detectó ningún control.

**Medidas nuevas de `medir_ataques.py`.** Siguen en el mismo proceso que los ataques y tardan 1,6 s en el Rondó (946 notas).
- **Altura.** Se mide en cada nota que suena sola al menos 120 ms, en sus primeros 400 ms. Se puntúan tres candidatas: la octava escrita, la de abajo y la de arriba. La puntuación es la media del espectro en los armónicos k·c menos la media en los huecos (k − ½)·c. La octava buena da todos los picos y ningún hueco. La de abajo da la mitad de los picos. La de arriba da tantos picos en los huecos como en los armónicos, así que puntúa cerca de 0. `medir_ataques.py --altura <mid> <wav>` mide una pista sola, de cualquier motor.
- **Notas mudas.** Son las notas que en SWAM suenan 25 dB más bajo que en sfizz, cada pista respecto a su pico. No cuentan las notas que tampoco suenan en sfizz.
- **Deriva.** Es la pendiente de la diferencia de ataques a lo largo de la obra. Solo es informativa (véase abajo).

**Calibración:**

| Pista | Notas medidas | En su octava | Mudas |
|---|---:|---:|---:|
| sfizz, Nocturno (violonchelo) | 166 | 100 % | — |
| SWAM V0–V3, Nocturno | 166 | 99,4–100 % | 0 |
| SWAM, Vals (violín) | 148 | 100 % | 0 |
| SWAM, Rondó (violín) | 132 | 100 % | 0 |
| SWAM con `Transpose −12`, Nocturno | 164 | 0,6 % (98 % una abajo) | 4 (2,4 %) |

Las 4 mudas de la pista con la octava mal son notas graves que, una octava por debajo, caían bajo la cuerda más grave del violonchelo.

**En `cuerda_swam.ajustar`.** Antes de igualar, `comprobar_notas` rechaza la pista en dos casos: menos del 80 % de las notas en su octava (con al menos 8 medidas), o 3 notas mudas o más que pasen del 2 %. Entonces la cuerda vuelve a sfizz con el aviso, como con los demás fallos de calidad. Pruebas en `test_cuerda_swam`: unitarias de los umbrales, y un render real con `transpose=-12` que `ajustar` rechaza.

**Deriva de tempo: SWAM no deriva.** La sesión «Generador» encontró que FluidSynth acumula redondeos con cientos de cambios de tempo (`aplanar_tempo`, commit `685dfb1`). Para SWAM se hizo una prueba controlada:
- un MIDI de 3,5 minutos con 5274 cambios de tempo (cada 13–60 ticks, entre 380 000 y 720 000 µs) y 190 notas cortas separadas por silencio;
- el instante exacto de cada nota, calculado con fracciones;
- resultado: el ataque a −20 dB llega 22,8 / 24,0 / 23,4 ms tarde en cada tercio, con una pendiente de −0,03 ms por minuto (180 de 190 notas, sin las atípicas).

Es el ataque constante del arco. `vst_render.py` pasa los tiempos en segundos que calcula mido, sin redondeo por evento, así que no hace falta aplanar el tempo antes de pedalboard. En las obras reales, la correlación de ataques por ventanas de 20 s salta ±50 ms adelante y atrás, sin tendencia: es la forma del ataque, no una deriva. Por eso la pendiente de `medir_ataques` es solo informativa y no bloquea.
