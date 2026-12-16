# Cuerda frotada: escritura idiomática

Cuándo leerlo: F6 (textura y orquestación) y F7. Los registros numéricos que comprueba el
analizador están en `herramientas/instrumentos.py`.
Fuentes de técnica: S. Adler, *The Study of Orchestration*; E. Gould, *Behind Bars*.

## 1. Instrumentos

| | Cuerdas al aire | Registro absoluto (cómodo) | Claves | Color por cuerda |
|---|---|---|---|---|
| Violín | G3 D4 A4 E5 | G3–G7 (G3–C7) | Sol | Sol: oscura, intensa (*sul G* para melodías apasionadas) · Re: cálida, suave · La: cantabile, clara · Mi: brillante; muy aguda, tensa o etérea |
| Viola | C3 G3 D4 A4 | C3–G6 (C3–A5) | Do en 3.ª (sol en pasajes agudos) | Do: oscura, rica · La: nasal, intensa |
| Violonchelo | C2 G2 D3 A3 | C2–C6 (C2–E5) | Fa; tenor desde ~D4; sol en lo muy agudo | Do: profunda, resonante · Sol/Re: cálidas · La: la voz de tenor cantabile (A3–A4), la más expresiva |
| Contrabajo | E1 A1 D2 G2 (altura real) | E1–G4 (E1–G3) | Fa (`\clef "bass_8"`: suena una 8.ª más grave) | Fundamento, *pizz* resonante |

**Registro expresivo para melodías *cantabile***: violín G4–A5 (A5–E6 para clímax);
violonchelo D3–A4 (hasta E5 en clímax); viola G3–D5.

**Tonalidades «agradecidas»** (aprovechan la resonancia de las cuerdas al aire): Do, Sol, Re,
La, Fa mayor y sus relativas menores. Las tonalidades con muchos bemoles (Mi♭, La♭, Re♭)
suenan más veladas: es un color, no un problema.

## 2. Arco y articulación

| Indicación | LilyPond | Efecto |
|---|---|---|
| Ligadura de arco | `c4( d e f)` | Notas en un mismo arco: legato |
| *Détaché* | sin signo | Arcos separados, sonido continuo |
| Picado / *staccato* | `c4-.` | Separado y corto |
| *Spiccato* | `c8-.` + texto `^"spicc."` | Saltado, ligero (rápido, en *p–mf*) |
| *Portato* | `c4-_( d-_ e-_)` | Notas separadas en un arco: expresivo, «hablado» |
| Acento / *martelé* | `c4->` | Ataque marcado |
| Arco abajo / arriba | `\downbow` `\upbow` | Abajo en el tiempo fuerte, arriba en la anacrusa |

- **Duración máxima de una ligadura de arco** (orientativa): *pp–p* ≈ 8–12 s; *mf* ≈ 4–6 s;
  *f* ≈ 2–3 s. Calcula los segundos antes de fijar la ligadura: pulsos × 60 ÷ tempo. A
  ♩ = 50, dos compases de 4/4 duran 9,6 s, válido solo en *p*.
- En un *cantabile*, lo normal es una ligadura por cada 1–2 compases, dentro de esos límites.

## 3. Técnicas

| Técnica | LilyPond | Uso |
|---|---|---|
| Pizzicato | `\pizz c4^"pizz."` … `\arco "cello" c^"arco"` | Bajo ligero, acompañamiento, color. No sostiene: notas cortas. Suena mejor en las cuerdas graves |
| *Con sordino* | `^"con sord."` … `^"senza sord."` | Velado, íntimo. Hacen falta unos segundos para poner o quitar la sordina |
| *Sul tasto* | `^"sul tasto"` | Suave, aflautado |
| *Sul ponticello* | `^"sul pont."` | Vidrioso, inquietante (poco romántico) |
| Trémolo | `c2:32` | Tensión, brillo, clímax, misterio en *pp* |
| Armónico natural | `e''4\flageolet` (violín, `\fixed c'`) | Etéreo. Finales, codas en *pp*. **Solo en las alturas de la lista de abajo** |
| *Portamento* / glissando | `c4\glissando e` | Deslizamiento expresivo romántico: con mucha moderación |

