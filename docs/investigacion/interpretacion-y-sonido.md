# Interpretación y sonido: por qué suena «a organillo» y qué hace el intérprete (14-12-2026)

Encargo: el usuario dice que nuestras piezas suenan «muy de organillo», mecánicas. Hay que
construir un intérprete que convierta el MIDI de LilyPond en una interpretación creíble de violín
(o violonchelo) y piano, e investigar SoundFonts y ajustes de FluidSynth mejores. Después se
descargaron el Salamander y Sonatina y se ajustó el sonido con mediciones (sección 6).

Herramienta: `herramientas/interpretar.py`, con sus pruebas en `herramientas/pruebas/test_interpretar.py`.
`python build.py obras/<obra>/<obra>.ly` la usa por defecto y deja dos audios en `salida/<obra>/`:
- `<obra>.mp3`: el crudo, igual que antes;
- `<obra>.interpretado.mp3`: el interpretado, con su MIDI `<obra>.interpretado.mid`.

`--sin-interpretar` vuelve a dar solo el crudo. Desde Python, `compilar()` sigue dando solo el
crudo salvo que se le pase `interpretar=True`, así que el kit a ciegas, el alineador y el resto de
herramientas no cambian.

## 1. Diagnóstico: qué trae el MIDI de LilyPond

Lo medí en «En vela» (`salida/2026-12-13-romanza-en-vela/romanza-en-vela.mid`):

| Aspecto | Qué hace LilyPond (con `\articulate`) | Efecto |
|---|---|---|
| Tempo | Escalones de `\tempoOculto`. Entre uno y otro, el pulso es exacto. | Metrónomo. Los rit. son escalones de golpe. |
| Velocidad del **piano** | **90 en sus 487 notas**, de pp a ff. Las dinámicas del piano están en `pianoDin`, una voz aparte del mismo pentagrama, y el `Dynamic_performer` de LilyPond solo actúa en su propia voz. | El piano no tiene ninguna dinámica. Es lo más «organillo» de todo. |
| Velocidad del **violín** | p = 81, mp = 87, f ≈ 101, ff = 106; el acento llega a 121. Los reguladores suben o bajan nota a nota. | El violín en p (81) suena **por debajo** del piano (90). |
| Duraciones | `articulate.ly`: a las notas sin ligadura les deja 7/8 de su valor. Las notas bajo ligadura conservan el valor entero, salvo la última de la ligadura, que se queda en 7/8. El staccato queda en 1/2 y el portato en 3/4. | Hay articulación, pero toda igual y sin solape. |
| Ataques | Todos en la rejilla. Los acordes suenan a la vez. | Sin respiración ni arpegiado. |
| Pedal | CC64 en el instante exacto del cambio, con el *off* y el *on* en el mismo tick. | Cambio seco. |
| Cuerda | Una velocidad fija por nota y nada más (sin CC11 ni CC1). | Las notas largas suenan planas, como un órgano. |

El intérprete no se fía de las velocidades de LilyPond. Rehace la dinámica de cada pentagrama con
los eventos de la partitura (`<obra>.eventos.tsv`): dinámicas y reguladores. Al piano le aplica las
del contexto `piano-din`. Si no hay eventos, usa las velocidades del MIDI.

## 2. Las reglas, con sus valores y fuentes

Todas las cifras están en `Opciones` (`interpretar.py`) y se pueden ajustar. Si una regla no tiene
fuente, es un criterio propio, elegido para que quede dentro del encargo; **solo la escucha del
usuario lo valida**, porque Claude no oye.

### 2.1 Frases (del plan)

Las frases salen del plan: cada sección se corta en sus cadencias (`SC:`, `CAI:`, `CAP:`, `CR:`,
`PL:` en `armonia`), y la llegada es el acorde marcado. Las frases de un solo compás se funden con
la anterior. La culminante es la nota más aguda de la melodía en la frase, o la del compás de
`[climax]` si cae en ella; se acota entre el 30 y el 85 % de la frase.

Sin plan, las frases son de 4 compases y la melodía es la cuerda.

La melodía de cada compás sigue el campo `melodia` de la sección. Si es el piano, la melodía es la
voz superior de la mano derecha y la cuerda pasa a contracanto.

### 2.2 Dinámica de frase

| Regla | Valor | Fuente |
|---|---|---|
| Nivel por dinámica | pp 54, p 64, mp 73, mf 82, f 93, ff 104 (unos 11 dB de pp a ff, comprimido como en una grabación) | Criterio propio, calibrado con la sonoridad del crudo (ver §3) |
| Reguladores | Rampa lineal hasta la dinámica de llegada; si no la hay, ±10 puntos | Criterio propio |
| Arco de frase | De −0,4·A al empezar a +A en la culminante y a −A en la cadencia, con curvas de coseno. A = 6 × (0,75 + 0,06 × tensión de la sección); en el acompañamiento, el 70 % | Todd (1992): la intensidad crece hacia el centro de la frase y decae al final, acoplada al tempo («más rápido, más fuerte»). Es la regla *Phrase arch* de Director Musices (Friberg, Bresin y Sundberg 2006) |
| Agudo, más fuerte | +0,3 por semitono sobre la altura media de la frase (±4 como máximo) | Regla *High loud* de Director Musices |
| Acento métrico | +3 en la parte fuerte; +1,5 en el 3.er tiempo de 4/4 y 12/8; +0,6 en los demás tiempos; −1,5 en las partes débiles. En la melodía, la mitad | Criterio propio: un acento leve, sin marcar el compás |
| Notas largas de la melodía | +3 desde una negra (≥ 0,6 s); +5 desde una blanca (≥ 1 s) | Regla *Duration contrast* de Director Musices (las largas, más fuertes) |
| Voces interiores del piano | −3 en las notas intermedias de los acordes de 3 o más | Criterio propio |
| Acentos (`->`, `sf`, marcato) | +10 | Criterio propio |
| **Equilibrio** | La melodía queda **entre +8 y +15** sobre la media del acompañamiento que suena con ella (el que ataca a un pulso o menos y el que sigue sonando). El margen parte de 11,5 y se mueve con la mitad del modelado expresivo de la melodía, así que la línea conserva su forma dentro de la franja. El contracanto de la cuerda va entre −2 y +5 | Encargo. Cualquier manual de música de cámara: el solista por encima |
| Jitter de velocidad | σ = 1,5 puntos, con semilla fija (2026) | Criterio propio |

### 2.3 Agógica: mapa de tempo global

El MIDI de salida tiene un único mapa de tempo, con un valor en cada semicorchea en la pista 0, y
todas las pistas lo comparten. La resolución sube de 384 a 1536 ticks por negra para que quepa el
microtiempo.

| Regla | Valor | Fuente |
|---|---|---|
| Arco de tempo | Factor 1 + a·arco: −0,5 al empezar, +1 en la culminante y 0 al final. a = 3,5 % × (0,7 + 0,075 × tensión); en el barroco, la mitad | Todd (1985, 1992): acelerar hacia el centro de la frase y frenar al final. Repp (1992) lo mide en 28 grabaciones de *Träumerei*: alargamiento en los finales de frase, en todas, con amplitudes muy variables |
| Ritardando de cadencia | Curva de Friberg y Sundberg (1999), v(x) = [1 + (wᵠ − 1)·x]^(1/q). Interna: q = 2 y w = 0,91 (SC), 0,88 (CAI y PL), 0,86 (CAP), en los 0,6–1 compases anteriores a la llegada | Friberg y Sundberg (1999), el modelo de la frenada del corredor; q ≈ 2–3 se ajusta a los rit. finales medidos |
| Ritardando final | q = 3 y w = 0,62, desde 1–1,5 compases antes del **último ataque**. La nota final se sostiene a ese tempo terminal | Ídem. En el modelo, w es el tempo de la última nota |
| Rit. ya escrito | Si la partitura frena con `\tempoOculto` en la cadencia, solo se añade el 35 % del nuestro, y el escalón escrito se convierte en una rampa de un pulso a cada lado | Criterio propio: no frenar dos veces |
| Vuelta al pulso | Tras la llegada, el tempo vuelve de w a 1 (curva y^0,7) antes de la frase siguiente, y cada frase empieza de nuevo al pulso | Encargo. Repp (1992): el tempo se recupera tras cada final de frase |
| Respiro | Antes de cada frase nueva, +110 ms tras una SC o una CR, +130 tras una CAI, +150 tras una PL y +170 tras una CAP; +40 más si empieza una sección. Como máximo, el 45 % de una negra, y se reparte en la corchea anterior. La cuerda despega el arco antes (la última nota de la frase acaba 0,6 respiros antes) | Regla *Punctuation* (micropausas en los límites de grupo) y *Phrase articulation* de Director Musices (Friberg et al. 2006). Los valores son criterio propio |
| Tiempo devuelto | Todo salvo el rit. final dura **exactamente** lo mismo que el original: el rubato devuelve lo que roba | La definición clásica de *tempo rubato*. Encargo: tempo medio dentro de ±5 % |

### 2.4 Articulación y legato

Las notas ligadas se reconocen porque `articulate` les deja la duración entera (razón ≥ 0,97 frente
al valor escrito del `eventos.tsv`). El staccato, el tenuto, el portato y el calderón se leen de las
articulaciones de los eventos.

| Caso | Duración | Fuente |
|---|---|---|
| Bajo ligadura (legato) | Acaba **después** del ataque siguiente: un solape del 8 % del intervalo, entre 20 y 50 ms. Si la siguiente es la misma nota, acaba 15 ms antes | Repp (1997): en el legato de piano, los dedos se solapan unas decenas de ms, y el solape crece con el intervalo entre notas |
| Normal | Del 85 % (notas de 0,15 s) al 95 % (notas de 1 s o más) de su valor | Encargo. Coincide con *Duration contrast articulation* de Director Musices: las cortas, más separadas |
| Staccato | 45 % (como máximo 0,25 s); staccatissimo 25 % | Encargo |
| Portato | 75 % | Igual que `articulate.ly` |
| Tenuto y calderón | 98 % | Criterio propio |

### 2.5 Microtiempo

| Regla | Valor | Fuente |
|---|---|---|
| Melodía de la cuerda frente al piano | **+8 ms (por detrás)** si el carácter es lírico (romanza, nocturno, lamento, arioso, largo, intermezzo…) o el tempo es menor de 80; **−10 ms (por delante)** si es animado. Se cambia con `--melodia-ms` | Rasch (1979) mide asincronías de 30–50 ms entre los músicos de un conjunto, con el que dirige un poco por delante. Por encargo usamos 5–15 ms. Qué signo corresponde a cada carácter es criterio propio |
| Melodía en el piano | La voz superior, 10 ms por delante del resto del acorde | Palmer (1996): la melodía se adelanta unos 20–30 ms. Goebl (2001) muestra que buena parte de ese adelanto es un efecto de la velocidad, y por eso aquí es menor |
| Acordes del piano | Del grave al agudo, las dos manos juntas: un tramo de 10 ms con 2 notas, +4 ms por nota más, hasta 25. Si los acordes son cortos y repetidos, el 60 %. Con `\arpeggio`, 40 ms por nota (máximo 250) | Encargo. Es la costumbre romántica de «romper» las manos |
| Jitter de ataque | σ = 4 ms por acorde del piano y σ = 4,8 ms por ataque de la cuerda (las dobles cuerdas, juntas), más σ = 1 ms por nota. Semilla fija: misma entrada, mismo MIDI | Criterio propio. Es la variabilidad motora de un intérprete, por debajo de lo que se oye como desajuste |

### 2.6 Pedal del piano (CC64)

- **Si la partitura trae pedal**, se respeta, pero se sincopa: se suelta 30 ms después del primer
  ataque de la armonía nueva y se vuelve a pisar 150 ms después (como máximo, el 40 % del tiempo
  hasta el cambio siguiente). Es el pedal *legato* o sincopado de los pianistas: el que mide Repp
  (1996), con el cambio de pedal un poco después del ataque del acorde nuevo.
- **Si no lo trae**, se genera: un cambio en cada acorde del plan, repartido en el compás como
  hace el analizador (`_reparto`). Sin plan, uno por compás. Se suelta en los silencios del piano
  y al final. En el **estilo barroco no se genera** (el Arioso y el Largo quedan sin pedal).

### 2.7 Expresión continua de la cuerda

Lo que más quita el «organillo» a la cuerda.

- **CC11 (expresión).**
  - Nivel de base: 112.
  - Notas de más de 0,35 s, *messa di voce*: la nota crece de 106 a 124 hacia el 60 % de su
    duración y se posa en 114. La hondura crece con la duración y es completa a partir de 1,55 s.
  - Notas largas bajo un regulador: de 104 a 120 en el crescendo y de 120 a 104 en el
    diminuendo. Así la nota «crece» o se apaga por dentro, que es lo que hace el arco.
  - Un punto cada 40 ms.
- **CC1 (vibrato).** El preset de violín de GeneralUser GS lo admite. Lo comprobé leyendo el
  SF2:
  - el LFO de vibrato del preset está a 5,0 Hz (`freqVibLFO` = −851 cents), sin retardo y con
    profundidad 0;
  - el preset no tiene ningún modulador propio sobre CC1, así que se aplica el modulador por
    defecto del estándar SF2 (CC1 → profundidad del vibrato, 50 cents a 127).

  El vibrato de las notas largas entra tras 0,12 s y llega en 0,5 s a CC1 ≈ 38 (unos ±15 cents),
  algo más en las notas fuertes; en el barroco, el 60 %. Las notas cortas llevan 8–18. Un violín
  real vibra a unos 5–7 Hz con unos ±20–30 cents, y en las notas largas el vibrato suele
  empezar tarde. Los valores quedan por debajo porque las muestras pueden traer ya vibrato
  grabado, y sumar los dos puede sonar a coro. Si se oye raro, se quita con `--sin-vibrato`.

## 3. Resultado en «En vela»

Salidas:
- crudo: `salida/2026-12-13-romanza-en-vela/romanza-en-vela.mp3`;
- interpretado: `salida/2026-12-13-romanza-en-vela/romanza-en-vela.interpretado.mp3`, con su MIDI
  `romanza-en-vela.interpretado.mid`.

