# Encargo: Vals del último baile

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`violin-piano`) | semilla (1 = violonchelo, 2 = violín; salió 2) |
| Estilo | romántico | encargo (por defecto) |
| Carácter / tipo | vals de concierto (vals brillante): A con fuoco, B *cantabile* | semilla (ver abajo) y criterio: «energía y lirismo» |
| Tonalidad | do menor (B en mi mayor, mediante cromática; la coda en do mayor) | semilla 5 (do menor) |
| Compás | 3/4 | lo impone el vals (`semillas.md`, dependencias) |
| Tempo | ♩ = 144, un solo tempo base (*Tempo di valse, con fuoco*); solo respiraciones y un *poco allargando* en el clímax | gusto conocido: lo rápido, como mucho ♩ ≈ 144, tempo base estable |
| Duración objetivo | ~2 min 30 s (2–3 min): ≈ 120 compases a 48 compases por minuto | encargo |
| Forma | ternaria A B A′ + coda (B vuelve en la coda en la tónica, plantilla «brillante») | semilla 3 (la 9, variaciones, descartada) |
| Imagen poética | El último baile en un salón que van a cerrar | semilla 3 (la 17 descartada) |
| Recurso firma | Mediante cromática sorprendente en la entrada de B (Sol → Mi por la nota común Si) | semilla 3 |
| Modo | autónomo | encargo |
| Versión del método | 2.1 (dúo primero; `[obra] version_metodo = 2`) | encargo |

## Petición literal del usuario

> Obra nueva con el método 2.1, en modo autónomo. El usuario no está en el bucle. Gusto conocido: el Rondó
> brillante es su favorito; no le gustan los comienzos lentos y graves; lo rápido, como mucho a ♩ ≈ 144; un tempo
> base estable. Decide con las semillas instrumento (violín o violonchelo con piano), carácter, forma y tonalidad, sin
> repetir las últimas obras del catálogo. Algo con energía y lirismo, de 2–3 minutos. Andamio: una obra real del
> mismo carácter, con su mapa de repetición y con lo que cambia debajo en cada regreso.

(Resumen del encargo que trae el agente que lanzó la tarea; el usuario no intervino.)

## Semillas tiradas y descartadas

Con `random.SystemRandom` (`python -c ...`), en este orden:

- **Carácter, 1.ª tirada → 1, 6, 9, 5.**
  - 1 nocturno, 6 barcarola y 9 serenata: descartados, porque son lentos o de *Allegretto* sin energía, y el encargo
    pide energía y lirismo.
  - 5 vals: dudé por el «oom-pah» (el analizador lo limita a ≤ 15 % en lo rápido) y volví a tirar: **7, 11, 10, 8, 2**.
    El 7 (scherzo) repite la última obra; el 11 (danza) no tiene modelo con energía y lirismo en el corpus local (la
    polonesa, que sería la danza natural, no tiene partitura en `repertorio/`, y no se descarga nada).
  - **Se vuelve al vals (5)**: su andamio, Chopin op. 64 n.º 1, está en el corpus, y tiene justo las dos caras del
    encargo (A *molto vivace* en movimiento perpetuo y trío *sostenuto*). El riesgo del «oom-pah» se asume como
    regla de textura: el vals lo hace la m.i. sola (bajo y acorde), y la m.d. canta o contesta (piano socio).
- **Instrumento → 2**: violín.
- **Tonalidad → 5, 10, 11, 12**: **5, do menor**, aceptada (no está entre las últimas tres: sol menor, sol mayor, la
  mayor).
- **Compás**: no se usa la tirada (4, 11, 11); el vals impone 3/4.
- **Forma → 9, 3, 10, 2.**
  - 9, tema y variaciones: descartada. Con el tempo del vals, en 2–3 minutos el tema de 16 sonaría 5–6 veces
    seguidas, por encima del techo de densidad, y el encargo pide dos caracteres, no uno variado.
  - **3, ternaria**: aceptada.
- **Imagen → 17, 3, 8.**
  - 17, «la primera luz después de una enfermedad»: descartada, porque ya dio título a la obra 1 («Primera luz»).
  - **3, «el último baile en un salón que van a cerrar»**: aceptada; es la imagen de un vals.
- **Recurso firma → 3, 2, 4, 12**: **3, mediante cromática sorprendente en la entrada de B**, aceptada (el 4, canon,
  fue el del Scherzo).

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`:
  - Rondó brillante (la mayor, 2/4, rondó, violín);
  - Csárdás (sol menor, 2/4, lassú + friss, violonchelo);
  - Scherzo del reloj (sol mayor, 3/4 a un pulso, scherzo con trío, violonchelo).
- **Tonalidad**: do menor no se repite.
- **Forma**: ternaria con B que vuelve en la coda en la tónica. El Scherzo era scherzo–trío–scherzo, también ternario,
  pero su trío no vuelve y su A se repetía; aquí B es un canto en una mediante cromática, y la coda lo transfigura en
  do mayor. Se anota como parecido de forma a vigilar: el mapa interior será distinto (F3).
- **Recurso firma**: la mediante cromática no se ha usado (Fa♮ del Rondó, armónico de la Csárdás, canon del Scherzo).
- **Carácter**: no hay ningún vals en el catálogo. El compás de 3/4 coincide con el Scherzo, pero el vals se siente en
  tres negras (♩ = 144) y no a un pulso (♩. = 76).
