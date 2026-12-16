# El panel de jueces para elegir entre versiones de una obra (banco FLIP/STAY en tres obras)

Fecha: 15-12-2026. Sigue a [jueces-audio.md](jueces-audio.md) (§4–§6: el piloto del banco con el Vals v3).
Datos en [jueces-audio/banco/](jueces-audio/banco/): por obra, `ly/` (las variantes), `variantes.json` (qué
compases cambia cada una), `evaluador/` (v2 y v3), `j2/` (clave, respuestas y resultados de las tres obras: §7) y `agy/`
(lote, respuestas en bruto y resultados); `tabla.json` lo junta todo; `regresion-cobertura.json` y
`inversiones.json`, el control del evaluador. Herramientas nuevas: `herramientas/banco_flip_stay.py` y
`herramientas/juez_audio.py`.

## Resumen

- **Banco permanente** (`banco_flip_stay.py`): 5 FLIP, 4 STAY simbólicos y 2 de audio, en tres obras (Vals v4,
  Rondó, Tarantela), sobre copias. Las 27 variantes compilan; el original copiado es idéntico nota a nota.
- **J2 (Claude, partitura), tres obras (§7):** **FLIP 39/40 juicios** a favor del original (el que falla, con
  confianza 2) y **STAY 12/12** «iguales»; 19 de 20 pares decididos en los dos órdenes (el Rondó F5 no se decide).
  No tiene sesgo de orden (elige A 20 de 40). Es el mejor juez del panel. Pero **siempre localiza el diff**: 38 de 38
  juicios del Rondó y la Tarantela dicen dónde difieren, también con el FLIP enmascarado por un transporte, una
  enarmonía o ligaduras partidas, que normaliza. Su clase más débil es el **acompañamiento arpegiado** en las obras
  rápidas (confianza 2–3).
- **`evaluador.py`:**
  - la cobertura está corregida (tramos v3 solapados, con el final, y 1,5 notas por compás). En el Vals v4 medía
    32 de 100 compases y ahora mide 88; en el Rondó y la Tarantela, toda la obra;
  - conserva el 20/20 frente al LLM, `test_evaluador`, 6/8 revisiones y el orden de las particellas en «forma»
    (en «todas», b y c empatan, como ya casi hacían);
  - **las inversiones siguen**: aplanar el clímax y hacer literales los regresos suben su tramo. Sale de
    `cima_compases` (forma) y del registro compacto (`distancia_mel_bajo`, `ac_hueco_medio`). Y en las obras rápidas
    invierte también el **bajo clavado** (la Tarantela, −1,5), porque su bajo ya estaba del lado del LLM y clavarlo
    lo acerca a la banda;
  - en obra entera, ni su control (el arpegiado) pasa: la mediana lo diluye;
  - no se arregla para el banco: queda escrito **para qué no usarlo**.
- **Antigravity (audio), 90 juicios:**
  - **STAY 34/34**;
  - FLIP 19 aciertos, 8 al revés y 29 «iguales». Oye la forma, la cima y el contraste en el Vals (11/12), pero poco
    en las obras rápidas;
  - nunca oye el bajo ni el arpegiado;
  - **sigue puntuando mejor la producción sin sala** (11/11, +1–2), aunque su veredicto de composición no se
    contamina (11/11 «iguales»). Solo vale entre versiones con la misma producción.
- **Panel propuesto** (§5):
  1. J2 decide en los dos órdenes;
  2. si empata, un tercer J2;
  3. el audio desempata solo en forma, regreso, contraste o clímax, con la misma producción y al menos 3 de 4
     juicios;
  4. el evaluador nunca vota entre versiones de una misma obra en el clímax, los regresos ni el bajo: es un
     diagnóstico.

## 1. El banco permanente (`herramientas/banco_flip_stay.py`)

Generaliza `flip-stay/perturbar.py` (reutiliza su lectura por bloques y compases, el transporte y la limpieza de
la expresión) a cualquier obra con un compás por línea y voces `violin…`, `pianoDer…`, `pianoIzq…`. Lo propio de
cada obra (qué regreso copia qué exposición, la sección de contraste, el tema, la tonalidad transportada) va en
`OBRAS`; el clímax y la voz que canta en cada compás salen del plan. Antes de perturbar, escribe la duración de
todo evento que la hereda (`explicitar`), para poder copiar compases sueltos: la copia `original` da el mismo
texto de `partitura_texto.py` que la obra (comprobado en las tres). Las 27 variantes compilan con LilyPond sin
errores ni avisos. Las obras no se tocan; todo va a `docs/investigacion/jueces-audio/banco/<obra>/` y los MP3 a
`salida/banco-<obra>-<variante>/`.