| Medida | Crudo | Interpretado |
|---|---|---|
| Duración musical | 128,9 s | 129,4 s (×1,004; sin el rit. final, ×1,000) |
| Frases (del plan) | — | 8: SC, SC, CAI, CAP, SC, SC, CAP, CAP |
| Velocidad del piano | 90 en todas las notas | 51–113 (media 80) |
| Melodía sobre el acompañamiento | el violín en p (81) queda **por debajo** del piano (90) | +12,6 de media; todas las notas entre +8 y +15 |
| Notas colgadas | 0 | 0 |
| Sonoridad integrada (EBU R128) | −21,8 LUFS | −23,1 LUFS |
| Rango de sonoridad (LRA) | 6,4 LU | 11,3 LU: ahora hay dinámica |
| Pico | −7,3 dBFS | −6,0 dBFS |
| Mayor salto de sonoridad momentánea en 200 ms | 7,5 dB (el final) | 5,6 dB (el final); los demás saltos, como mucho 5 dB, en las entradas escritas (c. 19 «poco agitato», c. 21) |

Tempo compás a compás:
- la culminante de cada frase va un 3–4 % más rápida;
- las llegadas de cadencia, un 5–11 % más lentas (los c. 10, 18, 26 y 42, con el respiro);
- los dos últimos compases, un 13–16 % más lentos, sobre el rit. que ya traía la partitura.

El salto mayor de velocidad entre notas seguidas de la melodía (21) está en el c. 25–26: es el
diminuendo escrito de f a p en un compás, y el CC11 lo suaviza dentro del Re♯ largo.

Lo pasé también por las otras seis obras (Arioso, Primera luz, El camino alto, Largo, Romanza en
sol). En todas sale 0 notas colgadas, un tempo de ×1,004 a ×1,016 y la melodía entre +8 y +15 en
el 100 % de las notas.

**Lo que falta: la escucha del usuario.** Las preguntas son si suena menos mecánico, si el rubato
se pasa o se queda corto y si el vibrato añadido suena natural. El interpretado queda 1,3 LU más
bajo de media, porque ahora tiene p de verdad. Para comparar a ciegas, hay que igualar la
sonoridad (`evaluacion_ciegas.py` ya normaliza).

## 4. SoundFonts gratuitos de más calidad (sf2, para FluidSynth)

Los tamaños son los que publica cada sitio. El Salamander y Sonatina ya están en `tools/soundfonts/` y suenan por defecto: ver la sección 6.

### Piano

| Nombre | URL | Licencia | Tamaño | Notas |
|---|---|---|---|---|
| **Salamander Grand Piano V3, SF2** (Yamaha C5, Alexander Holm) | https://freepats.zenvoid.org/Piano/SalamanderGrandPiano/SalamanderGrandPiano-SF2-V3+20200602.tar.xz | CC BY 3.0 (atribución) | 296 MiB comprimido | El SF2 oficial de FreePats. El original tiene 16 capas de velocidad, a 48 kHz y 24 bits; la página no dice cuántas tiene la conversión. **La mejora más grande:** el piano es media textura. Ficha: https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html |
| YDP Grand Piano | https://freepats.zenvoid.org/Piano/YDP-GrandPiano/YDP-GrandPiano-SF2-20160804.tar.bz2 | CC BY 3.0 | 36 MiB comprimido (113 MiB descomprimido) | Más ligero; mejor que el de GeneralUser |
| Upright Piano KW | https://freepats.zenvoid.org/Piano/UprightPianoKW/UprightPianoKW-SF2-20220221.7z | CC0 | 27 MiB comprimido (56 MiB) | Piano vertical, estéreo, 2 capas: más íntimo, para los nocturnos |

### Cuerda solista

| Nombre | URL | Licencia | Tamaño | Notas |
|---|---|---|---|---|
| **Sonatina Symphonic Orchestra, SF2** (Mattias Westlund) | http://ftp.osuosl.org/pub/musescore/soundfont/Sonatina_Symphonic_Orchestra_SF2.zip | CC Sampling Plus 1.0 | 503 MB descomprimido | Orquesta completa, con violín y violonchelo solistas (hay que comprobar los presets al abrirlo). La versión revisada de P. Eastman (https://github.com/peastman/sso) tiene violín 1 y 2, viola, violonchelo y contrabajo solistas, pero **solo en SFZ** |
| **All-Around Violin** (aaviolin.sf2) | https://polyphone.io/en/soundfonts/bowed-strings/270-all-around-violin | Dominio público (autor desconocido) | 50,6 MB | 8 presets: lento, rápido, con *slide* y sin *release*. Los usuarios lo valoran como de los mejores violines sf2 gratuitos. Pide registrarse en Polyphone |
| **Cello solo**, de Ethan Winer (cello_solo.sf2) | https://www.polyphone.io/en/soundfonts/bowed-strings/289-cello-solo | «Give credit» (atribución) | 4,8 MB | Muestreado en 3.as menores, con varias capas de velocidad. En el foro de MuseScore lo llaman el mejor violonchelo gratuito. Pide registrarse |
| Florestan Strings | https://www.polyphone.io/en/soundfonts/bowed-strings/282-florestan-strings | Dominio público | 10,3 MB | Antiguo; incluye violín solista. Solo como alternativa ligera |
| Aegean Symphonic Orchestra 4.08 | https://sites.google.com/view/hed-sounds/aegean-symphonic-orchestra | Gratis para uso personal; no se puede revender ni reempaquetar | ~194 MB en zip (352 MB descomprimido, según MuseScore) | Basado en Virtual Playing Orchestra 2. La página solo menciona secciones y el pizzicato solista: hay que comprobar si trae cuerda solista con arco |
| VSCO 2 Community Edition | https://github.com/sgossner/VSCO-2-CE | CC0 | ~3 GB | **No es sf2**: solo SFZ y WAV. Haría falta otro motor (p. ej. sfizz) o una conversión no oficial (hay una de ~1,6 GB en el foro de MuseScore, sin viola ni violonchelo solistas) |

### Bancos General MIDI (de repuesto)

| Nombre | URL | Licencia | Tamaño |
|---|---|---|---|
| MuseScore_General.sf2 | ftp://ftp.osuosl.org/pub/musescore/soundfont/MuseScore_General/MuseScore_General.sf2 | MIT | 208 MB |
| MuseScore_General_Full.sf2 (la versión HQ) | https://people.debian.org/~tg/sf/MuseScore_General_Full.sf2 | MIT | 467 MB |

**Recomendación:**
1. Primero el **Salamander SF2** para el piano.
2. Para la cuerda, probar a oído el **All-Around Violin** y el **violonchelo de Ethan Winer**,
   frente al violín de GeneralUser y al de Sonatina.

FluidSynth carga varios SF2 en pila, y el último cargado manda en el mismo banco y programa. Por
eso basta con `fluidsynth … GeneralUser-GS.sf2 Salamander.sf2 partitura.mid` para cambiar solo el
piano. Para la cuerda puede hacer falta remapear el programa (`-b` con desplazamiento de banco y
un *bank select* en el MIDI).

Con presets nuevos, el equilibrio de velocidades del intérprete se tendría que volver a escuchar:
cada preset responde a la velocidad de forma distinta.

## 5. Ajustes de FluidSynth (2.6.4, comprobados en `tools/`)

Antes, `compilar.py` llamaba a `fluidsynth -ni -q -g 0.6 -r 44100 -F x.wav GeneralUser-GS.sf2 x.mid`, con
los valores por defecto. Los ajustes de esta lista los acepta el binario. **Desde el 14-12-2026 se
aplican** (sección 6), salvo el motor de reverberación: sigue el `dat`, porque cambiarlo es una
decisión de oído. El crudo y el interpretado siguen pasando por el mismo render.

| Ajuste | Por defecto | Propuesta | Por qué |
|---|---|---|---|
| Reverberación, motor (`-o synth.reverb.engine=`) | `dat` | Probar `fdn` (también hay `free`, `lex` y `smith`) | La 2.6 trae varios motores; el FDN suele dar una cola más densa y menos metálica |
| `synth.reverb.room-size` | 0,5 | 0,6–0,7 | Sala de cámara, no cuarto |
| `synth.reverb.damp` | 0,2 | 0,3–0,4 | Agudos de la cola más apagados, como en una sala real |
| `synth.reverb.width` | 0,8 | 0,9–1,0 | Más amplitud estéreo |
| `synth.reverb.level` | 0,7 | 0,7–0,8 | La cantidad de cada canal la decide su envío (CC91) |
| Envío por canal (CC91 en el MIDI) | La pone el preset (GeneralUser: 7 % fijo + un modulador CC91 → +35 %) | Que el intérprete escriba CC91 ≈ 50–60 en la cuerda y ≈ 40 en el piano | Envío explícito y reproducible, sin depender del valor inicial del sintetizador |
| Coro (`synth.chorus.active`, CC93) | Activo, pero sin envío si el MIDI no manda CC93 | Dejarlo sin CC93 o desactivarlo (`-C 0`) | En una cuerda solista, el coro suena sintético |
| Interpolación | 4.º orden | `interp 7` (7.º orden), en un fichero de órdenes: `-f config.txt` con la línea `interp 7` | Menos aliasing al transportar muestras. Cuesta poco: «En vela» se renderiza en ~8 s |
| Ganancia (`-g`) | 0,6 | Mantenerla y normalizar después con ffmpeg (`loudnorm`, p. ej. a −18 LUFS) | El crudo tiene el pico en −7 dBFS y el interpretado en −6: hay margen, pero normalizar iguala la comparación de oído |
| Polifonía (`synth.polyphony`) | 256 | 512 con el Salamander | Con pedal y las capas de *release*, 256 voces se pueden agotar |
| Frecuencia de muestreo (`-r`) | 44100 | 48000 si se usa el Salamander a 48 kHz | Evita remuestrear |

## 6. Sonido nuevo: Salamander y Sonatina (medido, 14-12-2026)

El usuario autorizó mejorar el sonido y descargó el **Salamander Grand Piano** (SF2 de FreePats,
1,27 GB) y **Sonatina Symphonic Orchestra** (SF2, 495 MB). GeneralUser se queda como base y
respaldo. Créditos y licencias: `docs/creditos-sonido.md`. Claude no oye: todo lo de esta sección
se decidió con mediciones, y el juez final es la escucha del usuario. Para comparar, cada obra
probada tiene además `<obra>.interpretado.generaluser.mp3`, con el mismo MIDI interpretado
renderizado solo con GeneralUser.

Código: `herramientas/soundfonts.py` (lector de SF2, pila, preparación del MIDI y ajustes) y
`_renderizar` en `herramientas/compilar.py`. Pruebas: `python -m herramientas.pruebas.test_soundfonts`.
`python herramientas/soundfonts.py <sf2> [--filtro x] [--zonas "Preset"]` lista presets y zonas;
`--pila` muestra la pila que se usará.

### 6.1 Presets (leídos del chunk PHDR de cada SF2)

| SF2 | Presets | Lo que interesa |
|---|---|---|
| Salamander | Uno solo: «Instrument», banco 0, programa 0 | Notas 21–108; **16 capas de velocidad** (1–26, 27–34, 35–36, 37–43, 44–46, 47–50, 51–56, 57–64, 65–72, 73–80, 81–88, 89–96, 97–104, 105–112, 113–120, 121–127), estéreo, 48 kHz, *release* de 1 s. Sin moduladores propios: rigen los del estándar, así que la velocidad atenúa **además** de elegir capa (de ahí la curva empinada) |
| Sonatina | 44 presets, banco 0, programas 0–43 | Cuerda: 1st Violins Sustain (2) y Pizz. (3), 2nd Violins (4, 5), Viola Section (6, 7), Cello Section (8, 9), Basses (10, 11), **Violin Solo (12)** y **Cello Solo (13)**. No hay pizzicato ni legato de solista, ni viola solista. También trae un Steinway (0) |
| Sonatina, Violin Solo | | Teclas 55–96 en terceras menores, **una sola capa de velocidad**, estéreo (dos instrumentos con pan ±50 %), 44,1 kHz, **sin bucle**: muestras de 5–9 s. *Release* de 0,5 s |
| Sonatina, Cello Solo | | Teclas 36–84, una capa, sin bucle, muestras de 3,5–8 s. *Release* de 0,96 s |
| GeneralUser | Violin (0:40), Viola (0:41), Cello (0:42), Double Bass (0:43), Tremolo y Pizzicato Strings (0:44, 0:45), más secciones | Violín: muestras de 1,3 s a 27 kHz con bucle de ~0,5 s; violonchelo, a 30 kHz. Bancos usados: 0–26, 120 y 128 |

**Elegidos:** piano → Salamander; violín → Sonatina «Violin Solo»; violonchelo → Sonatina «Cello
Solo». La viola y el contrabajo siguen en GeneralUser, porque Sonatina solo los tiene en sección.

### 6.2 Cómo se eligen en FluidSynth 2.6.4 (comprobado)

- La pila se carga con un fichero de órdenes (`-f`): `load "<sf2>" 1 <desplazamiento>`, con el
  Salamander en el banco 80 y Sonatina en el 90 (están libres en GeneralUser y caben en CC0 en el
  modo GS por defecto). Las órdenes se ejecutan antes del reproductor.
- `preparar_midi` reescribe cada *program change* del MIDI (el de LilyPond y el interpretado):
  `CC0 = banco + desplazamiento`, `CC32 = 0` y el preset de destino. Probado: el bank select 90:12
  suena al violín de Sonatina, el 0:12 de GeneralUser a la marimba.
- Si falta un SF2, ese instrumento se queda en GeneralUser con un aviso (y a 44,1 kHz si falta el
  Salamander). Probado renombrando las rutas.
- `interp 7` va en el mismo fichero. **Una orden que falle invalida el fichero entero**
  (`interp 9` lo rompe: solo admite 0, 1, 4 y 7).

### 6.3 Curvas medidas

Notas aisladas de 2 s, media de tres alturas (piano: do3, do4 y do5; violín: mi4, la4 y mi5;
violonchelo: sol2, re3 y la3), sin reverberación, `-g 0.6`. RMS de 0–0,5 s en el piano y de
0,4–1,6 s en la cuerda, en dBFS:

