# Investigación: Tarantela en mi menor

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo y referencias leídas

- `references/estilos/romantico.md`: dominantes secundarias (V7/IV, V/V), intercambio modal (iv y ♭VI
  en mayor), N6 y sextas aumentadas en los culminantes, retardos en las voces superiores, diálogo
  real cuerda–piano, *pizz.* en los pasajes ligeros, rango dinámico amplio.
- `references/caracteres.md` §0 (cómo no sonar a organillo), §2 (tarantela), §8.2 (duraciones) y §8.3
  (qué da «entidad de obra»).
- `references/adn/beethoven.md`: motivo obstinado llevado a todas las voces, *sforzandi* en parte
  débil, retransición con pedal de V y *crescendo* largo, 2.º tema en III, unísono *ff* como gesto,
  coda «de martillo» con cadencias repetidas, diálogo de iguales (modelo op. 69 y op. 47).
- `docs/investigacion/ejes-de-riqueza.md`: la conclusión es combinar a la vez los tres ejes (armonía,
  frase, textura del piano), nunca uno solo.
- `docs/investigacion/cuaderno-bocetos.md`: escribir ≥ 8 candidatos de tema; preferir el que hace
  volver la célula (el IC a corto plazo más bajo), porque es el que al usuario se le quedó.

## Tres rasgos técnicos que emularemos

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **El motor de corcheas se reparte entre los dos instrumentos**: ninguno lo lleva siempre. Cuando el violín corre, el piano marca acentos o acordes cortos; cuando el violín sostiene o calla, el piano toma las corcheas y la célula. En el desarrollo, imitación estrecha (canon a un compás) de la célula entre el violín y la m.d. | Beethoven, Sonata op. 47 «Kreutzer», III *Presto* (M-923): el piano y el violín se pasan el moto perpetuo y el tema, como iguales (`adn/beethoven.md` §5) | Transición (c. 25–34), desarrollo D1 (canon, c. 63–72), reexposición del tema 1 con los papeles cambiados (el piano canta el tema y el violín hace el contracanto en corcheas, c. 105–118) |
| 2 | **Romper el pulso del 6/8 antes de acelerar**: un tramo en el que el 6/8 se agrupa en negras (3/4 dentro del 6/8, hemiolia) y una **parada *Adagio*** justo antes del último *Presto* | *Kreutzer*, III: episodios en 2/4 dentro del 6/8 (hacia los cc. 120–140 y 405–425) y paradas *Adagio* antes del *Presto* final (M-923, hacia los cc. 485–500), según `caracteres.md` §0 y §2 | Clímax con hemiolia sobre la 6.ª alemana (c. 100–102); parada *Adagio* tras el 2.º tema en mayor (c. 138–140), antes de la *stretta* (c. 141) |
| 3 | **Un *Maggiore* cantabile como sección contrastante, con otra textura y otro golpe de arco**, y una coda de acordes | Wieniawski, *Scherzo-Tarantelle* op. 16 (*Cantabile* en re mayor y *Maggiore*; coda con acordes [10] en `caracteres.md`); Squire, *Tarantella* para violonchelo: el carácter queda definido en los primeros compases y el final tiene gracia (`repertorio-referencia.md` §3) | 2.º tema (sol mayor, c. 35–54, *legato* en la cuerda Sol) y su vuelta en mi mayor (c. 119–137: el piano canta, el violín en *pizzicato*); lema *ff* al unísono en el c. 1–2; coda con acordes del violín (c. 159–170) |

Rasgo complementario, del §0 de `caracteres.md`: el «chunda-chunda» bien hecho (Chopin, mazurca
op. 6/1, M-1687: bajo en el 1.º, acorde en el 2.º y **nada en el 3.º**; la figura cambia a los pocos
compases). Aplicado al bajo de tarantela: bajo en las partes 1 y 4 que es una **línea** (inversiones,
notas de paso), acordes cortos por debajo del violín, y la figura se interrumpe en las cadencias
(silencio, bajo solo o acorde tenido).

## Búsquedas adicionales (si el encargo pide algo específico)

- ¿Qué técnicas tiene el modelo, el *Presto* de la *Kreutzer*? → `caracteres.md` §2 y §0 (M-923, con
  sus compases) y `adn/beethoven.md` → los rasgos 1 y 2. **No se copia**: ni su tema (notas repetidas
  con bordadura superior y arpegio descendente) ni su acorde *ff* inicial con calderón. Nuestro lema
  inicial es la célula propia, al unísono, y la armonía de apertura es otra.
- ¿Qué cuerda y qué arco? → `caracteres.md` §2 y `cuerdas.md` §2–§4: *spiccato* en el centro del arco
  en *p–mf*; *martelé* en *f*; nunca *spiccato* en notas largas ni en *f*; dobles cuerdas de 3.as y
  6.as o con cuerda al aire; acordes de 3–4 notas, en *f* y con cuerdas al aire.
- ¿Cuántos compases? → `caracteres.md` §8.2: 3 min a ♩. = 150 ≈ 225 compases. A ♩. = 138, con el 2.º
  tema de la reexposición más lento, 170 compases dan ≈ 2 min 35 s.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - **acompañamiento idéntico** (el organillo puro en una tarantela): una figura por sección, y
    dentro de la sección, interrupciones; el analizador avisa a partir de 12 compases iguales;
  - **bajo en rejilla**: en 6/8 la tentación es el bajo en 1 y 4 en todos los compases. El analizador
    avisa con > 45 % de compases con el mismo ritmo de bajo o 12 seguidos;
  - **pocos acordes invertidos** (umbral 30 %): el plan lleva V65, i6, V65/x e inversiones de paso;
  - **sensible doblada** en las dominantes secundarias: la lleva una sola voz;
  - **cifrados con 7.ª que suenan sin ella** y 7.ª que no baja;
  - **escalera**: secuencias de 2–3 eslabones como mucho, rotas;
  - **ff antes de la cima** y **descarga del clímax en un compás**: el *ff* se reserva al clímax y la
    reexposición entra en *f*, sin hueco;
  - **8.as paralelas** del bajo con la melodía cuando la melodía salta a la 5.ª;
  - **acordes de la m.d. al unísono con la melodía**: los acordes, por debajo de la nota más grave
    del violín en ese compás;
  - **la huella del método** (H8): «un acorde por compás, la melodía encima». Aquí el ritmo armónico
    cambia: 1 por compás en la presentación, 2 en la continuación, 1 cada 2–4 compases en los pedales;
  - **«rit.»/«a tempo» en texto plano** y `\tempoOculto` mal colocado: la agógica, como `\markup` y
    escalones invisibles; volver siempre al tempo.
- De `memoria/perfil-gusto.md`:
  - **transiciones que se oyen venir**: cada cambio de sección se prepara (anticipar la figura,
    *rit.*, pivote, liquidar);
  - **la repetición sin cambio baja la nota**: cada vuelta de la célula, con otra textura, registro,
    armonía o instrumento;
  - **le gusta el piano cantando**: el piano lleva el tema en la reexposición y el 2.º tema en mayor;
  - **los finales abiertos le suenan a no saber terminar**: CAP en la tónica, con acordes;
  - **el clímax «agudo y luego bajar» ya le suena a fórmula**: el clímax es rítmico;
  - **«memorable no basta»**: la célula que vuelve, pero con riqueza a la vez en armonía, frase y
    textura.