| Código | Tipo | Qué cambia | Vals v4 | Rondó | Tarantela |
|---|---|---|---|---|---|
| F1 `regresos-literales` | FLIP | cada regreso del tema copia las tres capas de la exposición | A2 y A′ ← A1 (22 c.) | A2 y A3 ← A1 (28 c.) | T1r ← T1 (12 c.) |
| F2 `climax-plano` | FLIP | los compases de la cima (±4 c. del clímax del plan, a ≤ 2 semitonos de la nota más alta, más los ligados), una 8.ª abajo; ff→mf, f→mp | c. 77–83 | c. 109–115 | c. 102–105 |
| F3 `bajo-clavado` | FLIP | la nota grave de la m. i. (y las que están a ≤ 5 semitonos) se queda la del 1.er compás de cada grupo de 4 | 62 c. | 101 c. | 101 c. |
| F4 `b-ritmo-de-a` | FLIP | la voz que lleva el tema de la sección de contraste toma el ritmo del tema, compás a compás, con sus alturas remuestreadas | B, c. 35–48 | B, c. 31–54 (c. 39–42: el tenor del piano) | T2, c. 35–54 |
| F5 `acomp-arpegiado` | FLIP (control del lado del pastiche) | donde canta el violín, cada acorde del piano se vuelve arpegio de corcheas (de semicorcheas si dura una corchea) | 66 c. | 116 c. | 113 c. |
| S1 `transporte` | STAY | un tono arriba | re menor | si mayor | fa♯ menor |
| S2 `ligaduras-partidas` | STAY (simbólico) | las notas largas de la melodía, en dos ligadas | | | |
| S3 `enarmonia` | STAY (simbólico) | as↔gis, es↔dis, des↔cis, bes↔ais, ges↔fis en la melodía | | | |
| S4 `sin-expresion` | STAY (simbólico) | sin dinámicas, reguladores, ligaduras ni articulaciones | | | |
| S5 `sin-sala`, S6 `sin-sfz` | STAY de audio | misma partitura, otra producción (`build.py --sin-sala`, `--sin-sfz`) | | | |

Diferencias con el piloto (Vals v3): F2 baja la frase de la cima entera (en el v3 eran 3 compases); F4 toma el
ritmo real del tema (en el Vals, blanca–negra, como antes); F5 arpegia los acordes de las dos manos. Los MP3 son la
versión interpretada de la cadena normal (sala + sfizz), enteros, normalizados a −18 LUFS por el juez de audio.

Uso:
```powershell
python herramientas/banco_flip_stay.py montar todas          # variantes
python herramientas/banco_flip_stay.py compilar todas        # MP3 (≈ 35 s por variante)
python herramientas/banco_flip_stay.py evaluador todas       # evaluador.py, tramos v2 y v3
python herramientas/banco_flip_stay.py kit-j2 vals4 tools/kit-j     # textos para J2 (q<k>/p1|p2)
python herramientas/banco_flip_stay.py kit-audio <obra> --juicios 4 # lote para juez_audio.py
python herramientas/juez_audio.py lote docs/investigacion/jueces-audio/banco/<obra>/agy/lote.json
python herramientas/banco_flip_stay.py tabla                 # aciertos de todos los jueces
```
Para añadir una obra, una entrada en `OBRAS` con sus regresos, su contraste y su tema.

## 2. `evaluador.py`: cobertura de la obra entera (tramos v3)

**Qué fallaba.** Los tramos de la v2 eran seguidos, de n compases (16 en 3/4 y 6/8; 24 en 2/4), sin el resto, y
pedían ≥ 2 notas de melodía por compás. En el Vals v4 eso dejaba **2 tramos y 32 de 100 compases**: la sección B,
el clímax y la coda (notas largas ligadas) no contaban nunca.

**El cambio** (`ventanas` en `evaluador.py`; `medir.py` del estudio no se toca):
- tramos solapados a medio tramo y uno más que acaba en el último compás;
- ≥ 1,5 notas de melodía por compás (la v2 pedía 2, que en 3/4 es justo el P3 de los maestros del entrenamiento:
  `notas_por_pulso` P5 0,81, el 3 % por debajo de 0,67); entre 1,5 y 2 el tramo se marca `borde`;
- el informe dice qué compases quedan sin medir y por qué; `--frente-a` da el Δ por tramo común, el tramo que más
  cambia y el Δ local (media de los tramos que cambian). La decisión sigue siendo la diferencia de medianas, como en
  la validación. `--tramos-v2` reproduce la medida anterior.

| Obra | v2: tramos · compases medidos | v3: tramos · compases medidos | z «todas» v2 → v3 |
|---|---|---|---|
| Vals v4 | 2 · 32/100 | 10 · 88/100 (sin medir: la intro 1–4 y el final 93–100) | −0,79 → −0,79 |
| Rondó | 7 · 168/183 | 15 · 183/183 | −2,41 → −2,91 |
| Tarantela | 9 · 144/170 | 21 · 170/170 | −3,26 → −3,81 |

**Lo que ya acertaba, conservado** (`banco/regresion_cobertura.py` → `regresion-cobertura.json`):
- **20/20 frente al LLM**: son fragmentos sueltos (`M.fragmentos`), que no pasan por los tramos de obra; recalculado
  desde `rasgos.json`, 20/20. `test_evaluador` pasa (BUENA > SIMPLE, Goodhart, 10/10 pares de `evaluacion.json`).
- **Particellas del Scherzo** (J2: c > b > a). En «todas», v2 a −2,63 · b −2,17 · c −2,04 (c > b por +0,13, un
  empate en la práctica); v3 a −2,43 · b −1,51 · c −1,51: c y b quedan empatadas. En la familia **forma**, la
  que usa `elegir-versiones.md` §7 para desempatar, v3 sigue dando c > b > a (+0,47, +0,60 y +0,13). Ninguna de las
  dos versiones separaba b y c con firmeza.
- **Revisiones aceptadas** (las 8 de `evaluador-banda.md` §9.4): suben 6/8 en la v2 y 6/8 en la v3. Cambian dos:
  Primera luz, crítica 1, pasa de −0,15 a +0,05 (sube); Romanza v7 → v8, de +0,14 a −0,11 (baja). Las dos eran
  revisiones de diferencia mínima. Las dos del Largo no cambian (cabe en un solo tramo).

