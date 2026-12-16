# Instalación y uso

Se ha desarrollado y probado en **Windows 10 con Python 3.12 y LilyPond 2.24.4**. El núcleo (compilar y analizar)
solo usa la biblioteca estándar y busca los programas en el PATH, así que debería funcionar igual en Linux y macOS;
la cadena de sonido de calidad tiene partes que hoy solo funcionan en Windows (§5).

Hay cuatro niveles; cada uno añade algo al anterior:

| Nivel | Para qué | Qué necesita |
|---|---|---|
| 1. Partitura y análisis | PDF, PNG, MIDI, analizador, validar el plan | Python 3.11+ y LilyPond 2.24 |
| 2. Evaluadores | evaluador de banda, escala de juicios, examen | + `pip install -r requirements.txt` |
| 3. Audio básico | MP3 con un SoundFont general | + ffmpeg, FluidSynth y GeneralUser GS |
| 4. Sonido de calidad | piano Salamander, cuerda en SFZ, sala por convolución | + las descargas de §4 |

Para **componer** hace falta además [Claude Code](https://claude.com/claude-code) (§6).

## 1. Partitura y análisis

```powershell
winget install Python.Python.3.12
winget install --id LilyPond.LilyPond -e
git clone <url-del-repositorio> musica
cd musica
```

En Linux: `sudo apt install python3 lilypond`; en macOS: `brew install python lilypond`. LilyPond se busca en el
PATH y, en Windows, también donde lo deja winget.

Comprobar que funciona, con una obra del repositorio:

```powershell
python build.py obras/2026-12-16-minueto-en-re/minueto-en-re.ly --sin-audio --png
python herramientas/analizar.py obras/2026-12-16-minueto-en-re/minueto-en-re.ly --plan obras/2026-12-16-minueto-en-re/plan.toml
python herramientas/partitura_texto.py obras/2026-12-16-minueto-en-re/minueto-en-re.ly --plan obras/2026-12-16-minueto-en-re/plan.toml
```

La salida va a `salida/<obra>/` (fuera de git). `analizar.py` también reescribe el `informe-analisis.md` de la obra:
si solo estás probando, `git restore` lo deja como estaba.

## 2. Evaluadores

```powershell
python -m pip install -r requirements.txt     # numpy, scipy, psutil
python herramientas/evaluador.py obras/2026-12-16-minueto-en-re/minueto-en-re.ly --plan obras/2026-12-16-minueto-en-re/plan.toml
```

## 3. Audio básico

1. **ffmpeg**: `winget install Gyan.FFmpeg` (Linux: `apt install ffmpeg`; macOS: `brew install ffmpeg`).
2. **FluidSynth 2.x**: en Windows, el zip `fluidsynth-v2.6.4-win10-x64-cpp11.zip` de las
   [releases de FluidSynth](https://github.com/FluidSynth/fluidsynth/releases), descomprimido en `tools/fluidsynth/`.
   En Linux y macOS, del gestor de paquetes (se busca en el PATH).
3. **GeneralUser GS**: `GeneralUser-GS.sf2` del repositorio
   [mrbumpy409/GeneralUser-GS](https://github.com/mrbumpy409/GeneralUser-GS), en `tools/soundfonts/`.

```powershell
python build.py obras/2026-12-16-minueto-en-re/minueto-en-re.ly --sin-sala
```

Sin el SoundFont, `build.py` hace el PDF y el MIDI y avisa de que no hay audio.

## 4. Sonido de calidad (opcional)

Cada pieza que falta se sustituye por la anterior con un aviso; ninguna es imprescindible. `tools/` no se versiona.

| Pieza | Descarga | Dónde |
|---|---|---|
| Piano | `SalamanderGrandPiano.sf2` (1,27 GB, CC BY 3.0), de [FreePats](https://freepats.zenvoid.org/Piano/SalamanderGrandPiano/) (`SalamanderGrandPiano-SF2-V3+20200602.tar.xz`) | `tools/soundfonts/` |
| Cuerda (SF2) | `SonatinaSymphonicOrchestra.sf2` (495 MB, CC Sampling Plus 1.0), del zip `Sonatina_Symphonic_Orchestra_SF2.zip` de ftp.osuosl.org (MuseScore) | `tools/soundfonts/` |
| Sala | `rir_jack_lyons_lp2_96k.wav` (CC BY 4.0) de [OpenAIR](https://webfiles.york.ac.uk/OPENAIR/IRs/) (Jack Lyons Concert Hall), y luego `python -I herramientas/mezcla.py preparar-ir` | `tools/descargas/ir/` → `tools/ir/` |
| Cuerda (SFZ) | sfizz 1.2.3 (`sfizz-1.2.3-win64.zip`, de [sfztools/sfizz](https://github.com/sfztools/sfizz/releases)): `sfizz_render.exe` y `sfizz.dll` | `tools/sfizz/` |
| Muestras SFZ | Sonatina 4.0, solo la cuerda solista (~345 MB): ver abajo | `tools/sso/` |
| Cuerda con SWAM | SWAM Violin 3 y Cello 3 (Audio Modeling, **de pago**), más un venv con `pedalboard==0.9.26` y `mido` | `C:\Program Files\Common Files\VST3\SWAM\Strings`, `tools/vst/venv` |

```powershell
git clone --depth 1 --branch v4.0 --filter=blob:none --sparse https://github.com/peastman/sso.git tools/sso
```

El `sparse-checkout` exacto de Sonatina está en
[investigacion/interpretacion-y-sonido.md](investigacion/interpretacion-y-sonido.md) (§8.2). Para medir el audio con
Meta Audiobox Aesthetics (opcional), ver la sección «Entorno» de [CLAUDE.md](../CLAUDE.md).

Con todo instalado, `python build.py <obra>.ly --png` da el MP3 «crudo» y el interpretado. Opciones para comparar o
ir más deprisa: `--sin-audio`, `--sin-sala`, `--sin-sfz`, `--sin-swam`. Con SWAM, una obra tarda 1–3 minutos; sin
él, unos 35 segundos. Las licencias de sonido piden atribución: [creditos-sonido.md](creditos-sonido.md).

## 5. Limitaciones conocidas

- **sfizz y SWAM** se buscan con rutas de Windows: en Linux y macOS la cuerda suena con Sonatina SF2.
- **El corpus de obras reales no se incluye** (las ediciones completas pesan ~86 MB y algunas no se pueden
  redistribuir). Los `.ly` de `repertorio/corpus/` son envoltorios que leen `repertorio/fuentes/`. Se descarga con
  los scripts de `repertorio/corpus/` (`tuberia.py`, `mutopia.py`, `preparar_fuentes.py`); algunas fuentes antiguas
  se trajeron a mano y no tienen todavía un script. Lo que no necesita el corpus funciona igual: los perfiles
  calibrados ya están en `repertorio/perfiles/`.
- **Los jueces externos** (G1 con Gemini por Antigravity, el juez de audio) necesitan sus propias herramientas y
  cuentas, y `taskkill` (Windows). Sin ellos, la skill usa el crítico de Claude.
- Los documentos de `docs/investigacion/` son el cuaderno de trabajo: algunos scripts de ahí dependen de datos o
  rutas que no están en el repositorio (`<repo>` y `<scratchpad>` marcan dónde había rutas locales).

## 6. Usar el compositor

1. Instala [Claude Code](https://claude.com/claude-code) y ábrelo en la carpeta del repositorio. Lee `CLAUDE.md`
   (el contexto del proyecto) y tiene la skill `compositor` y el subagente `critico-musical` en `.claude/`.
2. Pídelo en lenguaje natural, por ejemplo: «Compón un nocturno para violonchelo y piano, en modo autónomo».
3. La skill crea `obras/<fecha>-<nombre>/` y va fase a fase (F0–F11): encargo, investigación, plan, dúo, temas,
   particella, escritura, verificación, crítica y entrega. En modo colaborativo se para tres veces a preguntarte
   (concepto, tema y borrador); en modo autónomo decide con los evaluadores y deja el motivo escrito.
4. Cuenta con tiempo: el método escribe varios candidatos y versiones y los juzga a ciegas, así que una obra breve
   lleva horas de trabajo del agente, no minutos.

Comandos sueltos útiles (todos en [CLAUDE.md](../CLAUDE.md), sección «Comandos»):

```powershell
python herramientas/nueva_obra.py <slug> --plantilla violonchelo-piano --titulo "..."
python herramientas/validar_plan.py obras/<carpeta>/plan.toml
python -m herramientas.escala_bt frente <id1> <id2> --nivel obra --estricto
python -m herramientas.examen estado
```

## 7. Pruebas

Hay 20 suites en `herramientas/pruebas/`; se ejecutan con `python -m herramientas.pruebas.<suite>`.

| Necesitan | Suites |
|---|---|
| Solo el nivel 1 | `test_validar_plan`, `test_analizar`, `test_analisis_escritura`, `test_interpretar`, `test_soundfonts`, `test_mezcla`, `test_sfz`, `test_esquemas`, `test_expectativa`, `test_repeticion`, `test_superficie` |
| El nivel 2 (numpy) | `test_canon`, `test_escala`, `test_evaluador`, `test_examen`, `test_banco_flip_stay` |
| El corpus descargado | `test_idiolecto`, `test_cuaderno` |
| Sus herramientas (si faltan, se saltan) | `test_audiobox`, `test_cuerda_swam`, `test_mezcla` y `test_sfz` en su parte de audio |

`test_superficie` y el registro de juicios usan `git`: hace falta un clon, no un zip.
