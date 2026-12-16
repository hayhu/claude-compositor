# Material temático: Csárdás

> F5. Idea germinal, candidatos del tema del *lassú*, medición con el cuaderno, elección y genealogía
> de cada tema. Los candidatos están en `bocetos.ly` (10 × 4 c. de 4/4, sobre la armonía de la
> sección La del plan); el informe del cuaderno, en `cuaderno/cuaderno.md`.

## La idea germinal (*Grundgestalt*): la célula X

```
Si♭2 ↗ Do♯3 ↗ Re3        (cuerda Sol; en el friss, Si♭3 Do♯4 Re4 Re4 Re4)
 ♬      ♪.     ♩
```

- **Intervalos**: 2.ª aumentada que sube (♭3̂ → ♯4̂) y semitono que resuelve (♯4̂ → 5̂). Es la «2.ª
  gitana» de abajo; la de arriba, Mi♭–Fa♯–Sol (♭6̂ → 7̂ → 1̂), es la misma forma una 4.ª más alta: **X'**.
- **Ritmo**: lombardo (semicorchea + corchea con puntillo, el chasquido del verbunkos) y una nota larga
  en el 5.º grado.
- **Gesto armónico**: la nota acentuada (Do♯) es ajena al acorde de tónica y resuelve por semitono en
  una nota del acorde: una apoyatura cromática que se empeña en subir.
- **En el violonchelo**: X en la cuerda Sol (Si♭2–Do♯3–Re3) y X' en la cuerda Do (Mi♭2–Fa♯2–Sol2)
  tienen **la misma digitación**, una cuerda más abajo. La introducción (c. 2) lo enseña: la mano
  encuentra la célula en la cuerda Do y la repite en la Sol.
- **Por qué esta**: es la 2.ª aumentada «con su resolución», no la escala gitana de arriba abajo
  (la caricatura que `caracteres.md` §5.3 prohíbe); se puede alargar (lassú), comprimir (friss),
  invertir (La2, Meno) y cambiar de intervalo (coda: Si♮–Do♯–Re, 2.ª mayor) sin perder el ritmo ni
  el semitono final, que son su identidad.

## La promesa: el Si♮ (y el recurso firma)

| Dónde | Cómo suena | Qué es |
|---|---|---|
| La, c. 6 | el Sol al aire del violonchelo se convierte en su armónico Si♮4 en el mismo arco, sobre la 5.ª vacía Sol–Re del piano | un I mayor fantasma, sin explicar; el piano lo borra con Si♭ en el c. 7 |
| (lassú y friss I–II) | nunca: ni V/iv, ni Sol mayor, ni Si♮ de paso; el *Meno mosso* en Re conserva el Si♭ | la nota se guarda |
| Meno, c. 66–68 | Si♭ mayor (♭VI de Re) → Sol mayor (IV de Re): el Si♭4 de la melodía sube a Si♮; el violonchelo vuelve a tocar el armónico sobre Sol–Re | el fantasma, con acorde, pero como IV de la dominante |
| Coda, c. 97 | acorde de Sol mayor (con Si♮ en el piano) y el armónico con calderón | la 3.ª de la tónica |
| Coda, c. 98–113 | la célula con Si♮ (Si–Do♯–Re) y el descenso Re5–Do5–Si4–La4–Sol4 | la promesa se paga: entra en la célula y en la línea de fondo |

## Candidatos del tema del *lassú* (c. 3–6 del plan)

Diez enfoques sobre la armonía `i | i V7 | VI6 iv64 | VII i`, en la cuerda Sol, todos con el mismo
final (el Sol al aire) para comparar la cadencia; el armónico se añade en la partitura. Medidos con
`python -m herramientas.cuaderno elegir … --candidatos candidatos.toml`.

