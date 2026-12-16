# Investigación: Scherzo del reloj

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`: base funcional coloreada; mediantes cromáticas para cambiar la
  luz (aquí, una sola vez y en el clímax: ♭III bajo la nota que no se mueve); *pizz.* en los pasajes
  ligeros; el tema pasa del violonchelo al piano y al revés; scherzo como excepción rápida.
- `references/caracteres.md` §0 y §4 (scherzo): 3/4 a un pulso; el scherzo ligero vive en *p*;
  acordes cortos en las partes débiles; síncopas y hemiolias; trío en otra tonalidad y con otra
  textura; errores: *forte* continuo, trío sin contraste de textura, frases sin sorpresa métrica.

## Obra real de andamio (`obra-completa.md` §1)

- **Obra y fuente**: Beethoven, Sonata para violonchelo y piano n.º 3 op. 69, II, *Scherzo: Allegro
  molto* (la menor, 3/4 a uno), `repertorio/corpus/beethoven-op69-scherzo.ly` (Mutopia 684). Es del
  mismo carácter (scherzo con trío), de la misma plantilla (violonchelo y piano) y del mismo compás.
- **Esqueleto** (fragmento del corpus, 305 c.): scherzo c. 1–109 (la menor → do mayor → la menor) ·
  trío c. 110–196 (La mayor, homónimo) · scherzo c. 197–305, *da capo* escrito. Proporciones:
  36 % · 28 % · 36 %. El tema lo presenta primero el piano solo (c. 1–8) y lo repite el violonchelo
  (c. 8–16): la repetición inmediata del bloque con cambio de portador. Textura muy clara: el bajo da
  una nota (o un acorde corto) en el tiempo 1 y calla.
- **Mapa de repeticiones** (`docs/investigacion/anatomia-corpus/anatomia.py mapa
  beethoven-op69-scherzo`; L = literal, T = transportado, V = variado, N = nuevo, «-» = la melodía
  calla):
  - scherzo: 31 L · 31 T · 8 V · 9 N · 28 «-» (de 109): el 57 % de lo que suena es literal o
    transportado; solo el 8 % es nuevo;
  - trío: 49 L · 15 T · 4 V · 2 N (de 87): una unidad de 2 compases repetida en bloque sobre el pedal
    de La; el trío es lo más repetitivo de la obra;
  - regreso del scherzo: 81 L · 0 N (de 109): *da capo* literal. El cambio del regreso no está en las
    notas sino en el contexto (viene tras el trío).
- **Lo que tomamos** (forma, no notas): scherzo (binaria redondeada) – trío en otra tonalidad, más
  repetitivo y sobre un pedal – scherzo abreviado; el período del tema repetido seguido y escrito;
  textura clara con el bajo en el tiempo 1; el regreso del scherzo literal, con **una** capa añadida
  (el canon, nuestro recurso firma). Nos apartamos a propósito en dos cosas: el scherzo final se
  abrevia (los regresos menguan, `obra-completa.md` §6) y hay coda propia con el clímax (lo
  brillante, `obra-completa.md` §9), porque el fragmento del corpus deja fuera la coda de Beethoven.
- **Su bajo**: en el scherzo, una nota por compás en el tiempo 1 y silencio, con la línea por grados
  bajo el tema (la → sol♯ → la, por grados hacia la dominante) y muchos compases de bajo que calla
  mientras se mueve el canto; en el trío, **pedal de tónica** (La) durante la frase, y la capa que se
  mueve es el canto en dobles cuerdas del violonchelo y la voz superior del piano.

## Tres rasgos técnicos que emularemos

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Del bajo.** En el trío, pedal de tónica de 4 compases (a un pulso) en el bajo del piano mientras la armonía cambia encima (I – IV64 – V7/I – I); la capa que se mueve es el canto largo del violonchelo y una voz interior del piano por grados. Al quinto compás el pedal se suelta y el bajo baja por grados a la cadencia | Beethoven op. 69, II, trío (c. 110–125): pedal de La bajo el violonchelo | Trío T1 y su repetición T2 |
| 2 | **Repetición inmediata del período, escrita, con un cambio en la meta**: el período de 16 compases vuelve entero (melodía, bajo, piano) y solo cambian sus 4 últimos compases, que modulan a la dominante (CAP en Re) en lugar de la CAI en la tónica | Beethoven op. 69, II, c. 1–16 (el período dos veces, con otro portador); el minueto/scherzo clásico, cuya primera parte cierra en V | A2 (c. 17–32) y A3 (c. 57–72, donde el cambio es la CAP en Sol) |
| 3 | **Hemiolia y síncopa como sorpresa métrica** en la continuación: dos compases de 3/4 que se oyen como uno de 3/2 (blancas a contratiempo) antes de la cadencia, y la nota del tiempo 3 ligada sobre la barra («el reloj que se adelanta») | Beethoven op. 69, II, c. 1–8 (síncopas ligadas sobre la barra); la hemiolia de cadencia de los minuetos y scherzos (`caracteres.md` §4, `enganche.md` §3) | Sección B (c. 41–44) y la subida de la coda al clímax |

## Búsquedas adicionales

- No hacen falta: el carácter está en `caracteres.md` §4 y el modelo, en el corpus.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - el **bajo inquieto** de las rápidas (Tarantela, Rondó): a un pulso por compás, el bajo cambia en
    cada compás por defecto; aquí repite nota cuando la melodía repite y hace pedales con medida;
  - **rearmonizar la repetición**: A2, A3 y A' repiten el bloque; solo cambia lo que dice el mapa;
  - el **salto de manual** (3.ª–4.ª a nota larga en el tiempo, rellenada bajando);
  - la **plantilla de bajo** (la misma bajada por grados en cada frase);
  - la **escalera** de compases iguales hacia el clímax;
  - el *pianoDin* con compases de más y el `\tempoOculto` mal colocado;
  - la **huella del método** (obras «hechas igual»): no repetir la promesa del ♭6 ni el ♭VI de la coda
    del Rondó; aquí la promesa es rítmica (el tic que falta) y el color del clímax, ♭III.
- De `memoria/perfil-gusto.md`:
  - nada de empezar lento ni grave: el scherzo arranca en el compás 1, en el registro medio del
    violonchelo (Re3–Do5);
  - techo de tempo: un solo tempo (♩. = 76, 76 pulsos por minuto), sin *stretta*;
  - el piano también canta (la cabeza del tema en B, el tema del trío en T2, el canon en A', el trío
    en la coda);
  - los cambios de sección se preparan (retransiciones de 8 compases, nota común);
  - el final se oye como final (CAP con 1̂, *f*, acordes);
  - cuando una idea vuelve, vuelve con algo distinto (el cambio colocado de cada regreso);
  - el clímax «agudo y luego bajar» ya le suena a fórmula: aquí el clímax es armónico y la melodía
    se queda en el registro medio.
