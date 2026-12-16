# vals con music.build: proceso

Encargo: Vals (Tempo di valse) para violín y piano, la menor, 3/4, ♩ = 144, 40–48 c., A (16) – B (16, do mayor) – A′.
Resultado: **«Vals (music.build)», 48 compases**: A (16, la menor) + B (16, do mayor) + A′ (16, la menor: reexposición
a dos octavas, cadencia rota, cadencia perfecta y coda de 4 compases).

## Ficheros

| Fichero | Qué es |
|---|---|
| `mbd-vals.ly` | Convertido a nuestro formato (`notas_a_ly.py`, plantilla violin-piano) |
| `componer_vals_examen.py` (+ `comun.py`) | Script de composición (se ejecuta desde `tools/externos/music.build-salida/examen/vals/`) |
| `llamadas.txt` | Registro legible de las 126 llamadas, con respuestas y ms |
| `session.jsonl` | Registro de sesión de music.build (servidor limpio para esta obra; dos líneas por llamada) |
| `mbd_vals.ly`, `.mid`, `.musicxml`, `.pdf` | Lo que exporta music.build (.ly y .mid de la respuesta base64 de `export.all`) |
| `notas.json` | Notas cuantizadas (`query.voice` → `musicbuild_a_notas.py`) con las dinámicas añadidas |

No reutilicé el vals de prueba del analista: tema, plan armónico, forma y acompañamiento son nuevos.

## Herramientas de music.build usadas (126 llamadas, 2,5 s de servidor)

`score.set_metadata`, `instrument.info`, `harmony.set_key` / `harmony.set_bars` / `harmony.chord_progression`,
**`harmony.comp` («quarter_stabs», octava 3)** y **`harmony.harmonize`** (acompañamiento de A),
**`voice.set_bar` ×19** (retoque de lo generado), `voice.create`, **`motif.save` ×2, `voice.from_motif` ×2**
(el tema igual y una 8.ª arriba), **`voice.concat` ×5**, **`harmony.diatonic_transpose`** (terceras del piano en B),
**`transform.transpose`** (P8 abajo), `voice.append`, `harmony.suggest_harmony`, `voice.measure_count`,
`rules.check` por sección y al final, `form.create_section` ×3, `form.build`, `score.assign_instrument`,
`voice.set_dynamics`, `voice.add_expression_curve` ×4, `score.set_tempo_change` (rit. final 144 → 112),
`rules.check_range`, `score.describe`, `form.describe`, `export.all`, `export.musicxml`.

## Qué generó el sistema y qué escribí yo

- **A, mano derecha**: la generó `harmony.comp` (silencio en el 1.er tiempo y acorde en el 2.º y el 3.º, a partir del
  cifrado de `set_bars`). El generador pone cada acorde en estado fundamental sin enlazarlo con el anterior (do mayor
  en do3–mi3–sol3, mi7 saltando a mi3–sol♯3–si3–re4…); rehíce con `voice.set_bar` 11 de los 16 compases para
  enlazar por grado conjunto (la–do–mi → sol♯–si–re–mi → sol–si–re–fa → sol–do–mi → la–do–fa…). Los otros 5
  compases quedan como los generó.
- **A, bajo**: lo generó `harmony.harmonize` (una fundamental por compás, blanca con puntillo). Con `voice.set_bar`
  cambié 8 compases: bajada cromática la–sol♯–sol (Am – E7/G♯ – G7), notas de paso en el 3.er tiempo
  (do–la, mi–sol♯, do–do♯→re), el 6/4 cadencial y el final.
- **Violín**: escrito a mano (tema de 4 compases con apoyaturas y secuencia, continuación, cadencia). El tema se guarda
  con `motif.save` y la frase 9–12 es su repetición por `voice.concat`. En A′ el tema vuelve con `voice.from_motif`
  una 8.ª arriba (mi6–la6, la cima de la obra) y el piano lo dobla en su altura (`voice.from_motif` sin transformar).
- **B**: ritmo nuevo (breve–larga, acento en el 2.º tiempo), violín más grave; la vuelta de la frase (cc. 25–28) la
  dobla el piano una 3.ª abajo con `harmony.diatonic_transpose` (−2 grados en do mayor: funciona porque la frase es
  diatónica); hemiolia en cc. 29–30 sobre F – Fm (subdominante menor). La m.i. de B (bajo y acordes, «oom-pah-pah»)
  y los acordes sueltos de la m.d. en cc. 29–31, escritos a mano.
- **A′**: cc. 37–40 del piano, el violín de cc. 37–40 una 8.ª abajo con `transform.transpose`; el resto del piano y
  la coda (el piano recuerda el tema en voz baja), a mano.
- Dinámicas: `voice.set_dynamics` fija por voz + curvas CC 11 en el MIDI; en `notas.json` las traduje a marcas
  (mf; f en la cima de A, c. 13; p dolce en B; f en la reexposición; p y pp en la coda).

## Comprobaciones

- `voice.measure_count` antes de cada sección; `rules.check`: **sin infracciones** en cada sección y en la obra entera.
- `rules.check_range` (violín): 3 avisos de «registro extremo» (la6, sol♯6, sol6: la reexposición una 8.ª arriba,
  cc. 33–35). Los dejé: es la cima y está dentro de la tesitura escrita.
- `harmony.suggest_harmony`: en A propone Bdim y Em donde hay E7 (usa la menor natural y no ve sol♯); en B sí
  coincide en lo grueso (C, Dm, Em). No lo seguí.
- `python herramientas/partitura_texto.py mbd-vals.ly`: compila; **48 compases** (margen 40–48).

## Tiempo

Unos 25 min de composición y depuración; el servidor, 2,5 s para las 126 llamadas.

## Problemas

- Los generadores dan exactamente el «oom-pah» de estado fundamental: usarlos exige retocar casi todos los compases
  con `voice.set_bar` (11 de 16 en la m.d., 8 de 16 en el bajo).
- `diatonic_transpose` solo sirve en la parte diatónica (en la menor fallaría con sol♯); `suggest_harmony` no conoce
  la dominante mayor del menor.
- `set_bars` no admite inversiones: el cifrado de su .ly no refleja E7/G♯ ni el 6/4 cadencial; su .ly además rompe
  la línea de cifrados en 3/4 (duración de redonda) y no lleva llave de piano ni dinámicas.
- La ligadura de la hemiolia (`G5/q~tie` entre cc. 29–30) llega bien al .ly convertido; las articulaciones, no.
