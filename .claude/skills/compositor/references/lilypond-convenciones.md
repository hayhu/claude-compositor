# Convenciones LilyPond del proyecto

Objetivo: que el `.ly` sea **fiable de escribir para un LLM** y **analizable por las
herramientas**. Cada regla responde a un fallo real o a una necesidad del analizador.

## 1. Punto de partida

- Parte **siempre** de una plantilla de `plantillas/`: `violonchelo-piano.ly`,
  `violin-piano.ly`, `piano-solo.ly` o `cuarteto-cuerda.ly`.
- Cabecera: `\version "2.24.4"` e `\include "compositor.ly"`. Ese include trae
  `articulate.ly` y las utilidades del proyecto (§8). `compilar.py` ya añade la ruta de
  inclusión.

## 2. Estructura del fichero, en este orden

1. `\header`, `\paper`
2. `global`: tonalidad y compás iniciales
3. `marcas`: tempo, marcas de ensayo, dobles barras y barra final. Solo silencios
   invisibles (`s`). Va en el pentagrama superior.
4. Por instrumento: **una variable por sección del plan**, por ejemplo `celloA`, `celloB`,
   `celloA2`, `celloCoda`. Después, una variable que las concatena:
   `cello = { \clef bass \global \celloA \celloB … }`.
5. Piano: `pianoDer…`, `pianoIzq…`, `pianoDin` (dinámicas, entre pentagramas) y
   `pianoPedal` (debajo de la mano izquierda).
6. `partitura`, para la vista; `audio`, para el MIDI (las dinámicas y el pedal del piano se
   aplican a las dos manos), y los dos `\score`.

Así puedes reescribir una sección entera sin tocar el resto.

- **Cambios de compás**: `\time` puede ir en `marcas`, porque afecta a toda la partitura.
- **Cambios de tonalidad**: `\key` es de cada pentagrama. Un cambio de tonalidad va al
  principio de la variable de sección de **cada** instrumento, incluidas las dos manos del
  piano. En `marcas` solo afectaría al pentagrama superior.
- **Anacrusa**: `\partial 4` va en `global`. `marcas`, `pianoDin` y `pianoPedal`, que no
  incluyen `global`, empiezan con un silencio invisible de la misma duración (`s4`).

## 3. Nombres de pentagrama: obligatorios y canónicos

`\new Staff = "<id>"` con uno de estos identificadores: `violin`, `violin1`, `violin2`,
`viola`, `cello`, `contrabajo`, `piano-der`, `piano-izq`. El analizador deduce de ahí el
instrumento y sus registros. Si un pentagrama no tiene nombre reconocible, el analizador da
un aviso y no puede comprobar su registro.

## 4. Alturas: `\fixed`, nunca `\relative`

`\relative` es la principal fuente de errores de octava: una sola nota mal deja desplazado
todo lo que viene detrás. Cada variable de sección empieza con `\fixed`:

| Instrumento | Referencia | Ejemplos |
|---|---|---|
| Violín | `\fixed c'` | `g` = G4 · `e'` = E5 · `g,` = G3 (cuerda al aire más grave) |
| Viola | `\fixed c'` | `c,` = C3 (la cuerda más grave) · `a` = A4 |
| Violonchelo | `\fixed c` | `c,` = C2 (la cuerda más grave) · `a` = A3 · `a'` = A4 |
| Contrabajo | `\fixed c,` con `\clef "bass_8"` | se escribe a altura **real** |
| Piano m.d. | `\fixed c'` | `c` = do central (C4) |
| Piano m.i. | `\fixed c` | `c` = C3 · `c,` = C2 |

En `\fixed c'`, `c` es el do central; cada `'` sube una octava y cada `,` la baja, **siempre
respecto a la referencia**, nunca respecto a la nota anterior.

## 5. Un compás por línea, con comprobación y número

```lilypond
celloA = \fixed c {
  d2\p( f4 e) |                   % c. 1
  d4. c8 bes,2 |                  % c. 2
}
```

- Todo compás termina en `|` (comprobación de compás). LilyPond avisa si la duración no
  cuadra, y para el analizador ese aviso es un **error**.
- Comentario `% c. N` con el número de compás **real**. El analizador lo compara con la
  música y marca cualquier desfase.