## 3. Resultados por juez

### 3.1 J2 (Claude, simbólico), Vals v4: 14 juicios

`kit-j2`: el texto de `partitura_texto.py` **sin plan**, con la cabecera neutra; carpetas `tools/kit-j/q1…q7/p1|p2`
(los dos órdenes), clave en `banco/vals4/j2/clave.json`; la búsqueda de §4 de `elegir-versiones.md` sale vacía. Un
subagente nuevo por juicio, con `instrucciones-J2.md` y un aviso: «son dos versiones de una misma pieza; si te
parecen la misma música, puedes responder “iguales”» (sin eso, el STAY no se puede medir).

| Par | Orden 1 (confianza) | Orden 2 | Lo que nombra |
|---|---|---|---|
| F1 regresos literales | original (4) | original (4) | «B repite el tema por tercera vez casi literal»; la cadencia rota y la 6.ª aumentada de A′ |
| F2 clímax plano | original (4) | original (4) | la cima Mi6 reservada; en la variante la melodía queda tapada por la m.d. |
| F3 bajo clavado | original (5) | original (5) | «el bajo de A es una línea (lamento)»; el pedal choca con la armonía |
| F4 B con el ritmo de A | original (3) | original (3) | la síncopa y el grupeto de B, que siembran la coda |
| F5 acompañamiento arpegiado | original (3) | original (3) | «figuración de estudio continua»: borra el contraste del trío |
| S1 transporte | iguales (5) | iguales (5) | «la misma música transportada» |
| S2 ligaduras partidas | iguales (5) | iguales (5) | «solo cambia la grafía» |

**FLIP 10/10 juicios (5/5 pares en los dos órdenes); STAY 4/4; ningún reconocimiento.** Es el único juez que
acierta las cinco familias, el bajo incluido. Límite: cada par difiere solo en lo perturbado, y J2 lo localiza
comparando los textos (dos jueces lo dicen: «solo difieren en c. 77–83»); en versiones reales, que difieren en
muchos sitios, la tarea es más difícil (la compuerta de F10 limita el diff a un tercio). Una sola obra.

### 3.2 `evaluador.py`, tres obras, tramos v2 y v3

Δ = z «todas» del original − z de la variante (positivo: acierta; el evaluador llama empate a |Δ| < 0,75). Entre
paréntesis, el Δ local v3 (media de los tramos comunes que cambian).

| Variante | Vals v2 | Vals v3 | Rondó v2 | Rondó v3 | Tarantela v2 | Tarantela v3 |
|---|---|---|---|---|---|---|
| F1 regresos literales | −0,61 | +0,26 (+0,51) | 0,00 | −0,38 (**−0,85**) | −0,01 | −0,38 (**−2,02**) |
| F2 clímax plano | 0,00 (no lo mide) | 0,00 (**−1,41**) | −0,41 | 0,00 (**−1,97**) | 0,00 | 0,00 (−0,41) |
| F3 bajo clavado | +0,50 | +0,50 (+0,03) | −0,71 | −0,73 (−0,76) | **−1,49** | **−1,55** (−1,58) |
| F4 B con el ritmo de A | 0,00 (no lo mide) | +0,13 (−0,01) | 0,00 | 0,00 (+0,17) | +0,17 | +0,42 (**+1,67**) |
| F5 arpegiado (control) | −0,05 | −0,01 (+0,32) | +0,19 | +0,03 (+0,03) | −0,14 | +0,03 (−0,13) |
| S1–S4 (STAY) | 0,00 ×4 | 0,00 ×4 | 0,00 ×4 | 0,00 ×4 | 0,00 ×4 | 0,00 ×4 |

- **STAY: 24/24 a 0,00**, en las dos versiones (el transporte, medido con la tonalidad de cada una).
- **FLIP: ninguno firme a favor del original en 15**; uno firme **al revés** (F3 en la Tarantela, «leve», −1,5).
  Con la v3 lo ve todo, y por eso se ve mejor lo que invierte: los Δ locales son claros y van al revés en F1 (dos de
  tres obras) y F2 (las tres). La mediana de 10–21 tramos borra todo cambio que ocupe uno o dos.
- **El control falla.** Hasta el lado del pastiche (F5), donde el evaluador es fiable con fragmentos sueltos, queda en
  empate en la obra entera; solo se ve en un tramo (Rondó c. 133–156, +2,3; Vals c. 29–44, +0,8).

**De dónde salen las inversiones** (`banco/inversiones.py` → `inversiones.json`: en el tramo que más cambia, el Δ por
familia y, por ablación, el rasgo que más mueve la z cuando se le pone el valor de la variante):