| Instrumento | vel 30 | 60 | 90 | 120 | 30→120 | 60→120 |
|---|---|---|---|---|---|---|
| Piano Salamander | −60,8 | −41,4 | −30,8 | −22,6 | **38,3 dB** | 18,8 |
| Piano GeneralUser | −47,6 | −37,9 | −32,2 | −29,4 | 18,2 | 8,5 |
| Violín Sonatina | −47,2 | −35,1 | −28,1 | −23,1 | 24,1 | 12,0 |
| Violín GeneralUser | −43,4 | −33,4 | −27,5 | −23,3 | 20,1 | 10,1 |
| Violonchelo Sonatina | −47,5 | −35,4 | −28,4 | −23,4 | 24,1 | 12,0 |
| Violonchelo GeneralUser | −42,3 | −32,3 | −26,3 | −22,1 | 20,2 | 10,2 |

- **CC11 funciona igual en todos** (es el modulador estándar): 112 → −2,2 dB; 96 → −4,8; 80 → −8,0;
  64 → −11,9; 40 → −20,1. El CC7 sigue la misma curva (100, el valor por defecto, ≈ −4,1 dB).
- **Vibrato.** Las muestras de Sonatina ya vibran: unos 4 Hz y ±6–7 cents (desviación típica del
  tono: 7,3 c en el la4 del violín y 5,8 c en el la3 del violonchelo). El CC1 no tiene modulador
  propio en Sonatina, así que mueve el LFO de vibrato del estándar, a 8,2 Hz. Con CC1 = 46 la
  ondulación pasa a 8 Hz y 11 c: un temblor encima del vibrato grabado. **Para Sonatina se quita
  el CC1** (en «En vela», 1345 mensajes). El de GeneralUser vibra a ~5 Hz con ±14 c.
- **Sostenido.** Sin bucle, la nota se apaga con la muestra: la cola cae en los últimos 0,6–0,8 s.
  El la4 del violín cae −6 dB a los 4,8 s y el mi5 del violonchelo a los 3,1 s. Algunas muestras traen
  su propio *messa di voce* (el do5 del violonchelo baja a los 2 s y vuelve a subir).
- **Ataque**, en tiempo hasta −3 dB del nivel estable: violín de Sonatina, 330–530 ms; de GU,
  160–330. Violonchelo de Sonatina, 60–90 ms; de GU, 150–400. Corcheas a negra = 72 frente a la
  nota larga: violín de Sonatina, de −5,7 a −9,5 dB; de GU, de −2,3 a −4,7.
- **Timbre.** Energía por encima de 8 kHz respecto al total: violín de Sonatina −37,2 dB, de GU
  −32,9 (el de GU es más brillante); violonchelo −44,0 frente a −49,0; piano −59,3 frente a −67,0. «Vida» de la
  nota sostenida (desviación de la energía en 2–8 kHz, en tramos de 50 ms, de 1 a 3 s): violín 1,35
  frente a 0,89 dB, violonchelo 1,65 frente a 0,37 (los bucles de GU son estáticos).

**Por qué Sonatina para la cuerda:** grabaciones largas de 44,1 kHz, con vibrato y arco reales,
frente a bucles de medio segundo a 27–30 kHz. Su nota sostenida varía de 1,5 a 4 veces más, y el
ataque del violonchelo es mucho más rápido. Sus dos defectos, el ataque lento del violín y la falta
de bucle, se corrigen en la preparación del MIDI (6.4). Lo que no se puede corregir: una sola capa
de velocidad, así que el timbre no cambia del p al f; solo el volumen.

### 6.4 Ajustes

En `herramientas/soundfonts.py` (perfil de cada preset; se aplica al crudo y al interpretado):

| Ajuste | Valor | Por qué (medida) |
|---|---|---|
| Curva de velocidad del Salamander | Igual hasta 80; de 80 a 127, se comprime a 80–108 (factor 0,6) | Arriba sube 0,27 dB por punto, frente a 0,17 de la cuerda de Sonatina: en forte el piano tapaba la melodía |
| Cambio de arco (Sonatina) | Nota más larga que su muestra, que se calcula del SHDR (duración a esa altura − 0,8 s): se parte en arcos iguales y el reataque va 4 puntos más suave | La muestra se apaga; el *release* de la anterior (0,5–1 s) funde el cambio. En «Primera luz», 2 notas |
| Inicio adelantado (violín de Sonatina) | Nota ≤ 0,45 s: arranca 8191 muestras (186 ms) dentro de la muestra; entre 0,45 y 1,2 s, en proporción; las largas, desde el principio. NRPN del SF2: CC99 = 120, CC98 = 0 (`startAddrsOffset`), con 20 ms de ataque (CC98 = 34, +2614) | Corcheas de −5,7…−9,5 dB a −2,2…−5,0 dB, como en GU. Sin la rampa, el salto da un escalón de 2 ms (clic); con ella, una entrada limpia |
| CC1 (Sonatina) | Se quita | Vibrato grabado (6.3) |
| CC7 del violonchelo | 110 (+1,7 dB) | Con la misma velocidad da el RMS del violín, pero en sonoridad K queda 2–3 dB por debajo. Con 127 la melodía se iba a +7 dB |
| CC91 (reverberación) | Piano Salamander 96 (≈ 15 %), cuerda de Sonatina 110 (≈ 17 %). En GU: piano 40, cuerda 55 | Sonatina y el Salamander solo tienen el modulador estándar (CC91 → 20 % como mucho); envío explícito |

En `herramientas/interpretar.py`, lo mínimo para el equilibrio. Vale igual para GeneralUser,
porque el problema era de textura, no de banco:

| Ajuste | Valor | Por qué |
|---|---|---|
| `contencion_forte` | El acompañamiento pierde 0,5 puntos por cada punto de dinámica escrita sobre mf (ff: −11) | En forte, con la textura llena y el pedal, la melodía quedaba a +0…+1 dB del piano |
| `contencion_densidad` | −8 puntos por cada doble de ataques del acompañamiento por encima de 3 por pulso, como mucho −12 | Clímax de «Primera luz», c. 39–43: 31–38 notas por compás en el piano |
| Margen de la melodía | Se mide frente al acompañamiento **antes** de recogerlo | La melodía conserva su velocidad (cambia en ±1 de redondeo en 11 de 171 notas); el piano baja de media 6–7 puntos |

Y en FluidSynth (`AJUSTES_FLUIDSYNTH`): polifonía 512; reverberación `room-size` 0,65, `damp`
0,35, `width` 0,9 y `level` 0,75 (el motor sigue en `dat`); coro apagado; `interp 7`; 48 kHz con el
Salamander; `synth.dynamic-sample-loading=1`; `synth.cpu-cores` = 4; y salida en coma flotante, sin
recorte antes de normalizar. Normalización final con ffmpeg: se mide con `ebur128` y se aplica una
**ganancia lineal** hasta −18 LUFS, sin pasar de −1,5 dBTP (no se usa `loudnorm`, que comprime en
una pasada). Si manda el pico, la obra queda algo por debajo de −18 LUFS.

### 6.5 Equilibrio y rango, en las obras

Medida: cada obra se renderiza entera y por pistas (solo la cuerda; solo el piano). Se toma la
sonoridad momentánea EBU R128 (ponderación K, 400 ms) cada 0,5 s y se resta cuerda − piano en los
tramos en que, según el plan, la melodía es de la cuerda y suenan los dos. Los tercios suave, medio
y fuerte van por la sonoridad de la mezcla. El RMS sin ponderar daba al piano 2 dB de más (sus
graves), así que no sirve.

| Obra | Versión | Melodía − piano (mediana) | Suave / medio / fuerte |
|---|---|---|---|
| «En vela» (violín) | GU, intérprete anterior | +1,9 dB | +1,6 / +3,6 / +1,1 |
| | Salamander + Sonatina, sin ajustes | +3,6 | +4,7 / +4,5 / +1,0 |
| | + curva del piano | +3,9 | +4,7 / +4,5 / +2,4 |
| | + contención en forte | +4,0 | +4,7 / +4,1 / +3,4 |
| | **+ contención por densidad (final)** | **+4,3** | **+4,3 / +4,6 / +4,2** |
| «Primera luz» (violonchelo) | GU, intérprete anterior | +2,7 | +4,5 / +3,3 / +0,8 |
| | Salamander + Sonatina, sin ajustes | +2,5 | +3,4 / +3,6 / +0,4 |
| | + curva y las dos contenciones | +2,9 | +3,4 / +3,7 / +2,4 |
| | + CC7 = 127 en el violonchelo | +7,0 | +7,1 / +7,5 / +6,9 |
| | **CC7 = 110 (final)** | **+4,5** | **+4,8 / +5,3 / +4,2** |
| | (GU con los mismos ajustes) | +4,7 | +5,7 / +5,0 / +3,3 |

Rango: entre el P10 y el P90 de la sonoridad de la mezcla, «En vela» pasa de 9,6 dB con GU a 10,9,
y «Primera luz» de 11,5 a 12,9. LRA (EBU) del interpretado final: 10,1 LU en «En vela» (como el
anterior con GU) y 12,7 LU en «Primera luz» (9,3 con GU). El crudo, 6,2 y 8,1 LU. En velocidades,
del pp (54) al ff (104) el piano del Salamander abarca unos 15 dB con la curva, frente a 9 en GU;
la cuerda de Sonatina, unos 12, más lo que pone el CC11.

### 6.6 Comprobaciones, tiempos y memoria

- MP3 finales (`salida/2026-12-13-romanza-en-vela/` y `salida/2026-12-13-intermezzo-primera-luz/`):
  crudo de «En vela» −18,0 LUFS y −3,0 dBTP; interpretado −18,8 LUFS y −1,5 dBTP. «Primera luz»:
  crudo −18,1 LUFS y −1,6 dBTP; interpretado −19,8 LUFS y −1,5 dBTP. Ninguna muestra llega al tope.
  Notas colgadas: 0 (on = off; 773 + 2 cambios de arco = 775). Ningún hueco por debajo de −60 dBFS
  dentro de la obra. El sonido termina 0,4–1,3 s después del último *note off* (el *release*), y la
  duración es la del MIDI (129,4 s y 172,8 s en el interpretado).
- FluidSynth, un núcleo: «En vela» 15,9 s (GU: 7,4) y «Primera luz» 19,5 s (GU: 9,3). Con
  `synth.cpu-cores=4`, «En vela» 6,6 s, y el audio coincide con el de un núcleo (diferencia −103 dB,
  ±1 LSB). `build.py` completo (LilyPond, dos renders y la normalización): 19,6 s y 24,9 s.
- Memoria máxima de FluidSynth: 1266 MiB con `dynamic-sample-loading=1` y 1748 MiB sin él (se
  ahorran los 480 MiB de Sonatina que no se usan); con GU, 37 MiB. Cargar el Salamander cuesta ~1,5 s
  con la caché de disco caliente.
- Las pruebas del intérprete, del analizador, del validador y de la pila pasan.

**Pendiente de escucha:** si el violín de Sonatina con el inicio adelantado suena natural en los
pasajes rápidos; si los cambios de arco se notan; la reverberación (`dat` frente a `fdn`); y si el
violonchelo a CC7 = 110 queda bien. Comparar cada `*.interpretado.mp3` con su `*.interpretado.generaluser.mp3`.

## 7. Fuentes

- Todd, N. P. McA. (1985). A model of expressive timing in tonal music. *Music Perception* 3(1), 33–58.
- Todd, N. P. McA. (1992). The dynamics of dynamics: a model of musical expression. *JASA* 91(6), 3540–3550.
- Friberg, A. y Sundberg, J. (1999). Does music performance allude to locomotion? A model of final
  ritardandi derived from measurements of stopping runners. *JASA* 105(3), 1469–1484.
- Friberg, A., Bresin, R. y Sundberg, J. (2006). Overview of the KTH rule system for musical
  performance. *Advances in Cognitive Psychology* 2(2–3), 145–161. Las reglas de Director Musices
  (*Phrase arch*, *Final ritard*, *High loud*, *Duration contrast*, *Punctuation*…).
- Repp, B. H. (1992). Diversity and commonality in music performance: an analysis of timing
  microstructure in Schumann's «Träumerei». *JASA* 92(5), 2546–2568.
- Repp, B. H. (1996). Pedal timing and tempo in expressive piano performance: a preliminary
  investigation. *Psychology of Music* 24(2), 199–221.
- Repp, B. H. (1997). Acoustics, perception, and production of legato articulation on a
  computer-controlled grand piano. *JASA* 102(3), 1878–1890.
- Palmer, C. (1996). On the assignment of structure in music performance. *Music Perception* 14(1), 23–56.
- Goebl, W. (2001). Melody lead in piano performance: expressive device or artifact? *JASA* 110(1), 563–572.
- Rasch, R. A. (1979). Synchronization in performed ensemble music. *Acustica* 43, 121–131.
- SoundFont 2.01, especificación técnica: modulador por defecto de CC1 sobre el vibrato (50 cents).
- `articulate.ly` de LilyPond 2.24.4: los factores 7/8, 1/2 y 3/4 y el tratamiento de las ligaduras.
- Sitios de los SoundFonts: FreePats (freepats.zenvoid.org), Polyphone (polyphone.io), el manual de
  MuseScore (musescore.org/en/handbook/soundfonts), Versilian Studios (versilian-studios.com/vsco-community)
  y el espejo de Debian (people.debian.org/~tg/sf).

## 8. Siguiente salto de calidad (investigación, 14-12-2026)

El usuario dice que el sonido actual es «no maravilloso, pero mejor». Esta sección estudia el paso
siguiente con herramientas gratuitas y de licencia libre. No se ha descargado nada: los datos salen
de las páginas oficiales, de la API de GitHub (árboles de ficheros, *releases*, código fuente) y de
los listados de los servidores. Lo que no se ha podido comprobar se dice. Como siempre, Claude no
oye: cada paso se mide y luego lo juzga la escucha del usuario.

### 8.1 Resumen: opciones por ganancia frente a coste

