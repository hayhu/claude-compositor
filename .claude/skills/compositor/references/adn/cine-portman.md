# ADN: Rachel Portman (1960– )
> Lirismo pastoral inglés que nace al piano: melodías claras con apoyaturas sobre arpegios, cuerdas transparentes y maderas cálidas (clarinete, flauta, oboe), en armonía diatónica con colores modales suaves y un aire de vals.

Convenciones de cifrado: ver `grupo-cine.md` §2.

## 1. Huella en 10 segundos
- **Melodía primero, cantable**. Fue cantante antes que compositora, y piensa siempre primero en la melodía (Medium, sobre *Chocolat*).
- **Piano como base**: arpegios en corcheas o en tresillos con pedal. Todo se escribe al piano y luego se pasa a la orquesta (Sheet Music Direct; mfiles).
- **Cuerdas transparentes** con maderas solistas. El clarinete puede ser alegre o triste, el oboe es más triste y la flauta más romántica (sus palabras, en Sheet Music Direct).
- **Armonía diatónica** con IV, ii, vi, apoyaturas y alguna mediante suave; poco cromatismo.
- **Vals ligero** (3/4) y 6/8 pastoral; tempos moderados.

## 2. Melodía y tema
- **Frases de 4 compases**, A–A'–B–A, con una anacrusa breve y un culminante en el B.
- **Apoyaturas** en el tiempo fuerte (la 4.ª sobre la 3.ª, la 9.ª sobre la 8.ª) que dan ternura.
- **Melodía en grados conjuntos** con saltos de 3.ª y 6.ª; ámbito de una 10.ª.
- **Variación por instrumento**: el tema en el clarinete, luego en el violín, luego en el piano solo.

## 3. Armonía
- **Vocabulario**: I, IV, V, vi, ii7, IV sobre la tónica, V7sus4, iii en la secuencia, iv prestado en la coda.
- **Progresiones-tipo**:
  - Pastoral: `I | IV/I | I | V/I` sobre pedal, y luego `vi | IV | ii7 | V7`.
  - Vals tierno: `I | iii | IV | I6 | ii7 | V7 | I | %`.
  - Melancolía suave: `vi | IV | I | V` y `IV | iv | I` en la cadencia final.
  - Elevación: `IV | V | iii | vi | ii7 | V7 | I` (con una secuencia de 3.as).
- **Cadencias**: auténticas, a menudo con 4-3 en la voz superior, y plagales en el cierre.

## 4. Ritmo, pulso y ostinato
- **Arpegio de piano constante** (corcheas en 3/4 o 6/8) como motor suave.
- **Vals** y **6/8 pastoral**.
- **Ritmo armónico** moderado: un acorde por compás.

## 5. Textura y orquestación
- **Pianística**: compone al piano y orquesta después, a veces con un orquestador. Escribe por la mañana, pasea y orquesta por la tarde (Sheet Music Direct; mfiles).
- **Reducción a violín/violonchelo + piano**: es el formato de origen.
  - Su álbum *Beyond the Screen* recoge suites para piano de sus partituras, como la de *Emma*, que son la fuente más directa.
  - El violín o el violonchelo cantan; el piano mantiene el arpegio.
  - *Se pierde*: el color de las maderas (el clarinete, por ejemplo, se sustituye por el violonchelo en el registro tenor, que tiene la misma doble cara alegre y triste).

## 6. Dramaturgia
- **Calidez y humor delicado**: la música acompaña a los personajes con ternura, sin dramatismo excesivo. Las escenas de comedia, con *pizzicato* y maderas en *staccato*.
- **Clímax moderado**: la cuerda en octavas con el arpegio de piano más amplio; rara vez el *ff*.
- **Final**: el tema en un solista de madera o en el piano solo, con una cadencia plagal.

## 7. Método de trabajo
- **Todo al piano**: es pianista ante todo, y el piano es su compañía en la parte más solitaria de componer. Al principio trabajaba con papel pautado, lápiz y una buena goma (Sheet Music Direct).
- **La melodía primero** (Medium).
- Primera mujer en ganar el Óscar a la mejor banda sonora original (*Emma*, 1996) (Wikipedia).