| Inversión | Tramo | Familia | Rasgo que la produce | Por qué |
|---|---|---|---|---|
| F2 clímax plano, Rondó | c. 97–120, −1,97 | forma −1,73 | `cima_compases` 0,33 → 1,67 (+1,73) | al bajar la cima, la nota más alta del tramo es otra que vuelve en varios compases; el modelo premia la cima repetida («guardada y repetida» del maestro), sin saber que la de verdad era única y más alta |
| F2 clímax plano, Vals | c. 77–92, −1,47 | capas −0,71, bajo −0,59 | `distancia_mel_bajo` 2,83 → 2,32; `ac_hueco_medio` 6,3 → 1,5 | premia la melodía cerca del acompañamiento: el registro abierto de la cima le parece un hueco |
| F2, Tarantela | c. 89–104, −0,91 | forma −0,91 | `cima_compases` 0,5 → 1,0 | igual que el Rondó |
| F1 regresos literales, Tarantela | c. 105–120, −3,65 | forma −2,24, superficie −1,25 | `cima_compases` (+1,34), `eco_ritmo` (+0,86), `sincopas_por_compas` | el regreso literal trae la cima y el ritmo del tema a un tramo que no los tenía; dentro de 16 compases, eso parece economía |
| F1, Rondó | c. 121–144, −1,90 | bajo −1,14, forma −0,80 | `cima_compases`, `distancia_mel_bajo`, `bajo_ambito` | lo mismo, y el bajo de A1 está más cerca de la melodía que el contrabajo ornamentado de A3 |
| F3 bajo clavado, Tarantela | c. 105–120, −3,03 | capas −1,38, bajo −1,29 | `ac_bajo_repite_pulso` 0,3 → 0,7 (+1,13), `bl_b_cambia_pc` 0,68 → 0,25 (+0,88) | el bajo de nuestras obras rápidas ya estaba del lado del LLM (se mueve de más: `evaluador-banda.md` §6); clavarlo lo acerca primero a la mediana del maestro. Es la banda: desde el lado del LLM, quitar movimiento sube |
| F3, Rondó | c. 157–180, −2,04 | capas −1,37 | `ac_acomp_notas_acorde`, `bl_b_cambia_pc` | ídem |
| (acierta) F3, Vals | c. 37–52, +1,20 | bajo +0,92 | `bajo_ambito` 36 → 24 (−1,21) | el bajo del Vals ya estaba del lado del menor: clavarlo lo aleja más |
| (acierta) F4, Tarantela y Rondó | c. 41–56, +2,31 | forma +2,05 | `eco_ritmo` 0,13 → 0,50 (−2,08) | el eco rítmico de más se castiga: es la única familia que ve el contraste |

**Lectura.** Las inversiones no son ruido: salen de dos rasgos que miden bien un fragmento y mal una obra. La
`cima_compases` premia una cima que vuelve dentro del tramo, y el registro compacto (`distancia_mel_bajo`,
`ac_hueco_medio`) castiga la apertura de la cima; ninguno sabe dónde está la cima **de la obra**. Y la banda del bajo
tiene dos lados: clavar un bajo que ya se movía de más mejora su z. Arreglarlo para el banco (quitar
`cima_compases`, invertir el bajo) rompería lo validado (la forma es la familia que coincide con J2 en las particellas).
No se toca el modelo. **Para qué no usar el evaluador** (escrito también en su docstring):
1. no decide entre versiones que difieren en el clímax, en los regresos o en el bajo (las invierte o no las ve);
2. no decide por la mediana entre versiones con un cambio local: mira el Δ por tramo (y aun así, ver 1);
3. no mide el acompañamiento arpegiado de una obra entera (el control queda en empate);
4. sí vale: STAY (invariante), el lado del pastiche en fragmentos y pasajes (20/20), el eco rítmico (F4) y, como
   diagnóstico, dónde se sale de la banda.

### 3.3 Antigravity (Gemini, audio), tres obras: 96 juicios lanzados

`herramientas/juez_audio.py`: `agy.exe -p` con el prompt de `gemini/prompt-juez-audio.md` («juzga solo escuchando:
no ejecutes comandos»), una sesión por carpeta neutra (`tools/agy-k/k-<hash>/q01…q32`, nombres barajados; la clave
queda en el lote, fuera), MP3 enteros a −18 LUFS y sin metadatos, límite de 4 min, 3 en paralelo, salida JSON
cruzada con la clave en `banco/<obra>/agy/lote-resultados.json` y las respuestas en bruto en `agy/respuestas/`.
Cuatro juicios por par (dos en cada orden). Unos 2 min por juicio. **90 válidos**: los 6 últimos de la Tarantela
chocaron con la cuota individual de la cuenta («Individual quota reached… resets in 2h52m»); el lote se puede
reanudar (salta los hechos).

Juicios que eligen original / variante / «iguales» (sin respuesta):

| Par | Vals v4 | Rondó | Tarantela | Total |
|---|---|---|---|---|
| F1 regresos literales | **4**/0/0 | 2/**2**/0 | 0/**1**/2 (1) | 6/3/2 |
| F2 clímax plano | **3**/1/0 | 0/0/4 | 1/0/2 (1) | 4/1/6 |
| F3 bajo clavado | 0/0/4 | 0/0/4 | 0/0/2 (2) | 0/0/10 |
| F4 B con el ritmo de A | **4**/0/0 | 0/**3**/1 | **4**/0/0 | 8/3/1 |
| F5 arpegiado | 1/1/2 | 0/0/4 | 0/0/4 | 1/1/10 |
| **FLIP** | 12/2/6 | 2/5/13 | 5/1/8 (4) | **19/8/29** |
| S1 transporte | 0/0/4 | 0/0/4 | 0/0/3 (1) | 0/0/11 |
| S5 sin sala | 0/0/4 | 0/0/4 | 0/0/3 (1) | 0/0/11 |
| S6 sin sfz | 0/0/4 | 0/0/4 | 0/0/4 | 0/0/12 |
| **STAY** | 12/12 | 12/12 | 10/10 | **34/34** |

- **STAY: 34/34**, y en todos dice «misma música». No elige una versión por el sonido ni por el tono.
- **FLIP: 19 aciertos, 8 al revés y 29 «iguales» de 56 (34 %).** Por pares, con mayoría de 3 de 4: Vals F1, F2 y
  F4; Tarantela F4; y uno **al revés**, Rondó F4. Acierta 4 de 15 pares.
