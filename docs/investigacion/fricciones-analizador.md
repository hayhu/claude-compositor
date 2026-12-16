# Tres fricciones del analizador (16-12-2026)

Varios compositores señalaron tres fricciones del analizador. Las tres están arregladas, cada una con su prueba en
`herramientas/pruebas/`. Las cifras se han medido contra el corpus con los calibradores de siempre.

| Fricción | Dónde | Prueba |
|---|---|---|
| 1. Una licencia silenciaba todos los avisos de su compás | `analisis_musical.py`: `comprobaciones_licencia`, `licencia_cubre`, `_aplicar_licencias` | `test_analizar.probar_licencias_por_comprobacion` (con `armonia-sembrada.ly`) |
| 2. No se veían las 5.as y 8.as paralelas separadas por una nota de paso | `analisis_musical.py`: `paralelas_por_pulso`; calibrador nuevo `calibrar_paralelas.py` | `paralelas-por-pulso.ly` / `.toml`, `probar_paralelas_por_pulso` |
| 3. `[repetición rearmonizada]` comparaba clases de altura: una nota de paso bastaba | `analisis_bajo.py`: `_pulso`, `_misma_armonia` y `huella` de `repeticiones` | `repeticion-con-paso.ly` / `.toml`, `probar_repeticion_con_paso` |

## 1. Licencias por comprobación

**Antes.** Una `[[licencias]]` con `compas = N` tapaba todos los avisos musicales de ese compás. Daba igual qué regla
nombrara.

**Ahora.** La licencia dice qué aviso licencia, y solo tapa ese. Se lee así (`comprobaciones_licencia`):

1. El campo nuevo `aviso`: el nombre entre corchetes del informe, con corchetes o sin ellos, o una lista de nombres.
   Puede llevar detrás palabras del mensaje. Por ejemplo, `aviso = "sensible duplicada"` tapa los `[sensible]` que
   dicen «duplicada», pero no los de la sensible que no sube.