| # | Enfoque | Filtros | IC STM z | Células que vuelven | Nota |
|---|---|---|---:|---:|---|
| c01 | lombardo + notas largas + giro; X' una 4.ª arriba | pasa | −1,67 | 57 % | cierre de frase con IC 1,24 (el que mejor cierra); la célula vuelve exacta (X → X') |
| c02 | puntillo «kuruc» (♪. ♬), sin lombardo | pasa | −0,71 | 53 % | a 0,29 de c01: casi el mismo con otro ritmo; el lombardo es más del verbunkos |
| c03 | *parlando*: notas repetidas | pasa | −1,44 | 70 % | el que más se reaprovecha; finalista |
| c04 | saltos románticos (6.as) | **no**: células que no vuelven | +0,81 | 0 % | — |
| c05 | arpegio (control) | **no**: arpegio (59 % de 3.as) | 0,00 | 78 % | el control cae, como debe |
| c06 | lamento que baja, sin la célula | pasa | −0,70 | 60 % | finalista por distinto, pero no tiene la célula |
| c07 | tresillos fluidos | pasa | +0,15 | 58 % | pierde el chasquido |
| c08 | adornado: notas de adorno, trino, grupetos | pasa | −0,97 | 77 % | c01 adornado (distancia 0,18) |
| c09 | a contratiempo | pasa | −0,30 | 50 % | — |
| c10 | de la cuerda Do a la Sol | pasa | −0,32 | 29 % | culminante repetido; queda para la introducción |

`elegir` propone **c01, c03 y c06** (los más distintos entre sí).

## Elección

- **Tema del *lassú*: c01, con los adornos de c08** (nota de adorno antes de la célula, grupeto,
  mordente: el ornamento escrito que pide el encargo; las notas de adorno no cambian la medida).
- Por qué:
  - es el único con la célula X entera, su espejo X' y la cadencia que mejor cierra (IC del cierre
    1,24 bits, percentil 0: no sorprende donde tiene que cerrar);
  - se reaprovecha a sí mismo (STM z −1,67) sin ser una nota repetida;
  - c06 es bonito pero no tiene la célula: no podría engendrar el *friss*;
  - **de c03 se aprovecha la nota repetida**, que fue lo que más se le quedó al usuario en el
    cuaderno piloto: es la nota larga de X hecha notas repetidas de *cimbalom*, la cabeza del *friss*;
  - **de c10, la introducción**: X' en la cuerda Do antes que X en la Sol (c. 2).

## Genealogía: de dónde sale cada tema (variación que desarrolla)

