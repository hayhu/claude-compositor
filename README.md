# Claude como compositor

> [English version](README.en.md)

**Un sistema en el que una IA compone música clásica para violín, violonchelo y piano escribiendo la partitura, y
un conjunto de herramientas, subagentes y jueces comprueba si lo que escribe es bueno, porque la IA no oye.**

Construido el fin de semana del 19 y 20 de diciembre de 2026 con [Claude Code](https://claude.com/claude-code): 272
commits, 67 herramientas en Python (~36 000 líneas), 128 reglas de oficio calibradas con obras reales, 76 análisis de
partituras de maestros y 14 obras terminadas.

▶️ **[Vídeo de presentación (48 s)](https://hayhu.github.io/claude-compositor/#video)** · 🎧 **[Escuchar los ejemplos](https://hayhu.github.io/claude-compositor/)** ([audios y partituras](ejemplos/README.md)) · 📐 **[Cómo funciona](docs/COMO-FUNCIONA.md)** ·
🛠️ **[Instalación](docs/INSTALACION.md)** · 🔬 **[Resultados y pruebas](docs/RESULTADOS.md)**

![Primera página de «Mar en calma», romanza para violín y piano (método m30)](ejemplos/07-mar-en-calma.png)

<details>
<summary><b>In English</b></summary>

**Claude as a composer.** A system in which an LLM (Claude) composes classical chamber music for violin, cello and
piano by *writing the score* in LilyPond, not by generating audio. Built over one weekend (19–20 December 2026) with Claude Code: 272 commits,
67 Python tools (~36,000 lines), 128 craft rules calibrated against real works, 76 analyses of masterworks and 14
finished pieces.

- **The harness supplies craft and verification; the model supplies ideas.** A 12-phase workflow (brief → concept →
  form → melody-bass duet → theme → texture → writing → critique), each phase with a written artifact and a gate; an
  analyzer for harmony, voice leading and form; an independent critic subagent; blind judges.
- **The hard part was measuring, because the model cannot hear.** Every piece is compared blind, in both orders,
  against real works of the same character, and ranked on a Bradley–Terry scale with confidence intervals. We learned
  to distrust judges: a Claude judge shared the Claude composer's taste (its rankings ran opposite to an external
  Gemini judge, ρ = −0.94), and another model passed the easy test but picked "option A" in 24 of 25 close pairs.
  Every judge now passes a bank of known-answer changes first, and a fixed six-brief exam acts as a regression test
  for the method.
- **Results, honestly:** on two slow briefs the distance to the masters went from −3.2 to −1.4 and from −3.1 to −1.1
  (0 = master level) over six versions of the method. Not at the masters' level yet, and the repo says so with data.

Everything is open: code, scores, audio and the research notebook (in Spanish). Full English README:
[README.en.md](README.en.md) · Listen:
[ejemplos/](ejemplos/README.md) · Design: [docs/COMO-FUNCIONA.md](docs/COMO-FUNCIONA.md) · Setup:
[docs/INSTALACION.md](docs/INSTALACION.md).

</details>

## Qué es y qué no es

- **Es** un *harness* alrededor de un modelo de lenguaje: Claude escribe partituras en
  [LilyPond](https://lilypond.org) siguiendo un flujo de 12 fases, con un plan validado antes de escribir una sola
  nota, un analizador que mide armonía, conducción de voces y forma, un crítico independiente y jueces a ciegas que
  comparan cada obra con obras reales del mismo carácter.
- **No es** un modelo de audio ni un modelo entrenado para música. Todo el audio sale de la partitura: MIDI
  interpretado por reglas y sintetizado con instrumentos virtuales en una sala real.
- **No pretende** haber alcanzado a los maestros. Mide la distancia y la cuenta: en la escala de los jueces
  externos, nuestras obras siguen por debajo de las reales del mismo carácter, aunque la distancia se ha acortado
  ([Resultados](docs/RESULTADOS.md)).

## La idea en un dibujo

```mermaid
flowchart LR
    E[Encargo] --> P["Plan<br/>forma · bajo · armonía"]
    P -->|validado| L["Partitura<br/>LilyPond"]
    L --> A[Analizador]
    A -->|errores| L
    L --> C[Crítico independiente]
    C --> L
    L --> J["Jueces a ciegas<br/>frente a obras reales"]
    J --> X[("Escala<br/>Bradley–Terry")]
    L --> S["PDF · MIDI · MP3"]
```

El modelo pone la creatividad; el *harness* pone el oficio y la verificación:

| Pieza del *harness* | Dónde | Para qué |
|---|---|---|
| Skill orquestadora | [.claude/skills/compositor/SKILL.md](.claude/skills/compositor/SKILL.md) | Las 12 fases (F0–F11), cada una con su artefacto y su compuerta |
| Base de conocimiento | [.claude/skills/compositor/references/](.claude/skills/compositor/references/) | El canon de reglas (`reglas.toml`), lecturas de obras reales, técnicas de ~70 compositores |
| Herramientas | [herramientas/](herramientas/) | Compilar, analizar, validar el plan, interpretar, sonido, jueces, escala |
| Subagentes | [.claude/agents/critico-musical.md](.claude/agents/critico-musical.md) | El crítico, que no ve el razonamiento del compositor |
| Memoria | [memoria/](memoria/) | Errores frecuentes y lo aprendido de las escuchas |
| Contexto del proyecto | [CLAUDE.md](CLAUDE.md) | Lo que Claude lee al empezar cada sesión |

## Empezar en cinco minutos

Requisitos mínimos: Python 3.11 o posterior y LilyPond 2.24 (el núcleo solo usa la biblioteca estándar). Para los
evaluadores, `pip install -r requirements.txt`; para el audio, ffmpeg, FluidSynth y un SoundFont; el sonido de calidad
(piano Salamander, cuerda en SFZ, sala por convolución) es opcional. Todo, por niveles, en
[docs/INSTALACION.md](docs/INSTALACION.md).

```powershell
git clone <url-del-repositorio> musica
cd musica
python build.py obras/2026-12-16-minueto-en-re/minueto-en-re-piano.ly --sin-audio --png    # PDF, PNG y MIDI
python herramientas/partitura_texto.py obras/2026-12-16-minueto-en-re/minueto-en-re-piano.ly --plan obras/2026-12-16-minueto-en-re/plan-piano.toml
python -m herramientas.pruebas.test_analizar
```

Para **componer una obra nueva**, abre el repositorio con Claude Code y pídelo en lenguaje natural («compón un
nocturno para violonchelo y piano»): la skill `compositor` guía el resto. Ver [Usar el
compositor](docs/INSTALACION.md#usar-el-compositor).

## Estructura

| Ruta | Qué hay |
|---|---|
| `ejemplos/` | Audios y partituras seleccionados |
| `obras/` | Una carpeta por obra con todos sus artefactos (encargo, plan, candidatos, versiones, críticas); `catalogo.md` |
| `herramientas/` | El código: compilación, análisis, evaluación, sonido; `herramientas/pruebas/` |
| `.claude/` | La skill `compositor` y el subagente crítico |
| `repertorio/` | El corpus de obras reales (envoltorios: las fuentes se descargan aparte) y sus perfiles calibrados |
| `examen/` | El examen fijo: 6 encargos, prueba de regresión del método |
| `evaluacion/` | El registro de todos los juicios (`juicios.jsonl`) y la escala |
| `docs/` | Diseño, resultados e investigación (`docs/investigacion/`: más de 90 estudios) |
| `linea-base/` | Lo que Claude escribió sin el sistema, para comparar |
| `memoria/` | Gusto del oyente y errores frecuentes del compositor |

Los documentos de investigación son el cuaderno de trabajo y están tal como se escribieron. Las rutas locales de los
datos se han sustituido por marcadores: `<repo>` es la raíz del repositorio y `<scratchpad>`, una carpeta temporal.

## Idioma

Todo el proyecto (código, documentación y la propia skill) está en español.

## Licencias y créditos

- Código y documentación: ver [LICENSE](LICENSE).
- Partituras de terceros (extractos del corpus de Mutopia, OpenScore e IMSLP) con su licencia y su atribución:
  [docs/CREDITOS-PARTITURAS.md](docs/CREDITOS-PARTITURAS.md). Los extractos de ediciones CC BY-SA siguen bajo CC BY-SA.
- Sonido (SoundFonts, SFZ, SWAM y la respuesta al impulso): [docs/creditos-sonido.md](docs/creditos-sonido.md). Los
  instrumentos no se incluyen; se descargan aparte.
