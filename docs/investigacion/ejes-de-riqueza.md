# Ejes de riqueza: ¿qué cura lo «simplón» sin perder lo que se queda?

Encargo (14-12-2026). En la escucha a ciegas del cuaderno piloto, el tema que más se le quedó al
usuario fue el candidato **c10** («notas repetidas»): un 4 sobre 5. Su comentario sobre los seis
temas fue: «me llaman la atención y se me quedan, pero sigo creyendo que aún parecen simplonas».

La pregunta es qué eje de la escritura cura lo simplón sin tocar lo que hace que el tema se quede,
que es la célula de c10. Para responderla se ha montado un **experimento controlado**:
- 4 versiones del mismo tema;
- cada una enriquece **un solo eje** y deja los demás como en c10;
- una escucha a ciegas con dos preguntas: «¿se te queda?» y «¿suena simple o rico?».

**Resultado provisional.**
- Las 4 versiones están escritas, con su plan válido.
- El analizador da 0 errores en las 4. Los avisos de oficio reales están corregidos.
- La célula sigue volviendo en las 4, según la medición.
- El kit `ejes-piloto` está montado y **no se ha enviado al usuario**.
- Falta la escucha, que es la que decide.

## 1. Diseño

**La célula de c10.** Una negra y dos corcheas en la misma altura, y una negra o blanca que salta
o cae una 3.ª. Por ejemplo, Sol Sol Sol Sol–Si♭, en el compás 1.

**Qué tienen en común las 4 versiones:**
- la plantilla `violin-piano`;
- mi bemol mayor, 4/4, *Andante* a negra = 66;
- la misma dinámica: el violín en *p*, con un regulador hasta *mf* en la cima, y el piano en *pp*;
- el piano sin pedal, como en c10;
- el mismo renderizado (`evaluacion_ciegas.py`, con el volumen igualado);
- en todas, la célula abre el tema y la cima es el Do6.

**Qué cambia en cada una:**

| Versión | Fichero | Melodía | Armonía | Sintaxis | Piano |
|---|---|---|---|---|---|
| v0 (referencia) | `ejes/v0-referencia.ly` | c10 | c10 | período 4 + 4 | fórmula de c10 (acordes en negras, bajo en blancas) |
| v1 (armonía) | `ejes/v1-armonia.ly` | **igual que c10** (no hizo falta cambiar ninguna nota) | **romántica** | período 4 + 4 | la misma fórmula, con otros acordes |
| v2 (frase) | `ejes/v2-frase.ly` | célula desarrollada | diatónica, tan sencilla como c10 | **oración 4 + 7 (11 compases)** | la misma fórmula |
| v3 (textura) | `ejes/v3-textura.ly` | igual que c10 | igual que c10 (mismos acordes y bajos) | período 4 + 4 | **contracanto, imitación, figura que cambia, diálogo** |

- Todo está en `obras/2026-12-14-cuaderno-piloto/ejes/`.
- Cada versión tiene su `plan-vN.toml`, validado con 0 errores.
- **v0 es c10 tal cual.** Es una copia autónoma del recorte de `bocetos.ly`, sin `\mark` ni recorte,
  para que las 4 se compilen igual.

## 2. Qué se hizo en cada eje, compás a compás

### v1: armonía

**Qué cambia.**
- La melodía y la fórmula del piano no cambian; solo cambian los acordes.
- Todas las notas del violín caben en la nueva armonía. Por eso la melodía no ha cambiado ni una nota.

**Plan.**
- `I | V43/vi V65/vi | vi vii/o7/V | SC:V` y `I iii6 | V43/IV IV | ii/o65 V7 | CAP:I`.
- Bajo: Mi♭ Si♭ | Re **Si♮** | Do **La♮** | Si♭ Fa | Mi♭ Si♭ | Si♭ La♭ | La♭ Si♭ | Mi♭.

