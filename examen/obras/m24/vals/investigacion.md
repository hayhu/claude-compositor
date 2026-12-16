# Investigación: Vals en la menor «La carta»

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md` y `references/adn/chopin.md` (valses): bajo-acorde-acorde con el bajo como
  línea; notas largas que se mantienen mientras la armonía cambia debajo; voces interiores que se deslizan por
  semitonos sobre un bajo quieto; hemiolia ocasional en la cadencia; colores con función (sexta aumentada en la
  precadencia fuerte, 7.ª disminuida de paso).
- `caracteres.md` §5.2 (vals de concierto): melodía con notas largas que cruzan la barra; el piano varía el
  chunda-chunda (el 3.er tiempo calla); contracantos en el pulgar; nunca el chunda idéntico en todos los compases.

## Obra real de andamio (`proc.andamio`, `obra-completa.md` §1)

- Obra y fuente: Chopin, Vals op. 69 n.º 2 en si menor (corpus: `chopin-op69-2`, Moderato ♩ = 152). Vals en menor,
  forma por bloques de 16 c. con un B en la relativa mayor (re mayor). Solo su forma y su mapa; ni una nota.
- Esqueleto (de las primeras 48 c. que equivalen al encargo): A (c. 1–16, si menor, período 8 + 8: antecedente a
  la dominante, consecuente que cierra en la tónica), A repetido (c. 17–32), B (c. 33–48) en re mayor con otro pie
  (negra con puntillo + corcheas frente a las corcheas de A) y vuelta sobre un pedal de dominante (c. 40–41, Fa♯).
- Mapa de repeticiones: el consecuente repite la frase de 4 c. del antecedente en todas sus capas y cambia la
  cadencia (c. 13–16 frente a 5–8). La vuelta de A (c. 17–32) es literal salvo los últimos 4 c. (otra cadencia):
  un regreso sin cambio debajo, que aquí no cabe (`rep.sin-cambio`; el encargo da 16 c. a A′ y no admite repetir A
  entero). Lo que tomo: el consecuente que repite el bloque y cambia la llegada; B con otro pie; la retransición
  sobre V.
- Su bajo: en A, el bajo se queda en la tónica (Si2) cuatro compases (c. 5–8) mientras la voz interior del acorde
  sube y baja por semitono (Fa♯–Sol♯–Sol–Fa♯): la quietud del bajo, con la capa que se mueve escrita. En B, el bajo
  hace bordaduras alrededor de Re (Re–Do♯–Re) y baja a La al final de cada miembro. Antes del regreso, pedal de
  Fa♯ en 8.as.
- Clases de compás (aprox., 48 c.): literal ~40 %, variado ~10 %, nuevo ~50 % (B). Nuestro mapa: A1 + A2 (el
  consecuente con otro portador), B nuevo, A′ con la melodía literal y otro bajo: literal ~35 %, variado ~30 %,
  nuevo ~35 %. Diferencia mayor de 15 puntos en «variado»: es la regla 9 (`rep.regreso`), que el andamio incumple
  en su vuelta literal; se anota.

## Tres rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Del bajo.** El bajo se queda (nota tenida o repetida en el 1) mientras la armonía cambia encima por una voz interior que se desliza por semitono; en el regreso, otro tipo de línea: una bajada por grados (La–Sol–Fa–Mi) en contrario con la cabeza del tema | Chopin op. 69/2, c. 5–8 (bajo quieto y voz interior cromática); `dos-voces.md` §7 | A1 (c. 3–4, el bajo se queda en Re bajo iv → iiø65); A′ (c. 33–36, bajada por grados) |
| 2 | La nota larga de la melodía que cruza la barra y se hace retardo sobre el bajo que cambia (4–3, 9–8, 7–6) | Chopin, valses (notas largas que esperan); `caracteres.md` §5.2 | La célula del tema (candidato A) y el clímax (la cima tenida dos compases sobre el bajo que sube) |
| 3 | Hemiolia en la llegada fuerte de la sección central: dos compases de 3/4 leídos como tres blancas, con la cima tenida y el bajo que sube por semitono | Chopin, valses («melodía en hemiolia ocasional», `adn/chopin.md` §4); Brahms, op. 39 | B2, c. 27–28 (el clímax) |
| 4 | El piano varía el chunda: el 3.er tiempo calla en B y la m.d. lleva un contracanto en blancas; en el consecuente de A, el piano toma el tema | `caracteres.md` §5.2 y §0; `obra-completa.md` §11 | B (textura), A2 (portador) |

## Búsquedas adicionales

- No hacen falta: el encargo es un vals romántico; la ficha `caracteres.md` §5.2 y `adn/chopin.md` bastan.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - el salto de manual (3.ª–6.ª al tiempo fuerte, larga, rellenada bajando); en el Vals anterior, 17 veces;
  - el piano cambiante (un papel nuevo cada 1,6 c.: «catálogo»); una figura por sección;
  - seis cadencias por Cad64–V7 (`cad.formula`): Cad64 y 6.ª aumentada solo en la llegada fuerte (A′);
  - el clímax en bloques que borran el vals (`clim.caracter`): el bajo en el 1 y el acorde en el 2–3 siguen en la
    hemiolia;
  - la sensible doblada; la 7.ª que no baja; acordes de la m.d. al unísono con la melodía;
  - el regreso quieto (bloque sin cambio debajo) y la repetición anidada;
  - `pianoDin`/`pianoPedal` con compases de más; `\tempoOculto` antes del `s` del compás.
- De `memoria/perfil-gusto.md`:
  - le gusta el piano cantando: el piano toma el tema en el consecuente de A;
  - los cambios de sección bruscos le pierden: la entrada de B se prepara (la cadencia de A deja el Do5 del violín,
    que es la tónica de B) y la vuelta, con una retransición sobre V que liquida la cabeza;
  - el clímax «agudo y luego bajar» ya le suena a fórmula: la cima se queda tenida mientras sube el bajo, y la bajada
    es la cabeza del tema liquidada, no una escala;
  - los finales abiertos le suenan a no saber terminar: el recurso firma se resuelve, la última nota es La.