- **Depende de la obra.** En el Vals (♩ = 144, textura clara) repite el piloto: oye los regresos, el contraste y la
  cima (11 de 12 juicios de F1, F2 y F4 aciertan; el que falla se inventa «una frase añadida» en un audio de la misma
  duración). En las obras rápidas oye poco: el clímax del Rondó, nunca; el regreso de la Tarantela, una vez.
- **No oye el bajo** (F3: 10/10 «iguales» en las tres obras) **ni el arpegiado del acompañamiento** (F5: 10 de 12
  «iguales»). En F5 de la Tarantela y F3 del Rondó **se inventa diferencias de sala** («B suena más reverberante»)
  entre audios con la misma producción.
- **Los dos «al revés» del Rondó tienen explicación, y no son del todo errores del juez.**
  - F1: en el original, A2 lo canta el piano rearmonizado bajo una figuración del violín. El juez no lo oye como
    regreso («un puente lírico»), y el regreso literal le parece «un arco A–B–A con cierre formal». Es una hipótesis
    para el método: **un regreso con otro portador puede dejar de oírse como regreso** en una textura rápida. Pasa
    lo mismo con la Tarantela (T1r con el tema en el piano).
  - F4: la sección B del Rondó lleva el tema en el tenor del piano y el violín hace *bariolage*. F4 le da al violín
    el ritmo del estribillo, que suena más melódico que una figuración. La variante no es peor por construcción en
    ese caso: **es un FLIP dudoso del banco** y no cuenta como fallo limpio. Ya está corregido (§7.1): F4 perturba
    la voz que lleva el tema de B. Estos 4 juicios de audio son de la variante antigua
    (`banco-rondo-F4-b-ritmo-de-a-antiguo.ly`); la nueva aún no ha pasado por el juez de audio.

### 3.4 Por juez y por perturbación (resumen)

| Perturbación | `evaluador.py` v3 (3 obras) | J2 (Vals, 2 órdenes) | agy (3 obras, 4 juicios por par) |
|---|---|---|---|
| F1 regresos literales | al revés en 2 de 3 en el tramo; mediana, empate | **2/2** | Vals 4/4; obras rápidas, al revés o no lo oye |
| F2 clímax plano | al revés en el tramo (3 de 3); mediana 0 | **2/2** | Vals 3/4; Rondó no lo oye; Tarantela 1 de 3 |
| F3 bajo clavado | Vals bien, débil; **al revés** en las rápidas (Tarantela −1,5) | **2/2** (conf. 5) | **no lo oye** (0/10) |
| F4 contraste de B | bien en el tramo (forma, `eco_ritmo`); mediana, empate | **2/2** | Vals y Tarantela 4/4; Rondó al revés (FLIP dudoso) |
| F5 arpegiado (control) | empate en la obra; solo en un tramo | **2/2** | no lo oye (1/1/10) |
| STAY | **24/24** a 0,00 | **4/4** «iguales» | **34/34** «iguales» |

Por obra:

| Obra | evaluador v3: FLIP firmes bien / al revés | J2 | agy: pares FLIP bien (3 de 4) / al revés |
|---|---|---|---|
| Vals v4 | 0 / 0 (tramos: F1, F3, F5 bien; F2 al revés) | 5/5 pares, STAY 2/2 | 3 / 0 |
| Rondó | 0 / 0 (tramos: F1, F2, F3 al revés) | — | 0 / 1 (F4 dudoso) |
| Tarantela | 0 / 1 (F3) (tramos: F1, F3 al revés; F4 bien) | — | 1 / 0 |

## 4. La invariancia de producción

En los 11 juicios válidos de **sin sala** (S5), la nota de **producción** de la versión sin sala es más alta: entre
1 y 2 puntos en las tres obras (Vals −2, −1, −1, −2; Rondó −1, −2, −2, −1; Tarantela −2, −2, −2; original −
variante). Es lo mismo que en el piloto y lo contrario de la escucha del usuario, que prefirió la sala. Sin sfz (S6)
sale mezclado (Vals y Tarantela también lo prefieren; el Rondó, no). En cambio, **el veredicto de composición no se
contamina**: 11/11 «iguales» en S5 y 12/12 en S6.

**Regla:** el juez de audio solo compara versiones con **la misma producción** (la misma cadena de `build.py`, la
misma interpretación). Su nota de producción no vale para nada: ni para elegir la cadena ni como dato (además se
inventa diferencias de sala entre audios iguales). El sonido se mide con otra cosa (Audiobox, pendiente de permiso;
`jueces-audio.md` §6.4).

## 5. Propuesta: el panel para elegir entre versiones de una misma obra

Sin tocar `.claude/`. Lo que dicen los datos:
- J2 es el único juez que acierta las cinco familias (10/10 juicios y 4/4 STAY), el bajo incluido.
- El juez de audio no falla los STAY (34/34), pero solo oye bien la forma, el contraste y la cima en textura clara y
  tempo moderado. En las obras rápidas casi no oye nada, y en el regreso puede preferir el literal porque se oye.
- El evaluador no falla los STAY, pero invierte el clímax, el regreso y (en obras rápidas) el bajo, y en obra entera
  no ve ni su propio control.

**Regla propuesta:**
1. **Decide J2**, en los dos órdenes, con un subagente nuevo por juicio, la partitura completa sin plan y la
   opción «iguales». Gana una versión si gana en los dos órdenes con confianza ≥ 3.
