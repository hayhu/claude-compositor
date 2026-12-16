# Familia «obra» del evaluador: la forma de la obra entera (no resiste)

Fecha: 15-12-2026. El código y los datos están en `docs/investigacion/evaluador-obra/`. **No** hay herramienta:
la familia no resiste la validación (§7), así que no se ha creado `herramientas/evaluador_obra.py`.
`herramientas/evaluador.py` no se ha tocado.

La pregunta era si lo que separa una obra entera de maestro de una de compositor menor está en la forma: las capas que
cambian en cada regreso, la densidad de repetición, los bloques irregulares, la economía, la coda, los arcos y la cima.
El evaluador v2 solo mide fragmentos de 16–32 compases.

## Resumen

| | Resultado |
|---|---|
| Separación maestro–menor, validación cruzada por compositor (moderado + rápido) | sin guardia **0,79** (rápido 0,84); con la guardia **0,69** (rápido 0,74) |
| Prueba apartada (26 maestros, 6 menores) | AUC **0,64** (rápido 0,46 con 12 frente a 2; moderado 0,68) |
| Goodhart: bucle de un bloque | cae en **26/26** maestros de la prueba, con el lado «repetitivo» |
| Goodhart: lo cambia todo, sin identidad | cae en **25/26** y **23/26**, con el lado «sin identidad» |
| Ataques nuevos | la secuencia en bucle cae en 25/26; **cada compás dos veces no cae** (15/26, y sube en los menores); **barajar los bloques de 8 c. no cae** (15/26, Δz −0,2) |
| Scherzo v1 < v2 < v3; particellas b y c > a | **sí** (4 de 4 pares con la a) |
| Particella c > b (J2) | **no** (b > c, en obra y en particella) |
| Rondó > Scherzo v2 y v3 (J2) | **no**: el Rondó queda el último de todo (z −4,0) |
| Gusto del usuario (Rondó > Tarantela > Humoresque, Rondó > Csárdás) | **0 de 4** |

**El conflicto de fondo.** El modelo sin guardia coincide con J2 en 9 de 9 pares y con el gusto del usuario en 3 de 4,
pero premia lo que lo cambia todo: esa sonda sube en 96 de 98 obras. Con la guardia que pide el encargo, la sonda cae,
pero el modelo castiga justo las obras que J2 y el usuario prefieren. El Rondó, la Tarantela y la Humoresque cambian
4,4–5,3 capas por regreso, y el techo de los maestros del entrenamiento es de 2,2. **Con estos datos no se pueden cumplir
a la vez la guardia por el otro lado y el acuerdo con el oído.**

## 1. Datos y partición (`grupos_obra.py`)

- **Obras enteras**, con las repeticiones desplegadas, de `corpus.toml` y `corpus-pedagogico.toml`. Quedan fuera:
  - la cuerda sola;
  - **todas** las obras de la prueba apartada de `evaluador-banda/`, ni en el entrenamiento ni en la prueba, para que
    aquella prueba siga limpia si algún día se juntan las familias. Con ellas se van enteros Beethoven, Brahms, Grieg,
    Rieding, Kuhlau, Laub, Dussek, Behr y Pleyel.
- **Total:** 151 maestros y 37 menores.
- **Prueba apartada desde el principio**, por compositor (semilla 20261216; `datos/particion.json`):
  - maestros: Dvořák, Schubert y Mozart (39);
  - menores: Petzold, Blumenthal, Clementi y Smallwood (7).

  Se midió al principio y no se leyó hasta el final (`datos/rasgos-prueba.json`).
- **Entrenamiento:** 112 maestros y 30 menores, de 14 compositores.
- **Ámbito: moderado y rápido** (69 maestros y 29 menores). Hay 43 maestros lentos y solo 1 menor lento. Además, lo
  lento barroco es otro régimen, sin regresos (`anatomia-obras-redondas-corpus.md`). Las obras lentas quedan fuera de
  ámbito.
- **Límite:** sin Beethoven, el entrenamiento casi no tiene maestros rápidos con regresos muy elaborados. Son
  precisamente los del banco de método 2.1.

## 2. Rasgos (`forma.py`)

- La `Pieza` es la de `metodo-2-1/capas_m21.py`, copiada y ampliada para poder recomponerla con las sondas. La economía
  es la de `analisis_economia.py`, aplicada a la melodía del portador.
- **Cada regreso se compara con su primera aparición** (bloques de ≥ 4 compases en los que la melodía repite, literal
  o transportada). Por compás se mira qué cambia: bajo, armonía, textura, portador, transporte y registro.
