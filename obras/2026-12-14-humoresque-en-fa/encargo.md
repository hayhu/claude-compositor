# Encargo: Humoresque en fa

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo-piano | encargo |
| Estilo | romántico (tardío, de pieza de carácter: Dvořák, Squire, Popper) | perfil de gusto y encargo (modelo: Dvořák op. 101 n.º 7) |
| Carácter / tipo | *Humoresque*: juguetón y tierno a la vez; ritmo con puntillo, *rubato*, humor e ironía | encargo |
| Tonalidad | fa mayor; sección central en re menor (la relativa), más apasionada | encargo («puede ser en re menor»); se acepta: la relativa cambia el modo sin cambiar la armadura, y así el contraste lo hacen el carácter, la textura y el registro, no la armadura |
| Compás | 2/4 | encargo |
| Tempo | *Poco lento e grazioso*, ♩ = 66; B *Poco più mosso, appassionato*, ♩ = 76 | encargo (*Poco lento e grazioso*). ♩ = 66 y no 48 (la transcripción citada en `caracteres.md` §1): el encargo dice que es de las primeras obras **no lentas** del catálogo, y a 48 el puntillo se arrastra. B, más rápida, para que el contraste sea también de pulso |
| Duración objetivo | ≈ 2:45 (88 compases) | encargo (2½–3½ min). Se queda en la parte baja porque el perfil dice que 2:55 ya se le hizo «algo larga» |
| Forma | Ternaria A B A' + coda, con introducción y puente: Intro · A1 A2 · puente · B1 B2 B3 · retransición · A' · coda | encargo (ternaria con centro en menor) |
| Imagen poética | «Un eco que responde distinto» | semilla §5 → 18 |
| Recurso firma | Mediante cromática en la entrada de B, por nota común: el La del violonchelo se queda solo y el piano lo convierte de 3.ª de fa mayor en fundamental de La mayor (dominante de re menor). Vuelve, al revés, en la retransición y es el último guiño de la coda | semilla §6 → 3 (tras descartar la 2) |
| Modo | autónomo | encargo |

## Petición literal del usuario

> Una *Humoresque* para violonchelo y piano, en fa mayor, 2/4, *Poco lento e grazioso*, de unos
> 2½–3½ minutos. Carácter juguetón y tierno a la vez; ritmo con puntillo, *rubato*, humor e ironía.
> Forma ternaria con una sección central en menor que contraste de verdad; puede ser en re menor,
> más apasionada. Es de las primeras obras no lentas del catálogo.
>
> El listón: lo que generamos suena a «una melodía decente, muy de organillo». Pide «entidad de obra
> musical»: armonía con oficio (dominantes secundarias, mixtura, cromatismo de voz interior,
> retardos, cadencias evitadas, algún giro inesperado con gracia), frases no cuadradas, piano con
> escritura real (contracantos, imitación de la célula, diálogo, figura que cambia), forma con
> contraste y desarrollo de la célula (el regreso de A transformado), violonchelo idiomático
> (cuerda La aguda y cuerda Do, *pizzicato* con gracia, *glissando* puntual, armónicos naturales) y
> una coda con un último guiño.

## Semillas tiradas y descartadas

Tiradas con `random.SystemRandom` el 14-12-2026. El encargo fija plantilla, carácter, tonalidad,
compás, forma y modo: solo quedan libres la imagen y el recurso firma.
- imagen 18 → «Un eco que responde distinto»: **aceptada**. Le va a una *Humoresque* hecha de
  diálogo: el piano contesta a la célula del violonchelo, pero nunca igual (otra altura, otro modo,
  otra armonía). Da también el recurso del puente: la misma nota, otra respuesta.
- recurso firma 2 → pedal de dominante muy prolongado antes del regreso: **descartado**. Es el
  recurso firma de «En vela», y el usuario ya oyó que dos obras estaban «hechas igual». Además, la
  retransición de una *Humoresque* pide ligereza (falsas entradas), no 8 compases de pedal.
- recurso firma 3 → mediante cromática sorprendente en la entrada de B: **aceptado**. Se realiza
  con la imagen: el violonchelo sostiene La (la 3.ª de fa) y el piano le pone debajo La mayor (la
  dominante de re menor). La célula del tema, que el piano toca en ese momento (Do–La–Sol♯–La),
  cambia una sola nota (Do → Do♯) y se convierte en otra cosa. Es el eco que responde distinto.
- (sobrante) imagen 12 → «Despedida en un andén»: no se usa; se tiró de más por si la primera
  chocaba con el carácter.

## Comprobación contra el catálogo

Últimas 3 obras de `obras/catalogo.md`:
- Arioso en re: re mayor, 4/4, A1 A2 B1 B2 A3, retardos 7–6.
- Largo en do: do menor, 4/4, ritornello, motor de corcheas.
- Romanza en sol: sol mayor (sol menor en B), 4/4, A1 A2 B A3 coda, tema pentatónico.

No se repite la tonalidad (fa mayor es nueva), ni el compás (2/4 es nuevo), ni el recurso firma. La
forma ternaria con B en menor se parece a la Romanza en sol (B en el homónimo): aquí B va a la
**relativa**, más rápida, con otra textura y otro registro. El tipo de clímax de las tres últimas
fue registral agudo; aquí será **grave y oscuro** (ver `plan.toml`, `[climax]`).

**La huella del método** (`memoria/errores-frecuentes.md`, H8): la Romanza y el Largo se oyeron
«hechos igual» (un acorde por compás, período cuadrado, el tema que vuelve igual). Esta obra cambia
las tres cosas: oraciones con continuación que se fragmenta y se alarga (10 y 12 compases), ritmo
armónico que se acelera en las continuaciones y un regreso en que el tema pasa al piano, con el
violonchelo en *pizzicato*, y después vuelve reharmonizado con una voz interior cromática.
