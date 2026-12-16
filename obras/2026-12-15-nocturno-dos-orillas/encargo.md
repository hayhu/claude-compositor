# Encargo: Nocturno de las dos orillas

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo y piano (`violonchelo-piano`) | encargo |
| Estilo | romántico | encargo |
| Carácter / tipo | nocturno (lento cantabile, barcarola nocturna) | semilla 1 entre romanza, elegía y nocturno |
| Tonalidad | fa♯ menor (B en La mayor → re mayor; coda en fa♯ menor con 3.ª de Picardía solo en el acorde final) | semilla 12 (fa♯ menor o La♭/Re♭ mayor) → subtirada 1: fa♯ menor |
| Compás | 6/8 | tiradas 5, 7, 6 (3/4) descartadas, la 12 (9/8) también; tirada nueva entre 4/4, 6/8 y 12/8 → 6/8 |
| Tempo | ♩. = 52 (*Lento cantabile, con moto interno*): un solo tempo base; respiraciones y un *poco più mosso* en B (+8 %) | carácter (nocturno ♩ 50–72; en 6/8, la negra con puntillo a ~52) y gusto: tempo base estable |
| Duración objetivo | ~2 min 45 s (2,5–3 min): a ♩. = 52, un compás de 6/8 dura 2,3 s → ≈ 70 compases | encargo |
| Forma | binaria redondeada con coda: A (a a′) · recitativo · B · A′ · coda, contada por materiales | tiradas 2 y 5 (ternaria) descartadas; **10, binaria redondeada**, aceptada |
| Imagen poética | Dos voces que se buscan y no se encuentran | semilla 7 |
| Recurso firma | Recitativo libre del violonchelo (*senza misura*, solo) como puente | semilla 15 |
| Modo | autónomo | encargo |
| Versión del método | 2.2 (`[obra] version_metodo = 2`) | encargo |

## Petición literal del usuario

> La prueba de generalidad del método. Todo el método 2.2 se ha afinado con un vals rápido. Ahora va una obra de
> carácter opuesto: lento cantabile (romanza, nocturno o elegía; elígelo con semillas); violonchelo y piano; unos
> 2,5–3 minutos; romántico; sin repetir la tonalidad, la forma ni el recurso firma de las 3 últimas obras del
> catálogo. Ten en cuenta el gusto del usuario: no quiere arranques lentos y graves. Un lento puede empezar con
> luz, en un registro medio o agudo del violonchelo y con movimiento interno.

(Resumen del encargo que trae el agente que lanzó la tarea; el usuario no intervino.)

## Semillas tiradas y descartadas

Con `random` (`python -c ...`), en este orden:

- **Carácter → 1, nocturno** (entre 1 nocturno, 2 elegía y 3 romanza, los tres que permite el encargo). Aceptado.
- **Tonalidad → 12**: fa♯ menor, o La♭/Re♭ mayor. Subtirada (1 fa♯ menor, 2 La♭, 3 Re♭) → **1, fa♯ menor**.
  Aceptada: es buena para el violonchelo (Do♯ y Fa♯ en la cuerda La, el La al aire), y no está entre las tres
  últimas (sol menor, sol mayor, do menor).
- **Compás → 5 (3/4)**: descartado. El Vals, la obra que se pone a prueba, era 3/4, y un nocturno en 3/4 a la
  misma pulsación de compás mezclaría el carácter que se quiere separar. Nuevas tiradas: **7, 12, 6**: 3/4, 9/8
  (rareza que el carácter no pide) y 3/4, descartadas por lo mismo. Tirada entre 4/4 (1–4), 6/8 (5–6) y 12/8 (7)
  → **6, 6/8**, aceptado (barcarola nocturna, como el andamio).
- **Forma → 2 (ternaria A B A′ + coda)**: descartada, porque el Vals se encargó como ternaria A B A′ + coda y el
  Scherzo es scherzo–trío–scherzo. Nuevas tiradas: **2, 5** (ternaria otra vez, descartadas), **10, binaria
  redondeada**, aceptada. Se cuenta por materiales (F3.5): A, B y el recitativo de paso.
- **Imagen → 7, «Dos voces que se buscan y no se encuentran»**. Aceptada: el violonchelo y la voz alta del piano
  se contestan, se adelantan y se cruzan; solo se encuentran (cantan juntos el tema) al final.
- **Recurso firma → 15, recitativo libre del violonchelo (*senza misura*, solo) como puente**. Aceptado: no es de
  las tres últimas (armónico fantasma, canon en el regreso, la puerta del Vals).

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`:
  - Csárdás (sol menor → Sol mayor, 2/4, lassú + friss, recurso: el armónico fantasma);
  - Scherzo del reloj (sol mayor, 3/4, scherzo–trío, recurso: canon a un tiempo en el regreso);
  - Vals del último baile (do menor, 3/4, vals ternario / por materiales, recurso: el Mi♮ prometido y la puerta).
- ¿Se repite? **No**: fa♯ menor, 6/8, binaria redondeada con recitativo, recurso del recitativo *senza misura*.
  El encuentro final de las dos voces **no** es un canon: no hay imitación estricta en ningún regreso.
- Gusto (`memoria/perfil-gusto.md`): el arranque no es lento y grave. El violonchelo entra en la cuerda La
  (Do♯4–La4) sobre un balanceo de corcheas del piano (movimiento interno desde el c. 1); el grave (cuerda Do) solo
  como color breve en el recitativo. Final cerrado. ~2:45, en el borde de lo que no se le hizo largo.