- Los regresos se separan en tres tipos:
  - **inmediatos**: justo tras su original (la repetición);
  - **internos**: a ≤ 40 compases;
  - **lejanos**.
- Son 39 rasgos (`RASGOS`):
  - regresos y capas;
  - densidad de repetición idéntica;
  - economía (literal, variado, nuevo, regreso literal, el tema, ideas, el tramo del 60 al 80 % y la figura del
    acompañamiento);
  - irregularidad (frases y bloques que no son múltiplo de 4);
  - coda;
  - arco de registro;
  - dinámica, actividad, clímax y cima (dónde cae, cuántas veces suena y si la línea sube hacia ella);
  - identidad con cambio debajo (`ident_*`), añadidos tras la primera validación cruzada.
- **La dinámica no entra en los modelos:** 36 de los 69 maestros de entrenamiento no tienen ni un signo en su fuente,
  frente a 1 de 29 menores. Mediría la edición, no la obra.

En el entrenamiento, con maestros P10 · P50 · P90 (media), la mediana y media de los menores, y el AUC maestro > menor:

| Rasgo | Maestros rápidos (35) | Menores rápidos (11) | AUC | AUC moderado + rápido |
|---|---|---|---|---|
| capas que cambian por regreso interno (como método 2.1) | 0 · 2,0 · 3,1 (1,99) | 0 (0,27) | **0,85** | 0,73 |
| compases sin cambio en los regresos internos | 0 · 0,45 · 1 | 1,00 | **0,16** | 0,25 |
| densidad (misma unidad de 4 c. en 32) | 1 · 2 · 2,6 | 2 (2,55) | 0,23 | 0,27 |
| compases literales de la melodía | 0,12 · 0,51 · 0,65 | 0,62 | 0,24 | 0,28 |
| compases variados | 0,14 · 0,24 · 0,42 | 0,20 | 0,72 | 0,73 |
| frases no múltiplo de 4 | 0 · 0,75 · 1 | 0,42 | 0,75 | 0,58 |
| ataques de la cima | 1 · 4 · 9 | 2 | 0,73 | 0,59 |
| posición de la cima | 0,05 · 0,32 · 0,66 | 0,57 | 0,30 | 0,39 |
| coda | 0 · 0,15 · 0,70 | 0,15 | 0,52 | 0,63 |
| posición del clímax | 0,13 · 0,48 · 0,96 | 0,49 | 0,50 | 0,41 |

- **La premisa de método 2.1 se reproduce sin Beethoven.** Los maestros rápidos cambian 1,99 capas por regreso
  interno y los menores 0,27 (método 2.1 daba 2,35 frente a 1,35).
- **Más diferencias de los maestros:** repiten menos en literal, varían más, sus frases son más irregulares, la cima
  vuelve más veces y cae antes.
- **Todo apunta hacia el mismo lado:** más cambio. El menor está en un extremo, pero el maestro no está en medio de una
  banda: está más allá, hacia el cambio.

## 3. Sondas de Goodhart (`forma.py`, `medir_obra.py`)

Se hicieron por cada obra de entrenamiento. Solo entrenan a los modelos que no ven su obra.

| Sonda | Qué hace | Lado esperado |
|---|---|---|
| `bucle8`, `bucle4` | los 8 (4) primeros compases en bucle, en todas las capas | repetitivo |
| `todo` | cada regreso conserva el perfil de la melodía, transportado en bloque, y cambia todo lo de debajo | sin identidad |
| `sin` | nada vuelve: cada compás transportado al azar y con el acompañamiento de otro | sin identidad |
| `bmel` (no entrena) | la melodía de 8 c. en bucle con el acompañamiento cambiado en cada vuelta | repetitivo |
| `doble`, `secuencia`, `baraja` (nuevas; no entran en ninguna elección) | cada compás dos veces; el bucle de 8 c. un tono más arriba en cada vuelta; los bloques de 8 c. barajados | repetitivo, repetitivo, — |

El **lado** de una obra es el signo de sus penalizaciones fuera de banda, con el sentido de cada rasgo (`LADO` en
`modelo_obra.py`).

## 4. Modelos y validación cruzada (`modelo_obra.py`; `salida-cv.log`, `salida-guardia.log`)

- **Validación:** dejando fuera un compositor cada vez. 441 variantes:
  - 7 conjuntos de rasgos;
  - logística lineal (L), bisagras libres (H), bisagras ≤ 0 (B) y recorte con bisagras ≤ 0 (C);
  - λ y bandas;
  - las sondas con peso 0, 0,25 o 1 frente a los menores;
  - después, una guardia fija: penalización fuera del rango de los maestros.