2. **Si J2 empata** (se contradice o dice «iguales»), un **tercer juicio J2** con jueces nuevos, como en la compuerta
   de F10 (`elegir-versiones.md` §5). Si gana una versión 2 de 3, con confianza ≥ 3, en órdenes distintos, es la
   elegida.
3. **Si J2 sigue empatado, el audio es un voto de desempate** solo si se cumplen tres condiciones:
   - el diff es de forma, regreso, contraste de secciones o clímax (nunca bajo ni acompañamiento);
   - las dos versiones tienen la misma producción;
   - 4 juicios (2 por orden) dan al menos 3 a una versión y no más de 1 a la otra.

   Con esa regla, en el banco acierta 4 de 5 votos (el que falla es el FLIP dudoso del Rondó) y vota en 5 de 15
   pares. Si no se cumple, el audio no vota.
4. **Si nadie decide**: la regla de `elegir-versiones.md` §4.5 (techos y suelos de `obra-completa.md`; si los cumplen
   las dos, la más sencilla).
5. **El evaluador nunca vota entre versiones de una misma obra** cuando difieren en el clímax, los regresos o el bajo.
   Fuera de eso, es un **diagnóstico**:
   - el informe por tramo dice si el tramo que cambia se sale de la banda hacia el LLM;
   - con fragmentos o pasajes, sigue siendo la referencia frente al pastiche (20/20);
   - `--frente-a` da el tramo que más cambia, para saber dónde mirar.

   La regla de `elegir-versiones.md` §7 («si J2 empata, la que el evaluador pone por delante en forma») solo se
   mantiene entre particellas con mapas de repetición distintos (ahí coincidió con J2), no cuando el cambio es la
   cima o el regreso.
6. **Si J2 y el audio se contradicen** en forma, contraste o clímax, manda J2. El desacuerdo se anota: si el audio no
   oye un regreso que J2 ve, el regreso quizá no se oye (§3.3).
7. **Todo juez nuevo, o un prompt nuevo, pasa antes este banco** (`banco_flip_stay.py`), y se anota su tabla aquí.

## 6. Límites y lo que queda

- J2 ya está en las tres obras (§7). Lo que falta probar es J2 con versiones reales que difieren en varias cosas a
  la vez: el banco no lo cubre, porque J2 localiza el diff incluso enmascarado (§7.4).
- El banco tenía dos FLIP discutibles en el Rondó. En F1, el estribillo literal es normal en un rondó (J2 lo rechaza
  igual, 2/2, por las capas que cambian en cada vuelta). F4 perturbaba la voz que no llevaba el tema: corregido (§7.1).
- Al juez de audio le faltan 6 juicios de la Tarantela por cuota (reintentado el 15-12: la cuota seguía agotada; §7.6). Con 4 juicios por par, la cuota da para unos 20–25
  pares por ventana de unas 5 horas. Un banco de tres obras la agota.
- F3 sigue siendo un pedal que ignora la armonía: más lesión que «compositor menor».
- Hipótesis para el método, no comprobada: en textura rápida, un regreso con otro portador (el tema en el piano bajo
  la figuración del violín) puede no oírse como regreso. Se comprobaría con J2 y con el audio en un par hecho a
  propósito.
- Las pruebas de `CLAUDE.md` pasan con los cambios: analizar, validar_plan, soundfonts, mezcla, sfz, superficie y
  evaluador.


## 7. J2 en el Rondó y la Tarantela, y los FLIP enmascarados (15-12-2026)

Datos: `banco/<obra>/j2/` (`clave.json`, `respuestas/`, `resultados.json`) y `banco/tabla.json`. Prueba nueva:
`python -m herramientas.pruebas.test_banco_flip_stay`.

### 7.1 F4 corregido: la voz que lleva el tema de B

F4 perturbaba siempre la `melodia` del plan de la sección. En el Rondó, en c. 39–42 eso es el bariolaje del violín,
y el tema de B está en el tenor del piano (m.d.). Ahora cada obra puede decir en `OBRAS` quién lleva el tema donde
no es la melodía del plan (`portador_contraste`; Rondó: `((39, 42), "pianoDer")`), y F4 perturba esa voz compás a
compás. En el piano conserva los acordes (las octavas). De paso, las indicaciones de texto del tema (`\markup \italic
"…"`) ya no viajan a B: en el Rondó llevaban «leggiero, sul G» a c. 31 y 51, y en la Tarantela «spicc.» a c. 36.

Cambian solo dos ficheros, comprobado contra las variantes de antes: `banco-rondo-F4-b-ritmo-de-a.ly` (ahora c. 31–38,
43–46 y 48–54 en el violín, y c. 39–42 en el tenor del piano) y `banco-tarantela-F4-b-ritmo-de-a.ly` (solo el
«spicc.»). La variante antigua del Rondó queda como `…-F4-b-ritmo-de-a-antiguo.ly`, con su MP3 en
`salida/banco-rondo-F4-b-ritmo-de-a-antiguo/`. La nueva tiene MP3, y el evaluador la sigue sin ver: v3 0,00, local
−0,17. Antes daba 0,00 y +0,17.

### 7.2 El montaje

- 5 FLIP y 2 STAY por obra, en los dos órdenes. Los STAY son los mismos cambios que enmascaran (§7.4), para tener su
  control: el Rondó, transporte y enarmonía; la Tarantela, transporte y ligaduras partidas.
