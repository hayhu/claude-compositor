# Material temático: Rondó brillante

> F5. Idea germinal, candidatos del estribillo, medición con el cuaderno, elección y genealogía de
> cada tema (cambio de método del coordinador, punto 1). Los candidatos están en `bocetos.ly`; el
> informe del cuaderno, en `cuaderno/cuaderno.md`.

## La idea germinal (*Grundgestalt*): la célula X

```
La3 La3 La3 ↗ Fa♯4 ↘ Mi4        (en el estribillo grave; La4… en el registro medio)
 ♬     ♪      ♪   ⁀  ♪
```

- **Ritmo**: dos semicorcheas y una corchea picadas (la nota repetida tres veces) + dos corcheas
  ligadas.
- **Intervalo**: salto de **6.ª ascendente** y **2.ª descendente**.
- **Gesto armónico**: la nota a la que se salta es **ajena al acorde** y cae por grado a una nota
  del acorde: una apoyatura 6–5 sobre la tónica (Fa♯ → Mi sobre La). Cada vez que la célula aparece,
  el acorde de debajo decide qué es esa nota.
- **Carácter**: una pregunta que se empeña (la nota repetida) y salta con un suspiro. Jocosa en el
  picado, lírica si se alarga.
- **Por qué esta**: la nota repetida es lo que más se le quedó al usuario (c10 del cuaderno piloto,
  un 4); el salto de 6.ª y la apoyatura le dan la riqueza que le faltaba a aquel tema («simplón»), y
  el intervalo puede cambiar sin perder la identidad (la nota repetida y el ritmo la conservan).

## La promesa (punto 2)

En el c. 7 del estribillo, la célula salta a **Fa♮** (6.ª menor) en lugar de Fa♯, sobre el Cad64.
Es un ♭6 que ensombrece un instante la cadencia, y nadie lo explica. Lo que hace a lo largo de la obra
(estado tras la crítica 2, 183 c.: solo suena en los puntos estructurales; se quitó de los c. 13, 67
y 125, donde lo explicaba demasiado pronto o lo gastaba):

| Dónde | Cómo suena | Qué es |
|---|---|---|
| A1, c. 7 | La La La **Fa♮** Mi, sobre Cad64 | la nota extraña (♭6 que cae a 5) |
| A2, c. 68–70 | el bajo Mi → **Mi♯** → Fa♯ (la cabeza del c. 67 ya va con Fa♯) | la misma nota escrita Mi♯ abre fa♯ menor |
| C, c. 77 y 84 | el antecedente se para en **Mi♯** (SC); la CAP resuelve Mi♯ → Fa♯ | sensible de fa♯ menor: tonaliza el episodio |
| C, c. 82 | **viio7** de fa♯ (Mi♯ Sol♯ Si Re) | el acorde que será el pivote |
| C2, c. 91 | **Fa♮** como 3.ª de re menor | el modo menor de la subdominante abre el desarrollo |
| Desarrollo, c. 112–120 | **Fa6** ff, la cima, en cuatro octavas contra el Mi del bajo (el ♭9 desnudo, c. 112–113); en el c. 114, el trémolo de la m.d. Sol♯–Si / Re–Fa completa el V♭9; después la bajada en octavas por el viio7 (Re Si Sol♯ Fa) hasta Fa → Mi (c. 119–120) | el ♭9 del clímax; el acorde de Mi♯ de C, respelado, es ahora el pivote hacia La (A3) |
| Cadencia, c. 143–145 | el tema de C en la menor acaba en **Fa** (c. 143); después Fa5–Mi5 a solas, dos veces, con calderón | la promesa como pregunta, con el violín solo |
| Coda, c. 150–156 | el antecedente del estribillo en **Fa mayor** (♭VI) tras la cadencia, en el piano, con el violín que lo imita | la nota extraña hecha tonalidad |
| Coda, c. 157–158 | alemana Fa–La–Do–Re♯ → Cad64: **Fa → Mi** | la promesa se paga: el ♭6 baja a 5 |
| Coda, c. 168–170 | la célula con Fa♮ (p, iv6) y en seguida con **Fa♯** (f, IV) | la corrección: la 6.ª vuelve a ser mayor |