## 8. Recetas aplicables
1. **Vals tierno para violín y piano** (Mi♭ mayor, 3/4 *Allegretto*)
   - Plan: `I | iii | IV | I6 | ii7 | V7 | I | %` (A) y `vi | IV | ii7 | V7sus4` (B, en `plan.toml` `V7`, con nota).
   - El piano en arpegios de corcheas (1̂–5̂–3̂–5̂–3̂–5̂).
   - El violín, con una apoyatura en el 1.er tiempo de los c. 1, 3 y 5.
   - Repetición con el violonchelo en la melodía y el violín en contracanto de 3.as.
2. **Pastoral en 6/8**
   - Pedal de tónica en el piano (5.ª vacía) con `I | IV/I | I | V/I`.
   - El violonchelo, con una melodía de grado conjunto en negra con puntillo + corchea.
   - En el c. 9, el bajo se mueve (`vi | IV | ii7 | V7`) y la melodía sube a su culminante.
3. **Coda con iv prestado**
   - La última frase acaba en `IV | iv | I`, y la melodía hace 6̂–♭6̂–5̂.
   - El piano, con un arpegio cada vez más lento (escrito: de corcheas a negras).

## 9. Firmas que NO hay que copiar
- El **tema principal de *Emma*** (vals con flauta y cuerda) y el de ***Chocolat*** (vals con guitarra y acordeón).
- El **tema de *Las normas de la casa de la sidra***.
- El **tema de *Never Let Me Go*** (violín solo y piano).

## 10. Escuchas para estudiar
- *Emma* (1996).
- *Las normas de la casa de la sidra* (1999).
- *Chocolat* (2000).
- *Nicholas Nickleby* (2002).
- *Never Let Me Go* (2010): violín, piano y cuerda. Muy útil.
- *One Day* (2011).
- *Beyond the Screen* (álbum de piano).

## 11. Medidas esperables
| Medida | Nivel | Comentario |
|---|---|---|
| `mel_paso` | alta | |
| `mel_tercera` | media | |
| `mel_cromatismo` | bajo | |
| `mel_frase` | regular | |
| `arm_apoyaturas_8` | alto | |
| `arm_quinta_desc` | media | |
| `arm_cadencias_8` | media-alta | |
| `arm_tonalidades` | baja | |
| `tex_ostinato` | alto | Arpegio |
| `tex_ataques_acomp` | constante | |
| `exp_dinamicas_8` | baja-media | Rango *p–mf* |

## 12. Raíces clásicas
- **Vaughan Williams, Elgar y Finzi**: el lirismo pastoral inglés.
- **Schubert**: la canción y el arpegio de piano.
- **Fauré**: el vals tierno y el acompañamiento fluido.
- **Mozart**: la claridad.

## Fuentes
- Sheet Music Direct, «Inside the Music with Rachel Portman» (2025): [enlace](https://blog.sheetmusicdirect.com/2025/10/inside-the-music-with-rachel-portman.html).
- mfiles, «Rachel Portman: Composing for Stage and Screen»: [enlace](https://www.mfiles.co.uk/composers/Rachel-Portman-interview.htm).
- Medium (Outtake), «A chat with Oscar-winning composer Rachel Portman»: [enlace](https://medium.com/outtake/a-chat-with-oscar-winning-composer-rachel-portman-8c259c1a9733).
- Isis Magazine, «A Fantastic Alchemy» (2023): [enlace](https://isismagazine.org.uk/2023/06/a-fantastic-alchemy-in-conversation-with-composer-rachel-portman/).
- WKAR/NPR, «Scoring the screen: Rachel Portman…» (2014): [enlace](https://www.wkms.org/2014-12-25/scoring-the-screen-rachel-portman-on-hitting-the-right-emotional-note).
- Wikipedia, «Rachel Portman»: [enlace](https://en.wikipedia.org/wiki/Rachel_Portman).
- Lo no citado (progresiones-tipo) procede del conocimiento general del repertorio. Es orientativo.
