# Investigación: Andante cantabile en mi♭

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`: intercambio modal (iv prestado en mayor, iv–I en el final), dominantes
  secundarias (V7/IV), la napolitana en el momento culminante, cromatismo en las voces interiores, el violín en la
  cuerda Sol para la intensidad, diálogo real (el tema pasa al piano en la b), *rubato* con `\tempoOculto`.

## Obra real de andamio (`proc.andamio`)

- **Dvořák, *Romantische Stücke* op. 75 n.º 1** (*Cavatina*; si♭ mayor, 4/4; violín y piano; corpus
  `dvorak-op75-1`, 80 c. con las repeticiones desplegadas). Del banco del paquete lento («Dvořák op. 75»): es una
  forma de canción de violín y piano, en mayor y en 4/4. Su tempo (*Allegro moderato*, ♩ ≈ 100) es más vivo que el
  del encargo: se toma la forma y el mapa, no el carácter. Es un dúo: la m.d. ya tiene su papel.
- Esqueleto (leído con `montar_ancla2.py ver`): a 1–8 (2 miembros de 4, semicadencia en c. 8, bajo que baja por
  grados Si♭–La–Sol–Fa–Mi♭–Re) · a′ 9–16 (la melodía de a, con **el bajo una 8.ª más arriba** y otra cadencia,
  CAP en c. 16) · [a a′ repetidos] · b 33–44 (12 c.: sale por la♭, sol menor y la dominante; pedal de Fa en
  40–44) · a″ 45–52 (la melodía de a′ **literal** y debajo **un bajo cromático nuevo**: La–La♭, Sol–Sol♭, Fa–Mi)
  · [b a″ repetidos] · coda 73–80 (la♭, mi♭ menor prestado y la tónica). Clímax: en b (c. 41–43, el registro
  agudo del violín sobre el pedal de dominante).
- Mapa de repeticiones: **a′ = a con otra capa debajo** (el registro del bajo) y la cadencia cambiada (un cambio
  colocado hacia la meta); **a″ = a′ con el bajo nuevo** (cromático); la b no vuelve más que con su repetición de
  signo. Proporciones: a 20 %, a′ 20 %, b 30 %, a″ 20 %, coda 10 %. Unidades: 8, 8, 12 (4 + 4 + 4 sobre el pedal),
  8, 8.
- Su bajo: **grados** en a (baja una 8.ª en 6 c.), el mismo en a′ una 8.ª arriba, **mixto** en b (saltos y pedal de
  dominante con la melodía que se mueve encima) y **cromático** en a″: el tipo cambia entre secciones.
- La m.d.: acordes repetidos en corcheas con una nota que se mueve por grados dentro; en a″, la voz interior
  cromática acompaña al bajo nuevo.

## Tres rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Del bajo:** en el regreso (a″), la melodía literal sobre un bajo que baja por semitonos (Mi♭–Re♭–Do–Do♭–Si♭–La♭) y da otra armonía (V42/IV, iv6 prestado) sin tocar el canto; el bajo de a había bajado por grados diatónicos | Dvořák op. 75 n.º 1, c. 45–48 (el bajo La–La♭, Sol–Sol♭, Fa–Mi bajo la melodía literal) | a″ (c. 25–28) |
| 2 | La repetición inmediata (a′) repite el bloque y cambia una capa colocada: el registro del bajo (una 8.ª arriba, la textura más clara) y la cadencia, que se va a la dominante en lugar de cerrar | Dvořák op. 75 n.º 1, c. 9–16 | a′ (c. 9–16) |
| 3 | La voz interior del piano se mueve cuando el violín se queda (la nota larga del tema) y lleva el color de paso (el Do♭ del iv prestado, apoyaturas cromáticas); en la b, la m.d. toma la cabeza del tema y el violín pasa al contracanto en la cuerda Sol | Mozart K. 379, Adagio, c. 13–17 (cumbres de la m.d. que resuelven, en línea); Chopin op. 27 n.º 2, c. 29 (la nota interior que sube por semitono bajo la nota tenida); Schumann op. 28 n.º 2, c. 17–20 (la melodía pasa a la m.d.) (`piano.md` §8) | a, a′, a″ (voz interior); b (el tema en la m.d.) |

## Búsquedas adicionales

- No hacen falta: el encargo no pide danza, modelo ni recurso específico.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - 8.as paralelas melodía–bajo en el bajo cromático del regreso: comprobar nota a nota;
  - cifrados con 7.ª que suenan sin ella; la 7.ª que sube; la sensible doblada;
  - la nota de resolución sonando en otra voz mientras suena la apoyatura;
  - agógica con `\markup` y `\tempoOculto`, y volver al tempo;
  - *ff* antes de la cima; descarga del clímax en un compás;
  - m.d. muda; acompañamiento idéntico más de 30 s;
  - la escalera de compases iguales hacia el clímax.
- De `memoria/perfil-gusto.md`:
  - el violín es su instrumento preferido; quiere lo cantable, el piano cantando en algún tramo largo y un cierre que
    se oiga como cierre (el recurso deja abiertos los finales intermedios, pero el último cierra en 1̂, con una coda
    plagal);
  - la repetición sin cambio le baja la nota: a′ y a″ cambian una capa debajo;
  - los cambios de sección se preparan; el clímax no es «agudo y luego bajar».
