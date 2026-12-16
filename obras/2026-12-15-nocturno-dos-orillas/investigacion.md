# Investigación: Nocturno de las dos orillas

> F1. Perfil de estilo: `references/estilos/romantico.md`. Memorias: `memoria/perfil-gusto.md`, `memoria/errores-frecuentes.md`.

## 1. El andamio: Mendelssohn, *Venetianisches Gondellied* op. 30 n.º 6 (fa♯ menor, 6/8)

`repertorio/corpus/mendelssohn-op30-6.ly` (77 c. con la repetición desplegada; Allegretto tranquillo, ♩ = 78, es
decir ♩. = 52: el tempo de esta obra). Fuera de la prueba apartada. Es una barcarola nocturna en la misma tonalidad,
compás y tempo, de ~2:45. Se toma la forma, las proporciones y el mapa de repetición; ni una nota.

Mapa (clases de `anatomia.py mapa`: N nueva, L literal, V variada, T transportada, TEX misma melodía con otra textura):

| Compases | Qué es | Clase | Qué cambia debajo |
|---|---|---|---|
| 1–2 | la figura de barcarola del piano, sola (bajo Fa♯2 en el 1 y acordes en corcheas) | N | — |
| 3–6 | dos «llamadas» largas (Mi♯4, Sol♯4, *f* con acento) sobre la figura; anacrusa al tema | N | — |
| 7–12 | el tema (6 c.): Do♯5 tenido y repetido sobre la barra, carrera de corcheas desde La5, cadencia | N | — |
| 13–18 | las llamadas una 8.ª arriba y el tema otra vez | L/V, **TEX** | la m.d. dobla y abre el registro; el bajo, igual |
| 19–28 | continuación: el canto **a dos voces en terceras** (c. 23–28), el bajo sube Do♯–Fa♯–Mi–La–Fa♯ (Re♯°) | N | — |
| 29–34 | las llamadas en la dominante, *ff* | T | transporte y dinámica |
| 35–40 | el tema en do♯ menor, una 8.ª arriba | L/V | transporte, registro |
| 41–64 | repetición de signo de 19–42 | L | ninguna (signo) |
| 65–77 | coda: idea cadencial nueva liquidada dos veces; las llamadas al final | N, r | — |

Lo que enseña:
- **Un motor único**: la misma figura de barcarola en la m.i. de principio a fin; lo que cambia es la armonía, el
  registro de la m.d. y la dinámica. «Variar mucho exige un motor único» (`obra-completa.md` §2).
- **Las llamadas** (notas largas acentuadas) abren, vuelven en la dominante antes del tema transportado y cierran.
  Son el hilo de las costuras.
- El tema es breve (6 c.) y vuelve 4 veces; el canto en terceras (dos voces juntas) es la sección central.
- La repetición de 19–42 es de signo: la única sin cambio debajo, y es lejana.

Proporciones del modelo (sin la repetición de signo): introducción 8 %, tema y su repetición 23 %, centro 40 %,
coda 25 %. Nosotros, sin signo de repetición: más tema (las dos voces que lo cantan por separado) y una coda del
~15 % con el material de B en la tónica.

## 2. Tres rasgos técnicos que se emulan

1. **El motor que dura una sección y la llamada que cose** (Mendelssohn op. 30/6, c. 1–6, 29–33, 76). La figura
   de barcarola del piano empieza sola en el c. 1 (movimiento interno desde el principio, en el registro medio) y se
   sostiene toda la sección A; la llamada (una nota larga del violonchelo que se queda mientras la armonía cambia
   debajo) abre el tema, vuelve como bisagra antes de A′ (al final del recitativo) y cierra la coda. *Dónde*: Intro,
   A1, final del recitativo, coda.
2. **El canto a dos voces en terceras y sextas, guardado** (Mendelssohn op. 30/6, c. 23–28; Schumann, Romanza op.
   28 n.º 2, donde el canto va en las voces centrales, en terceras y sextas entre los pulgares). Aquí es la promesa
   de la imagen: el violonchelo y la voz alta del piano cantan por separado (se contestan, se adelantan) y solo en
   la coda cantan juntos, en 10.as y 6.as. *Dónde*: coda (c. final −10).
