# Investigación: Lento cantabile en re menor

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`: dominantes secundarias (V7/ii en la B), apoyaturas y retardos en las voces
  superiores, cromatismo en las voces interiores por semitonos (la voz interior del piano), pedales en introducción y
  coda, sexta aumentada en el momento culminante, *rubato* con `\tempoOculto`, el violonchelo en la cuerda La para el
  canto y el diálogo real (el tema pasa al piano en la B).

## Obra real de andamio (`proc.andamio`)

- **Mendelssohn, *Venetianisches Gondellied* op. 19 n.º 6** (sol menor, 6/8, *Andante sostenuto*; corpus
  `mendelssohn-op19-6`, 46 c.). Del mismo carácter y compás (paquete lento, F1). Es de piano solo.
- Esqueleto (leído con `montar_ancla2.py ver`): introducción 1–6 (barcarola sola, pedal de i) · A 7–14 (período
  4 + 4 sobre pedal de sol) con extensión cadencial 15–17 · zona media 18–25 (secuencia que pasa por do menor y la
  dominante de sol, pedal de V en 25) · A′ 26–33 (la cabeza del tema, una 8.ª arriba, en arpegio de semicorcheas y con
  el bajo una 8.ª más grave; cadencia en 33) · coda 34–46 (la cabeza del tema dos veces sobre el pedal de i, la
  figura de la introducción y el final). Clímax de registro en 36–39 (re6), ya en la coda.
- Mapa de repeticiones: la introducción vuelve literal en la coda (40–43); la cabeza del tema vuelve tres veces
  (7, 26, 34–35) y **en cada regreso cambia la capa de debajo**: en A′ el bajo baja una 8.ª y la textura pasa a
  semicorcheas; en la coda vuelve sobre el pedal pero con la melodía en otro registro y la respuesta nueva. Unidades:
  4 + 4 + 3 (la extensión cadencial no es múltiplo de 4).
- Su bajo: **pedal** de sol durante todo A (7–17), con la capa que se mueve encima (la melodía que gira y la figura);
  en la zona media **se mueve** (Do → Fa♯ → Sol/Mi♭ → Re: la línea hacia la dominante); en A′ baja al registro grave
  (Sol1–Si♭1–Re2), y en la coda vuelve el pedal. El tipo de línea cambia entre secciones.
- **La m.d. cuando el canto pase a la cuerda** (andamio de piano solo y obra en dúo): en el original la m.d. lleva el
  canto y la m.i. la barcarola entera. En el dúo, la m.d. queda libre: llevará **una voz interior por grados** en el
  alto (Re4–Si♭4 cuando el violonchelo canta en la cuerda La, por encima de él en sus notas graves, por debajo cuando
  sube), que se mueve cuando el violonchelo se queda (`piano.voz-interior`, técnica 2 de `piano.md` §8); en la B, el
  tema de la B (el piano canta, técnica 4).

## Tres rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Del bajo:** pedal de tónica bajo el primer miembro del tema, con la armonía que cambia encima (i–iv64–i) y la voz interior que se mueve por semitono; el bajo se suelta por grados en el segundo miembro (lamento Re–Do–Si♭) y llega a la dominante desde el iv | Mendelssohn op. 19 n.º 6, c. 7–17 (pedal de i bajo el tema); Mozart K. 545, II, c. 1–4 y 6–8 (pedal y subida a la semicadencia, `dos-voces.md` §2) | A (c. 3–18) |
| 2 | En el regreso del tema, la melodía literal y **otro bajo debajo**: una bajada cromática por semitonos (Re–Do♯–Do–Si–Si♭–La) que da otra armonía sin tocar el canto | Dvořák op. 75 n.º 1, c. 45–48 (el bajo cromático La–La♭, Sol–Sol♭, Fa–Mi bajo la melodía literal del regreso) | A′ (c. 31–38) |
| 3 | La figura del piano lleva la armonía y **una de sus notas canta** (la cumbre del arpegio es una apoyatura que resuelve, y juntas trazan una línea por semitonos); el piano expone el tema de la B y la cuerda pasa al contrapunto | Mozart K. 379, Adagio, c. 13–17 (cumbres de la m.d. en apoyatura); Fauré, *Sicilienne* op. 78, c. 51–53, y Schumann op. 28 n.º 2, c. 17–20 (melodía en la m.d., la cuerda en contrapunto) (`piano.md` §8) | A, retransición (voz interior); B (el piano canta) |

## Búsquedas adicionales

- No hacen falta: el encargo no pide danza, modelo ni recurso específico. No se usa la biblioteca de ADN.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - 2.ª aumentada en el bajo (iv6 → V65 en menor: Si♭–Do♯): comprobar la línea del bajo en cada cadencia;
  - 8.as paralelas melodía–bajo en el bajo cromático (Do♯–Re contra Do♯–Re): en el regreso con bajo cromático, mirar
    nota a nota;
  - la sensible doblada en la voz interior y en el violonchelo; acordes de la m.d. que tocan al unísono la nota de la
    melodía; la nota de resolución sonando en otra voz mientras suena la apoyatura;
  - `\tempoOculto` en negras (♩. = 50 → 75), antes del `s` del compás; volver al tempo; agógica con `\markup`;
  - descarga del clímax en un compás; *ff* antes de la cima;
  - finales con notas tenidas sin contenido: la coda con la cabeza y el recuerdo de la B;
  - m.d. muda (el Nocturno: 39 de 64 c.); bajo clavado en lo lento.
- De `memoria/perfil-gusto.md`:
  - el usuario quiere lo cantable y un cierre que se oiga como cierre (nada de final abierto);
  - no le gusta el violonchelo lento en el grave: el canto en la cuerda La (La3–La4, `reg.lento`);
  - los cambios bruscos de sección le pierden: la entrada en la B y la vuelta se preparan;
  - «agudo y luego bajar» le suena a fórmula: el clímax es de ruptura (la cadencia rota del recuerdo), no una escalera
    a la nota más aguda;
  - la repetición sin cambio le baja la nota: cada regreso cambia una capa.