## Candidatos del estribillo (antecedente, c. 1–8 del plan)

Diez enfoques sobre la misma armonía (`I | V65 I | V43 | I6 | IV | V65/V | Cad64 | SC:V`), en el
registro grave en que sonará (cuerda Sol y Re), con el mismo bajo. Medidos con
`python -m herramientas.cuaderno elegir … --candidatos candidatos.toml` (informe en `cuaderno/`).

| # | Enfoque | Filtros | IC STM z | Células que vuelven (umbral) | Cadencia del c. 8 (IC) | Nota |
|---|---|---|---:|---:|---|---|
| c01 | repetidas + salto de 6.ª + suspiro; promesa en el c. 7 | **pasa** (su copia c11; ver abajo) | +0,37 | 63 % (21) | Sol♯4, 1,3: cierra | 9 % de 3.as |
| c02 | puntillo saltarín | no: STM +1,30 y cadencia abierta | +1,30 | 50 % | 5,8 abierta | ritmo único en 6 de 8 compases |
| c03 | síncopas | no: arpegio y STM | +1,24 | 38 % | 3,7 | 15 notas: poca señal |
| c04 | golpeteo de semicorcheas repetidas | no: cadencia abierta | −2,09 | 90 % | 5,9 abierta | el que más se repite; contorno «típico» p0 |
| c05 | arpegio (control) | no: arpegio | +0,67 | 89 % | 4,6 | el control cae, como debe |
| c06 | escala que sube y cae | pasa | −0,16 | 77 % | 2,2 | 1 célula de 6 notas en común con un vals de Brahms |
| c07 | trino y bordadura, galante | pasa | +0,14 | 79 % | 2,0 | el adorno sirve para A3 |
| c08 | salto de 4.ª y suspiro largo | pasa | +0,90 | 63 % | 4,0 | cima a la mitad (55 %) |
| c09 | entrada en la parte débil | no: arpegio | +0,69 | 45 % | 4,3 | — |
| c10 | la célula en disminución, dos veces por compás | no: STM +1,04 | +1,04 | 71 % | 5,1 | demasiado cerca de c01 (0,21) |

**c01 y el recorte.** c01 dio «3 errores», todos de longitud («el violín termina en el c. 8, las demás
partes llegan al 80»): el recorte del primer tramo del cuaderno no cortó el piano. No es la música. Se
comprobó copiando c01 tal cual al final de los bocetos (c11, c. 81–88): **pasa todos los filtros**, con
las mismas medidas.

`elegir` propone **c06, c07 y c08** (los más distintos entre sí). En modo colaborativo esos tres irían
al oyente. En modo autónomo decido yo, con el encargo y el perfil de gusto.

## Elección

- **Estribillo: c01.**
- Por qué:
  - Es la única célula de 3–5 notas con un intervalo, un ritmo **y un gesto armónico** propios (la
    apoyatura de 6.ª que cae), que es lo que pide el método: de ella tienen que salir los demás temas
    por variación. c06 es una escala; c07 un adorno; c08 un salto de 4.ª con nota larga, sin célula
    rítmica que vuelva igual.
  - Lleva dentro la promesa (c. 7).
  - Su cadencia es la que mejor cierra (IC 1,3 bits frente a 2,0–4,0 de los finalistas).
  - Se reaprovecha a sí misma lo justo (STM z +0,37; 63 % de células que vuelven) sin caer en lo que
    al usuario le sonó «simplón».
  - Nota repetida: el rasgo que más se le quedó al usuario.