| # | Opción | Ganancia esperada | Coste | Descarga |
|---|---|---|---|---|
| 1 | **Reverberación por convolución** con la respuesta al impulso de una sala de conciertos real, en un bus de envío, y la reverberación de FluidSynth apagada | **Alta.** La sala real es lo que más «une» unas muestras de orígenes distintos; el README de Sonatina lo dice expresamente | **Bajo**: solo ffmpeg (`afir`), en `compilar.py` | 2,9 MB |
| 2 | **Mezcla por pistas**: cada instrumento por separado, con ecualización suave, panorama y profundidad, y un limitador de pico verdadero | Media. Da el escenario (violín delante a la izquierda, piano detrás) | Bajo a medio. Ya se renderiza por pistas para medir el equilibrio (6.5) | Nada |
| 3 | **sfizz (`sfizz_render`) con las cuerdas solistas de Sonatina 4.0 en SFZ** (repositorio de P. Eastman) | **Alta.** El sostenido tiene bucle y no decae; hay legato de verdad (transición sin ataque), filtro de brillo por dinámica, violín muestreado por semitonos, staccato y spiccato grabados, y vibrato controlable (CC21) en el violín sin vibrato | Medio: un segundo motor de render, un MIDI por instrumento, y volver a medir el equilibrio | 7,9 MiB + ~345 MB |
| 4 | **Intérprete: portamento, vibrato que crece, ataque y final de arco por articulación, notas largas vivas** | Media a alta, pero el vibrato solo se puede modelar con muestras sin vibrato (opción 3) | Medio (`interpretar.py`) | Nada |
| 5 | **Salamander en SFZ** (24 bits, con muestras de *release*) con sfizz | Baja a media: finales de nota más naturales | Bajo, si ya está sfizz | 707 MiB |
| 6 | Virtual Playing Orchestra 3: violín y violonchelo solistas de No Budget Orchestra, con bucle | Media, como timbre alternativo para comparar a ciegas | Medio (como la 3) | 603 MB |
| 7 | VSCO 2 CE: violín solista | Baja: 2 capas sin fundido, sin legato y **sin violonchelo solista** | Medio | 135 MB (solo el violín) |
| 8 | Iowa MIS 2012: violín y violonchelo en pp, mf y ff, en cámara anecoica | Alta en teoría: son las únicas capas de dinámica reales con licencia libre | **Alto**: hay que cortar escalas en notas, poner bucles y escribir el SFZ con fundidos | Cientos de MB por instrumento |
| — | Descartados | VCSL (no tiene cuerda frotada); Philharmonia, Decent Samples, Spitfire LABS y BBC SO Discover (gratis, pero sin licencia libre o sin render por línea de órdenes); los IR de Voxengo (son modelados y la licencia es *freeware*: solo para comparar) | | |

### 8.2 Cuerda solista: bancos y reproductor

#### sfizz y `sfizz_render` (comprobado en el código de la 1.2.3)

- **Licencia:** BSD-2-Clause (según la API de GitHub; desde la 1.1.0 el *plugin* LV2 se distribuye con ISC).
- **Binario para Windows:** `sfizz-1.2.3-win64.zip`, de 8 286 178 bytes (7,9 MiB), publicado el
  14-01-2024: https://github.com/sfztools/sfizz/releases/download/1.2.3/sfizz-1.2.3-win64.zip.
  - Es un zip portátil: no necesita instalarse ni permisos de administrador.
  - El CI de la 1.2.3 compila todos los objetivos (`SFIZZ_RENDER=ON` por defecto) y empaqueta
    `build\library\*`, que es donde CMake deja los ejecutables (`library/bin`). Por eso
    `sfizz_render.exe` debería estar dentro, en `bin/` o `bin/Release/`. **Hay que comprobarlo al
    descomprimir** con `sfizz_render --help`.
  - Se enlaza con el *runtime* estático de MSVC (`MultiThreaded`), así que no necesita el
    redistribuible. Aun así, `msvcp140.dll` ya está en `System32`.
  - El instalador `sfizz-ui` (`.exe`) solo trae los *plugins* VST3 y LV2: no hace falta.
- **Uso:** `sfizz_render --sfz x.sfz --midi x.mid --wav x.wav [-s 48000] [-q 0-3] [-p polifonía] [--use-eot]`.
  - La frecuencia es de 48 kHz por defecto, la calidad de remuestreo 2 y la polifonía 64.
- **Qué lee del MIDI** (`clients/sfizz_render.cpp`):
  - *note on/off*, **todos los CC** (pasan tal cual a `synth.cc()`) y el ***pitch bend***;
  - el mapa de tempo, a través de `fmidi_player`, y el tiempo de cada evento con precisión de una muestra;
  - **ignora los *program change*, el *aftertouch* y la presión de canal.**
- **CC11 y CC1:**
  - Si el SFZ no usa el CC7, el CC10 o el CC11, sfizz conecta por defecto el CC7 y el CC11 a la
    amplitud con la curva 4 (cuadrática) y el CC10 al panorama (`Synth.cpp`). Es la misma curva que
    medimos en FluidSynth (CC11 = 64 → −11,9 dB), así que el CC11 del intérprete vale sin cambios.
  - El CC1 hace lo que diga cada SFZ (en Sonatina, la dinámica; ver abajo).
  - El CC64 es el pedal (`sustain_cc` = 64 por defecto).
- **Keyswitches:** son notas, así que llegan. sfizz admite `sw_last`, `sw_lokey` y `sw_hikey`
  (SFZ v1). La nota del *keyswitch* tiene que ir antes que la nota que cambia, en el mismo tick o
  antes.
- **Pitch bend:** ±200 cents por defecto (`bend_up` y `bend_down`). sfizz no lee el RPN 0: para
  más rango hay que poner `bend_up` y `bend_down` en el SFZ.
- **Dos limitaciones de la 1.2.3:**
  - **todos los canales van a un solo SFZ**: hace falta un MIDI por instrumento, o por articulación,
    y una pasada para cada uno;
  - **escribe WAV de 16 bits**: hay que dejar margen de pico (que el SFZ no pase de −1 dBFS) y
    normalizar después.

  La rama `develop` (con actividad hoy mismo) ya tiene `--channel-sfz CANAL=FICHERO`, pero no se ha
  publicado como versión. Compilarla necesitaría Visual Studio Build Tools (con administrador): no.

#### Sonatina Symphonic Orchestra 4.0 en SFZ (P. Eastman) — **la recomendada**

- **Repositorio:** https://github.com/peastman/sso. Versión v4.0 del 24-12-2024; el último arreglo
  es del 14-12-2026 (el volumen del trémolo del violín 2).
- **Licencia:** CC Sampling Plus 1.0, la misma del SF2 que ya usamos. Probado con sfizz.
- **Formato:** estéreo, 16 bits y 44,1 kHz; el *release* no trae ficheros adjuntos. Lo que trae
  cada instrumento solista (README y árbol de ficheros):

| Instrumento | Articulaciones | Muestras |
|---|---|---|
| **Violín solista 2** (nuevo) | *Sustain* y *Marcato*, con vibrato y sin él; *Legato* con y sin vibrato; *Staccato*, *Spiccato*, *Pizzicato*, *Tremolo* y armónicos. Versión con *keyswitches* (C2–B2) | **Por semitonos** (41 notas por articulación). La versión con vibrato, con bucle (`loop_mode=loop_continuous`): 187 MB sin bucle y 90 MB con bucle |
| Violín solista 1 | *Sustain* y *Marcato*, con bucle y sin él; *Staccato*, *Spiccato*, *Legato*, *Pizzicato* y armónicos | En terceras menores, las mismas del SF2: 42 MB |
| Violonchelo solista | *Sustain* (con bucle), *Marcato*, *Staccato*, *Legato*, *Pizzicato* y armónicos. *Keyswitches* G6–D7 | Las mismas del SF2: 25 MB |

- **Cómo se controla:** hay dos variantes.
  - **«Notation»**: la velocidad pone el volumen **y el brillo**, con un filtro paso bajo de un polo
    (`cutoff=1100`, `fil_veltrack=4800`, es decir, cuatro octavas de recorrido) que sigue la tecla.
    El CC1 solo dosifica el acento del *marcato*.
  - **«Performance»**: el CC1 pone la dinámica: `gain_cc1=29` dB y `cutoff_cc1=4800`, así que el
    timbre se abre al crecer, *dentro* de la nota. La velocidad no cambia el volumen
    (`amp_veltrack=0`).
- **No hay capas de dinámica reales.** Pero el filtro da lo que hoy nos falta del todo: que el p
  suene más oscuro que el f. Es una aproximación de una capa, no una grabación en p.
- **Legato:** dos grupos monofónicos.
  - La primera nota usa `trigger=first` y suena entera.
  - Las ligadas usan `trigger=legato`: entran con `offset=20000` (se saltan el ataque) y un fundido
    de 0,2 s; la nota anterior se apaga con `off_by` en 1 s.
  - Se dispara cuando la nota nueva empieza antes de que acabe la anterior, que es justo lo que ya
    hace el intérprete con el solape de 20–50 ms (2.4).
  - Es monofónico: las dobles cuerdas tienen que ir a otro canal, con *Sustain*.
- **Vibrato del violín 2 sin vibrato (`includes/vibrato.sfz`):**
  - el CC21 mueve a la vez la profundidad (hasta 40 cents), la velocidad (de 4,5 a 5,5 Hz), una
    ondulación de 1 dB y la de la ecualización en torno a 2 kHz, con una onda compuesta;
  - lleva un retardo de 0,5 s y entra en 0,5 s.

  Una rampa de CC21 da el vibrato que crece en la nota larga.
- **Descarga:** no hay zip de *release*. Hay dos caminos.
  - **El zip de la etiqueta:** https://github.com/peastman/sso/archive/refs/tags/v4.0.zip. El
    servidor no da el tamaño; los ficheros del árbol suman 1481 MB, así que serán unos 1,4 GB.
  - **Recomendado: solo lo necesario**, con `git` 2.55, que ya está en el equipo, y sin
    administrador. Son unos 345 MB:

    ```
    git clone --depth 1 --branch v4.0 --filter=blob:none --sparse https://github.com/peastman/sso.git tools/sso
    git -C tools/sso sparse-checkout set --no-cone "/Sonatina Symphonic Orchestra/Strings - Notation/" "/Sonatina Symphonic Orchestra/Strings - Performance/" "/Sonatina Symphonic Orchestra/Samples/Violin 2/" "/Sonatina Symphonic Orchestra/Samples-looped/Violin 2/" "/Sonatina Symphonic Orchestra/Samples/Cello/" "/Sonatina Symphonic Orchestra/Samples-looped/Cello/" "/Sonatina Symphonic Orchestra/Samples/Violin/" "/Sonatina Symphonic Orchestra/Samples-looped/Violin/" "/LICENSE" "/README.md"
    ```

    Si se usa el *pizzicato* del violonchelo, hay que añadir su carpeta de muestras (sale de un
    paquete de Freesound).
- **Integración:**
  - un `Perfil` nuevo, de tipo «sfz»: el violín y el violonchelo van a `sfizz_render` y el piano
    sigue en FluidSynth;
  - `preparar_midi` saca un MIDI por canal (con la pista de tempo) y, si se quieren articulaciones
    con ficheros separados, un canal por articulación: *Legato*, *Sustain*, *Staccato*, *Marcato*;
  - se quitan los cambios de arco y el inicio adelantado: con bucle no hacen falta, y el
    *staccato* ya está grabado;
  - las dos pistas, a 48 kHz, se mezclan con 8.4;
  - y hay que volver a medir el equilibrio (6.5), porque cambia la respuesta a la velocidad.

  Hay que empezar por **Notation**, que encaja con el intérprete actual (velocidad más CC11). Si se
  quiere que el timbre cambie dentro de la nota, se pasa a **Performance** (la dinámica de frase en
  el CC1 y la *messa di voce* en el CC11).
- **Cómo se probaría:**
  1. Las notas aisladas de 6.3, con las mismas medidas.
     - Sostenido: la nota de 8 s no debe bajar más de 3 dB.
     - Timbre: el centroide espectral y la energía por encima de 4 kHz, con velocidad 40 y con 110
       (se espera que difieran varios dB; en el SF2 actual difieren 0).
     - Ataque: el tiempo hasta −3 dB.
  2. Una escala ligada: el mínimo de RMS entre dos notas no debe hundirse más de 3 dB (hoy cada
     nota se vuelve a atacar).
  3. «En vela» y «Primera luz» completas: la melodía menos el piano, el LRA y las notas colgadas.
  4. Escucha a ciegas frente a la cadena actual, con `evaluacion_ciegas.py`, que iguala la
     sonoridad.
  5. Tiempo de render y memoria.

#### Virtual Playing Orchestra 3 (P. Battersby)

- **Página:** http://virtualplaying.com/virtual-playing-orchestra/. Archivos de onda v3.2 (603 MB):
  https://virtualplaying.com/go/virtual-playing-orchestra-v3-2-wave-files-onedrive/ (redirige a
  OneDrive). Guiones SFZ Standard v3.3 (536 KB):
  https://virtualplaying.com/go/virtual-playing-orchestra-v3-3-standard-scripts/. Performance v3.3
  (357 KB): https://virtualplaying.com/go/virtual-playing-orchestra-v3-3-performance-scripts/.
- Hay una copia no oficial en GitHub (`open-soundfonts/Virtual_Playing_Orchestra_3`, unos 590 MB)
  que sirvió para leer los SFZ.
- **Licencia:** mixta, por las fuentes.
  - Sonatina: CC Sampling Plus 1.0; Westlund: CC BY-SA 3.0; **No Budget Orchestra: CC BY-SA 4.0**;
    VSCO 2: CC0; Iowa: sin restricciones.
  - El autor solo pide crédito si se redistribuye, y que no se revenda.
- **Cuerda solista** (leída de los SFZ):
  - violín 1 y 2, viola, violonchelo y contrabajo solistas: *sustain*, *staccato* con
    *round robin*, *accent*, *pizzicato*, trémolo y *keyswitches* (`-KS-C2`, `-KS-C6`);
  - el violín y el violonchelo solistas salen de **No Budget Orchestra**, con bucles añadidos
    (`-PB-loop`), y el violonchelo tiene muestras de *release*;
  - una sola capa: en «PERF», `gain_cc1=34` y `amp_veltrack=60`, y la velocidad acorta el ataque;
  - trae aleatoriedad propia (`pitch_random=12` cents, `amp_random=1.5` dB, `delay_random=12` ms),
    que habría que quitar: el intérprete ya pone la suya, con semilla fija;
  - sin legato.
- **Para qué:** un timbre de violín distinto (otra grabación) para comparar a ciegas con Sonatina 4.0.
- **Cómo se probaría:** igual que Sonatina 4.0.

#### VSCO 2 Community Edition (Versilian Studios)

- **Repositorio:** https://github.com/sgossner/VSCO-2-CE (rama `SFZ`). Licencia **CC0**. El *release*
  1.1.0 no trae ficheros adjuntos y el repositorio pesa 3,2 GB.