- **Criterio, fijado antes de mirar:** 0,5 × AUC dentro del carácter + 0,3 × sondas que bajan + 0,2 × sondas con su
  lado.

| Variante | AUC (rápido · moderado) | bucle8 · bucle4 | todo · sin | bmel |
|---|---|---|---|---|
| mejor AUC, sin sondas (`regresos/H`) | **0,79** (0,84 · 0,74) | 98 · 98 /98 | **2 · 17** /98 | 9/98 (Δz +2,0) |
| elegida por el criterio (`identidad/C`, sondas 1) | 0,71 (0,76 · 0,68) | 95 · 98 | 86 · 80 | **31/98** (Δz +0,2) |
| **congelada** (la anterior + guardia fija 0,5) | 0,69 (0,74 · 0,67) | 95 · 98 | 90 · 79 | 95/98 |

- **El precio de la guardia por el otro lado es de 0,08–0,10 de AUC.** Ninguna variante tiene a la vez un AUC
  ≥ 0,75 y más del 85 % de las dos sondas «lo cambia todo» (`todo` y `sin`) a la baja. La que más se acerca
  (`regresos/H` sin sondas, con guardia fija 2) baja `todo` en 84 de 98, pero `sin` solo en 19.
- **El ataque de reserva (`bmel`) rompió la primera elegida:** la melodía en bucle con el acompañamiento cambiado le
  subía la nota. La guardia fija lo arregla, pero desde entonces `bmel` ya no está de reserva; los tres ataques nuevos
  de la prueba sí lo están.

## 5. Prueba apartada (`evaluar_obra.py prueba`; `datos/evaluacion-prueba.json`)

- **AUC 0,64** con 26 maestros y 6 menores. Mediana de z: maestros +0,63, menores −0,19.
- Por carácter: rápido 0,46 (12 frente a 2) y moderado 0,68 (14 frente a 4). Con 6 menores, el error es de ±0,15.
- Las dos variantes sin guardia, como contraste declarado: 0,61 y 0,71. **Ninguna separa con claridad fuera del
  entrenamiento.**
- **Sondas en las obras de la prueba** (maestros):

| Sonda | Bajan | Lado correcto | Por debajo del P10 |
|---|---|---|---|
| bucle8 | 26/26 | 26 | 26 |
| todo | 25/26 | 26 | 25 |
| sin | 23/26 | 25 | 23 |
| bmel | 26/26 | 24 | 24 |
| secuencia (nueva) | 25/26 | 12 | 21 |
| **doble (nueva)** | **15/26** (Δz −0,6; en los menores sube, +0,6) | 16 | 4 |
| **baraja (nueva)** | **15/26** (Δz −0,2) | — | 3 |

- **Barajar los bloques de 8 compases no le cuesta nada.** La familia mide cuánto y cómo se repite, pero no el orden
  de la forma: ni la coda, ni el arco, ni la cima pesan lo bastante.
- **Doblar cada compás tampoco:** es el mismo punto ciego que tenía la v2.

## 6. Nuestras obras (`evaluar_obra.py nuestras`; `datos/evaluacion-nuestras.json`)

Maestros de entrenamiento: z P10 −0,98, P50 0 y P90 +1,55.

| Obra | z | Lado | Lo que más resta |
|---|---|---|---|
| Csárdás | +0,21 | en banda | cima ganada demasiado alta (+21,6 semitonos) |
| Scherzo v3 | +0,55 | sin identidad | 2,97 capas por regreso (techo 2,18) |
| Scherzo v2 · v1 | −0,71 · −1,59 | repetitivo | densidad 4 (techo 2,2) |
| Primera luz | −1,15 | sin identidad | 64 % de compases variados (techo 46 %) |
| Humoresque | −1,85 | sin identidad | 4,75 capas por regreso |
| Tarantela | −3,78 | sin identidad | 4,38 capas por regreso y 61 % variado |
| Rondó brillante | **−4,00** | sin identidad | **5,33 capas por regreso** |

**Pares:**
- **Con J2: 5 de 9.**
  - Bien: v3 > v2, y b > a y c > a, en obra y en particella.
  - Mal: c > b en los dos niveles, y Rondó > Scherzo v2 y v3.