3. **El bajo que se queda y luego sube contra la melodía que baja** (Mendelssohn op. 30/6, c. 7–12 frente a
   19–28). En el tema, el bajo hace pedal de tónica en el 1 de cada compás mientras una voz interior se mueve
   (Mi♯–Fa♯) y solo se mueve hacia la cadencia; en la continuación, sube por grados Do♯–Fa♯–Mi–La bajo el canto.
   Aquí: en A1 el bajo se queda dos compases en Fa♯ (con la figura que se mueve) y después **sube** por grados hasta
   la dominante mientras el violonchelo baja (contrario largo, oblicuo dentro de cada compás); en A′, bajo la misma
   melodía, el bajo es otro tipo de línea (baja por semitonos desde la tónica: la regla 9 en el regreso); en B,
   arpegio con meta. *Dónde*: A1, A′ y B (el tipo cambia de una sección a la siguiente).

Otros apoyos (técnica, no material): Fauré, *Élégie* op. 24 (el tema que vuelve tras el clímax, más breve; la
cima sostenida en nota larga y la descarga gradual); Chopin, nocturno op. 27 n.º 2 (la apoyatura larga en el
culminante de la frase; el bajo en arpegios amplios con una nota grave que hace línea).

## 3. Lo que dice el gusto del usuario (`memoria/perfil-gusto.md`)

- No abrir lento y grave: el violonchelo entra en la cuerda La (Do♯4–La4), el piano con movimiento (la barcarola)
  desde el c. 1. El grave (cuerda Do) solo como color, dentro del recitativo, y breve.
- Lo cantable y familiar, la melodía que vuelve: el tema entero ≥ 2 veces y su cabeza muchas.
- Le gusta el piano cantando: el piano toma el tema (transición) y canta con el violonchelo en la coda.
- Los cambios bruscos de sección le pierden: el recitativo se prepara (la figura del piano se deshace antes) y la
  vuelta del tema se oye venir (la llamada).
- El clímax «agudo y luego bajar» le suena a fórmula: el clímax será **armónico** (la promesa, la napolitana, en el
  punto de máxima espera), con la cima de registro y la de dinámica separadas.
- Final cerrado: CAP con 1̂ en el violonchelo y el piano juntos.
- ~2:30–2:45: no más.
- Lo lento y sin contraste le aburre: B con su propio pie (hemiolia contra la barcarola) y *poco più mosso*.

## 4. Errores frecuentes que amenazan esta obra (`memoria/errores-frecuentes.md`)

| Error | Por qué amenaza aquí | Cómo se evita |
|---|---|---|
| Lento y grave al empezar (Csárdás) | nocturno, violonchelo | tema en la cuerda La; el grave, color breve en el recitativo |
| Bajo clavado en las lentas (`[bajo clavado]`) | la barcarola invita a la pedal de tónica | pedal ≤ 2 c. con su capa que se mueve; un tipo de línea por sección |
| Acompañamiento idéntico de principio a fin | el andamio tiene un solo motor | una figura por material; A′ cambia la figura (regla 9) |
| El salto de manual (3.ª–6.ª a nota larga en tiempo fuerte, rellenado) | los nocturnos lo piden | el salto del maestro: la 8.ª abajo, a contratiempo, a nota breve, desde la nota larga |
| Clímax «agudo y luego bajar» | lírico | clímax armónico (N6) con la cima de registro en otro sitio |
| Final abierto | la imagen («no se encuentran») lo sugiere | la imagen queda en la penúltima frase; la última cierra con CAP |
| Cambios de sección bruscos | el recitativo *senza misura* es un corte | la figura se liquida antes; la llamada lo cose |
| La huella del método (todo «hecho igual») | 4/4 de la serie de obras 2.x en vals | otro compás, otro tipo de clímax, el recitativo |
| Dinámica en notas ligadas / reguladores sobre una nota tenida | notas largas del canto | reguladores repartidos en varias notas |
| `\tempoOculto` en negras | 6/8 con ♩. | ♩. = 52 → `\tempoOculto 78` |