**Armónicos naturales posibles** (sonidos reales; parciales de cada cuerda al aire):
- Violín: Sol: G4 D5 G5 B5 D6 · Re: D5 A5 D6 F♯6 A6 · La: A5 E6 A6 C♯7 · Mi: E6 B6 E7.
- Viola: Do: C4 G4 C5 E5 G5 · Sol: G4 D5 G5 B5 · Re: D5 A5 D6 F♯6 · La: A5 E6 A6.
- Violonchelo: Do: C3 G3 C4 E4 G4 · Sol: G3 D4 G4 B4 D5 · Re: D4 A4 D5 F♯5 · La: A4 E5 A5.
- Otras alturas en armónico serían armónicos artificiales (difíciles): evítalos.

## 4. Dobles cuerdas y acordes

Lo comprueba el analizador: las notas deben poder repartirse en cuerdas adyacentes.
- **Fáciles**: 3.ª y 6.ª (las más usadas), cualquier intervalo con una cuerda al aire,
  unísono con una cuerda al aire.
- **Medias**: 8.ª (afinación delicada), 4.ª.
- **Difíciles**: 5.ª pisada (el mismo dedo sobre dos cuerdas: afinación incierta), 7.ª, 2.ª.
- **Con extensión**: 10.ª. Evítalas salvo con una justificación clara.
- **Violonchelo** (la mano abarca menos): fáciles, la 6.ª y cualquier intervalo con cuerda al
  aire; media, la 3.ª (con extensión); difícil, la 8.ª (extensión o pulgar); la 10.ª pisada es
  imposible. El analizador da un aviso a partir de la 7.ª menor y un error por encima de la 8.ª.
- Si una de las dos notas es **cuerda al aire**, la abertura no importa: la mano solo pisa
  la otra.
- **Acordes de 3–4 notas**: se arpegian (solo se pueden sostener las 2 notas superiores).
  Úsalos en finales y en *forte*, mejor con cuerdas al aire, en el registro grave-medio.
- No escribas pasajes largos en dobles cuerdas pisadas: cansan y desafinan. Es mejor
  repartir entre instrumentos o usar *divisi* en la orquesta de cuerda.

## 5. Figuras de acompañamiento idiomáticas

- **Notas largas o acordes tenidos** (colchón armónico): el recurso básico. Con reguladores
  para que respiren.
- **Corcheas repetidas** (pulsación) en *p*: impulso tranquilo; en *f*: agitación.
- **Síncopas** a contratiempo: inquietud, anhelo.
- ***Bariolage*** (alternar una cuerda pisada y una al aire): brillo, movimiento.
- **Arpegios** a través de las cuerdas: fluidez.
- **Pizzicato** en el bajo: ligereza (valses, serenatas).
- **Trémolo**: tensión o atmósfera.

## 6. En el dúo con piano

- El **registro de la melodía de cuerda debe quedar libre**: el piano no toca la misma
  octava, ni acordes densos encima o alrededor de ella.
- El violonchelo en la cuerda Do o Sol, bajo un piano denso, se tapa. En *f*, aclara el
  piano o sube el violonchelo.
- **Intercambio de papeles**: la cuerda no tiene por qué llevar siempre la melodía. Cuando
  el piano canta, la cuerda acompaña (notas largas, *pizz.*, contracanto). En A', es típico
  invertir los papeles.
- Las introducciones e interludios del piano dejan respirar a la cuerda y dan forma.

## 7. En el cuarteto

- El violín I lleva la melodía la mayor parte del tiempo, pero no siempre. Da la melodía al
  violonchelo (en registro de tenor) o a la viola en la sección B o en A'.
- El violín II y la viola llevan voces interiores con vida propia: figuración rítmica,
  contracantos, retardos. Nunca solo «relleno».
- El violonchelo es el bajo, pero también puede cantar.
- Textura homofónica (coral) frente a polifónica (imitación): alternarlas da forma.

## 8. Notas para el audio MIDI

- El sonido de cuerda del SoundFont es estático, así que conviene escribir las dinámicas
  explícitas.
- **En el MIDI, un regulador solo cambia el volumen de las notas que empiezan durante él.**
  Sobre una nota tenida (una sola pulsación) no se oye. Si el *crescendo* debe oírse, repártelo
  en varias notas o en notas repetidas. En la partitura, el regulador sobre la nota larga
  sigue siendo correcto.
- El *pizz.* se oye solo si se usa `\pizz` (cambia el instrumento MIDI).
- Sordina, *sul tasto* y *sul pont.* no suenan distinto en el MIDI. Se escriben igual,
  pensando en la partitura.