- **Cuerda solista: solo el violín** (`SViolin*.sfz`, «Solo Violin»):
  - arco con vibrato, trémolo, spiccato y pizzicato, con *keyswitches* en C2–D♯2;
  - **dos capas por velocidad** (p hasta 62 y f desde 63), con salto y sin fundido;
  - sin legato;
  - 135 MB.
- **El violonchelo, la viola y el contrabajo solo están en sección.** No resuelve el violonchelo.
- **Cómo se probaría:** el salto de timbre entre las velocidades 62 y 63, que es un escalón (se
  espera que se oiga en un regulador).

#### Versilian Community Sample Library (VCSL)

- https://github.com/sgossner/VCSL, CC0, 4 GB.
- **No tiene violín ni violonchelo.** Sus cordófonos son arpas, pianos (Steinway B, Kawai,
  verticales), claves, el *strumstick*, el *dan tranh* y el salterio de arco. La cuerda frotada de
  Versilian es la de VSCO 2.
- Como piano alternativo CC0, el Steinway B tiene *sustain*, *release* y notas sin pedal.

#### Otros bancos con violín y violonchelo solistas y fundido de dinámica

- **Iowa MIS 2012** (University of Iowa Electronic Music Studios):
  - https://theremin.music.uiowa.edu/MISviolin2012.html y
    https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISCello2012.html;
  - el uso es libre: la página dice que se pueden usar «for any projects, without restrictions»;
  - **pp, mf y ff**, arco y pizzicato, por cuerda, en 24 bits y 96 kHz, estéreo y mono, grabado en
    cámara anecoica, así que encaja con la convolución de 8.3;
  - pero vienen como **escalas cromáticas en un fichero por cuerda y dinámica**
    (`Violin.arco.mf.sulD.D4A4.stereo.aif`). Hay que cortar nota a nota, poner bucles y escribir
    un SFZ con `xfin_locc1`/`xfout_locc1` para fundir las tres capas con el CC1;
  - las páginas no dan el tamaño de los zip;
  - es el único camino libre hacia capas de dinámica reales. Queda como proyecto aparte, si tras
    los pasos 1–3 el timbre fijo sigue siendo lo que más falla.
- **Descartados por la licencia o por el motor:**
  - Philharmonia Orchestra: gratis, pero no se puede redistribuir y las notas son cortas;
  - Decent Samples (Lewis E. Pyle Violin): licencia propia, con registro por correo;
  - Pianobook y Decent Sampler: sin render por línea de órdenes;
  - Spitfire LABS y BBC SO Discover: *plugins* propietarios con su aplicación, sin línea de órdenes.

### 8.3 Reverberación por convolución

#### Respuestas al impulso (IR)

| IR | Licencia | Qué es | Tamaño | URL |
|---|---|---|---|---|
| **Jack Lyons Concert Hall** (Univ. de York), OpenAIR — **recomendada** | **CC BY 4.0** (lo dice su ficha; la atribución es a www.openairlib.net, al Audiolab de la Universidad de York y a A. Duffell, A. Sridhar y Z. Li) | Sala de conciertos hexagonal de hasta 350 plazas: el tamaño de un recital de violín y piano. **4 IR en B-format** (Soundfield ST450, 96 kHz, 16 bits, 4 canales, 4 s). La fuente está en el centro de la orquesta. lp1: el director, a 3 m; **lp2: butaca D22, en el centro, a 10 m**; lp3 y lp4: los laterales, a 10 m | 2,9 MB cada una (o el zip con todo, 8,1 MB) | https://webfiles.york.ac.uk/OPENAIR/IRs/jack-lyons-concert-hall-university-york/b-format/rir_jack_lyons_lp2_96k.wav (y `..._lp1_96k.wav`); zip: https://webfiles.york.ac.uk/OPENAIR/IRs/jack-lyons-concert-hall-university-york/jack-lyons-concert-hall-university-york.zip |
| Usina del Arte Symphony Hall (Buenos Aires), OpenAIR | **Sin comprobar**: la ficha (https://www.openair.hosted.york.ac.uk/?p=770) tiene hoy el certificado caducado. En OpenAIR la licencia va por ficha | Sala sinfónica, según la norma ISO 3382. Estéreo: **cabeza artificial KEMAR** (binaural, 16 bits y 48 kHz, 1,8–2,3 s), que no es lo ideal para altavoces. Mono M50 y B-format | 0,33–0,43 MB por IR estéreo; zip de 8,3 MB | https://webfiles.york.ac.uk/OPENAIR/IRs/usina-del-arte-symphony-hall/ |
| Detmold, base de datos de respuestas espaciales (Hochschule für Musik Detmold) | **CC BY 4.0** | Konzerthaus (unas 600 plazas), **Brahmssaal (sala de cámara de unas 100 plazas)** y Sommertheater. Cabeza artificial y arrays | **986 MB** (un solo zip) | https://zenodo.org/records/4116247 (v0.2, DOI 10.5281/zenodo.4007388) |
| Otras de OpenAIR (iglesias, el auditorio Arthur Sykes Rymer, St Margaret's Church, el NCEM, que es sala de música antigua, para el barroco) | CC por ficha; comprobar cada una | Casi todas en B-format. St Margaret's pesa 432 MB | 4–10 MB, salvo St Margaret's | https://webfiles.york.ac.uk/OPENAIR/IRs/ |
| Voxengo, «IMreverbs» | *Freeware*: uso libre, también comercial, pero no se puede vender ni modificar al redistribuir. **No es una licencia libre** | 38 IR **modeladas** (Impulse Modeler), no medidas, aunque se llamen «Musikvereinsaal» o «Scala Milan»; 44,1 kHz y 16 bits | 6,9 MB | https://www.voxengo.com/files/impulses/IMreverbs.zip |

#### De B-format a estéreo (Jack Lyons)

Se hace con dos cardioides virtuales coincidentes a ±50°. Con W a −3 dB (FuMa) y canales W, X, Y, Z:
L = 0,707·W + 0,321·X + 0,383·Y y R = 0,707·W + 0,321·X − 0,383·Y.

```
ffmpeg -i rir_jack_lyons_lp2_96k.wav -af "pan=stereo|c0=0.707*c0+0.321*c1+0.383*c2|c1=0.707*c0+0.321*c1-0.383*c2,aresample=48000" ir_jl_lp2_est.wav
```

Hay que comprobar el orden y la normalización de los canales con el `Read Me.txt` del zip. Una
pista: W es omnidireccional y es la que más energía tiene. Si L y R salen cambiados, en una sala
simétrica apenas importa.

#### Cómo se prepara el IR

1. Se recorta el silencio inicial hasta el sonido directo. Si no, la cola llega con los ~29 ms del
   vuelo a 10 m de retraso, y en paralelo con la señal seca da un eco o un filtro de peine.
2. Se quita el propio sonido directo (los ~2,5 ms primeros desde el pico, con un fundido de 2 ms):
   el directo ya lo pone la pista seca. Así el IR solo aporta las reflexiones y la cola.
3. El *predelay* se vuelve a poner a mano en el bus: **12–20 ms**.
   - En las buenas salas, el hueco entre el directo y la primera reflexión (ITDG) es de unos 20 ms
     o menos (Beranek 2004).
   - Un *predelay* más largo acerca la fuente; más corto, la aleja.
   - Por eso el violín (delante) lleva ~20 ms y el piano (más atrás) ~10 ms.
4. Se mide el IR antes de usarlo, con la integral de Schroeder: T30, EDT y C80 por octavas. Para
   cámara se busca un T30 en medios de **unos 1,4–1,8 s** (Beranek 2004). Si la sala da más, se
   acorta el IR con un fundido (`afir=length=` o `afade`).

#### Cómo se aplica con ffmpeg (8.4 tiene el grafo completo)

- **`afir` no mezcla seco y húmedo**: `dry` es la ganancia de entrada y `wet` la de salida, y la
  salida es toda reverberada. Por eso: `asplit` → `afir` en el envío → `amix` con la pista seca
  (`normalize=0`).
- Conviene `gtype=none` e `irnorm=1`, con el nivel fijado a mano con `volume`, para que no dependa
  de la normalización automática.
- `afir` convoluciona canal a canal (IR estéreo con señal estéreo, `irfmt=input`); con el
  particionado por defecto es rápido.
- Una sola convolución sobre un **bus de envío** (la suma de los envíos de cada pista, con niveles
  distintos) basta para dar profundidad, y cuesta un solo `afir`.
- Proporción de partida:
  - la vuelta del bus, a unos **−12 dB** respecto a la señal seca del violín;
  - el envío del piano, 3 dB más alto que el del violín, para que quede detrás;
  - se prueban −8, −12 y −16 a ciegas.
  - Medida de control: el C80 de la mezcla. Una grabación de cámara clara suele quedar en positivo
    (≈ +2…+6 dB); en la butaca de una sala sinfónica está en torno a 0. Es un criterio propio, que
    se ajusta de oído.
- **La reverberación de FluidSynth, fuera** (`synth.reverb.active=0` y CC91 = 0): si no, se suman
  dos salas.

### 8.4 Mezcla por pistas con ffmpeg

- **Pistas.** Se rinde una por instrumento, con el mismo MIDI filtrado por canal. FluidSynth para el
  piano y FluidSynth o sfizz para la cuerda, todo a 48 kHz y sin reverberación interna. Si se
  mezclan motores, hay que comprobar que no se desfasan: una nota de prueba en t = 1 s en cada motor
  y correlación cruzada.
- **Escenario.** En un recital, el violinista está delante, a la izquierda del público, y el piano
  detrás, a la derecha y en el centro; el violonchelista, sentado, un poco a la izquierda.
  - Violín: panorama −0,2 y anchura reducida al 50 %. Con la ley de seno y coseno, θ = (p + 1)·π/4,
    gL = √2·cos θ = 1,14 y gR = √2·sin θ = 0,83 (√2 para que el centro quede a ganancia 1). La anchura
    se reduce con L′ = 0,75·L + 0,25·R y R′ = 0,25·L + 0,75·R, y salen los coeficientes del `pan` del grafo.
  - Piano: panorama +0,1, con anchura del 70 % (el Salamander es estéreo de micrófonos cercanos y
    abierto del todo suena «piano de 3 m»).
  - Profundidad: más envío a la sala, menos *predelay* y un poco menos de agudo en el piano (estante
    de −1 dB a 8 kHz).
- **Ecualización suave** (cada corte de más de 2 dB, solo si lo confirma la medida):
  - Violín: paso alto a **150–160 Hz**, de 12 dB/oct (su nota más grave es el sol3, 196 Hz): quita
    el retumbe y el ruido grave. Si el espectro medio muestra dureza en torno a 2,5–4 kHz, −1,5 dB
    con Q = 1,5. Si la mezcla queda opaca, +1 dB de «aire» en estante a 10 kHz.
  - Violonchelo: paso alto a **55 Hz** (do2, 65 Hz).
  - Piano: paso alto a 30 Hz. Si el promedio espectral lo confirma, −1,5…−2 dB a 200–300 Hz (Q ≈ 1),
    la zona turbia de la toma cercana de un piano de cola. Resonancias puntuales: picos de más de
    6 dB sobre el espectro suavizado por tercios de octava de toda la pista, con un `equalizer`
    estrecho (Q 4–8) y −2…−3 dB.
- **Dinámica y entrega.** La música de cámara no se comprime: el LRA de 10–13 LU es una virtud.
  - Se mantiene la **ganancia lineal hasta −18 LUFS** (es lo que ya se hace).
  - Se añade un **limitador de pico verdadero** solo para los picos. `alimiter` no mide el pico
    verdadero, así que se sobremuestrea antes, con techo de −1,5 dBTP (`limit=0.84`).
  - −18 LUFS con ≤ −1 dBTP sirve para cualquier plataforma: Spotify (−14), YouTube (−14) y Apple
    Music (−16) normalizan.
  - Para un máster a −16 LUFS, el limitador permite subir 2 dB sin recortar.
  - Solo si el LRA pasa de 15 LU: una compresión de «pegamento» muy suave (1,5:1, umbral alto, 30 ms
    de ataque y 300 ms de liberación).
- **Grafo de ejemplo** (violín y piano, IR estéreo ya preparado):

```
ffmpeg -i violin.wav -i piano.wav -i ir_jl_lp2_est.wav -filter_complex "
 [0:a]highpass=f=155:poles=2,pan=stereo|c0=0.858*c0+0.286*c1|c1=0.208*c0+0.624*c1,asplit=2[vs][ve];
 [1:a]highpass=f=30,equalizer=f=250:t=q:w=1:g=-1.5,pan=stereo|c0=0.78*c0+0.14*c1|c1=0.16*c0+0.91*c1,asplit=2[ps][pe];
 [ve]adelay=20|20,volume=-3dB[ve2]; [pe]adelay=10|10,treble=g=-1:f=8000[pe2];
 [ve2][pe2]amix=inputs=2:normalize=0[envio];
 [2:a]aresample=48000[ir]; [envio][ir]afir=gtype=none:irnorm=1,volume=-12dB[sala];
 [vs][ps][sala]amix=inputs=3:normalize=0,aresample=192000,alimiter=limit=0.84:attack=5:release=80:level=false,aresample=48000[mezcla]"
 -map "[mezcla]" mezcla.wav
```

  Después vienen, como ahora, la medición `ebur128` y la ganancia lineal hasta −18 LUFS. Las cifras
  del panorama y de los niveles son puntos de partida: se fijan midiendo (la melodía menos el piano,
  6.5) y escuchando.
- **Cómo se probaría:**
  - la melodía menos el piano (6.5) antes y después; el panorama no debe alterar la sonoridad K de
    la melodía en más de 0,5 dB;
  - la correlación entre L y R de la mezcla (> 0,3; que no haya desfase);
  - el C80 y el T30 aparentes de la mezcla;
  - la escucha a ciegas de tres variantes (seco y FluidSynth `dat`; convolución a −12; convolución
    a −8), normalizadas.

### 8.5 Interpretación: qué más da humanidad a la cuerda en MIDI

Todo esto va en `interpretar.py` y funciona con los dos motores, con dos matices: la profundidad del
*pitch bend* y el vibrato (abajo). Un principio general, publicado por Desain y Honing (1996): el
vibrato y el portamento **no se estiran con el tempo**. Su frecuencia y su duración van en segundos,
no en ticks. Con el rubato, cambia el número de ciclos, no su velocidad.

- **Portamento en los saltos ligados expresivos.** Flesch (1924) distingue dos clases:
  - el **portamento B**: se desliza el dedo que empieza y la nota nueva entra al llegar;
  - el **portamento L**: se desliza el dedo que llega, desde abajo o desde arriba.

  Leech-Wilkinson (2009) y Katz (2006) documentan que en las grabaciones de antes de 1930 era
  frecuente y que luego se volvió escaso. Yang, Rajab y Chew (2016) modelan la transición de altura
  con una **curva logística**: casi todo el cambio ocurre en un tramo corto, cerca del final.
  - Regla propuesta (criterio propio):
    - solo bajo ligadura, en saltos de una 3.ª menor o más, en carácter lírico;
    - hacia la culminante o en el suspiro de una cadencia;
    - como mucho uno o dos por frase, y nunca en el barroco;
    - una duración de 80–180 ms, robada del final de la nota anterior;
    - con forma logística.
  - En FluidSynth, el rango del *pitch bend* se sube con el RPN 0 (lo admite) a ±12 semitonos, para
    deslizar el intervalo entero; el paso de 14 bits da 0,15 cents.
  - En sfizz, con ±200 cents (o con `bend_up`/`bend_down` en un SFZ envoltorio, por comprobar), el
    portamento L sirve: la nota nueva entra 1–2 semitonos por debajo y llega en ~120 ms. Con el
    `trigger=legato` de Sonatina 4.0, eso da un portamento creíble.
  - FluidSynth tiene además portamento nativo (CC65, CC5 y CC84, con `setportamentomode`; modo 1:
    solo en las notas ligadas) y modo mono y legato (CC68 y `setlegatomode`; modo 1, *multi
    retrigger*, aprovecha la voz anterior si la muestra es la misma). Es más barato, pero el tiempo
    va por CC5 y la forma es fija: hay que probarlo frente al *pitch bend*.
- **El vibrato que crece en la nota larga.** Medidas publicadas: el violín vibra a unos 5,5–6,5 Hz
  y el violonchelo un poco más despacio, con una anchura de unas décimas de semitono (±10–25 cents),
  algo mayor en forte. Ver Seashore (1938), Geringer y Allen (2004) y MacLeod (2008).
  - En las notas largas, el vibrato empieza tarde y crece. Varía con la duración de la nota y con su
    lugar en la frase (Timmers y Desain 2000).
  - Con muestras **que ya vibran** (Sonatina, en el SF2 y en el violín 2 con vibrato) **no se añade
    nada**: está medido (6.3) que sumar un LFO da un temblor.
  - Con el **violín 2 sin vibrato** de Sonatina 4.0, una rampa de CC21:
    - las notas de 0,6 s o más: 0 hasta 150–250 ms; luego crece hasta un 60–80 % en 0,4–0,8 s;
    - en la culminante y en forte, hasta el 100 %;
    - en el barroco, un 40 % y más tarde;
    - el LFO del SFZ ya acelera de 4,5 a 5,5 Hz con el CC21 y modula volumen y timbre.

    La otra vía es escribir el vibrato con *pitch bend*: una senoide de 5,5–6 Hz, con ±2 % de
    variación de frecuencia por ciclo, profundidad creciente y un poco de modulación de amplitud
    acoplada (±0,5–1 dB, por las resonancias del cuerpo).
  - Para el violonchelo no hay muestras sin vibrato libres, salvo las de Iowa: se queda con el
    grabado.
- **Ataque y final de arco según la articulación.**
  - **Ligada:** la transición de legato (Sonatina 4.0) o, en FluidSynth, el solape actual.
  - **Normal (*détaché*):** el ataque de la muestra y, al final, un «despegue» del arco: el CC11 cae
    ~8–12 puntos en los últimos 60–100 ms antes del *note off*.
  - **Fin de frase:** caída más larga, de 150–300 ms, unida al respiro (2.3).
  - **Acento o *marcato*:** el *Marcato* de Sonatina 4.0. En Notation, el CC1 dosifica el golpe
    inicial, así que puede crecer con el acento escrito.
  - ***Staccato*:** las muestras de *staccato* o *spiccato* (spiccato si es rápido), en lugar de
    acortar el *sustain*.
  - **Tenuto:** sin despegue y con el arco pesado (+3 en CC11 al principio).

  Guettler y Askenfelt (1997) miden que los oyentes aceptan transitorios de ataque de unas decenas
  de milisegundos: un ataque limpio de arco se establece en ese tiempo, y es lo que da la muestra
  sin recortar.
- **El sostenido que no decae.** El arreglo de fondo es el bucle (`loop_continuous` en Sonatina 4.0;
  bucles añadidos en VPO): sustituye a los cambios de arco forzados de 6.4. Para que el bucle no
  suene estático:
  - se mantiene la *messa di voce* del CC11 (2.7);
  - se añade una deriva lenta y pequeña de presión de arco: ruido suavizado de 0,3–1 Hz, ±0,5–1 dB,
    con semilla fija;
  - en las notas de más de ~5 s, un cambio de arco real: un hueco de 30–50 ms en el CC11, o un
    nuevo ataque en *legato*.

  Medida: la desviación de la energía en 2–8 kHz de la nota sostenida («vida», 6.3) tiene que
  quedar por encima de 1 dB.
- **Cómo se probaría:**
  - pruebas unitarias en `test_interpretar.py`: el portamento solo en saltos ligados y no en el
    barroco; el *pitch bend* vuelve a 0 antes de la nota siguiente; el CC21 es 0 en las notas cortas;
    nada de esto cambia la duración total;
  - una medida de altura (f0 con autocorrelación, como en 6.3) en un salto con portamento: la forma
    logística y la duración;
  - el vibrato: la frecuencia y la anchura en el tramo estable, y su retardo;
  - y, otra vez, la escucha a ciegas, la nota y la frase, con el usuario.

### 8.6 Recomendación: qué descargar y en qué orden

1. **IR de la Jack Lyons Concert Hall** (OpenAIR, **CC BY 4.0**):
   - `rir_jack_lyons_lp2_96k.wav` (2,9 MB):
     https://webfiles.york.ac.uk/OPENAIR/IRs/jack-lyons-concert-hall-university-york/b-format/rir_jack_lyons_lp2_96k.wav;
   - y `rir_jack_lyons_lp1_96k.wav` (2,9 MB), para comparar una toma más cercana.

   Se guarda en `tools/ir/`. Hay que poner la cadena de 8.3 y 8.4 y apagar la reverberación de
   FluidSynth. Es el mayor salto por el menor coste: no cambia ni el intérprete ni los bancos.
2. **sfizz 1.2.3 para Windows de 64 bits** (BSD-2-Clause, 8 286 178 bytes = 7,9 MiB):
   https://github.com/sfztools/sfizz/releases/download/1.2.3/sfizz-1.2.3-win64.zip → `tools/sfizz/`.
   Comprobar que trae `sfizz_render.exe`.
3. **Sonatina Symphonic Orchestra 4.0 en SFZ** (CC Sampling Plus 1.0): solo la cuerda solista, unos
   345 MB, con la orden *sparse* de 8.2 → `tools/sso/`. Si no puede ser con git, el zip entero, unos
   1,4 GB: https://github.com/peastman/sso/archive/refs/tags/v4.0.zip.
   - Se empieza por «Violin Solo 2 Legato» y «Sustain», y por «Cello Solo Legato» y «Sustain»,
     variante Notation.
   - Después, el CC21 y el portamento de 8.5.
4. *Opcional*, si la escucha de los pasos 1–3 pide más piano: **Salamander en SFZ y FLAC**, 48 kHz
   y 24 bits, con *release* (CC BY 3.0, 707 MiB):
   https://freepats.zenvoid.org/Piano/SalamanderGrandPiano/SalamanderGrandPiano-SFZ+FLAC-V3+20200602.tar.gz.
5. *Opcional*, para comparar timbres de violín a ciegas: **Virtual Playing Orchestra 3**. Los
   archivos de onda v3.2 (603 MB):
   https://virtualplaying.com/go/virtual-playing-orchestra-v3-2-wave-files-onedrive/; los guiones
   Standard v3.3 (536 KB): https://virtualplaying.com/go/virtual-playing-orchestra-v3-3-standard-scripts/.
   Licencia mixta, con la parte de No Budget Orchestra en CC BY-SA 4.0.

Cada descarga hay que añadirla, con su licencia y su atribución, a `docs/creditos-sonido.md` y a
`CREDITOS` en `soundfonts.py`. La IR de OpenAIR pide atribución (CC BY 4.0).

### 8.7 Fuentes de esta sección

- sfizz: https://github.com/sfztools/sfizz (código de `clients/sfizz_render.cpp`, `src/sfizz/Synth.cpp`,
  `cmake/SfizzConfig.cmake` y `.github/workflows/build.yml` en la etiqueta 1.2.3; *releases* leídas con la API de GitHub).
- Sonatina Symphonic Orchestra (P. Eastman): https://github.com/peastman/sso (README, LICENSE y los SFZ
  de `Strings - Notation` y `Strings - Performance`).