| C. | c10 | v1 | Recurso |
|---|---|---|---|
| 1 | I | I | Igual: el fondo diatónico contra el que se oye el color |
| 2 | V6 | V43/vi → V65/vi | **Dominante secundaria** de vi. El bajo baja por cromatismo: Re–Si♮–Do. La 7.ª (Fa) la canta el violín y pasa a la m.d. del piano en el 3.er pulso, para bajar a Mi♭ |
| 3 | vi | vi → vii/o7/V | **Semidisminuido de la dominante**: La♮ Do Mi♭ Sol. El Sol del violín (4.º pulso) es su 7.ª y baja a Fa. El bajo hace Do–La♮–Si♭ |
| 4 | V | V con **retardo 4–3** | El Mi♭ de la voz interior se liga desde el c. 3 y resuelve en Re. El bajo pasa a Si♭–Fa para no duplicar la sensible |
| 5 | I | I → iii6 | Empieza la **voz interior cromática**: Mi♭–Re… |
| 6 | V43/IV IV | V43/IV IV | Los mismos acordes que c10. La voz interior sigue: …Re♭–Do… |
| 7 | ii65 V7 | **ii/o65** (Do♭) → V7 | **Mixtura modal**: el ii semidisminuido prestado del menor, que es el iv con 6.ª añadida. La voz interior acaba: …Do♭–Si♭. La 7.ª de V7 (La♭) entra cuando el violín la deja |
| 8 | I | I con **retardo 4–3** | El La♭ se liga y resuelve en Sol sobre la tónica final |

**Dosificación.**
- 5 de los 13 acordes son cromáticos (2 dominantes secundarias, 1 semidisminuido secundario,
  1 prestado y el V43/IV, que ya estaba en c10).
- El resto es diatónico, en línea con `armonia.md` §4.
- No hay cadencia rota. Habría alargado la frase y mezclado el eje armonía con el eje frase. Se
  usaron los retardos, que la consigna daba como alternativa.

### v2: frase

**Qué cambia.**
- La armonía sigue siendo diatónica y la fórmula del piano es la de c10. Solo cambia la sintaxis.
- El 4 + 4 pasa a ser una **oración de 4 + 7** (11 compases).

**Plan.**
- `I | V6 | vi | SC:V`, `I | IV | Cad64 V7 | I6 (cadencia evitada)` y `ii65 | V7 | CAP:I`.

| C. | Función | Violín | Técnica |
|---|---|---|---|
| 1–2 | presentación: idea básica | Sol Sol Sol Sol–Si♭ · Fa Fa Fa Re | La de c10 |
| 3–4 | presentación: repetición | Mi♭ Mi♭ Mi♭ Mi♭–Sol · Fa | La de c10: la idea, una 3.ª más abajo |
| 5 | continuación (I) | Sol Sol Sol · Si♭ Si♭ Si♭ | **Fragmentación**: solo la cabeza (negra y dos corcheas), en medio compás; dos veces, subiendo una 3.ª |
| 6 | continuación (IV) | Do Do Do · La♭ La♭ La♭ | La cima (Do6). La 3.ª, **invertida** (cae) |
| 7 | continuación (Cad64 V7) | Sol Sol Si♭ Si♭ La♭ La♭ Fa Fa | **Disminución** de la cabeza a parejas de corcheas: el ritmo de superficie acelera y la armonía pasa a 2 acordes por compás |
| 8 | **cadencia evitada** (I6) | Sol Sol Sol Sol–Si♭ | En lugar de la tónica, I6 sobre Sol. La célula vuelve a empezar: **«una vez más»** |
| 9 | expansión cadencial (ii65) | La♭ (blanca) La♭ La♭ | **Aumentación** de la célula: blanca, negra, negra |
| 10 | expansión (V7) | Fa–Re (blancas) | El final del c. 7 de c10, a doble valor |
| 11 | CAP (I) | Mi♭ | — |

**Piano.**
- Es la fórmula de c10, con tres retoques de oficio en los compases que ya existían:
  - c. 2, sin la sensible duplicada en la m.d.;
  - c. 4, bajo Si♭–Fa;
  - c. 6–8, otras posiciones para evitar 8.as paralelas.
- Ninguno cambia un acorde.

**La cima.**
- Queda al 55 %. El validador lo da como aviso, porque lo orientativo es entre el 60 y el 75 %.
- Se dejó en el c. 6, como en c10, para no tocar el perfil.

### v3: textura

**Qué cambia.**
- La melodía, los acordes y los bajos son los de c10. Solo cambia lo que hace el piano.

