# Investigación: Nocturno en re menor («Sombras junto al fuego»)

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca** se copian temas ni
> pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`: canto en la cuerda La del violonchelo (§5); apoyaturas y retardos en las voces
  superiores y cromatismo por semitonos en las interiores (§2); la 6.ª aumentada en el momento culminante (§2);
  dúo real, con el tema que pasa del violonchelo al piano y vuelve (§5); un solo clímax, preparado por oleadas, y
  descenso a una coda íntima sobre pedal de tónica (§6–§7); nada de Alberti continuo (§8).
- Paquete `references/paquetes/lento.md`, entero; plan modelo `artefactos/plan-lento.toml`.

## Obra real de andamio (`proc.andamio`)

- **Schumann, Romanza op. 28 n.º 2** (fa♯ mayor, 6/8, *Einfach*), `repertorio/corpus/schumann-op28-2.ly`, leída con
  su ficha `references/lecturas/schumann-op28-2.md`. Mismo compás y carácter (romanza lenta en 6/8), duración
  parecida (34 c. de edición), ternaria pequeña. No se toma ni una nota: tonalidad, modo, tema y figura son otros.
- **Esqueleto**: A 8 c. (repetido: 16) · B 8 + puerta 1 · A′ 7 que se desvía al calderón · cadenza 6 · coda 4.
  Tonalidades: Fa♯ → do♯ (A); sol♯ m, re♯ m, napolitana (B); Fa♯ (A′). Picos: armónico en B (57 %) y de registro en
  la cadenza (79 %).
- **Mapa de repeticiones**: A vuelve literal la primera vez (repetición escrita); en A′ los c. 1–4 vuelven literales
  pero **sobre el bajo de dominante** (otra capa debajo) y desde el c. 5 se desvían hacia la cima; la coda trae solo
  la cabeza (regresos que menguan: 8, 8, 4, 2).
- **Su bajo**: A, pedal de tónica cada medio compás (c. 1–4) y bajada por dominantes secundarias (c. 5–8); B, el bajo
  en 8.as **canta** (sube cromático hacia la napolitana); A′, pedal de dominante bajo el tema (el regreso se
  desliza). Cuando el bajo se queda, se mueve el dúo de 3.as del centro y el halo de semicorcheas.
- **Qué hará la m.d. cuando el canto pase a la cuerda** (el andamio es de piano solo): el tenor de Schumann es aquí
  el violonchelo. La m.d. toma el **halo por encima** (una voz lenta que se mueve cuando el violonchelo se queda) y
  la m.i. la figura abierta del centro, con la 10.ª (P1). En B, como en Schumann, la textura se da la vuelta: la m.d.
  canta arriba y el violonchelo dialoga en su registro de canto (P2).
- **Dos lecciones que se toman** (técnica, no notas): el contraste de B por **inversión de la textura** (no por
  material nuevo: B deriva de la cabeza de A) y el **regreso que se desliza sobre la dominante** (el tema entra sobre
  el 6/4 antes de que el bajo llegue a la tónica).

## Rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Del bajo.** Bajo que se queda en la tónica cuatro compases (pedal con una nota de paso, D–C♯–A–D) mientras el violonchelo canta la idea básica y su versión en dominante; en la continuación el bajo se pone en marcha por quintas (iv–VII–III–VI–ii°–V), un eslabón por medio compás: la quietud al principio, la marcha hacia la cadencia | Schumann op. 28/2, c. 1–8 (pedal de tónica y bajada por dominantes secundarias); `dos-voces.md` §2 (`mixto`) | A, c. 3–10 y 11–18 |
| 2 | **Del bajo, en el regreso.** La misma melodía con otro bajo: el tema entra sobre el pedal de dominante (6/4 que se resuelve a V) y el bajo sube después por grados (Mi–Fa–Sol) y baja en cuña (Sol–Fa–Re–Si♭–La) mientras la melodía sube a la cima: un bajo por grados, una nota por compás, bajo notas largas | Schumann op. 28/2, c. 26–27 (regreso sobre la dominante); Dvořák op. 75 n.º 1 (bajo que baja por grados una nota por compás, `esquemas-de-frase.md` §4.3) | A′, c. 31–39 (P5, P4) |
| 3 | **La figura lleva la armonía y una de sus notas canta**: dentro de la figura abierta de la m.i., una nota sube por semitono hacia el acorde siguiente; y la m.d., cuando el violonchelo se queda en su nota larga, mueve una voz por grados en negra con puntillo | Mozart K. 379, Adagio, c. 13–17; Chopin op. 27 n.º 2, c. 29 (`piano.md` §8, técnica 2) | A, A′ y coda (P1) |
| 4 | **La melodía en el piano y la cuerda en contrapunto, por miembros**: el piano canta un miembro de 2 c., la cuerda contesta con el siguiente; en la segunda frase se cambian los papeles | Fauré, *Sicilienne* op. 78, c. 51–53 (violonchelo como línea contraria bajo el canto del piano); dúo romántico (`piano.md` §8, técnica 4) | B, c. 19–27 (P2) |
| 5 | **La 6.ª aumentada como predominante alargado** que resuelve al 6/4 cadencial, sobre la cima tenida del solista: la nota larga se queda mientras la armonía cambia debajo (iv6 → 6.ª aumentada italiana) | `estilos/romantico.md` §2; Schumann op. 28/2, la napolitana como meta de la subida de B (c. 24) | clímax, c. 37–38 (P4) |

## Búsquedas adicionales

- La hemiolia en 6/8 (recurso firma): un compás de 6/8 reagrupado en tres negras; es la cadencia de Brahms y de
  Schumann. Aquí: las manos del piano siguen en corcheas, pero agrupadas de dos en dos (bajo + nota del acorde), y la
  melodía y el bajo cambian en cada negra. No hace falta ADN (no es un encargo «a la manera de»).

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - 2.ª aumentada en el bajo iv6 → V6/5 en menor (Si♭ → Do♯): en la continuación de A se evita con la marcha por
    quintas.
  - Contraste de B con el molde rítmico de A: B tiene su propio pie (anacrusa con puntillo, `e. s e`).
  - Sensible doblada en la m.d. y en el violonchelo; la 7.ª que sube (G4 de la V7 debe bajar a F4).
  - Acordes de m.d. cuya voz superior coincide al unísono con la melodía: el halo va por encima del violonchelo,
    nunca a su altura.
  - Descarga del clímax en un compás; *ff* antes de la cima.
  - `pianoDin` y `pianoPedal` con compases de más; `\tempoOculto` antes del `s` del compás.
  - Lento y grave al empezar: el violonchelo canta en la cuerda La (La3–Si♭4), nunca abre en Do o Sol.
- De `memoria/perfil-gusto.md`: los cambios bruscos de sección le pierden (las costuras se preparan: la figura de B
  se anticipa en el c. 18 y el regreso se desliza sobre la dominante); el clímax «agudo y luego bajar» le suena a
  fórmula (aquí el clímax es de textura en cuña y la cima se sostiene mientras cambia la armonía); quiere un final
  que cierre (CAP en la tónica con hemiolia y coda plagal sobre pedal); le gusta el piano cantando (B).
