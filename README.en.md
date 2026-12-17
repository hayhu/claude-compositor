# Claude as a composer

> [Versión en español](README.md)

**A system in which an AI composes classical music for violin, cello and piano by writing the score, while a set of
tools, subagents and judges checks whether what it writes is any good, because the AI can't hear.**

Built over the weekend of 19–20 December 2026 with [Claude Code](https://claude.com/claude-code): 272 commits, 67 Python
tools (~36,000 lines), 128 craft rules calibrated against real works, 76 analyses of masterwork scores and 14 finished
pieces.

▶️ **[Presentation video (48 s)](https://hayhu.github.io/claude-compositor/en/#video)** · 🎧 **[Listen to the examples](https://hayhu.github.io/claude-compositor/en/)** ([audio and scores](ejemplos/README.md)) · 📐 **[How it works](docs/COMO-FUNCIONA.md)** ·
🛠️ **[Installation](docs/INSTALACION.md)** · 🔬 **[Results and tests](docs/RESULTADOS.md)** (documents in Spanish)

![First page of «Mar en calma» (Calm sea), romance for violin and piano (method m30)](ejemplos/07-mar-en-calma.png)

## What it is and what it isn't

- **It is** a *harness* around a language model: Claude writes scores in [LilyPond](https://lilypond.org) following a
  12-phase workflow, with a plan validated before a single note is written, an analyzer that measures harmony, voice
  leading and form, an independent critic and blind judges that compare each piece with real works of the same
  character.
- **It isn't** an audio model or a model trained for music. All the audio comes from the score: MIDI performed by rules
  and rendered with virtual instruments in a real concert hall.
- **It doesn't claim** to have reached the masters. It measures the distance and reports it: on the external judges'
  scale, our pieces are still below real works of the same character, although the gap has narrowed
  ([Results](docs/RESULTADOS.md)).

## The idea in one picture

```mermaid
flowchart LR
    E[Brief] --> P["Plan<br/>form · bass · harmony"]
    P -->|validated| L["Score<br/>LilyPond"]
    L --> A[Analyzer]
    A -->|errors| L
    L --> C[Independent critic]
    C --> L
    L --> J["Blind judges<br/>against real works"]
    J --> X[("Bradley–Terry<br/>scale")]
    L --> S["PDF · MIDI · MP3"]
```

The model brings the creativity; the harness brings the craft and the verification:

| Part of the harness | Where | What for |
|---|---|---|
| Orchestrating skill | [.claude/skills/compositor/SKILL.md](.claude/skills/compositor/SKILL.md) | The 12 phases (F0–F11), each with its artifact and its gate |
| Knowledge base | [.claude/skills/compositor/references/](.claude/skills/compositor/references/) | The rule canon (`reglas.toml`), readings of real works, techniques of ~70 composers |
| Tools | [herramientas/](herramientas/) | Compile, analyze, validate the plan, perform, sound, judges, scale |
| Subagents | [.claude/agents/critico-musical.md](.claude/agents/critico-musical.md) | The critic, which doesn't see the composer's reasoning |
| Memory | [memoria/](memoria/) | Frequent mistakes and lessons from listening |
| Project context | [CLAUDE.md](CLAUDE.md) | What Claude reads at the start of each session |

## How it measures without hearing

- **Blind comparisons against real works.** Each piece is compared, unnamed and in both orders, with real works of the
  same character, and all the judgments go to one register and onto a Bradley–Terry scale with confidence intervals:
  "A beats B" only counts if the interval excludes zero.
- **Judges are tested before they are trusted.** A Claude judge shared the Claude composer's taste: its rankings ran
  opposite to those of an external Gemini judge (ρ = −0.94). Another model passed the easy test but picked "option A"
  in 24 of 25 close pairs. Every judge now first passes a bank of changes with known answers.
- **A fixed exam.** Six briefs, against real works the composer never studies, act as a regression test for the
  method: no rule learned from a single piece gets in without passing it.
- **Results, honestly:** on two slow briefs the distance to the masters went from −3.2 to −1.4 and from −3.1 to −1.1
  (0 = master level) over six versions of the method. Not at the masters' level yet.

## Get started in five minutes

Minimum requirements: Python 3.11 or later and LilyPond 2.24 (the core uses only the standard library). For the
evaluators, `pip install -r requirements.txt`; for audio, ffmpeg, FluidSynth and a SoundFont; high-quality sound
(Salamander piano, strings in SFZ, convolution reverb) is optional. Everything, level by level, in
[docs/INSTALACION.md](docs/INSTALACION.md).

```powershell
git clone <repository-url> musica
cd musica
python build.py obras/2026-12-16-minueto-en-re/minueto-en-re-piano.ly --sin-audio --png    # PDF, PNG and MIDI
python herramientas/partitura_texto.py obras/2026-12-16-minueto-en-re/minueto-en-re-piano.ly --plan obras/2026-12-16-minueto-en-re/plan-piano.toml
python -m herramientas.pruebas.test_analizar
```

To **compose a new piece**, open the repository with Claude Code and ask in plain language ("compose a nocturne for
cello and piano"; the skill works in Spanish, but it understands a request in English): the `compositor` skill guides
the rest.

## Layout

| Path | What's there |
|---|---|
| `ejemplos/` | Selected audio and scores |
| `obras/` | One folder per piece with all its artifacts (brief, plan, candidates, versions, critiques); `catalogo.md` |
| `herramientas/` | The code: compilation, analysis, evaluation, sound; tests in `herramientas/pruebas/` |
| `.claude/` | The `compositor` skill and the critic subagent |
| `repertorio/` | The corpus of real works (wrappers: the sources are downloaded separately) and its calibrated profiles |
| `examen/` | The fixed exam: 6 briefs, the method's regression test |
| `evaluacion/` | The register of every judgment (`juicios.jsonl`) and the scale |
| `docs/` | Design, results and research (`docs/investigacion/`: more than 90 studies) |
| `linea-base/` | What Claude wrote without the system, for comparison |
| `memoria/` | The listener's taste and the composer's frequent mistakes |

The research documents are the working notebook, kept as they were written. Local data paths have been replaced by
placeholders: `<repo>` is the repository root and `<scratchpad>` a temporary folder.

## Language

The whole project (code, documentation and the skill itself) is in Spanish. This file and the summary in
[README.md](README.md) are the English entry points.

## Licenses and credits

- Code (MIT) and pieces, audio and documentation (CC BY 4.0): see [LICENSE](LICENSE).
- Third-party scores (excerpts from the Mutopia, OpenScore and IMSLP corpus), with their license and attribution:
  [docs/CREDITOS-PARTITURAS.md](docs/CREDITOS-PARTITURAS.md). Excerpts from CC BY-SA editions remain CC BY-SA.
- Sound (SoundFonts, SFZ, SWAM and the impulse response): [docs/creditos-sonido.md](docs/creditos-sonido.md). The
  instruments are not included; they are downloaded separately.