- Virtual Playing Orchestra: http://virtualplaying.com/virtual-playing-orchestra/; SFZ leídos en la copia
  https://github.com/open-soundfonts/Virtual_Playing_Orchestra_3.
- VSCO 2 CE: https://github.com/sgossner/VSCO-2-CE (rama `SFZ`). VCSL: https://github.com/sgossner/VCSL.
- University of Iowa MIS: https://theremin.music.uiowa.edu/MIS.html.
- OpenAIR: https://webfiles.york.ac.uk/OPENAIR/IRs/ (listados y `Read Me.txt`); fichas en
  https://www.openair.hosted.york.ac.uk/ (?p=571, Jack Lyons; ?p=770, Usina del Arte).
- Detmold SRIR: https://zenodo.org/records/4116247. Voxengo: https://www.voxengo.com/impulses/.
- FreePats, Salamander: https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html.
- FluidSynth, manual de usuario (`doc/wiki/UserManual.md`: modos mono y poli, legato y portamento) y `include/fluidsynth/synth.h`.
- ffmpeg 9.1 (el que está instalado): `ffmpeg -h filter=afir` y los demás filtros citados.
- Beranek, L. (2004). *Concert Halls and Opera Houses: Music, Acoustics, and Architecture*, 2.ª ed. Springer.
- Desain, P. y Honing, H. (1996). Modeling continuous aspects of music performance: vibrato and portamento. *Proc. ICMPC*.
- Flesch, C. (1924). *Die Kunst des Violinspiels*, vol. 1 (los tipos de portamento B y L).
- Geringer, J. M. y Allen, M. L. (2004). An analysis of vibrato among high school and university violin and cello students. *JRME* 52(2), 167–178.
- Guettler, K. y Askenfelt, A. (1997). Acceptance limits for the duration of pre-Helmholtz transients in bowed string attacks. *JASA* 101(5), 2903–2913.
- Katz, M. (2006). Portamento and the phonograph effect. *Journal of Musicological Research* 25(3–4), 211–232.
- Leech-Wilkinson, D. (2009). *The Changing Sound of Music*, cap. 4. CHARM.
- MacLeod, R. B. (2008). Influences of dynamic level and pitch register on the vibrato rates and widths of violin and viola players. *JRME* 56(1), 43–54.
- Seashore, C. E. (1938). *Psychology of Music*. McGraw-Hill.
- Timmers, R. y Desain, P. (2000). Vibrato: questions and answers from musicians and science. *Proc. ICMPC 6*.
- Yang, L., Rajab, K. Z. y Chew, E. (2016). AVA: an interactive system for visual and quantitative analyses of vibrato and portamento performance styles. *Proc. ISMIR*.

## 9. Hecho: sala, mezcla por pistas y cuerda en SFZ (medido, 14-12-2026)

Lo propuesto en 8 está hecho y es **la ruta por defecto** de `compilar.py` (y de `build.py`) si
están los recursos de `tools/`: la respuesta al impulso preparada (`tools/ir/`), sfizz
(`tools/sfizz/`) y Sonatina 4.0 (`tools/sso/`). Si falta la respuesta al impulso, el render de
siempre (FluidSynth con su reverberación) con un aviso; si falta sfizz o el SFZ, o sfizz falla, esa
pista con FluidSynth y Sonatina SF2, también con aviso. `--sin-sala` y `--sin-sfz` fuerzan las
rutas anteriores, para comparar.

Código: `herramientas/mezcla.py` (respuesta al impulso, pistas, escenario, sala, limitador),
`herramientas/sfz.py` (cuerda con sfizz), `herramientas/interpretar.py` (portamento, vibrato, arco),
`herramientas/medir_sonido.py` (las medidas de esta sección). Pruebas: `test_mezcla`, `test_sfz` y
`prueba_cuerda` en `test_interpretar`.

### 9.1 La sala (fase A)

**Respuesta al impulso.** `rir_jack_lyons_lp2_96k.wav` (OpenAIR): la fuente en el centro del
escenario y el micrófono en la butaca D22, a 10 m.
- **Orden de canales, comprobado:** W, X, Y, Z (FuMa). El vector principal del sonido directo
  (100–3000 Hz) es [0,85; 1; −0,16; −0,13], y W tiene el ruido de fondo más bajo (−78 dBFS frente a
  −71 en Y y Z).
  - **Rareza:** Y y Z llevan más energía de cola que W. En un B-format de verdad no debería pasar.
    No cambia el resultado (la decodificación pesa W y X), pero se anota.
- **Preparación** (`python -I herramientas/mezcla.py preparar-ir`, reproducible byte a byte):
  - dos cardioides virtuales a ±50°: L = 0,707 W + 0,321 X + 0,383 Y; R = 0,707 W + 0,321 X − 0,383 Y;
  - recortada a la llegada del directo (37,4 ms) y sin él (de 2,5 ms tras el pico, con un fundido de 2 ms):
    el directo lo pone cada pista seca;
  - la cola, acortada con una envolvente exponencial: T30 de 1,79 a **1,59 s**, una sala de cámara
    (Beranek 2004: 1,4–1,8 s). Por bandas: 1,86 s a 125 Hz, 1,89 a 250, 1,60 a 500, 1,61 a 1 k,
    1,50 a 2 k y 1,18 a 4 kHz;
  - 3 s con un fundido final de 0,25 s, a 48 kHz;
  - normalizada a energía unidad **con ponderación rosa** entre 100 Hz y 8 kHz. Normalizada a energía
    blanca, la sala sumaba +3,6 dB al violonchelo y +7,6 dB al piano;
  - correlación L/R de la cola: 0,06 (muy ancha, como se busca).