| C. | Violín | Piano | Recurso |
|---|---|---|---|
| 1 | célula en Sol | m.d.: Mi♭5 (blanca), Re5, Do5. m.i.: bajo y una nota del acorde, en blancas | **Contracanto** en la voz interior: una escala que baja mientras el violín repite notas (movimiento oblicuo y contrario) |
| 2 | Fa Fa Fa Re (blanca) | Si♭4 (blanca), La♭4, Sol4 | El contracanto **se mueve cuando el violín sostiene** (`melodia-y-motivo.md` §7) |
| 3 | célula en Mi♭ | Sol4 (blanca), Do5, Re5 | El contracanto sube y prepara la respuesta |
| 4 | Fa (blanca con puntillo) | silencio, y luego Si♭ Si♭ Si♭ Si♭ | **Diálogo e imitación**: mientras el violín sostiene, el piano imita la célula desplazada al 2.º pulso. Acaba sola en el pulso en que calla el violín |
| 5 | célula en Sol | Sol4 (la célula del piano acaba cayendo una 3.ª) y acordes quebrados en corcheas | **El acompañamiento cambia de figura** con la frase |
| 6 | Si♭ Si♭ Si♭ Do6 (blanca) | corcheas (V43/IV) y luego La♭ La♭ La♭ | **Imitación** de la célula bajo la cima, mientras el violín sostiene el Do6 |
| 7 | La♭ La♭ La♭ Fa Re | Fa4 (la célula del piano cae una 3.ª), luego corcheas Do–Mi♭ · Re–Si♭–Fa–La♭ | La figura sigue. La 7.ª del ii65 (Mi♭), que faltaba en c10, baja a Re |
| 8 | Mi♭ (blanca con puntillo) | Sol Sol Sol Sol–Mi♭ | **Respuesta** a la cadencia: la célula, con el salto **invertido** (cae). El piano cierra solo |

## 3. Mediciones

### Analizador

Las órdenes:
- `python herramientas/analizar.py <ly> --plan <plan-vN.toml>`;
- `python herramientas/validar_plan.py <plan-vN.toml>`, que da 0 errores en los 4 planes.

| Versión | Errores | Avisos | Cuáles |
|---|---:|---:|---|
| v0 | 0 | 6 | Sensible duplicada (c. 2, 4, 7), al ii65 del c. 7 le falta la 7.ª, ritmo de la melodía poco variado, 31 % de células exactas que vuelven. Todos son de c10 y se dejan, porque es la referencia |
| v1 | 0 | 2 | Ritmo poco variado y 31 % de células: son de la melodía, que no cambia. Se corrigieron las 8.as y 5.as paralelas de la 1.ª posición del c. 3–4 y la 7.ª duplicada |
| v2 | 0 | 1 | 38 % de células exactas. El aviso del ritmo desaparece. Se corrigieron dos 8.as paralelas (violín–piano en los c. 6–7 y violín–bajo en los c. 8–9), la 7.ª duplicada del c. 7 y las sensibles duplicadas |
| v3 | 0 | 2 | Ritmo y células: son de la melodía, que no cambia. Se corrigió una 5.ª paralela violín–bajo en los c. 3–4, que en realidad venía de cómo el analizador lee el bajo «con pedal» cuando la m.i. toca un acorde en el 3.er pulso |

**El aviso de células.**
- Está calibrado con obras enteras. En un tema de 8 compases no vale: rechazaría al 55 % de los
  temas de autor (`cuaderno-bocetos.md` §2).
- Aquí se lee la medida del cuaderno, que está calibrada con temas (tabla siguiente).

### Expectativa y reaprovechamiento de la célula

Las órdenes:
- `python -m herramientas.expectativa medir <ly…> --tonalidad "mi bemol mayor" --pulso 4 --melodia violin`;
- `cuaderno.huella_tema` sobre la línea del violín: % de células de 4 notas que vuelven, por
  intervalos o por contorno con su ritmo.

| Versión | Notas | IC medio | IC STM | IC STM del corpus a igual longitud | z STM | 3.as | Células que vuelven | Células exactas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| c10 (cuaderno) | 29 | 2,99 | 3,08 | 3,84 | **−1,49** | 25 % | 46 % | 33 % |
| v0 | 29 | 2,99 | 3,08 | 3,84 | −1,49 | 25 % | 46 % | 33 % |
| v1 | 29 | 2,99 | 3,08 | 3,84 | −1,49 | 25 % | 46 % | 33 % |
| v2 | 45 | 2,91 | 3,15 | 3,50 | **−0,79** | 23 % | **68 %** | 35 % |
| v3 | 29 | 2,99 | 3,08 | 3,84 | −1,49 | 25 % | 46 % | 33 % |