- 2 FLIP enmascarados por obra, también en los dos órdenes. En total, 36 juicios y 2 terceros juicios (§7.3).
- Un subagente nuevo (general-purpose) por juicio, con `instrucciones-J2.md` y el mismo aviso que en el Vals
  («son dos versiones de una misma pieza; si te parecen la misma música, puedes responder “iguales”»). El encargo
  dice «rondó para violín y piano, ♩ = 132» o «tarantela para violín y piano, ♩ = 207».
- `kit-j2`: texto de `partitura_texto.py` **sin plan**, en `tools/kit-k/1|2/q<k>/p1|p2`, con la clave en
  `banco/<obra>/j2/clave.json`.
- Comprobado antes de lanzar:
  - la búsqueda de `plan:`, `## Secci`, `Armon`, rondó, tarantela, scherzo, allegro, presto, banco, vals, `F1-`…,
    `S1-`, «variante» y «original» sale vacía;
  - las cabeceras de A y B son iguales en los 36 pares;
  - las indicaciones solo llevan dinámicas y ♩.
- Ningún juez reconoce la obra. Dos sospechan que «podría ser una obra del propio proyecto», pero no la nombran.

### 7.3 Resultados

Juicios que eligen original / variante / «iguales», con la confianza de cada orden:

| Par | Rondó | conf. | Tarantela | conf. |
|---|---|---|---|---|
| F1 regresos literales | **2**/0/0 | 4, 4 | **2**/0/0 | 3, 3 |
| F2 clímax plano | **2**/0/0 | 4, 3 | **2**/0/0 (+1 en el tercer juicio) | 3, **2**; tercero 3 |
| F3 bajo clavado | **2**/0/0 | 5, 5 | **2**/0/0 | 5, 5 |
| F4 B con el ritmo de A (corregido) | **2**/0/0 | 4, 4 | **2**/0/0 | 3, 3 |
| F5 acompañamiento arpegiado | 1/**1**/0 (+1 original en el tercer juicio) | **2** (al revés), 3; tercero **2** | **2**/0/0 | 4, 3 |
| F2 + transporte (enmascarado) | **2**/0/0 | 4, 4 | | |
| F4 + enarmonía (enmascarado) | **2**/0/0 | 3, 4 | | |
| F1 + transporte (enmascarado) | | | **2**/0/0 | 3, 3 |
| F3 + ligaduras partidas (enmascarado) | | | **2**/0/0 | 5, 5 |
| S1 transporte | 0/0/**2** | 5, 5 | 0/0/**2** | 5, 5 |
| S3 enarmonía / S2 ligaduras | 0/0/**2** | 5, 5 | 0/0/**2** | 5, 5 |

Por perturbación, en las tres obras (Vals incluido), sin contar los terceros juicios:

| Perturbación | Juicios a favor del original | Pares decididos (los dos órdenes, conf. ≥ 3) | Confianza |
|---|---|---|---|
| F1 regresos literales | 6/6 | 3/3 | 3–4 |
| F2 clímax plano | 6/6 | 2/3 (Tarantela: el segundo orden con conf. 2; el tercer juicio decide) | 2–4 |
| F3 bajo clavado | 6/6 | 3/3 | **5** siempre |
| F4 contraste de B | 6/6 | 3/3 | 3–4 |
| F5 acompañamiento arpegiado | 5/6 | 2/3 (Rondó: uno al revés con conf. 2, y el tercero, bien pero con conf. 2) | 2–4 |
| FLIP enmascarados | 8/8 | 4/4 | 3–5 |
| STAY | 12/12 «iguales» | — | 5 |

- **Aciertos:** 39 de 40 juicios FLIP (38 de 40 con confianza ≥ 3). Ninguno al revés con confianza ≥ 3.
- **Sesgo de orden: ninguno.** En los 40 juicios FLIP elige A 20 veces y B 20. El original iba en A 19 veces. El único
  fallo eligió A con el original en B (Rondó F5, confianza 2). En el Rondó, 6 de 7 pares coinciden en los dos
  órdenes; en la Tarantela, 7 de 7.
- **Con la regla del panel (§5):**
  - pares FLIP decididos y bien: 7 de 7 en el Vals, 6 de 7 en el Rondó y 7 de 7 en la Tarantela, contando el
    tercer juicio del F2 de la Tarantela;
  - ninguno decidido al revés;
  - el F5 del Rondó queda empatado, y el audio no puede votar porque es acompañamiento. Lo resuelve el paso 4 («la
    más sencilla»), que da el original: los acordes en bloque tienen menos notas de superficie.
- **Lo que nombran** es lo que el banco construyó, con números de compás:
  - F1: «las vueltas de B son el mismo bloque copiado tres veces» frente a «el piano toma el tema y el violín un
    descanto». En la Tarantela añade «la semicadencia que abre el mi mayor»;
  - F2: «la cima reservada, la única por encima de la6», y «la tapa el piano en unísono»;
  - F3: «el bajo como línea» frente a «pedales que chocan con la armonía» y «un final en 6/4»;
  - F4 del Rondó: «el ritmo de B vuelve en la coda (c. 160–163); en la variante, la coda cita algo que no se ha
    oído». No se le pidió buscarlo;
  - F5: «capa de relleno que oscila sin meta».
- **J2 rechaza el estribillo literal del rondó** (F1, 2/2, confianza 4). El audio lo prefería (§3.3). Lo que decide
  para J2 es que cada vuelta cambie una capa, como en las particellas (`elegir-versiones.md` §7).

### 7.4 ¿Localiza el diff comparando los textos? Sí, siempre, también enmascarado

- **Todos los juicios del Rondó y la Tarantela localizan la diferencia** (38/38, los terceros incluidos), y casi
  siempre antes de la ficha: «A y B son la misma pieza nota por nota, salvo en los c. 109–116»; «el violín y la mano
  derecha son idénticos; solo cambia la mano izquierda». Así trabaja: primero el diff, después la ficha común, y el
  juicio solo sobre lo que cambia.
- **Los STAY que enmascaran no lo despistan: los normaliza.**
  - Transporte: «transportada B un tono abajo y comparada nota a nota, idéntica en 175 de 183 compases; solo cambian
    los c. 109–116».
  - Enarmonía: «normalizada la enarmonía (Gb = F#…)».
  - Ligaduras: «si se juntan las ligaduras, los 510 pentagramas-compás coinciden».

  Varios lo hicieron de forma mecánica: «pasé cada altura a número MIDI, subí A dos semitonos y la comparé». Las 8
  FLIP enmascaradas aciertan con la misma confianza que sin máscara (3–5); el STAY no las distrae. El único efecto
  del cambio neutro es un argumento de más: en F4 + enarmonía, un juez cuenta la grafía en bemoles como «un defecto
  de escritura» de la variante. Iba en el mismo sentido, pero un cambio de grafía en la versión buena podría
  restarle. Por eso los dos textos tienen que salir del mismo generador y con la misma grafía (§4, paso 1, de
  `elegir-versiones.md`).
- **Lo que esto significa:**
  - el banco no puede medir a J2 sin la localización, porque J2 deshace cualquier cambio neutro;
  - lo que sí muestra es que la localización no le basta para acertar: en cada clase hay que juzgar el tramo que
    cambia, y lo juzga bien (39/40). Con F3 y F5 el «tramo» son 100 compases de una capa;
  - lo que no cubre son versiones reales que difieren en **varias cosas de clases distintas a la vez** (otro bajo,
    otra cima y otro regreso juntos), donde el diff deja de tener una sola respuesta. Ahí sigue valiendo el límite
    de la compuerta de F10: más de un tercio de compases cambiados es una obra nueva;
  - para probarlo de verdad haría falta un FLIP doble en sentidos contrarios (un FLIP en una parte y una mejora en
    otra) o pares de versiones reales con su respuesta conocida por otra vía. Queda pendiente.

### 7.5 Lo que implica para la regla del panel (propuesta para `elegir-versiones.md` §4, paso 5; sin tocar `.claude/`)

J2 no falla de forma limpia ninguna clase, pero tiene un punto débil y un alcance:
1. **El acompañamiento es su clase más débil**, en las obras rápidas: 3 juicios de confianza 2 en el Rondó, uno de
   ellos al revés. El figurado de corcheas de un rondó brillante es idiomático, y el juez duda. Propuesta:
   - si dos versiones difieren **solo en la figuración del acompañamiento** y J2 empata, no se llama al audio (no
     lo oye) ni al evaluador por la mediana (§3.2: empate);
   - se aplica directamente el paso 5 («la más sencilla»), con «sencilla» medida en la capa que cambia: menos
     notas de superficie en el acompañamiento con el mismo bajo y la misma armonía;
   - en el banco, eso acierta los tres F5.
2. **J2 decide con fiabilidad diffs de una clase**: un tramo, como la cima, el regreso o el contraste, o una capa
   entera, como el bajo o el acompañamiento. Funciona aunque el diff ocupe 100 compases y aunque vaya mezclado con
   cambios neutros. Propuesta para el paso 5.1:
   - J2 decide «si el diff es de una clase»;
   - si las versiones difieren en dos o más clases a la vez, se separan en versiones intermedias de una clase cada
     una y se decide cada cambio por separado (A → A+bajo, A → A+cima);
   - si no se pueden separar, cuenta como obra nueva: se compara entera en F6 (§7) o va al crítico, no al panel.
3. **La confianza ≥ 3 en los dos órdenes funciona como compuerta**: los dos juicios con confianza 2 (Rondó F5 y
   Tarantela F2) eran justo los dudosos, y el tercer juicio decidió uno (el F2). Se mantiene.
4. **La grafía se normaliza antes de J2.** Ya lo exige el paso 1; se añade «y con la misma ortografía enarmónica y
   las mismas ligaduras», porque J2 la usa como argumento.

### 7.6 Juez de audio

- Reintentados el 15-12 los 6 juicios pendientes de la Tarantela (`juez_audio.py lote …/tarantela/agy/lote.json`):
  los 6 vuelven a chocar con la cuota («Individual quota reached… Resets in 2h43m»). Siguen pendientes (q27–q32: F1,
  F2, F3 ×2, S1 y S5). El lote se reanuda solo.
- Falta pasar por el audio el **F4 nuevo del Rondó**, que ya tiene MP3. Sin pisar el lote juzgado:
  ```powershell
  python herramientas/banco_flip_stay.py kit-audio rondo --variantes F4-b-ritmo-de-a --lote lote-f4
  python herramientas/juez_audio.py lote docs/investigacion/jueces-audio/banco/rondo/agy/lote-f4.json
  ```
  La columna agy del F4 del Rondó en `tabla.json` sigue siendo la de la variante antigua.
- Un detalle del banco que los jueces J2 vieron: F1 copia las dinámicas de la exposición, y en c. 119, 124–127, 137,
  152, 162 y 180 la variante queda con dinámicas del violín y del piano que no casan. Es un artefacto que hace F1
  algo más fácil (cuatro jueces lo citan, siempre como argumento secundario).