- De los finalistas se aprovecha lo que tienen de bueno: el trino de c07 es el adorno de A3; la nota
  larga ligada de c08, la cima del consecuente (Si5 tenido, c. 18).

## Genealogía: de dónde sale cada tema (variación que desarrolla)

| Tema | Dónde | Cómo sale de X | Técnica |
|---|---|---|---|
| Estribillo | A1, A2, A3 | X tal cual (c. 1), sobre V con 6.ª menor (Sol♯ → Mi, c. 3), fragmentada (c. 5), con 7.ª en lugar de 6.ª (c. 6, 11), con la promesa (c. 7) | repetición variada, cambio de intervalo, fragmentación |
| Tema de B | c. 31–39 y 160–163 | X **invertida** (la nota repetida arriba y el salto de 6.ª hacia abajo, que sube por grado: Si5 → Re♯5 → Mi5) y **sincopada** (corta–larga–corta: la nota repetida se alarga en el tiempo débil) | inversión, cambio de métrica (síncopa) |
| Bariolaje de B | c. 39–44 | la nota repetida de X convertida en la cuerda al aire (Mi5) que vuelve en cada semicorchea | la repetición como timbre |
| Tema de C | c. 73–84 | X **aumentada al doble** y en **menor**: Do♯ Do♯ Do♯ (corchea, corchea, negra) → La (6.ª menor) → Sol♯; en el consecuente, con 7.ª (Do♯ → Si → La) | aumentación, cambio de modo, cambio de intervalo |
| C2 | c. 85–92 | el tema de C en Re mayor resulta ser **X aumentada**: La La La Fa♯ Mi (el estribillo, a doble valor) | revelación por aumentación |
| Transiciones | T1, R1 | X en el **bajo** del piano (sobre La, sobre Fa♯; en el tenor sobre el pedal de Mi); en T1 (c. 25–29), X se **liquida** en el violín: entera, luego solo la cola, cada vez más corta, hasta la cesura del c. 30 | cambio de registro y de voz, liquidación |
| Desarrollo | c. 93–110 | X en **canon** a medio compás; en **disminución** (semicorcheas) en si menor; la cabeza (nota repetida + salto) sube por escalones | imitación, disminución, fragmentación, liquidación |
| Clímax | c. 107–120 | la célula sube por grados sobre el pedal de Mi, sin notas repetidas en bloque: Si5×3–Do♯6 (c. 107), Do♯6×3–Re6 (c. 108), Re6×3–Mi6 (c. 109, el primer Mi6), escala al Mi6 (c. 110); X **aumentada** en cuatro octavas: La La La (c. 111) → **Fa6** sostenido (la promesa en la cima, c. 112–114) → Mi6 → Re6; bajada en octavas en 4 c. | aumentación, escalera por grados, registro reservado |
| Cadencia | c. 138–149 | X en la cuerda Sol; el tema de C en la menor, en 6.as (memoria de C); la cola de X reducida a Fa–Mi; X en bariolaje con el Mi al aire, por el V7 | recapitulación de temas, liquidación |
| Coda | c. 150–183 | el antecedente del estribillo en Fa (♭VI), en el piano, imitado por el violín; en la stretta, el tema de B en el violín (en La) sobre X comprimida en octavas en la m.d.: los dos personajes juntos, con los papeles cambiados; con Fa♮ y con Fa♯; liquidada en el 5–4–3–2–1 | transposición, combinación, liquidación |

Tres técnicas de desarrollo que se aplican y dónde (`melodia-y-motivo.md` §6): **inversión** (B),
**aumentación** (C, C2 y el clímax) y **canon/fragmentación** (desarrollo); además, la
**combinación** de X con la síncopa de B en la *stretta*.

## Revisión de la particella (F6, `particella.ly`: melodía y bajo de los 170 compases)

Las cinco preguntas de `composicion-global.md` §6, contestadas sobre la particella antes de escribir
la textura:

1. **¿La línea de fondo avanza y los escalones suben?** Sí. Las cimas: Si5 (A1, c. 18), Do♯6
   (T1, c. 21), Re♯6 (B, c. 45), Re6 (A2, c. 65, el mismo escalón, sin pasarlo), Fa♯5 (C, en la
   cuerda Sol, escalón grave a propósito), Re6 y Mi6 (desarrollo, c. 102–109), Fa6 (clímax, c. 112),
   y nada por encima del Mi6 después. Todos los estribillos cierran en 3̂ (Do♯) o en semicadencia;
   el 5–4–3–2–1 (Mi6–Re6–Do♯6–Si5–La5) solo se cumple en la coda (c. 159–163).
2. **¿La promesa se oye y se resuelve?** Sí: Fa♮ en el c. 7 (sin explicar); en el bajo del c. 13
   (lamento); en el piano en A2 (c. 67); como Mi♯, sensible de fa♯ menor (c. 69–84, resuelta solo en
   la CAP del c. 84); como 3.ª de re menor (c. 91) y Si♭ del V9 (c. 92); como Fa6, ♭9 en la cima del
   clímax (c. 112), que baja a Mi en el violín y el bajo a la vez (c. 116–117); adornada en A3
   (c. 125); como tónica de Fa mayor (♭VI) tras la cadencia (c. 141); alemana Fa–Re♯→Mi (c. 144–145);
   última vez en p (c. 155) y corregida a Fa♯ en la cuerda Sol (c. 157).
3. **¿Los regresos son distintos?** Sí: A1 en la cuerda Sol y luego una 8.ª arriba; A2 cantado por
   el piano con el violín de contracanto, reharmonizado (ii65 en el c. 65) y desviado a fa♯ por el Mi♯;
   A3 adornado (grupetos, trino), con bajo de jenízaros, el consecuente una 8.ª arriba con 4.ª en vez
   de 6.ª (c. 127) y abierto a la cadencia; en la coda, en Fa y comprimido a semicorcheas (stretta).
4. **¿La frase respira en arcos largos?** Las frases van de 8 a 12 compases (A1 8+12 con la
   cadencia evitada del c. 16; B 8+8+8; C 12 con la SC en el c. 77; desarrollo 26 en una sola
   subida; la stretta, el descenso y los martillos, un arco de 24). El punto débil: dentro de cada
   frase, la célula marca el compás uno a uno (su ritmo ♬♪ se repite), y el arco largo depende de
   la armonía y del registro más que del ritmo.
5. **¿La matriz de contraste se cumple?** Sí (tabla en `plan.toml`): ninguna sección repite más de
   2 columnas de la anterior.

Cambios que trajo la revisión al plan armónico: el acorde final de C2 (era `V7/iii`; es el V7 de re
menor que abre el desarrollo), el V9 del clímax pasa al c. 112 (el Fa6 cae ahí) y el c. 116 es el
viio43 (la bajada en octavas Re–Si–Sol♯–Fa).

## Cambios en la textura (F7) y la verificación (F8)

- **C, c. 78–81:** la segunda frase empieza con la célula sobre Fa♯ (no sobre Do♯): el Mi♯ del c. 77
  resuelve así por semitono y la célula cambia de intervalo (variación que desarrolla). La 7.ª del
  V7/iv baja a Re (c. 81).
- **C, contracanto:** el piano lo lleva en el tenor (La3–Fa♯4), por debajo del violín en la cuerda Sol,
  no por encima: no le tapa.
- **B, c. 39–42:** el tema de B en el tenor del piano, a una voz, y el bariolaje del violín por
  encima, con el Mi al aire.
- **Clímax, c. 111–114:** la m.d. dobla al violín en trémolo medido de octavas (densidad) y la m.i.
  sigue con el trémolo del pedal de Mi: así el clímax medido cae en el c. 113.