**v1 y v3.** La línea del violín es idéntica a la de c10, nota a nota. Su IC y su STM son por
fuerza los mismos: la célula vuelve exactamente igual. El modelo de expectativa solo mira la
melodía, así que no ve la armonía ni la textura.

**v2. La célula vuelve más que en c10: el 68 % de las células, frente al 46 %.** Vuelve
fragmentada, invertida, disminuida y aumentada, con el mismo contorno y ritmo o con los mismos
intervalos.
- El IC STM bruto apenas cambia (3,15 frente a 3,08 bits).
- La z sube de −1,49 a −0,79 porque la referencia del corpus baja con la longitud: con 45 notas,
  el STM del corpus ya ha aprendido más.
- Sigue muy por debajo del filtro del cuaderno (z > +1 = «no se reaprovecha»): **la célula sigue
  volviendo**.
- Los picos de IC pasan de 4 a 7 (15,6 % de notas de IC alto, frente al 13,8 %).
  - Los 4 de la presentación (c. 1–2) y el Do6 de la cima son los de c10.
  - Los 3 nuevos caen donde la célula se transforma: la 3.ª invertida del c. 6 (La♭5), la
    disminución del c. 7 (La♭5) y el Re5 de la cadencia aumentada (c. 10).
  - Es lo que se espera de una continuación que desarrolla.

**El piano de v3, como dato aparte.** Se midió la voz superior de la m.d. (`--melodia piano-der`):

| Línea | Notas | IC STM | z STM |
|---|---:|---:|---:|
| m.d. de v0 | 28 | 2,04 | −3,54 |
| m.d. de v3 | 39 | 4,18 | +1,24 |

- En v0 es un acorde repetido: lo más predecible posible.
- En v3 es una línea propia, que el STM no predice con lo que lleva oído (z > +1). Es lo que debe
  ser un contracanto. No compite con la célula, que sigue en el violín.
- La imitación de la célula en el piano (c. 4, 6 y 8) usa el ritmo pero otras alturas, así que
  el STM de la línea del piano no la premia.

## 4. Hipótesis que pone a prueba la escucha

**Pregunta.** ¿Lo «simplón» viene de la **armonía** (acordes diatónicos en bloque), de la **sintaxis**
(4 + 4 cuadrado, que repite casi literalmente) o del **piano** (una fórmula que no cambia en todo el tema)?

**Predicción por eje.** Para el eje que cure lo simplón, la versión debería sacar **más de «rico»
que v0** sin bajar en «¿se te queda?».

| Hipótesis | Si es cierta, la escucha dará… | Riesgo que se pone a prueba |
|---|---|---|
| **H1, armonía**: lo simplón es la paleta diatónica | v1, «rico» ≥ v0 + 1, y «se queda» igual que v0. La melodía es idéntica, así que cualquier diferencia en «se queda» vendrá de la armonía | Que el color distraiga de la célula, o que suene «más bonito» pero igual de simple |
| **H2, frase**: lo simplón es la cuadratura y la repetición casi literal | v2, «rico» ≥ v0 + 1. «Se queda» igual o mejor: la célula vuelve más (68 % frente al 46 %) | Que desarrollar la célula la diluya: que se recuerde «algo con notas repetidas», pero no el tema |
| **H3, textura**: lo simplón es el acompañamiento en fórmula | v3, «rico» ≥ v0 + 1, y «se queda» igual que v0. La célula también suena en el piano (c. 4, 6 y 8) | Que el contracanto tape o disperse la atención y baje «se queda» |
| **H0**: lo simplón es la propia melodía (notas repetidas, ámbito de una 7.ª, Re5–Do6, y solo 3 ritmos de compás) | Ninguna versión sube «rico» de forma clara (todas a menos de 1 punto de v0) | Entonces el siguiente paso es el tema, no el entorno: más ámbito, un intervalo característico, un ritmo menos uniforme |

**Cómo se lee.** Hay un solo oyente y 4 piezas, así que una diferencia de 1 punto es indicativa y
no concluyente.
- **Si gana un eje claramente**, pasa a ser la primera palanca contra lo simplón: una regla en la
  skill y un experimento de confirmación con otro tema del cuaderno.
