# rapido-brillante con music.build: proceso

Encargo: Allegro brillante para violín y piano, la mayor, 2/4, ♩ = 132, 40–48 c.; primera página de un rondó:
estribillo (16) – copla (16, mi mayor o fa♯ menor) – estribillo (16) que cierra en la tónica.
Resultado: **«Rondó (music.build)», 48 compases**: estribillo (16, la mayor) + copla (16, mi mayor) + estribillo
(16, la mayor: 12 compases recuperados del motivo guardado y 4 de cadencia nueva con la cima, la6, y acorde triple).

## Ficheros

| Fichero | Qué es |
|---|---|
| `mbd-rapido-brillante.ly` | Convertido a nuestro formato (`notas_a_ly.py`, plantilla violin-piano) |
| `componer_rondo.py` (+ `comun.py`) | Script de composición (se ejecuta desde `tools/externos/music.build-salida/examen/rapido-brillante/`) |
| `llamadas.txt` | Registro legible de las 87 llamadas, con respuestas y ms |
| `session.jsonl` | Registro de sesión de music.build (servidor limpio para esta obra; dos líneas por llamada) |
| `mbd_rapido_brillante.ly`, `.mid`, `.musicxml`, `.pdf` | Lo que exporta music.build (.ly y .mid de la respuesta base64 de `export.all`) |
| `notas.json` | Notas cuantizadas (`query.voice` → `musicbuild_a_notas.py`) con las dinámicas añadidas |

## Herramientas de music.build usadas (87 llamadas, 2,4 s de servidor)

`score.set_metadata`, `instrument.info`, `harmony.set_key` / `harmony.set_bars` por sección, `voice.create`,
articulaciones en línea (`~stac`, `~acc`, `~ten`, `~trill`), **`motif.save` ×3 + `voice.from_motif` ×3 +
`voice.trim` ×3** (vuelta del estribillo), `voice.append`, **`harmony.walking_bass`** (aproximación diatónica) y
**`harmony.comp` («eighth_pump», octava 3)** en la copla, **`voice.replace_range` ×2** y **`voice.set_bar` ×2** (retoque
de lo generado), `harmony.suggest_harmony`, `voice.measure_count`, `rules.check` por sección y al final,
`form.create_section` ×3, `form.build`, `score.assign_instrument`, `voice.set_dynamics`,
`voice.add_expression_curve` ×3, `score.set_tempo_change` (allargando en los 2 últimos compases), `rules.check_range`,
`score.describe`, `form.describe`, `export.all`, `export.musicxml`.

## Qué generó el sistema y qué escribí yo

- **Estribillo**: violín escrito a mano: arpegio que cruza las cuerdas en *staccato*, nota larga con grupeto en
  semicorcheas, el arpegio al revés, escala, semicadencia; la frase de 4 compases vuelve en cc. 9–12 (la misma cadena
  de notas reutilizada en el script); cadencia con trino (el trino no llega a nuestro .ly: el conversor descarta los
  adornos). Piano escrito a mano: bajo Alberti en corcheas con línea (la–do♯–si–sol♯ | la–fa♯–mi) y acordes
  picados en el pulso en la m.d., con un enlace en semicorcheas al final de la primera frase.
- **Copla (mi mayor)**: violín a mano: canto *tenuto* en la cuerda de la (cc. 17–24) y bariolaje en semicorcheas
  (cc. 25–30), escala con re natural que convierte mi en dominante de la (c. 31) y arpegio de E7 hacia el estribillo.
  El acompañamiento de los 16 compases lo **generaron `harmony.walking_bass` y `harmony.comp` («eighth_pump»)**; dejé
  lo generado bajo el bariolaje (cc. 25–30: bajo fundamental + aproximación y cuatro corcheas de acorde en estado
  fundamental), cambié dos compases del bajo generado (c. 31: ponía re♯ contra el re natural del violín; c. 32: mi–mi
  repetido) con `voice.set_bar`, y sustituí los 8 primeros con `voice.replace_range` por un acompañamiento a
  contratiempo con el bajo en blancas (B7/A → E/G♯, etc.), para que el canto contraste con el estribillo.
- **Vuelta del estribillo**: las tres voces salen de los motivos guardados (`voice.from_motif` + `voice.trim` a 12
  compases); los 4 últimos son nuevos (a mano): arpegio a fa♯6, cascada, escala hasta sol♯6 y la6 con acorde triple
  final (mi4–do♯5–la5) y el piano en octavas.
- Dinámicas: `voice.set_dynamics` + curvas CC 11 en el MIDI; en `notas.json`: f en el estribillo, p en el canto de la
  copla, mf → f en el bariolaje, f en la vuelta y ff en los 4 compases finales.

## Comprobaciones

- `voice.measure_count` antes de cada sección; `rules.check`: 0 errores ni avisos; **12 sugerencias** (tritonos en el
  Alberti de E7 —sol♯–re— y en el bariolaje sobre F♯7, y un salto de 17 semitonos del bajo); son propios de la
  figuración y los dejé.
- `rules.check_range` (violín): 2 avisos de «registro extremo» (sol♯6 y la6, la cima final, cc. 47–48).
- `harmony.suggest_harmony`: coincide en lo grueso en la copla; en el estribillo, cifra por compás sin dominantes
  con 7.ª. No lo seguí.
- `python herramientas/partitura_texto.py mbd-rapido-brillante.ly`: compila; **48 compases** (margen 40–48).

## Tiempo

Unos 20 min de composición y depuración; el servidor, 2,4 s para las 87 llamadas.

## Problemas

- El generador de bajo no sabe que el compás 15 de la copla es E7 «hacia la mayor»: pone re♯ (escala de mi mayor),
  que choca con el re natural del violín; `rules.check` no lo detecta (no compara voces entre sí).
- El «eighth_pump» repite cuatro veces el mismo acorde en estado fundamental, sin conducción de voces; aceptable
  bajo el bariolaje, no en el canto.
- Trino, *staccato*, acentos y *tenuto* se pierden al pasar a nuestro .ly (el conversor no lee articulaciones ni
  adornos); sí suenan en el MIDI de music.build.
- Su .ly: cifrados con duración de redonda en 2/4 (fallan las comprobaciones de compás), sin llave de piano ni
  dinámicas.
