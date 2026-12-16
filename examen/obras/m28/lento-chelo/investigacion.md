# Investigación: Romanza «El eco que responde distinto»

> F1. Técnicas concretas y de dónde vienen. Se emulan técnicas; no se copia ni una nota.

## Perfil de estilo leído

`references/estilos/romantico.md`. Lo que aplica aquí:
- melodía lírica de 8 + 8 con un culminante intenso (la firma: apoyatura cromática en él);
- armonía funcional coloreada: dominantes secundarias, iv prestado y, en el clímax, una sexta aumentada;
- apoyaturas y retardos en las voces superiores, cromatismo de paso en la voz interior;
- ABA′ con A′ reconocible, una capa nueva y más breve; coda sobre pedal de tónica;
- dúo real: el tema pasa al piano en B y el violonchelo le contesta.

## Obra real de andamio (`proc.andamio`)

**Mendelssohn, *Lied ohne Worte* op. 19 n.º 6 (Venetianisches Gondellied), sol menor, 6/8, 46 c.**
(`repertorio/corpus/mendelssohn-op19-6.ly`, leída con `partitura_texto.py`). Mismo carácter (lento compuesto, menor),
mismo compás y casi la misma duración. Es de piano solo: el canto (m.d.) pasa aquí al violonchelo.

- **Esqueleto.**
  - Introducción c. 1–6: la barcarola sola y un lema de 3 notas (Re–Fa–Mi♭–Re) en c. 3–5.
  - A c. 7–17: tema en 3.as y 6.as, 4 + 4 + 3 (extensión), sale a re menor (v).
  - Medio c. 18–25: do menor (iv) y una 7.ª disminuida sobre Fa♯ (c. 22–23), llega a V (c. 25).
  - A′ c. 26–33: el tema vuelve con otra textura; clímax c. 31–32 (sfz Sol5, ~70 %).
  - Coda c. 34–46: cabeza del tema con ecos en 8.as agudas (Re5–Re6, c. 36–39), el lema de la introducción
    (c. 40–42) y pedal de tónica.
- **Mapa de repeticiones.** La cabeza del tema vuelve literal en A′ (c. 26–27) y en la coda (c. 34–35); el lema de
  la intro vuelve literal en la coda (c. 40–42). **Qué cambia debajo en cada regreso**: en A′, el bajo y la textura (la
  barcarola se para: bajo en 8.as en el tiempo, G1–G2, B♭1–B♭2, C2–C3, D2–D3, y acordes a contratiempo en la m.d.);
  en la coda, la textura (la barcarola vuelve y la m.d. añade los ecos en 8.as agudas). Unidades: 4 + 4 + 3 en A, 8
  en el medio, 8 en A′, 13 en la coda.
- **Su bajo.** A: pedal de tónica G2 en el tiempo, con la barcarola encima (la capa que se mueve es la melodía en
  3.as); medio: bajo por saltos de cadencia (C2, F♯2, G2, E♭2, D2); A′: bajo en 8.as por grados, el cambio de la
  reexposición. Clímax en el regreso (78 % según `escalas.md`) con una coda larga que lo descarga.
- **Qué hará la m.d. cuando el canto pase a la cuerda.** En el andamio la m.d. canta en 3.as y 6.as. Aquí el canto lo
  lleva el violonchelo (tenor, La3–La4) y la m.d. hace **el eco**: contesta, en el alto (La4–Re5), en las notas largas
  del violonchelo; en las notas que se mueven del violonchelo, una nota tenida que baja por grados. En B, al revés: la
  m.d. canta y el violonchelo hace el eco (`piano.voz-interior`, `piano.md` §8, técnicas 3 y 4).
- **Proporciones que se toman** (no las notas): intro brevísima; A ~1/3; medio + retransición ~1/4; A′ con el clímax
  hacia el 80 %; coda ≥ 10 %. El encargo limita la intro a 2 c., así que el lema de la intro no existe aquí: el eco
  hace su papel.

## Rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **El eco en el hueco.** Cuando la melodía se queda en una nota larga, la otra voz contesta con la cola de la frase en otro registro, y la contestación cambia un intervalo (el eco «responde distinto»). | Mendelssohn op. 19 n.º 6, c. 36–39 (ecos Re5–Re6 sobre la cabeza del tema); Dvořák op. 75 n.º 4, c. 8 y 14 (la m.d. acaba la frase que el violín deja tenida; `piano.md` §8, técnica 3) | A (la m.d. contesta en c. 3, 5, 7…); B (el violonchelo contesta al piano); coda (el último eco contesta Sol♮ y no Sol♯) |
| 2 | **Del bajo: el regreso con el bajo en 8.as por grados en el tiempo** y la figura parada, bajo la misma melodía. El bajo va en contrario con el canto en la subida al clímax. | Mendelssohn op. 19 n.º 6, c. 26–31 (A′) | A′ (c. 29–36): el bajo deja el arpegio de A y baja por grados en 8.as |
| 3 | **Bajada de lamento a la semicadencia frigia** (i – v6 – iv6 – V, bajo Re–Do–Si♭–La) una sola vez, en el antecedente; el consecuente llega a la cadencia por otro camino (subida 3–4–5–1). | la bajada por grados del bajo bajo una melodía que sube (`dos-voces.md` §2, tipo `grados`: Dvořák op. 75 n.º 1, c. 1–6; Bach BWV 1017/1, c. 1–4) y la semicadencia frigia iv6–V del lamento barroco; una sola vez, para no hacer plantilla (`bajo.plan`) | A, c. 6–9 (antecedente); el consecuente cambia el bajo de la cadencia |
| 4 | **La cumbre del arpegio canta una línea cromática** sobre un bajo quieto o que sube: cada cumbre es una apoyatura que resuelve, y juntas trazan una línea. | Mozart, K. 379, Adagio, c. 13–17 (`piano.md` §8, técnica 2); Chopin op. 27 n.º 2, c. 29 (el semitono dentro del arpegio) | retransición c. 26–28: sobre el pedal de La, la m.d. sube La–Si♭–Si♮–Do♯ |

## Búsquedas adicionales

No hacen falta: el encargo no pide un compositor modelo ni una danza.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - el Nocturno de las dos orillas: la m.d. muda en 39 de 64 c. → aquí la m.d. tiene el eco y una voz tenida que baja;
  - `pianoDin` y `pianoPedal` con compases de más; `\tempoOculto` antes del `s` del compás;
  - B que repite el molde rítmico de A sin segunda línea (coral) → B cambia textura y portador y el violonchelo
    lleva una segunda línea propia (`forma.b-lento`);
  - acordes de la m.d. al unísono con la melodía; voz superior del piano en 8.as con el violonchelo en las cadencias;
  - sensible doblada; 7.as que no bajan; 6.ª aumentada con 5.as de Mozart al resolver (→ Al6 → Cad64 → V);
  - escalera de compases idénticos hacia el clímax; *ff* antes de la cima;
  - quintas con 5.as y 6.as graves en la m.i. por debajo de Si♭1/Fa2;
  - última nota aislada que evoca una cita célebre.
- De `memoria/perfil-gusto.md`:
  - lo cantable y lo que vuelve; el piano cantando en un tramo largo (B);
  - transiciones que se oyen venir (la nota común Fa entre A y B; la retransición sobre La);
  - nada de clímax «agudo y luego bajar» por fórmula: clímax textural, el eco que alcanza a la voz;
  - final que se oiga como cierre (CAP y plagal); nada de lento largo en la cuerda Do;
  - la repetición sin cambio le baja la nota: cada regreso cambia una capa debajo.