- **c. 117:** el violín baja Fa–Mi a la vez que el bajo: la promesa del clímax se resuelve por grado.
- La m.d. se baja una 8.ª en A3 y en la stretta para no tapar al violín (de 25 % a < 10 % de pulsos
  por encima).

## Diagnóstico del oído interno (`expectativa.py`, solo informativo)

781 notas de melodía: IC medio 2,66 bits (z +0,24 frente al corpus), IC de memoria corta 2,78
(corpus 2,75): la melodía reaprovecha su material como el repertorio. El IC rítmico es bajo (1,14
frente a 1,74): el ritmo es más previsible que en el corpus, porque la célula ♬♪ vuelve en casi
todas las secciones. Es el precio de la idea germinal y lo compensan C (negras y corcheas), C2
(tresillos) y la cadencia.

## Crítica 1: cambios (176 compases)

Las secciones de la revisión de la particella (F6) y de la textura (F7–F8) se dejan como se escribieron,
con la numeración de 170 compases. Lo que cambió con la crítica 1 (detalle en `critica-1.md`):

- **Numeración:** la cadencia pasa de 6 a 12 compases (c. 135–146), así que todo lo que había del c. 141
  en adelante se corre 6 compases: la coda va de los c. 147 a 176, la stretta de los c. 153 a 160, el
  5–4–3–2–1 ocupa los c. 165–169 y los martillos los c. 173–176. `particella.ly` está al día con esa
  numeración.
- **La línea de fondo:**
  - el Mi6 ya no aparece antes del clímax (c. 109–110 llegan solo al Re6), así que el Fa6 del c. 112
    es el primer escalón por encima del Re6;
  - el único ff antes de los martillos es el del c. 112;
  - el descenso de la coda va en f con crescendo.
- **La promesa:** fuera de los c. 13, 67 y 125 (tabla de arriba, ya corregida). Se añade la pregunta
  Fa–Mi de la cadencia.
- **Contraste T1/B:** la transición ya no anticipa la síncopa ni las corcheas repetidas de B. Liquida X
  y se para (cesura, c. 30). B estrena la síncopa y cambia la figura del piano (Alberti en el tenor).
- **Clímax, textura:** la m.d. ya no dobla al violín en octavas. Toca el V♭9 en trémolo medido
  (Sol♯–Si / Re–Fa), y el compás más tenso medido sigue siendo el 113.

## Crítica 2: cambios (183 compases)

Detalle en `critica-2.md`. Lo que cambia en el material y en la forma:

- **Numeración:** el clímax gana 3 compases (el Fa6, sostenido uno más; la bajada en octavas, en 4) y
  el Fa mayor de la coda pasa de 3 a 8 compases. A3 va de los c. 122 a 137 y la cadencia de los c. 138
  a 149. La coda ocupa los c. 150–183: la stretta los c. 160–167, la última célula los c. 168–171, el
  5–4–3–2–1 los c. 172–176 y los martillos los c. 180–183. `particella.ly` está al día.
- **La escalera:**
  - antes del c. 109 nada pasa del Re6: B llega al Do♯6 (c. 45) y el contracanto de A2 también (c. 62);
  - en los c. 107–110 la célula sube por grados, y el Mi6 suena por primera vez en el c. 109.
- **El clímax es el del plan:** unísono en cuatro octavas, con el ♭9 desnudo contra el Mi del bajo.
- **La promesa:** el bajo de lamento de los c. 9–14 vuelve, sin Fa♮ (La–Sol♯–Sol–Fa♯–Mi). La
  promesa sigue reservada a los puntos estructurales.
- **Después de la cima, la obra ya no se para:**
  - sin calderón en el c. 137;
  - la cadencia acaba en un bariolaje brillante;
  - el Fa mayor es un antecedente entero del estribillo;
  - las indicaciones de tempo bajan de 15 a 11.
- **B en la coda:** el tema sincopado vuelve en el violín (en La) y X, en la m.d. Es la única vez que
  los dos personajes suenan juntos.