- Los silencios de varios compases (`R1*4 |  % c. 9`) llevan el número del primero.
- Si hay anacrusa (`\partial`), es el compás 0: `% c. 0`, y en el plan la primera sección
  empieza en el c. 0 (`anacrusa = true`), con su cifrado (o `-` si la anacrusa no tiene acorde).
  Basta `\partial`: **no fijes `currentBarNumber`** ni escribas la anacrusa como un compás
  aparte. El analizador y la partitura en texto leen la anacrusa como c. 0 (desde el
  16-12-2026; antes la juntaban con el c. 1). Una anacrusa en la línea de `% c. 1` también se
  acepta (partituras anteriores).
- Si el último compás está incompleto (porque compensa la anacrusa), **no lleva `|`**. Si lo
  lleva, LilyPond avisa de un fallo de comprobación de compás. Si suma con la anacrusa un
  compás entero, el analizador no lo da por incompleto.

## 6. Notación musical

- **Sin repeticiones** (`\repeat`): todo escrito tal cual. El MIDI y el análisis lo ven
  igual que la partitura. En la línea base, un `\repeat unfold` con una dinámica dentro
  duplicó la dinámica.
- **Dinámica explícita** al comienzo de cada sección y en cada instrumento. Los reguladores
  (`\<`, `\>`) se cierran con una dinámica o con `\!`.
- **Articulación y arco explícitos**: ligaduras de expresión `( )`, de arco, picados `-.`,
  acentos `->`, tenutos `--`. Lo que no está escrito no suena en el MIDI.
- Ligaduras de expresión abiertas y cerradas dentro de la misma variable de sección.
- Tresillos: `\tuplet 3/2 { c8 d e }`.
- Polifonía en un pentagrama: `<< { voz superior } \\ { voz inferior } >>`. Úsala solo cuando
  haga falta.
- Cambios de clave en el violonchelo (tenor) y la viola (sol) cuando el pasaje lo pida:
  `\clef tenor`, `\clef treble`.
- Términos de tempo y carácter en italiano (*Adagio*, *dolce*, *rit.*), como es costumbre.
  Los textos de agógica (*rit.*, *rall.*, *accel.*, *a tempo*) van **siempre** como
  `\markup` (ver §8).

## 7. Cuerda: técnicas que afectan al sonido

- Pizzicato: `\pizz c4^"pizz."` … `\arco "cello" d2^"arco"`. Cambian el instrumento MIDI.
  En `\arco`, el nombre del instrumento: `"violin"`, `"viola"`, `"cello"`, `"contrabass"`.
- Sordina, *sul tasto*, *sul pont.*: texto (`^"con sord."`). El MIDI no lo reproduce, pero
  se anota.
- Trémolo: `c2:32`. Armónicos naturales: `e''4\flageolet` (violín), solo en las alturas que
  lista `cuerdas.md` §3.

## 8. Tempo y agógica en el audio

- Tempo inicial en `marcas`: `\tempo "Adagio" 4 = 60`.
- **Cuidado con `articulate.ly`**: si encuentra el texto **plano** «rit.», «rall.», «accel.»,
  «poco rit.» o «a tempo» (`^"rit."`), cambia el tempo del MIDI de golpe (−40 %, o −10 % con
  «poco»). Por eso:
  1. Escribe la agógica siempre como `\markup`, que articulate no detecta:
     `^\markup \italic "rit."`.
  2. Realízala con escalones invisibles en `marcas`:
     `s2^\markup \italic "rit." \tempoOculto 54 s4 \tempoOculto 48 s4 |`
  3. **Vuelve al tempo** con `\tempoOculto <tempo original>` donde la partitura diga
     *a tempo*. Es fácil olvidarlo, y el resto de la obra quedaría lenta.
- `\tempoOculto` va **siempre en negras**. Si el metrónomo está en negra con puntillo
  (`\tempo 4. = 54`), multiplica por 1,5: ♩. = 50 → `\tempoOculto 75`.
- Calderón al final: `\tempoOculto` lento en el último compás.

## 9. Verificación obligatoria tras cada sección

```powershell
python herramientas/analizar.py obras/<fecha>-<slug>/<slug>.ly --compases <N del plan>
```

Cero errores antes de seguir. Los avisos se corrigen o se justifican en el registro de
licencias de la obra.