| Tema | Dónde | Cómo sale de X | Técnica |
|---|---|---|---|
| Introducción | c. 1–2 | el piano baja el tetracordo Sol–Fa♯–Mi♭–Re (X' al revés); el violonchelo contesta con X' subiendo en la cuerda Do | retrógrado; la célula «descubierta» |
| Tema del *lassú* | La, c. 3–6 | X tal cual (c. 3) → la nota larga se adorna y baja al Sol al aire; X' una 4.ª arriba (c. 5); cierre modal | repetición transportada (2 eslabones, no 3) |
| Segunda estrofa | La2, c. 7–10 | el tema en el piano dos octavas arriba, rearmonizado (VII6, VI6, iv6) y con otro final (frigio) | cambio de instrumento y de armonía |
| Ascenso | Lb, c. 11–14 | X' en la cuerda Do; el relleno por grados del salto (quintillo, seisillo); la cima sobre la disminuida que contiene el Do♯ de X | relleno de un salto, ampliación |
| Cadenza | c. 15–16 | X' acelera: ♬. → ♬♪ → tresillos de semicorchea; X en semicorcheas + Re repetidos = la cabeza del *friss* | disminución progresiva |
| Tema del *friss* | F1, c. 19–34 | X en **disminución** con la nota larga hecha **notas repetidas** (Si♭–Do♯–Re–Re–Re); X' una 4.ª arriba; el suspiro Mi♭–Re del *lassú* como respuesta | disminución, repetición como timbre (*cimbalom*) |
| Tema de la oleada II | F2, c. 39–46 | las notas repetidas pasan al tiempo fuerte (6.as dobles) y la célula al 2.º tiempo, **en mayor**: Re–Mi♮–Fa, la 2.ª aumentada hecha 2.ª mayor | desplazamiento métrico, cambio de modo y de intervalo |
| Subida de la oleada II | c. 51–53 | X' sobre IV (Mi♭–Fa–Sol) y sobre V/vi (Fa♯–Sol–La): dos eslabones; el tercero se rompe en la cima Si♭4 | secuencia de 2 + ruptura |
| *Meno mosso* | c. 59–70 | el tema del *lassú* en el piano, en Re: **las mismas notas** Si♭–Do♯–Re, que ahora son ♭6̂–7̂–1̂ de Re; la respuesta baja por la 2.ª aumentada al revés (Do♯–Si♭) | reinterpretación tonal, inversión de la respuesta |
| Regreso | F3, c. 71–76 | el tema del *friss* en el piano, una 8.ª arriba, con el violonchelo en bariolaje | cambio de instrumento, de registro y de textura |
| Subida al clímax | c. 77–84 | X en *stretto* (dos veces por compás), escalones Re4 → Sol4 → Do5 (el tercer eslabón cambia los intervalos) → Re5 | *stretto*, escalones, ruptura de la secuencia |
| Clímax | c. 85–90 | **el tema del *lassú*** en su ritmo lombardo, ff, dos octavas arriba (Si♭4–Do♯5–Re5–**Mi♭5**), sobre el motor del *friss* | combinación de los dos personajes (aumentación relativa) |
| Descarga | c. 91–96 | X entera, luego sin cola, luego solo el chasquido (Do♯–Re), cada vez más grave | liquidación |
| Coda | c. 97–116 | la célula con la promesa dentro: **Si♮**–Do♯–Re (2.ª mayor) y X' Mi♮–Fa♯–Sol; la última sombra Mi♭–Fa♯–Sol sobre ♭VI; el descenso 5̂–1̂ | cambio de intervalo, liquidación |

Tres técnicas de desarrollo y dónde (`melodia-y-motivo.md` §6): **disminución** (cadenza y *friss*),
**desplazamiento métrico con cambio de modo** (oleada II) y **combinación** (el *lassú* dentro del
*friss*, clímax); además, la **reinterpretación** de X en Re (*Meno mosso*).

## Revisión de la particella (F6, `particella.ly`: melodía principal y bajo de los 116 compases)

`analizar.py --plan` sobre la particella: **0 errores**. Los avisos que quedan son del formato de dos
líneas, no de la música: el «registro del violonchelo» (La5, Sol5, Fa5) y la «cima gastada» de los
c. 4, 47–50 y 71–75 son la melodía del **piano** (La2, Meno, el piano en 8.as), que la particella
escribe en el mismo pentagrama; las 3.as y 7.as «que faltan» las pone la textura; las paralelas «entre la
voz superior del piano y el bajo» son el bajo consigo mismo. Correlación de la tensión medida con la del
plan: 0,88; el compás más tenso medido es el 85 (clímax del plan: 87). Fórmulas de catálogo: 1 (el Cad64
del c. 111). Lo que cambió al revisarla (anotado también en `plan.toml`):

- **Lb (c. 11–14)**: el quintillo pasa a la 2.ª parte de Mi♭ y el Mi♮ llega con el Do mayor (antes
  rozaba el Mi♭ del piano); la subida del c. 13 es un trino escrito Mi♭–Fa (la disminuida no se ensucia);
  la disminuida del c. 14 va en 1.ª inversión para no duplicar el Do♯ del seisillo.
- **Subida al clímax (c. 77–84)**: en la particella primera, el violonchelo tocaba Re5 en los c. 80–85:
  seis compases a un semitono de la cima. Ahora la célula llega a Do5 (c. 79), se repliega a Si♭4
  (c. 80–82: la tensión se acumula en la disminuida, no en el registro) y solo toca Re5 en la subida final
  (c. 84–85). El Mi♭5 se oye por primera y única vez en el c. 86.
- **Bajo**: del 22 % al 31 % de acordes invertidos (iv6, V43, IV6, I6, V65, i6 en los sitios donde la
  melodía lo pedía); el bajo ya no sigue a la melodía en 8.as (c. 7–8, 22–23, 39–40, 105) y las
  sensibles y 7.as del bajo resuelven (c. 30, 52, 70, 90, 102).
- **Liquidación (c. 91–96)**: iv64 pasa a i–iv: el chasquido Do♯–Re no cabía sobre iv64.

Las cinco preguntas de `composicion-global.md` §6:

1. **¿La línea de fondo avanza y los escalones suben?** Sí, en el violonchelo: Sol3 (La) → Mi♭3
   (contracanto de La2, escalón grave a propósito) → Sol4 (Lb, c. 13) → Re4 (cadenza) → La4 (F1, c. 28) →
   Si♭4 (F2, c. 53) → armónicos en el Meno → Do5 (c. 79) → Re5 (c. 84–85) → **Mi♭5** (c. 86–87, una sola
   vez) → Re5 en la coda, sin pasarlo. El Re (5̂) es la nota de cabeza de todas las secciones: meta de X en
   el lassú, 3.ª de Si♭ (c. 46: la CAI cierra en Re), tónica del Meno, y el Mi♭5 del clímax es su vecina
   que cae a él (c. 87). El 5–4–3–2–1 solo se completa en la coda (Re5–Do5–Si4–La4–Sol4, c. 109–113).
   Ninguna sección anterior cierra en 1̂ agudo: La en el armónico, La2 en La4 (2̂), Lb y Cad en Re (5̂),
   F1 en un Sol grave y breve (c. 34) y luego en Re (c. 36), F2 en Re.
2. **¿La promesa se oye y se resuelve?** Sí. El Si♮ suena tres veces como armónico (c. 6, 68, 97) y
   ninguna fuera de ellas: no hay Si♮ en el lassú, el friss I–III ni el Meno antes del c. 68 (la F2 está en
   Si♭ y el Meno en Re con Si♭, comprobado nota a nota). Se resuelve en la coda al entrar en la célula
   (Si–Do♯–Re, c. 98) y en la línea de fondo (Si4, c. 111, sobre el único Cad64). Su contrario, Mi♭–Fa♯–Sol,
   sale una última vez en el c. 106 (♭VI) y cede.
3. **¿Los regresos son distintos?** Sí. El tema del lassú vuelve tres veces y nunca igual: en el piano y
   rearmonizado (La2), en el piano en Re, donde las mismas notas significan otra cosa (Meno), y en el
   violonchelo ff en la cuerda La sobre el motor del friss (clímax). El tema del friss vuelve en el piano
   una 8.ª arriba con otra armonía al final (V65–i6 en vez de V7–SC, c. 75–76) y en mayor en la coda,
   con la promesa dentro. El bajo no calca ningún tramo anterior.
4. **¿La frase respira en arcos largos?** En el lassú, sí: 2 + 2 con respuesta del piano, y Lb + Cad
   forman un solo arco de 6 compases hasta el calderón. En el friss, el riesgo es la cuadratura del
   2/4: la contrarresta el plan hipermétrico (F1: 2 + 6 + 10 + 4, con la cadencia rota del c. 31 que
   alarga el consecuente; F2: 8 + 4 + 4 + 4 con frenazo; F3: 6 + 8 + 6 + 6). El analizador marca 1 frase
   «compás a compás» de 10 (10 %). Lo más débil: los c. 47–58 y 59–69 no tienen culminante clara en la
   particella (el piano canta y el violonchelo acompaña: la culminante del c. 53 está en el violonchelo
   y la del Meno, a propósito, no existe: es una sección suspendida).
5. **¿La matriz de contraste se cumple?** Sí (tabla en `plan.toml`): cada sección cambia al menos cuatro
   de las seis columnas respecto a la anterior, y el ritmo dominante no se repite en secciones
   contiguas (lombardo → contracanto en blancas → grupos irregulares → célula acelerando → ♬♪♪♪ picado →
   6.as en el tiempo fuerte → negras cantadas → stretto → Presto).

## De la particella a la partitura (F7–F8)

- Integrado el friss (c. 17–116) en `csardas.ly`. El analizador pasó de 8 errores y 22 avisos a 0 y 0.
- Cambios de nota con motivo musical, no solo técnico:
  - **c. 15**: era V9. Con el Mi♭ del violonchelo y el Do del piano sonaba la 7.ª disminuida
    completa sobre el bordón de Re, que es la fórmula de catálogo vetada. Ahora es V (el piano, La–Re)
    y el Mi♭ queda como ♭9 melódica.
  - **c. 47–50 y 71–76**: el bariolaje del violonchelo iba en 8.as con el piano, que cantaba el tema
    en octavas. Ahora alterna cuerda aguda y grave (pedal de cuerda al aire o de 5.ª), así que el bariolaje
    es una capa propia y no un doblaje.
  - **Meno (c. 59–70)**: la m.i. era un bajo de blanca más acordes a contratiempo, en dos voces, e
    intocable sin pedal (22 aberturas > 9.ª). Ahora es un vals de corcheas (bajo · acorde · silencio · acorde),
    con el mismo ritmo y más ligero.
  - **c. 76**: plan `i6` → `i`. El bajo Sol, que sigue al Fa♯ del V65, resuelve la sensible.
- Licencias: ninguna. Todo lo que el analizador marcó se corrigió en las notas.

## Revisión 1, tras la crítica 1

Lo que cambió, y cómo se respondió a cada punto: `critica-1.md`.

- **Segunda idea del friss: el moto perpetuo.**
  - Material: la cola del c. 3 (Re–Mi♭–Re–Do–Si♭–La) en semicorcheas ligadas.
  - Genealogía: disminución de la cola, igual que el tema del friss lo es de la cabeza.
  - Dónde aparece: c. 35–38 (sustituye al frenazo), c. 79–90 (el stretto) y c. 108–115 (coda, con Si♮).
  - En cada compás, la 1.ª parte es una vuelta sobre una nota del acorde (como mucho una nota ajena) y la
    2.ª, una escala de paso.
- **Clímax:** el tema del lassú en aumentación ×4 (c. 91–100), con la cima Mi♭5 ensanchada a dos compases.
  El piano toca debajo la célula del friss: es la combinación de los dos temas, que la genealogía preveía
  para el clímax.
- **Meno mosso:** ahora canta el violonchelo (6 + 8). Con eso, la reinterpretación del tema en Re
  (♭6̂–7̂–1̂) es suya y no del piano.
- **Coda:** reunión. El piano lleva el tema del friss y el violonchelo el moto perpetuo.

## Revisión 2, tras la crítica 2

Lo que cambió, y la respuesta a cada punto: `critica-2.md`. La obra pasa de 126 a 133 compases.

- **La cabeza del friss se convierte en material de imitación** (stretto, c. 79–88). Hasta ahora la cabeza
  (Si♭–Do♯–Re: 3.ª menor + semitono, corta–corta–larga) solo la tenía el violonchelo. Ahora el piano la
  transpone y la reparte entre las manos, en entradas cada vez más juntas:
  - c. 79 m.i. (Si♭–Do♯–Re);
  - c. 81 m.d. (Mi♭–Fa♯–Sol);
  - c. 83: el violonchelo la toma él (rompe la secuencia);
  - c. 84 m.i. (Mi♭–Fa♯–Sol);
  - c. 85 m.d. (Si♭–Do♯–Re);
  - c. 86 m.i. y c. 87 m.d. (Re–Fa–Fa♯);
  - c. 88 a medio compás.
- **Combinación de los dos temas en el clímax** (c. 91–102). El lassú en aumentación va en el violonchelo:
  Re5 cuatro compases y Mi♭5 cuatro compases. El piano lo acompaña con un contracanto en 8.as hecho con la
  cabeza del friss en secuencia:
  - Si♭–Do♯–Re (c. 91);
  - La–Do–Re (c. 93);
  - Si♭–Do–Re (c. 94);
  - Re–Mi♭–Fa (c. 95);
  - Sol–La–Si♭ (c. 96);
  - X' Mi♭–Fa–Sol (c. 97).

  El Mi♭5 cambia de función bajo el piano: es la fundamental del VI (c. 97–98), la 3.ª del iv7 (c. 99, Do–Mi♭–Sol–Si♭) y
  la 9.ª menor del V9 (c. 100). Luego resuelve en Re (c. 101). La cola del lassú (Mi♭–Re, ♭6̂–5̂) queda así
  como resolución del clímax.
- **El tema del friss en mayor pasa al bajo** (coda, c. 110–117). La m.i. lo toca en octavas y el
  violonchelo hace encima el moto perpetuo con el Si♮. Es el mismo reparto de papeles que en la oleada III
  (c. 73–78), pero invertido de registro: allí el tema va arriba y el bariolage abajo. Después, la cabeza
  X' sobre Mi♭ (c. 118–121) y el címbalo responden en la m.d.
- **El descenso 5̂–1̂** (Re–Do–Si–La–Sol, c. 126–130), que en el lassú era la cola de la frase, lo canta ahora
  el piano en octavas, ff. El violonchelo sigue debajo en semicorcheas.
- **Meno mosso.** La m.d. tiene un contracanto propio por encima del canto: Si♭5–La5–Fa♯5… en los c. 59–64,
  y Fa♯5–Sol5–Mi5–Re5 en los c. 65–68.