- **Si ganan dos**, el siguiente experimento los combina, para saber si suman.
- **El orden de preferencia** desempata y dice si «rico» y «me gusta» van juntos.

**Predicción del compositor**, escrita antes de la escucha para poder contrastarla:
- v1 será la que más suba en «rico»: rearmonizar las notas repetidas es la manera clásica de
  hacerlas expresivas, porque la misma nota cambia de función bajo cada acorde;
- después, v3;
- v2 subirá menos en «rico», pero será la que mejor se quede.

**Posibles confusiones del diseño**, para tenerlas en cuenta al leer:
- **La duración.** v2 dura 42 s y las demás, 31–32 s. La duración delata cuál es la más larga, y
  durar más puede sonar por sí mismo a «más elaborado».
- **v1 y v3 cambian algo más que su eje.** Las posiciones del piano se retocaron para corregir
  duplicaciones y paralelas. Además, v3 cambia el registro y el número de notas del piano.
- **El piano sin pedal** (como en c10) hace que las corcheas de v3 suenen secas. Se mantuvo para
  no cambiar el renderizado entre versiones.
- **v0 conserva sus defectos de oficio.** Las sensibles duplicadas siguen ahí, porque es la
  referencia.

## 5. El kit

- **Audio**: `salida/evaluacion-ejes-piloto/pieza-A.mp3` … `pieza-D.mp3`, con el volumen igualado,
  sin metadatos y con las letras al azar.
- **Cuestionario**: `docs/evaluacion-ejes-piloto/cuestionario.md`. Pregunta por cada pieza:
  - «¿Se te queda?», del 1 al 5;
  - «¿Simple o rico?», del 1 (simplón) al 5 (rico);
  - un comentario.

  Al final pide un orden de preferencia. Se monta igual que el kit del cuaderno (`cuaderno.kit`):
  escuchar una vez, esperar unos minutos y tararear.
- **Clave**: `docs/evaluacion-ejes-piloto/clave.b64`. No la ha leído nadie.
- **Revelar**: `python -m herramientas.cuaderno revelar ejes-piloto` lee la primera puntuación
  («¿se te queda?») y la tabla de la clave. La segunda columna («¿simple o rico?») la muestra bajo
  la cabecera «¿Lo tarareas?», porque ese `revelar` se escribió para el kit del cuaderno.
  `evaluacion_ciegas.py revelar` no sirve: espera las 5 preguntas de la escucha de obras.
- **Estado**: montado y **no enviado al usuario**.

## 6. Reproducir

```bash
python herramientas/validar_plan.py obras/2026-12-14-cuaderno-piloto/ejes/plan-v1.toml
python herramientas/analizar.py obras/2026-12-14-cuaderno-piloto/ejes/v1-armonia.ly --plan obras/2026-12-14-cuaderno-piloto/ejes/plan-v1.toml
python -m herramientas.expectativa medir obras/2026-12-14-cuaderno-piloto/ejes/v*.ly --tonalidad "mi bemol mayor" --pulso 4 --melodia violin
python herramientas/evaluacion_ciegas.py montar ejes-piloto obras/2026-12-14-cuaderno-piloto/ejes/v0-referencia.ly obras/2026-12-14-cuaderno-piloto/ejes/v1-armonia.ly obras/2026-12-14-cuaderno-piloto/ejes/v2-frase.ly obras/2026-12-14-cuaderno-piloto/ejes/v3-textura.ly
```

`expectativa medir` busca `plan.toml` junto a la partitura. En `ejes/` los planes se llaman
`plan-vN.toml`, así que hay que pasar la tonalidad, el pulso y la melodía a mano.

## Decisión (14-12-2026)

El kit no se envía. El usuario pidió menos pruebas y más entidad de obra
(«que pase de ser una melodía que queda decente, muy de organillo, a algo ya con entidad de obra
musical»). Las cuatro versiones quedan como material de estudio, y la conclusión de oficio se aplica
directamente: una obra profesional combina a la vez los tres ejes. Esos ejes son:
- una armonía con dominantes secundarias, mixtura y retardos;
- una frase que no es 4 + 4, con fragmentación, cadencia evitada y expansión;
- un piano con contracanto, imitación de la célula y figura cambiante.
Nunca uno solo.
