# Encargo: Rondó brillante

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.
> Modo autónomo: cada decisión que el usuario habría tomado lleva su motivo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`violin-piano`) | usuario (encargo) |
| Estilo | romántico temprano / clásico tardío (modelo de técnica: Beethoven op. 61, III; Mozart K. 331, III y K. 478, III) | encargo (modelos) |
| Carácter / tipo | rondó brillante (final de concierto en miniatura) | usuario (encargo) |
| Tonalidad | **La mayor**; B en Mi mayor (V); C en fa♯ menor (vi, el relativo menor), *cantabile*; coda con un desvío a Fa mayor (♭VI) | usuario (re o la mayor) + criterio: re mayor ya está en el catálogo (Arioso); la mayor no se ha usado nunca. Fa♯ menor es el relativo que pide el encargo para el episodio *cantabile*, y el propio *alla turca* lleva su episodio central a fa♯ menor (`caracteres.md` §3) |
| Compás | **2/4** | usuario (2/4 o 6/8) + criterio: la última obra (la Tarantela) estaba en 6/8; el 2/4 la separa de ella y deja las semicorcheas del virtuosismo y los tresillos del episodio *cantabile* como contraste métrico (3 contra 2) |
| Tempo | *Allegro vivace*, ♩ = 132; C *Poco meno mosso* ♩ = 112; cadencia del violín *ad libitum* (medida, más lenta); *stretta* *Più mosso* ♩ = 144 | usuario (*Allegro vivace*) + `caracteres.md` §8.2 (rondó en 2/4, ♩ = 132). A 132 las semicorcheas (8,8 por segundo) se tocan en *spiccato*/*sautillé* |
| Duración objetivo | ≈ 2 min 45 s (170 compases) | usuario: «unos 3 minutos»; el perfil de gusto dice que 2:55 ya le sonó «algo largo»: se queda algo por debajo |
| Forma | **Rondó A B A C A + cadencia + coda** (A1 · T1 · B · retransición · A2 · C · desarrollo y clímax · A3 · cadencia · coda) | usuario (ABACA o ABACABA + coda) + criterio: en 3 minutos y a 132, la de siete partes daría episodios de 12 compases, sin tiempo para que contrasten de verdad |
| Imagen poética | «Dos voces que se buscan y no se encuentran» … hasta que se encuentran: violín y piano se persiguen (imitación, falsa entrada, canon) y coinciden por fin en el unísono del clímax | semilla (imagen 7), aceptada y girada hacia el final feliz que pide un rondó brillante |
| Recurso firma | **La promesa del Fa♮**: un ♭6 extraño en el estribillo (c. 7) que vuelve como sensible (Mi♯) del episodio en fa♯ menor, como ♭9 en la cima del clímax (V7♭9 = viio7 de fa♯ reinterpretado: el pivote del regreso), como tónica de Fa mayor en la coda y que solo allí se corrige en Fa♯ | criterio del coordinador (la *promissory note* de E. T. Cone); sustituye a la semilla tirada |
| Modo | autónomo | usuario (encargo) |

## Petición literal del usuario (vía coordinador)

> Un **Rondó brillante para violín y piano**, Allegro vivace en 2/4 o 6/8 (elígelo y justifícalo),
> de unos 3 minutos. Tonalidad: re mayor o la mayor. Forma: rondó ABACA o ABACABA + coda, con
> episodios contrastantes de verdad (uno en el relativo menor o en la subdominante, cantabile, y otro
> de desarrollo o de virtuosismo), un estribillo que vuelve transformado cada vez, transiciones que
> sean música y una coda brillante. «Entidad de obra», no «melodía de organillo»: armonía con oficio,
> frases no cuadradas, piano con escritura real, desarrollo de los motivos, violín idiomático con
> virtuosismo dosificado y tocable.
>
> Cambio de método (coordinador, durante F1): idea germinal (*Grundgestalt*) de la que sale todo;
> una «promesa» (nota extraña que se reinterpreta y se resuelve en la coda); plan tonal y línea de
> fondo; matriz de contraste; particella completa (melodía y bajo) antes del detalle; los detalles,
> al final, con el analizador.

## Semillas tiradas y descartadas

`python -c "import random; ..."`, el 14-12-2026. El usuario fijó carácter, plantilla, tempo, forma
(dos opciones), tonalidad (dos opciones) y compás (dos opciones).

- Imagen: `randint(1, 20)` → **7, «Dos voces que se buscan y no se encuentran»** → aceptada. Se
  presta a la escritura en diálogo que pide el encargo (el piano con escritura real) y da sentido al
  clímax textural: el único momento en que las dos voces tocan lo mismo.
- Recurso firma: `randint(1, 20)` → **3, «Mediante cromática sorprendente en la entrada de B»** →
  descartada: el coordinador pidió como identidad la promesa del ♭6. La mediante cromática no se
  pierde: es la consecuencia de la promesa en la coda (el estribillo en Fa mayor, ♭VI).
- Compás: `randint(1, 12)` → **7, 3/4** → descartada: el encargo solo admite 2/4 o 6/8. Se decide por
  criterio (2/4, arriba).

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Romanza en sol (sol mayor, 4/4, A1 A2 B A3 coda), Humoresque
  en fa (fa mayor, 2/4, ABA'), Tarantela en mi menor (mi menor, 6/8, sonatina).
- Tonalidad: la mayor no se repite (nunca se ha usado). Forma: el rondó no se ha usado nunca.
- Compás: 2/4 coincide con la Humoresque (penúltima), pero no con la última; el carácter y el tempo
  (*Allegro vivace* frente a *Poco lento e grazioso*) no tienen nada que ver.
- Recurso firma: la promesa del ♭6 no se parece a ninguno. **Riesgo vigilado**: la Tarantela tenía
  la bordadura 5–♭6–5 en la cabeza. Aquí el ♭6 no es una bordadura de la cabeza, sino una nota
  extraña que aparece **una vez** en el estribillo, llegada por salto de 6.ª menor, y cuya función
  cambia en cada sección.
- Clímax: el de la Tarantela fue **rítmico** (hemiolia) y el de la Humoresque **armónico** (alemana).
  Aquí será **textural**: las dos voces que se buscaban, por fin en octavas (`enganche.md` §4).