- Los datos (T30, C80 y la energía acumulada) quedan en `tools/ir/jack_lyons_lp2_estereo_48k.json`.

**Mezcla** (un solo grafo de ffmpeg):
1. Cada instrumento en su pista: `separar_pistas` saca un MIDI por instrumento (el piano junta sus dos
   manos) con la pista de tempo. La cuerda se renderiza con sfizz y el piano con FluidSynth, **sin
   reverberación** (CC91 = 0 y `synth.reverb.active=0`), todo **en paralelo**.
2. Escenario (`PUESTOS`):

   | Pista | Panorama | Anchura | Ecualización | Envío a la sala | Predelay | C80 resultante |
   |---|---|---|---|---|---|---|
   | violín | −0,20 | 0,5 | paso alto 155 Hz | −7 dB | 20 ms | +9,7 dB |
   | violonchelo | −0,15 | 0,5 | paso alto 55 Hz | −7 dB | 18 ms | +9,8 dB |
   | piano | +0,10 | 0,7 | paso alto 30 Hz, −1 dB sobre 8 kHz | −4 dB | 10 ms | +7,6 dB |

   El piano, con más sala, suena más lejos.
3. Una sola convolución (`afir`) en el bus de envío, con paso alto de 60 Hz en el retorno.
4. **«La sala decide la distancia, no el volumen»** (`igualar`): cada pista, ya en su puesto y con su
   parte de sala, se iguala a la sonoridad integrada de su pista seca. Sin esto, la Humoresque perdía
   1,7 dB de melodía sobre el piano.
5. Entrega: ganancia lineal a **−18 LUFS** (el limitador quita como mucho 4 dB), limitador de pico
   verdadero a **−1,5 dBTP** con sobremuestreo ×4, y MP3.

### 9.2 La cuerda en SFZ (fase B)

**Elección del SFZ.** «Strings - Notation», con *keyswitches*:
- violín: `Violin Solo 2 KS.sfz`, **sin vibrato** (KS 37, 39, 41), con el vibrato por CC21;
- violonchelo: `Cello Solo KS.sfz`, que no tiene CC21: su vibrato es el grabado.

| Medida (nota aislada, la4) | SF2 / Violín 1 | Violín 2 sin vibrato |
|---|---|---|
| Centroide | ~1360 Hz | ~650 Hz |
| Energía sobre 2 kHz | −4,4 dB | −14 dB |
| Vibrato con CC21 = 117 | — | ±31 cents, 5,3 Hz; nivel estable (bucle) |

- El vibrato grabado del violín 2 decae 4 dB en 5 s. El violín 1 es más brillante, pero en terceras
  menores y con vibrato fijo.
- Se elige el violín 2 sin vibrato, porque deja dosificar el vibrato nota a nota (8.5). Es **más
  oscuro**: en la escucha hay que juzgar si le falta presencia.

**Del MIDI del intérprete al SFZ** (`sfz.preparar`):
- **Marca de articulación:** el intérprete escribe un CC102 antes de cada nota de la cuerda
  (normal 0, legato 1, staccato 2, staccatissimo 3, portato 4, tenuto 5; +16 si va acentuada).
  Sin marcas (el MIDI crudo de LilyPond), se deduce de las duraciones.
- **Keyswitch elegido:**
  - pizz. → pizz;
  - doble cuerda → sustain (el legato del SFZ es monofónico);
  - ligada o legato → legato;
  - staccato → spiccato si la nota siguiente llega en ≤ 0,3 s, staccato si no;
  - acento → marcato (CC1 = 80);
  - lo demás → sustain.
- **Cómo se envía:** el *keyswitch* se pulsa y se suelta antes de la nota, solo cuando cambia.
- **Lo que se quita:** cambios de programa, CC91/93, CC1, CC7, NRPN y el CC102. Al violonchelo,
  también el CC21.
- **Cambio de arco:** en las notas de más de 5 s, un hueco de 40 ms en el CC11.
- **Registro igualado:** un CC7 por nota con la corrección de su tecla (ver la calibración, abajo).

**Calibración del nivel** (`python -I herramientas/sfz.py --calibrar --escribir`). Método: notas de
2 s en todo el registro, a velocidades 50, 80 y 110, por los dos motores; se compara la sonoridad K.

| | Violín 2 SFZ | Violonchelo SFZ |
|---|---|---|
| Nivel frente a Sonatina SF2 (mediana) | −0,8 dB más alto: ganancia −0,8 dB | **6,4 dB más bajo** (el SF2 lleva además CC7 = 110): ganancia +6,4 dB |
| Diferencia por velocidad | ±0,1 dB | ±0,1 dB |
| Desviación entre teclas (SFZ / SF2) | 1,6 / 0,8 dB | 3,1 / 2,3 dB |
| Salto máximo entre semitonos (SFZ / SF2) | 4,2 / 2,5 dB | 7,4 / 4,6 dB |
| Tras el CC7 por tecla (sfizz: CC7 127 → +4,2 dB; 50 → −12 dB) | ±0,2 dB | ±0,2 dB |
| Brillo (energía sobre 2 kHz), SF2 | −7,3 dB en todas las velocidades | −19,3 dB en todas |
| Brillo, SFZ: p (v50) / f (v110) | −10,3 / −9,5 dB | −20,1 / −19,4 dB |

Registro calibrado: violín de sol3 a do7 (55–96), violonchelo de do2 a do6 (36–84). El resultado,
en `herramientas/sfz_calibracion.json`.

**Legato.** Escala ligada a corcheas (0,5 s), con la caída en el paso de nota a nota:

| | Legato | Détaché |
|---|---|---|
| Violín | −2,5 a −6,5 dB | −8 a −14 dB |
| Violonchelo | −4 a −7 dB | −6 a −11 dB |

El objetivo de 8.2 (≤ 3 dB) se cumple solo a medias: la transición del SFZ (fundido de 0,2 s) deja
un valle.

**Intérprete (8.5).**
- **Portamento** «L», con *pitch bend*:
  - solo en saltos ligados de 3.ª menor o más, en la melodía, en carácter lírico, nunca en el
    barroco, y como mucho 2 por frase;
  - solo hacia la culminante o en la caída a la cadencia;
  - dura 80–180 ms (25 % del intervalo entre ataques), con curva logística; la nota nueva se
    adelanta un 60 % del deslizamiento y el *bend* vuelve a 8192.
- **Vibrato por CC21** que crece en la nota larga:
  - 0 en las notas de menos de 0,25 s; 45 % en las medias;
  - en las largas, 0,2 s quieto y luego sube al 70–100 % en 0,6 s (100 en la culminante);
  - en el barroco, ×0,4 y más tarde.
- **Final de arco:** −10 en el CC11 al final de las notas normales seguidas de silencio, −18 al
  final de frase.
- **Tenuto:** +3 al principio.
- **Notas de más de 1 s:** una deriva lenta de ±4.

Resultado en el interpretado: Humoresque, 5 portamentos, CC21 en 169 notas y final de arco en 112;
Tarantela, 0 portamentos (no es lírica), 130 y 193. Notas colgadas: 0.

**Equilibrio del solista** (`mezcla.equilibrio_solista`). Con un instrumento de cuerda y el piano,
la cuerda se sube lo que haga falta para que su melodía quede +5 dB sobre el piano en las pistas
secas (≈ +4 en la sala), como mucho +3 dB. Es el trabajo del ingeniero con el solista de cada obra;
el intérprete no puede compensar la diferencia de timbre entre motores.

### 9.3 Antes y después (las dos obras)

«Antes» es la cadena de la sección 6 (FluidSynth con su reverberación, todo junto); los MP3, en
`salida/<obra>/<obra>[.interpretado].antes.mp3`. «Después», la de esta sección.

| | LUFS | LRA | Pico | Cresta | Recortes |
|---|---|---|---|---|---|
| Tarantela, crudo, antes | −18,6 | 7,0 | −1,5 dBTP | 20,2 dB | 0 |
| Tarantela, crudo, después | −18,0 | 7,7 | −2,3 | 19,0 | 0 |
| **Tarantela, interpretado, antes** | **−21,1** | 10,4 | −1,5 | 22,8 | 0 |
| **Tarantela, interpretado, después** | **−17,9** | 11,0 | −1,7 | 19,8 | 0 |
| Humoresque, crudo, antes | −21,2 | 7,3 | −1,5 | 22,3 | 0 |
| Humoresque, crudo, después | −18,0 | 7,9 | −1,6 | 19,0 | 0 |
| Humoresque, interpretado, antes | −18,0 | 12,1 | −1,6 | 19,5 | 0 |
| Humoresque, interpretado, después | −18,0 | 11,2 | −1,5 | 19,4 | 0 |

- La cadena anterior se quedaba corta en sonoridad cuando un pico mandaba (−21 LUFS). La nueva da
  siempre −18, con el limitador quitando ≤ 0,7 dB.
- El LRA se conserva (±1 LU).

**Melodía de la cuerda − piano** (6.5; mediana y tercios suave / medio / fuerte), en el interpretado:

| | Antes | Sala + FluidSynth (fase A) | **Sala + SFZ (final)** |
|---|---|---|---|
| Tarantela (violín) | −1,8 (−0,5 / −2,6 / −2,8) | −2,3 sin el solista; +0,7 con él | **+3,7 (+3,8 / +3,5 / +3,9)** |
| Humoresque (violonchelo) | +5,6 (+6,6 / +7,5 / +4,3) | +5,0 | **+4,0 (+5,1 / +5,1 / +3,1)** |

El violín de la Tarantela, que antes quedaba bajo el piano, ahora queda delante; los tercios,
parejos.

**Brillo del p frente al f** (centroide de las notas de cuerda de ≥ 0,3 s; p con velocidad ≤ 70,
f ≥ 88; y a igual altura):

| | Antes: p / f | Antes: p/f a igual altura | Ahora: p / f | Ahora: p/f a igual altura |
|---|---|---|---|---|
| Humoresque (25 p, 31 f, 9 alturas comunes) | 687 / 878 Hz | 0,973 (−18 Hz) | **512 / 888 Hz** | **0,923 (−33 Hz)** |
| Tarantela (8 p, 31 f, 3 alturas comunes) | 1583 / 2076 Hz | 0,964 | 1185 / 1864 Hz | 0,999 |

- En la Humoresque, el p es ahora más oscuro que el f, como se buscaba. El filtro del SFZ da una
  diferencia modesta: el doble que antes.
- En la Tarantela hay pocas notas p para concluir. El violín 2 es, en todo, unos 400 Hz más oscuro.

**Tiempo y memoria**, por audio:

| | sfizz (cuerda) | FluidSynth (piano) | Mezcla y limitador | Total | Compilar una obra (crudo + interpretado, PDF incluido) |
|---|---|---|---|---|---|
| Antes | — | — | — | ~7 s, ~1,3 GB | — |
| Ahora | 1,3–2,7 s, 60–141 MiB | 6,3–7,3 s, 1248 MiB | 4,7–5,1 s | ~12 s, ~1,4 GB en el pico | 34–38 s |

La cuerda y el piano se renderizan a la vez.

### 9.4 Problemas y pendientes

- **Juicio de escucha pendiente.** Claude no oye: todo lo de arriba son medidas.
- **Timbre del violín 2 sin vibrato, más oscuro** (2,2 a 3 dB menos de energía sobre 2 kHz que el SF2). Si en
  la escucha le falta presencia, dos salidas: un realce suave (+2 dB a 3 kHz en `PerfilSfz.eq`) o el
  violín 1.
- **Valle en las transiciones de legato** (resuelto en el violín: §10.3) (2,5–6,5 dB en el violín, 4–7 en el violonchelo): es el
  fundido del propio SFZ. Si se oye «hipo», se puede alargar el solape del intérprete o bajar el
  `offset` del legato en una copia del SFZ.
- **Portamento** (resuelto con dos voces: §10.3)**:** durante el deslizamiento, la nota anterior (que se apaga con `off_by` en 1 s)
  también se desafina, porque el *pitch bend* es de canal. Con 80–180 ms y ≤ 2 por frase no debería
  notarse, pero hay que oírlo.
- **Salamander** (compensado: §10.3)**:** sus muestras traen 13,5 ms de silencio previo. El piano entra ~12 ms tarde
  respecto a la cuerda (sfizz, 0,2 ms). Está dentro del microtiempo del intérprete (2.5), pero no se
  compensa.
- **El SFZ del trémolo** da errores de lectura en sfizz. Son inofensivos: no se usa.
- **El equilibrio del solista sube la cuerda en el crudo** (+3 dB, el máximo, en las dos obras):
  el MIDI crudo no trae la dinámica del intérprete.
- **La licencia de la IR** (CC BY 4.0) es la de la ficha de OpenAIR: el `Read Me.txt` descargado no
  la trae.

## 10. Interpretación que sigue la forma y el carácter (medido, 15-12-2026)

Hasta aquí el intérprete (`herramientas/interpretar.py`) trataba igual todas las fronteras de frase y todas
las obras: un arco de tempo y un ritardando por frase, un respiro fijo y el mismo rubato en un rondó que en
una romanza. Medido en el Rondó brillante y la Tarantela, el resultado era un «frena en cada frase»: el final
de frase se alargaba lo mismo (+27–28 %) que el de sección (+32–38 %) y casi lo mismo que el final de la obra
(+37–45 %). Ahora la interpretación lee la forma (jerarquía de fronteras) y el carácter (perfil por sección).
El intérprete anterior se conserva como recurso en `herramientas/interpretar_anterior.py`: si el nuevo falla,
`compilar.py` lo usa y deja un aviso en el resumen de la interpretación.

### 10.1 Valores publicados de referencia

