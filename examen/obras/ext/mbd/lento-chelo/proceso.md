# lento-chelo con music.build: proceso

Encargo: Lento cantabile para violonchelo y piano, re menor, 6/8, ♩. = 50, 36–44 c., A (16) – B (12, relativa) – A′.
Resultado: **«Romanza (music.build)», 42 compases**: introducción del piano (2) + A (16, re menor) + B (12, fa mayor) +
A′ (12, re menor, variado y con coda breve).

## Ficheros

| Fichero | Qué es |
|---|---|
| `mbd-lento-chelo.ly` | Convertido a nuestro formato (`notas_a_ly.py`, plantilla violonchelo-piano) |
| `componer_lento.py` (+ `comun.py`) | Script de composición: todas las llamadas MCP (se ejecuta desde `tools/externos/music.build-salida/examen/lento-chelo/`) |
| `llamadas.txt` | Registro legible: cada llamada, argumentos, respuesta del servidor y ms |
| `session.jsonl` | Registro de sesión de music.build (servidor arrancado limpio para esta obra; dos líneas por llamada, defecto conocido) |
| `mbd_lento_chelo.ly`, `.mid`, `.musicxml`, `.pdf` | Lo que exporta music.build (.ly y .mid sacados de la respuesta base64 de `export.all`; el PDF, de su carpeta `generated_tracks/8_mbd_lento_chelo/`) |
| `notas.json` | Notas cuantizadas leídas con `query.voice` (`musicbuild_a_notas.py`), con `"unidad": "4."` y las dinámicas añadidas |

## Herramientas de music.build usadas (99 llamadas, 2,1 s de servidor)

`score.clear`, `score.set_metadata` (tempo 75 a la negra = ♩. 50: el servidor cuenta siempre a la negra),
`instrument.info` (violonchelo, piano), `harmony.set_key` y `harmony.set_bars` por sección (re menor / fa mayor /
re menor; un acorde por compás), `voice.create` / `voice.append`, **`motif.save` + `voice.from_motif` (transpose)
+ `voice.slice` + `voice.concat`**, `harmony.suggest_harmony` (como contraste del plan), `voice.measure_count`,
`rules.check` tras cada sección y al final, `form.create_section` ×4, `form.describe`, `form.build`,
`score.assign_instrument`, `voice.set_dynamics`, `voice.add_expression_curve` ×5 (arcos de CC 11),
`score.set_tempo_change` (rit. final 75 → 60), `rules.check_range` (violonchelo y piano), `score.describe`,
`export.all`, `export.musicxml`.

## Qué generó el sistema y qué escribí yo (con sus herramientas de notas)

- **Escrito a mano** (lenguaje de notas en `voice.create`/`append`): el tema (A, cc. 1–4), la continuación de A
  (cc. 7–16), la melodía de B, el contracanto del violonchelo y el final de A′, y todo el piano (arpegios de la mano
  izquierda, ecos y halo de la derecha, balanceo de barcarola en A′).
- **Derivado con sus transformaciones**:
  - A, cc. 5–6: el tema una 4.ª justa arriba (`voice.from_motif` transpose P4 + `voice.slice`): re–si♭–la | sol–fa–mi♭–re;
  - A′, cc. 1–4: el tema pasa al piano una octava arriba (`voice.from_motif` transpose P8) mientras el violonchelo
    contrapuntea en décimas.
- **Generadores de acompañamiento** (`harmony.walking_bass`, `harmony.comp`, `harmony.harmonize`): probados en 6/8
  antes de componer (`walking_bass` da fundamental–5.ª en negras con puntillo; `comp` da el mismo acorde en estado
  fundamental en cada pulso o «r/dq + díada»). No los usé en esta obra: no hay en ellos un arpegio de nocturno ni
  enlace de voces, y su resultado habría que reescribirlo entero.
- Dinámicas: `voice.set_dynamics` (fija por voz) y curvas CC 11 en el MIDI; en `notas.json` las traduje a marcas
  (mp, mf en la cima de A, p/mp en B, f en la cima de A′ c. 36, p y pp al final), porque el conversor no lee CC.

## Comprobaciones

- `voice.measure_count` antes de cada `form.create_section` (todas las voces con los compases de la sección).
- `rules.check`: 0 errores. Respondí a sus avisos: dos saltos de más de 19 semitonos en la m.i. (A, cc. 14–15) y un
  tritono en el violonchelo (A′ c. 7, sol–do♯) los cambié; el final dice **0 avisos y 20 sugerencias**, todas en la
  m.i. (tritonos dentro de los arpegios de A7 y Em7♭5, y saltos de más de una octava al cambiar de bajo), propios del
  arpegio; los dejé.
- `rules.check_range`: el violonchelo da 8 avisos de «registro extremo» por re5–fa5 (la cima es fa5, c. 36); la m.i.
  del piano, 36 avisos por re2/si♭1/la1/sol1 (su modelo marca como extremo cualquier nota bajo mi2). Sin errores.
- `harmony.suggest_harmony` frente al plan: confunde la dominante (propone Edim/Am donde hay A7, porque usa la menor
  natural) y es un cifrado por compás; no lo seguí.
- `python herramientas/partitura_texto.py mbd-lento-chelo.ly`: compila; **42 compases** (margen 36–44).

## Tiempo

Unos 25 min de composición y depuración (dentro de ~75 min para los tres encargos, lectura de la guía incluida);
el servidor tarda 2,1 s en las 99 llamadas.

## Problemas

- El tempo de music.build es siempre a la negra (`\tempo 4 = 75` en su .ly); el ♩. = 50 se recupera en la
  conversión (`"unidad": "4."`).
- Su .ly: violonchelo en clave de sol (defecto conocido), cifrados con duración de redonda en 6/8 (fallan las
  comprobaciones de compás), sin llave de piano ni dinámicas; por eso el entregable es el convertido.
- `set_bars` no admite inversiones (`Dm/F`) ni `m6`: el plan armónico declarado es de un acorde por compás en
  estado fundamental; las inversiones y los cambios a mitad de compás solo están en las notas.
- `diatonic_transpose` es inservible en menor con sensible (do♯ «no está en la escala»): la secuencia se hizo con
  transposición cromática a la 4.ª justa.
- Las articulaciones y el pedal no llegan a nuestro .ly (el conversor no los lee).