2. Si no hay `aviso`, se mira el campo que ya existía, `regla`:
   - los nombres de comprobación entre corchetes (`"[armonía]/[séptima] notas de paso"`);
   - o la regla que empieza por un nombre seguido de «:», «(», «;», «,» o «/», o que es solo ese nombre
     (`"armonía: notas ajenas…"`, `"repetición rearmonizada (rep.inmediata)"`, `"séptima"`).
3. Si no nombra ninguna comprobación, sigue valiendo para todo el compás, como antes. La tabla «Licencias» del
   informe lo anota: «**Licencia sin comprobación: silencia todo el compás** (c. …)». También anota los nombres que no
   son de ninguna comprobación, que no tapan nada.

Más detalles:

- Un aviso queda cubierto si cada uno de sus compases tiene una licencia que lo cubre.
- `NO_LICENCIABLES` («choque de manos», «grave cerrado») no cambia.
- Los avisos de toda la obra, que no tienen compases, siguen sin poder licenciarse.
- La tabla «Licencias» nombra ahora cada aviso cubierto.
- El catálogo de nombres es `COMPROBACIONES`: todos los avisos de `analisis_*.py`, más los que aparezcan en el informe.
- Actualizados: el modelo comentado de `artefactos/plan.toml`, `SKILL.md` (F8) y la regla `proc.licencia` de
  `reglas.toml`, con su mala lectura. Los paquetes están regenerados.

## 2. Paralelas de pulso a pulso

**El caso.** Lento-chelo m27, c. 34, antes de corregirlo. La voz de arriba de la m.d. iba Si3 → (La3, corchea) → Si♭3
sobre el bajo Si2 → Si♭2. Son 8.as paralelas entre los dos pulsos. `paralelas` compara nota a nota y no las veía,
porque la corchea de paso parte el movimiento.

**La regla** (`Analisis.paralelas_por_pulso`, el mismo aviso `[paralelas]`, con «de pulso a pulso, con una nota de
paso entre medias»). Las condiciones son estas:

- las dos voces externas atacan en dos pulsos seguidos (la `unidad_tempo` del plan), en el mismo sentido;
- en los dos pulsos forman la misma 5.ª u 8.ª;
- entre medias hay como mucho **una** nota en cada voz (y al menos una en alguna), sin silencios;
- esa nota va **por grado**, 1–2 semitonos, desde la nota del pulso o hacia la siguiente: nota de paso, bordadura o
  escapada, no un arpegio;
- no cuenta si entre medias las dos voces siguen a la misma 5.ª u 8.ª: eso es una duplicación que se mueve junta, que
  ya ve `paralelas`, o una reiteración.

**Calibración** (`python -m herramientas.calibrar_paralelas`; tablas completas en
`calibracion-paralelas-tablas.md`). Se cuentan las paralelas entre las voces externas del analizador, por cada 100
compases, y entre paréntesis las piezas que tienen alguna:

| Grupo | Nota a nota (`paralelas`, ya existía) | De pulso a pulso (nuevo) |
|---|---:|---:|
| Maestros del corpus (186) | 38,8 (73 %) | **0,50 (15 %)** |
| — con piano: dúo o piano solo (129) | 22,9 (74 %) | **0,21 (9 %)** |
| — de conjunto: cuarteto, orquesta (57) | 74,4 (70 %) | 1,13 (28 %) |
| Maestros pedagógicos (32) | 4,7 (38 %) | **0,09 (3 %)** |
| Menores pedagógicos (51) | 2,6 (47 %) | 0,05 (2 %) |
| Pastiches LLM (30) | 13,7 (67 %) | **2,17 (23 %)** |
| Nuestras obras (10) | 2,2 (40 %) | 0,49 (40 %: una en cada una de 4 obras) |

- **Tasa de los maestros**: 0,50 por cada 100 compases y el 15 % de las piezas con alguna.
  - Con piano, que es nuestra plantilla: 0,21 y el 9 %.
  - En los pedagógicos: 0,09 y el 3 %.
  - Es como mucho el 1–2 % de lo que ya da `paralelas` nota a nota en esos mismos grupos.
- El pastiche da 10 veces más que el maestro con piano (2,17 frente a 0,21 por cada 100 compases).
- El nivel de aviso es el de `paralelas`: un aviso por caso, sin umbral. Así, el aviso nuevo apenas añade ruido
  frente al que ya existía.
- En el conjunto quedan sobre todo duplicaciones de octava entre instrumentos; en una obra de dúo no pasa.
- Variantes descartadas (en `calibracion-paralelas-tablas.md`):

  | Variante | Maestros | Con piano | Por qué se descarta |
  |---|---:|---:|---|
  | Sin el filtro de duplicaciones | 4,05 (26 %) | — | Casi todo eran unísonos orquestales (K. 478, RV 549) |
  | Sin exigir el grado | 1,14 (23 %) | 0,57 (19 %) | El arpegio no esconde las paralelas: las separa |
  | Dos notas por voz | 0,64 (18 %) | — | — |

- Los casos de nuestras obras:
  - Primera luz, c. 49, La4/Re3 → Fa♯4/Si1;
  - Rondó, c. 101, Si5/Mi3 → La5/Re3;
  - Tarantela, c. 37, Re5/Re4 → Mi5/Mi4;
  - Csárdás, c. 4, Si♭3/Fa5 → Sol2/Re5.

`reglas.toml`: `duo.oblicuo` dice ahora que las paralelas no valen «tampoco de pulso a pulso con una nota de paso entre
medias». La cifra no cambia.

## 3. `[repetición rearmonizada]` por bajo y acorde

**Antes.** Las clases de altura del acompañamiento se comparaban por unidad estructural (medio compás o compás), con
la nota más grave de la unidad como bajo. Supongamos dos versiones con notas de paso distintas: Fa en una, Re en la
otra, sobre el mismo Do–Mi–Sol. Comparten 3 de 5 clases, menos de ⅔, y el compás sale «rearmonizado». Una nota de paso
grave en el bajo, a contratiempo, cambiaba además «el bajo» de la unidad.

**Ahora** (`_pulso`, `_misma_armonia`):

- **El bajo de cada pulso** es la nota más grave del bajo que suena al empezar el pulso. Una nota de paso a
  contratiempo no lo cambia. Si en el pulso hay silencio, cuenta la más grave que se ataca dentro.
- **Las notas de acorde del pulso** son las que suenan al empezar el pulso y las que se atacan dentro. De las que se
  atacan dentro se quitan las de paso y las bordaduras: más cortas que el pulso y a 1–2 semitonos de una nota que
  suena al empezar este pulso o el siguiente. El arpegio y el bajo de Alberti conservan sus notas, porque saltan.
- **«Misma armonía»** exige dos cosas:
  - el mismo bajo en cada pulso. En los pulsos que no empiezan unidad estructural vale otra nota, si cada bajo está
    en el acorde del otro (el bajo de Alberti). En el tiempo fuerte, otro bajo (otra inversión) es otra armonía;
  - las notas de acorde de cada unidad, unidas sobre sus pulsos para que una apoyatura del acompañamiento no cuente,
    contenidas una en otra o compartiendo ⅔.
- Los umbrales no cambian: `rearm_max = 0,50` en las tres casillas, y la cifra de `rep.inmediata` (maestro 19 %,
  pastiche 64 %).

**Prueba.** `repeticion-con-paso.ly`: la frase de `repeticion-rearmonizada.ly` cuatro veces con el mismo bajo y la
misma armonía. Solo cambian las notas de paso de la m.d. y del bajo.

| Medida | Antes | Ahora |
|---|---|---|
| `[repetición rearmonizada]` | Sí: 2 de 3 pasajes, c. 5–7 y 9–11 | No: 6 compases «misma armonía» y 3 «igual» |

`repeticion-rearmonizada.ly`, que sí cambia la armonía, sigue dándolo (2 de 3 pasajes).

**Calibración** (`python -m herramientas.calibrar_bajo --rehacer`; `calibracion-bajo-tablas.md` está rehecha):

| | Antes: compases · pasajes rearmonizados | Ahora: compases · pasajes | Aviso antes → ahora |
|---|---|---|---|
| Maestros del corpus (168) | 9 % · 13 % | **13 % · 18 %** | 2 % → **5 %** (lentos 4 → 9 %, rápidos 0 → 1 %) |
| Maestros pedagógicos (32) | 8 % · 14 % | 12 % · 21 % | 0 % → 0 % |
| Menores pedagógicos (51) | 6 % · 12 % | 8 % · 15 % | 0 % → 0 % |
| Pastiches LLM (30) | 24 % · 39 % | **45 % · 60 %** | 7 % → **20 %** |
| Originales de los pastiches (30) | 9 % · 16 % | 11 % · 21 % | 3 % → 3 % |
| Nuestras obras (10) | 35 % · 39 % | 52 % · 57 % | 10 % → 30 % |

- **La separación sigue y mejora.**
  - Por pasajes, ahora 18 % (maestro) frente a 60 % (pastiche), cerca del 19 % / 64 % de
    `discriminador-armonia-capas.md`. Antes era 13 % frente a 39 %.
  - Pares del mismo fragmento: avisa solo el pastiche en 5 pares, solo el maestro en 0 y los dos en 1. Antes era
    1 / 0 / 1.
- **Lo que cambia en cada compás** (repeticiones dentro del tema, el código de antes frente al de ahora):

  | Grupo | Rearmonizados antes que ya no lo son (nota de paso) | No rearmonizados antes que ahora sí (otro bajo en un pulso) |
  |---|---:|---:|
  | Maestros | 27 | 310 |
  | Pastiches | 0 | 34 |
  | Nuestras | 1 | 22 |

  El arreglo de la nota de paso quita pocos casos. Lo que más cambia es comparar el bajo pulso a pulso: el pastiche
  cambia el bajo dentro del compás al repetir la melodía mucho más que el maestro.
- **El precio.** El P90 de los maestros lentos sube a 0,59 (antes 0,40), por encima del umbral, que se mantiene en
  0,50 como pide el encargo. El aviso salta en 7 de 74 maestros lentos (9 %):
  - Chopin op. 28/4 y op. 28/6, op. 27/2;
  - Beethoven op. 66 y op. 31/2-2;
  - Bach BWV 1017/3;
  - Mozart K. 387/3.

  En rápido, solo Beethoven op. 30/2, final. Si molesta, subirlo a 0,60 dejaría a los maestros en su P90, y
  perdería parte de los pastiches.
- **En nuestras obras** avisa en tres:
  - Primera luz, como antes;
  - Humoresque (0,64);
  - Rondó (0,69).

  Son repeticiones con otro bajo en algún pulso, que la medida de antes daba por «misma armonía».

## 4. Las dos obras m29 con licencias por comprobación (`analizar.py --plan`, sin tocarlas)

**Lento-chelo** (7 licencias). Avisos: 1 (antes, 1).

- Seis licencias empiezan por «armonía: notas ajenas…». Ahora son de `[armonía]` y siguen tapando sus 5 avisos de
  armonía (c. 6, 7, 14, 34, 35); la del c. 32 no tapa nada.
- La del c. 11, «tocabilidad: abertura de la m.i.…», no nombra ningún aviso del analizador musical. El informe la
  anota como «licencia sin comprobación: silencia todo el compás».
- El único aviso es `[tocabilidad piano]` (c. 11–15). Ya estaba antes: las licencias nunca tapan los avisos de
  tocabilidad, que no son musicales.
- No sale nada nuevo.

**Lento-violin** (12 licencias). Avisos: **4** (antes, 0). Los cuatro estaban tapados por licencias de otra regla en
el mismo compás:

| Aviso | Compás | Qué dice | Qué lo tapaba |
|---|---|---|---|
| `[paralelas]` | c. 9 | 5.as de pulso a pulso entre el violín y el bajo: Sol4/Do2 → Si♭4/Mi♭3, con nota de paso. Es el aviso nuevo del §2 | La licencia de `[repetición rearmonizada]` |
| `[armonía]` | c. 9 | Notas ajenas en el 1.er tiempo (La♭4, Re4) sobre el vi (Do–Mi♭–Sol) | La misma licencia |
| `[apoyatura]` | c. 32 | El Si♭4 del violín suena a la vez que su resolución (Do♭4) en otra voz | Una licencia de `[plantilla de bajo]` |
| `[plantilla de bajo]` | c. 17–20, 29–32 | — | Las licencias de `[plantilla de bajo]` cubren c. 17–20 y 30–32. El c. 29 solo tiene una de `[sensible]`, que antes tapaba también la plantilla (la regla dice «a″ (c. 29–32)», pero falta la licencia del c. 29) |

Siguen tapados los cuatro `[sensible]` (c. 4, 12, 28, 29). La licencia de `[repetición rearmonizada]` del c. 9 ya no
tapa nada: con la medida nueva las repeticiones de m29 son «misma armonía» en el 100 %, y el aviso no salta.

## Pruebas

Las cuatro pasan:

- `python -m herramientas.pruebas.test_analizar`, con tres pruebas nuevas: licencias por comprobación, paralelas de
  pulso a pulso y repetición con notas de paso;
- `python -m herramientas.pruebas.test_canon`, con los paquetes regenerados;
- `python -m herramientas.pruebas.test_analisis_escritura`;
- `python -m herramientas.pruebas.test_examen`.

## Reproducir

```powershell
python -m herramientas.calibrar_paralelas --rehacer --md docs/investigacion/calibracion-paralelas-tablas.md
python -m herramientas.calibrar_bajo --rehacer --md docs/investigacion/calibracion-bajo-tablas.md
python herramientas/analizar.py examen/obras/m29/lento-violin/lento-violin.ly --plan examen/obras/m29/lento-violin/plan.toml
```

## Ajuste posterior: el umbral lento de `[repetición rearmonizada]`, al P90 (16-12-2026)

Con la medida nueva (bajo por pulso y notas de acorde), el P90 de los maestros lentos es 0,59 y el 0,50 de antes avisaba
en el 9 % de ellos. Como el resto de umbrales del bajo están en el P90–P95 de los maestros de su carácter, el lento pasa a
**0,60** (avisa en el 7 % de los maestros lentos); el rápido se queda en 0,50 (P90 = 0,33, avisa en el 1 %). Canon
(`rep.inmediata`) y tablas (`calibracion-bajo-tablas.md`) puestos al día.