| Medida | Valor publicado | Fuente |
|---|---|---|
| Alargamiento de final de frase, por nivel | crece con el nivel de la frontera; frase +14 % (Mozart K. 331, Haydn) a +41 % (Chopin) | Todd 1985 ([pdf](https://continuum-hypothesis.com/music/todd.pdf)) |
| Último intervalo de frase | +14–57 % en versiones musicales (2–20 % en mecánicas); *Träumerei*, cadencia de sección +26 % | Penel y Drake 1998 ([pdf](https://continuum-hypothesis.com/music/ContentServer.pdf)) |
| Jerarquía de frase | 26–40 % de alargamiento por nivel; la estructura explica el 44 % de la varianza del tempo | Friberg 1995 ([pdf](https://www.diva-portal.org/smash/get/diva2:1246563/FULLTEXT01.pdf)) |
| Ritardando final | v(x) = [1 + (wᵠ − 1)x]^(1/q); tempo terminal 0,43 (0,32–0,51) en 12 rit. de Bach, q ≈ 2–3; dura ≥ 1,3 s | Friberg y Sundberg 1999 ([pdf](https://continuum-hypothesis.com/music/Does_music_performance_allude_to_locomotion_A_mode.pdf)) |
| Variabilidad del tempo (CV) | barroco 13 %, clásico 20 %, romántico 37 % (pianistas, ASAP); Chopin op. 10/3, 10–30 % | Yan 2026 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13468805/)); Repp 1998 ([pdf](https://continuum-hypothesis.com/music/repp1.pdf)) |
| Rango de velocidad (obra) | 47 (barroco) – 54 (clásico) | Yan 2026 |
| Vals vienés | 1.er tiempo 25–30 % del compás, 2.º 34–42 %; Filarmónica de Viena ≈ 1 : 1,37 : 1,28 | Bengtsson y Gabrielsson 1983 ([pdf](https://www.speech.kth.se/music/publications/kma/papers/kma39-ocr.pdf)); Yang 2022, *Musicologica Austriaca* (secundaria) |
| Adelanto de la melodía | ≈ 20 ms (Palmer 1989), 20–30 ms (Goebl 2001); asincronía media 17 ms (Timmers 2000) | — |
| Asincronía entre músicos | 30–50 ms (Rasch 1979) | — |

Los finales de nuestras obras rápidas son brillantes, no un rit. de coral: el tempo terminal se deja más alto
(0,60–0,62) que el 0,43 de Bach. Los CV publicados son de piano romántico solo; en danza rápida con piano
acompañante el pulso debe ser más firme, y el CV dentro de la frase baja a propósito.

### 10.2 Qué cambió en el intérprete

- **Jerarquía de fronteras.** Cada frase lleva un nivel: 1 frase, 2 período (CAP, CAI, PL o CF dentro de la
  sección), 3 sección (fin de una `[[secciones]]` del plan), 4 final de obra. Una sección que enlaza
  (`cadencia_final = "-"` sin cadencia conclusiva) es una frontera **elidida**: sin rit. ni respiro. Sin plan,
  las secciones salen de la segmentación por novedad de `analisis_forma.py` (frases de 4 compases, cada
  segunda de nivel 2). Las frases de más de 12 compases sin cadencia se parten en subfrases elididas.
  Hondura del rit. por nivel 5 / 10 / 17 % (escalada por el peso de la cadencia y el perfil); largo
  0,6 / 0,9 / 1,25 compases (mínimo 0,5 / 0,8 / 1,2 s); respiro 70 / 130 / 230 ms, con tope relativo al
  pulso (35 / 45 / 70 %). El rit. final sigue la curva de Friberg y Sundberg (q = 3, ≥ 1,3 s).
- **Perfil por sección** (`PerfilAgogico`, `perfil_de_seccion`): sale de `id`, `caracter_seccion`,
  `caracter` de la obra, la función y el tempo. Stretta > rapsódico (improvisado, cadenza, lassú) > cantabile
  (tempo relativo < 0,85 o palabra clave en tempo lento) > vals > danza (rondó, tarantela, giga, allegro…) >
  obra lírica > por tempo (≥ 120 danza, < 80 cantabile).

  | Perfil | arco (rubato de frase) | rit. interno | nivel mínimo del rit. | final (w) | dinámica |
  |---|---|---|---|---|---|
  | danza | 0,3 | 0,6 | 2 (la frase suelta solo respira) | 0,50 | 0,85 |
  | vals | 0,6 | 0,85 | 1 | 0,48 | 1,0 |
  | normal | 1,0 | 1,0 | 1 | 0,45 | 1,0 |
  | cantabile | 1,5 | 1,3 | 1 | 0,42 | 1,2 |
  | rapsódico | 2,0 | 1,6 | 1 | 0,42 | 1,2 |
  | stretta | 0 | 0,4 | 3 (solo el final) | 0,50 | 0,8 |
- **Vals:** en los compases de 3/4 de un perfil vals, pesos 0,955 / 1,03 / 1,015 del pulso (31,8 / 34,3 /
  33,8 %), dentro de lo publicado y más sutil que la Filarmónica; el acompañamiento apoya algo el 1.º.
- **Stretta con techo:** desde la primera sección stretta el tempo no pasa de +15 % sobre la referencia (la
  del plan o, si es mayor, la mediana de las secciones movidas anteriores: en la Csárdás el plan da un pulso
  medio con el lassú). En la Tarantela la partitura escribe ♩ = 252 y suena ♩ = 238; el rubato devuelto no
  puede saltarse el techo.
- **Clímax del plan:** empuje de +2 % dos compases antes, −5 % en la cima, recuperación en un compás, y un arco
  de +5 de velocidad; arco de sección (tensión del plan) de ±2 de velocidad.
- Opciones nuevas en `Opciones`: `jerarquia`, `perfiles`, `clima`, `vals`, `techo_stretta`; `rit_final = None`
  toma el del perfil.

### 10.3 Pendientes de sonido resueltos

- **Latencia del piano.** Las muestras del Salamander traen silencio previo: el piano entraba 10,6–14,4 ms
  tarde. `mezcla.Puesto.adelanto_ms` recorta 13 ms (`atrim`) a la pista de piano cuando suena con Salamander
  (`LATENCIA_SALAMANDER_MS`). Medido después: −2,3 … +1,9 ms.
- **Valle del legato (violín).** No viene del *release* de la nota anterior (solapes de 0,04 a 0,6 s no lo
  cambian) ni del `ampeg_attack` del grupo legato (0,2 → 0,04 s en una copia del SFZ: igual); es el fundido de
  la propia transición del SFZ. Se compensa en `sfz.preparar` con una envolvente de CC7 en cada nota que entra
  ligada (`VALLE_VIOLIN`, medida sobre 15 transiciones), con el CC7 de base en 72 y la ganancia de la pista
  subida lo mismo (40·log10(100/72)), para tener margen. En las corridas rápidas la nota no llega a salir del
  valle: un extra fijo según el intervalo (`EXTRA_CORRIDA_VIOLIN`). Medido:

  | | sin compensar | compensado |
  |---|---|---|
  | valle (mínimo bajo el nivel estable), mediana | 6,2 dB | 3,0 dB; perfil medio dentro de ±1,1 dB |
  | corrida ligada de notas de 0,12 s frente a nota larga | −11,6 dB | −4,4 dB |
  | corrida de notas de 0,25 s | −5,9 dB | −0,3 dB |

  El violonchelo no se compensa: su perfil medio no tiene valle (sube 2–4 dB).
- **Portamento por voces.** El *pitch bend* es de canal en sfizz: la nota que se apaga (off_by, 1 s) también
  se desafinaba. `sfz.partir_portamentos` reparte la línea en dos voces que se alternan en cada portamento:
  la llegada (y lo que la sigue) va a la otra voz con su bend; la nota de salida se apaga sin bend. Para que
  la llegada entre ligada, la voz nueva lleva una nota muda (velocidad 1) 60 ms antes: la llegada sube como
  una nota ligada (−3 dB a 148 ms) y no como una nota suelta. `compilar.py` renderiza las dos voces con sfizz
  en paralelo y las suma con ffmpeg; si algo falla, vuelve a una sola voz con un aviso. Rondó y Tarantela no
  tienen portamentos; las obras líricas, 4–8 (Romanza «En vela»: 7, render correcto).

### 10.4 Medidas antes y después

`herramientas/medir_interpretacion.py <ly> --midi <mid...> --mp3 <mp3...>`: por pulso, duración tocada / escrita;
alargamiento del último pulso de cada frontera frente a la mediana de su frase; correlación del log del tempo
con el nivel de frontera; CV del tempo (dentro de la frase: sin los dos pulsos antes de cada frontera), rango de
velocidad de la melodía por frase y sonoridad por frase (LU). Audio con `medir_sonido.py`.

| | Rondó antes | Rondó después | Tarantela antes | Tarantela después | publicado |
|---|---|---|---|---|---|
| alargamiento: frase | +27 % | +12 % | +28 % | +14 % | +14 % (clásico, Todd) |
| período | +49 % (n = 1) | 0 % (en la stretta) | +35 % | +27 % | — |
| sección | +38 % | +41 % | +32 % | +39 % | +26 % (Penel y Drake) a +41 % |
| final | +45 % | +60 % | +37 % | +60 % | +14–57 % (último intervalo) |
| ρ(nivel, alargamiento) | 0,50 | 0,84 | 0,46 | 0,73 | creciente (Todd, Friberg) |
| r(log tempo, nivel) | 0,69 | 0,63 | 0,56 | 0,58 | 44 % de varianza (r ≈ 0,66, Friberg) |
| tempo terminal del rit. final | 0,69 | 0,62 | 0,73 | 0,62 | 0,43 (0,32–0,51, Bach) |
| CV del tempo, total | 7,9 % | 7,2 % | 8,1 % | 8,1 % | 13–20 % (piano barroco–clásico) |
| CV dentro de la frase | 4,1 % | 3,6 % | 4,5 % | 3,5 % | — (danza: pulso firme) |
| CV de la sección cantabile | 9,1 % | 10,4 % | 9,1 % | 7,8 % | — |
| melodía: rango de velocidad por frase (P10–P90) | 16,5 | 17,5 | 23,4 | 23,1 | obra 47–54 |
| sonoridad por frase | 6,1 LU | 6,6 LU | 7,4 LU | 6,5 LU | — |
| duración del cuerpo | ×1,000 | ×1,000 | ×1,000 | ×1,007 (techo) | — |
| LUFS / LRA | −18,0 / 10,6 | −18,0 / 9,8 | −17,9 / 11,0 | −18,0 / 9,9 | — |

Lectura: la jerarquía ahora es monótona (frase < sección < final) y el final de frase en danza queda en el
+12–14 % que Todd mide en Mozart y Haydn, en vez del +27 % de antes; el final, en +60 %, en el borde alto de
Penel y Drake. La r global baja algo en el Rondó porque las fronteras de frase ya no frenan (es lo pedido:
pulso firme en la danza). El período del Rondó cae dentro de la Coda (stretta), que no frena hasta el final.
La LRA baja ~1 LU porque el valle del legato ya no hace huecos. El CV global sigue por debajo de lo publicado
para piano solo: con un piano que acompaña danza rápida es lo esperable, pero no está medido en repertorio
equivalente.

Audios (cadena actual, sala y SFZ): `salida/2026-12-14-rondo-brillante/rondo-brillante.interpretacion-antes.mp3`
y `…-despues.mp3`; `salida/2026-12-14-tarantela-en-mi/tarantela-en-mi.interpretacion-antes.mp3` y `…-despues.mp3`
(«antes»: intérprete anterior, sin compensar latencia ni valle).

### 10.5 Pendientes

- La escucha del usuario de los dos pares (antes y después).
- Medir la agógica de grabaciones reales del mismo carácter (tarantela, rondó brillante con piano) en vez de
  usar valores de piano solo.
- El vals y el perfil rapsódico solo están probados en pruebas sintéticas y en la clasificación de las obras;
  falta el Vals del último baile (no compilado aquí) y la Csárdás.
- La compensación del valle es del violín 2 de Sonatina; si se cambia de violín, hay que volver a medirla.

### 10.6 Ajuste con el Vals del último baile (v4)

Con el plan v4 del Vals (muchas secciones cortas que se abren a la siguiente) la jerarquía se rompía:
`medir_interpretacion.py` daba frase +1 %, sección +49 % (n = 10), final +24 %, ningún período y ρ = 0,49.
Tres causas y su arreglo:

- **Toda sección cerraba al nivel 3.** Ahora el nivel 3 es solo para la sección que acaba en cadencia
  conclusiva (CAP, CAI, PL, CF); la que acaba en semicadencia o cadencia rota (la puerta, la retransición) es
  de nivel 2, como un período; y la que el plan dice que enlaza («sin frenazo», «attacca», «enlaza»… en la
  función o la dinámica) queda elidida.
- **El final se medía contra una partitura que ya frena** (♩ = 132, 120, 104) y el intérprete solo ponía el
  35 % de su rit. Ahora pone lo que falte hasta su tempo terminal (algo menos hondo: el compositor ya escribió
  la forma), con ese 35 % como mínimo. Y una sección final corta (≤ 4 compases, la tónica tenida) tras una
  frontera abierta forma una sola frase con la anterior: sin respiro ni vuelta al pulso antes del final.
- **Respiros:** el vals respira en todas las fronteras, con un factor de 0,6 (antes 0,9 y solo desde el
  período). La danza baja de 0,8 a 0,7.

`medir_interpretacion.py` da ahora, además, el alargamiento **que suena** (segundos tocados por negra, con los
rit. escritos), que es lo que miden Todd y Penel y Drake.

| | Vals v4 antes | Vals v4 después | Rondó | Tarantela | publicado |
|---|---|---|---|---|---|
| frase | +1 % (n = 3) | +10 % | +10 % | +13 % | +14 % (Todd) |
| período | — (n = 0) | +20 % (n = 5) | +18 % | +21 % | — |
| sección | +49 % (n = 10) | +35 % (n = 3) | +38 % | +39 % | +26–41 % |
| final (del intérprete / el que suena) | +24 % / +35 % | +45 % / +72 % | +60 % | +60 % | +14–57 % |
| ρ(nivel, alargamiento) | 0,49 | 0,95 | 0,71 | 0,80 | creciente |
| tempo terminal que suena | 0,68 | 0,57 | 0,63 | 0,62 | 0,43 (0,32–0,51) |
| CV del tempo | 10,0 % | 6,2 % | 5,9 % | 7,1 % | — |

El final del Vals suena +72 % porque se apaga en pp sobre una tónica tenida; está por encima del +57 % de Penel
y Drake, pero su tempo terminal (0,57) queda cerca del rango de Friberg y Sundberg. En el Rondó, la ρ baja de
0,84 a 0,71 porque sus secciones en semicadencia pasan a período, pero las medianas siguen siendo crecientes y
todas quedan en el rango publicado. Los MP3 «después» del Rondó y la Tarantela están rehechos con este ajuste.