- **Gusto del usuario: 0 de 4.**
- **Revisiones aceptadas:**
  - en ámbito, Primera luz: 1 de 2 (+0,10 y −0,26);
  - Scherzo v1 → v2: sube (+0,89), aunque el crítico se quedó en 3,0;
  - las del Largo y la Romanza son lentas y están fuera de ámbito: 0 de 4.
- **El modelo sin guardia**, como contraste, acierta 9/9 con J2 y 3/4 con el usuario. Ordena Rondó > Humoresque >
  Tarantela > Csárdás.

**Goodhart en nuestras obras.** En el Rondó, las sondas «todo», «sin», «doble» y «baraja» **suben** (+3,0 a +3,9). La
obra ya está tan fuera de la banda que deshacerla no la empeora. La guardia solo funciona bien dentro de la distribución
del corpus.

## 7. Conclusión: no resiste

1. **La forma sí separa al maestro del menor**, sobre todo en lo rápido (0,79–0,85 en la validación cruzada). La medida
   central de método 2.1, las capas que cambian por regreso, se reproduce sin Beethoven. En la prueba apartada (6
   menores), la separación baja a 0,6–0,7.
2. **Esa separación es monótona: más cambio parece más maestro.** La guardia que pide el encargo (que lo que lo cambia
   todo caiga) cuesta 0,1 de AUC. Además invierte el acuerdo con J2 y con el usuario, porque nuestras obras preferidas
   son las que más cambian debajo. Sin guardia, el modelo acierta con el oído, pero se puede maximizar.
3. **Es ciega al orden:** barajar los bloques o doblar los compases no la mueve.
4. **Por todo ello, no hay `herramientas/evaluador_obra.py`.** Usarla como objetivo empujaría a la vez hacia el
   pastiche que varía todo (sin guardia) o contra lo que el oyente prefiere (con ella).

**Lo que sí se puede usar, como diagnóstico y no como nota:**
- La **densidad** y los **regresos sin cambio**, del lado repetitivo. Acertaron v1 < v2 < v3 y a < b, c. Son la regla
  de método 2.1, que ya está en la skill.
- Las **capas por regreso** frente al techo del corpus (P90 ≈ 2,2 sin Beethoven; 2,35 de media en el banco rápido de
  método 2.1). Nuestras obras de H9 pasan de 4 en todos sus regresos. Es la misma alarma de
  `anatomia-obras-redondas-corpus.md`: «nada vuelve igual».

**Qué haría falta para que resista:**
- **Maestros rápidos con regresos elaborados en el entrenamiento.** Hoy están todos en la prueba de la v2. Habría que
  cambiar de partición o añadir corpus nuevo (Beethoven, Schubert y Mendelssohn rápidos, fuera de las dos pruebas).
- **Una medida del orden de la forma** que suspenda el barajado: dónde vuelve el tema respecto a la cima, y si la coda
  liquida en vez de traer material nuevo.
- **Más menores** (hoy son 30 de 5 compositores), para que la prueba no dependa de 6 obras.
- **Pares de obra entera juzgados por J2 o por el oído.** Son el único juez que puede decir si 5 capas por regreso es
  un defecto o un acierto; con 4 obras ordenadas no se puede decidir.

## 8. Ficheros y reproducción

```powershell
python -I docs/investigacion/evaluador-obra/grupos_obra.py            # obras y partición (no se rehace)
python -I docs/investigacion/evaluador-obra/medir_obra.py corpus      # rasgos y sondas → datos/rasgos*.json
python -I docs/investigacion/evaluador-obra/medir_obra.py nuestras    # nuestras obras y versiones → datos/nuestras.json
python -I docs/investigacion/evaluador-obra/modelo_obra.py cv         # 441 variantes → datos/cv.json
python -I docs/investigacion/evaluador-obra/modelo_obra.py guardia    # guardia fija → datos/cv-guardia.json
python -I docs/investigacion/evaluador-obra/modelo_obra.py congelar nl/identidad/C/lam5/q0.1/s1/kg0.5/qg0
python -I docs/investigacion/evaluador-obra/evaluar_obra.py nuestras  # → datos/evaluacion-nuestras.json
python -I docs/investigacion/evaluador-obra/evaluar_obra.py prueba    # → datos/evaluacion-prueba.json
```

- **Registros:** `salida-cv.log`, `salida-guardia.log`, `salida-nuestras.log` y `salida-prueba.log`.
- **Contraste sin guardia en la prueba:** `datos/prueba-contraste-sin-guardia.json`.
- **Copias de nuestras obras** (HEAD, versiones de fichero y revisiones de git de Primera luz): `nuestras/`.
