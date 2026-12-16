# Créditos del sonido

Los audios del proyecto (`salida/<obra>/*.mp3` y los kits de escucha a ciegas) se renderizan con
FluidSynth (LGPL 2.1) a partir de los SoundFonts siguientes y, desde el 14-12-2026, el violín y el
violonchelo con sfizz (BSD-2-Clause) y Sonatina 4.0 en SFZ; todo se mezcla con ffmpeg (LGPL) en una
sala por convolución (la respuesta al impulso de OpenAIR). Los que piden atribución en cualquier
obra que se distribuya la llevan:
- en la etiqueta ID3 `comment` de cada MP3;
- en el `CREDITOS-SONIDO.txt` que `compilar.py` deja junto a los MP3 y `evaluacion_ciegas.py` en
  cada kit.

Si se publica un audio, hay que copiar estos créditos en la descripción.

## Piano: Salamander Grand Piano

- **Obra:** Salamander Grand Piano V3, un Yamaha C5 muestreado por **Alexander Holm**.
- **Versión usada:** SF2 «V3+20200602», montada por el proyecto FreePats (freepats.zenvoid.org).
  Fichero: `tools/soundfonts/SalamanderGrandPiano.sf2`, con su `SalamanderGrandPiano-LEEME.txt`.
- **Licencia:** Creative Commons Reconocimiento 3.0 (CC BY 3.0),
  https://creativecommons.org/licenses/by/3.0/
- **Cambios:** ninguno en las muestras. Se tocan con una curva de velocidad propia (por encima de
  80, comprimida a 80–108).
- Texto de atribución: «Piano: Salamander Grand Piano V3 (Yamaha C5) de Alexander Holm, versión
  SF2 de FreePats, CC BY 3.0».

## Violín y violonchelo: Sonatina Symphonic Orchestra

- **Obra:** Sonatina Symphonic Orchestra, de **Mattias Westlund** (sso.mattiaswestlund.net).
- **Versión usada:** la conversión a SF2 de «Symphony2» (usuario de musescore.org), distribuida
  por MuseScore. Fichero: `tools/soundfonts/SonatinaSymphonicOrchestra.sf2`, con su
  `SonatinaSymphonicOrchestra-LEEME.txt`. Presets: «Violin Solo» y «Cello Solo».
- **Licencia:** Creative Commons Sampling Plus 1.0, https://creativecommons.org/licenses/sampling+/1.0/
  Permite muestrear y transformar para cualquier fin salvo la publicidad, con atribución. El banco
  entero solo se puede copiar sin fines comerciales: por eso `tools/` no se versiona ni se
  redistribuye.
- **Cambios:** ninguno en las muestras. Se tocan con cambios de arco en las notas largas, con el
  inicio adelantado en las cortas (NRPN del SF2), sin el vibrato por CC1 y con su propio CC7 y CC91.
- Texto de atribución: «Violín y violonchelo: Sonatina Symphonic Orchestra de Mattias Westlund,
  versión SF2 de "Symphony2", CC Sampling Plus 1.0».

## Violín y violonchelo en la sala: Sonatina Symphonic Orchestra 4.0 en SFZ, con sfizz

- **Obra:** Sonatina Symphonic Orchestra, de **Mattias Westlund** (2011), revisada y ampliada en
  la versión 4.0 por **Peter Eastman** (github.com/peastman/sso). El violín solista 2 es nuevo de
  esa revisión.
- **Versión usada:** la etiqueta v4.0, clonada en parte (solo la cuerda solista) en `tools/sso/`.
  Ficheros: `Strings - Notation/Violin Solo 2 KS.sfz` y `Cello Solo KS.sfz`, con sus muestras.
- **Licencia:** Creative Commons Sampling Plus 1.0 (`tools/sso/LICENSE`, comprobado), como el SF2.
  No se puede usar en publicidad.
- **Cambios:** ninguno en las muestras. Se tocan con *keyswitches* (legato, spiccato, staccato,
  marcato, pizz.), vibrato por CC21, portamento por *pitch bend* y un CC7 por tecla que iguala el
  registro con el del SF2 (`herramientas/sfz_calibracion.json`).
- **Reproductor:** sfizz 1.2.3 (`sfizz_render.exe`, sfztools, github.com/sfztools/sfizz), licencia
  BSD-2-Clause, en `tools/sfizz/`.
- Texto de atribución: «Violín y violonchelo: Sonatina Symphonic Orchestra 4.0 de Mattias Westlund
  y Peter Eastman, CC Sampling Plus 1.0; tocados con sfizz».

## Sala: respuesta al impulso del Jack Lyons Concert Hall (OpenAIR)

- **Obra:** respuesta al impulso del Jack Lyons Concert Hall (University of York), posición «lp2»
  (fuente en el centro del escenario, micrófono Soundfield ST450 en la butaca D22, a 10 m), de la
  biblioteca **OpenAIR** (www.openairlib.net), Audiolab, University of York; medida por
  A. Duffell, A. Sridhar y Z. Li.
- **Fichero original:** `tools/descargas/ir/rir_jack_lyons_lp2_96k.wav` (B-format, 4 canales,
  96 kHz), con su `Read Me.txt`, que no dice la licencia.
- **Licencia:** Creative Commons Reconocimiento 4.0 (CC BY 4.0), **según la ficha de OpenAIR**
  (no se ha podido confirmar en el fichero descargado). https://creativecommons.org/licenses/by/4.0/
- **Cambios:** decodificada a estéreo (dos cardioides virtuales a ±50°), sin el sonido directo, con
  la cola acortada (T30 de 1,79 a 1,59 s) y remuestreada a 48 kHz:
  `tools/ir/jack_lyons_lp2_estereo_48k.wav` (`python -I herramientas/mezcla.py preparar-ir`).
- Texto de atribución: «Sala: respuesta al impulso del Jack Lyons Concert Hall, OpenAIR, University
  of York (A. Duffell, A. Sridhar, Z. Li), CC BY 4.0, modificada».

## Base y respaldo: GeneralUser GS

- **GeneralUser GS v2.0.3**, de S. Christian Collins (www.schristiancollins.com). Licencia propia
  (`tools/soundfonts/GeneralUser-GS-LICENSE.txt`): uso libre en la creación musical, privada o
  comercial. Suena en lo que no cubren los otros dos (viola, contrabajo…) y en todo si faltan.

Los textos que van en los MP3 están en `CREDITOS` de `herramientas/soundfonts.py`; cada MP3 lleva
solo los de lo que ha sonado en él.

Detalles técnicos y mediciones: `docs/investigacion/interpretacion-y-sonido.md`, secciones 6 y 9.
