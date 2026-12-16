# El bajo como línea: anatomía, esqueleto y un método de dos voces

*15-12-2026. Carpeta de trabajo: `docs/investigacion/bajo-como-linea/` (scripts, datos, fichas, kit a ciegas y el
borrador del método). No toca la skill.*

## La pregunta

Cuatro estudios señalan el bajo como la capa decisiva:
- contra el LLM, el bajo del maestro **se queda**;
- contra el menor, el bajo del maestro **se mueve con el canto**;
- en las lesiones, el bajo en fundamental hace caer al maestro;
- en los contrafácticos, el bajo como línea es causa en los dos sentidos.

La skill no compone el bajo: lo deriva del cifrado de F4. Las preguntas de este estudio:
- ¿cómo es, medido, un bajo de maestro?
- ¿se reduce la frase a un dúo melodía–bajo del que sale lo demás?
- ¿se puede enseñar a componerlo junto con la melodía?

## Respuesta corta

1. **El bajo del maestro está en una banda, por los dos lados**, en cinco medidas a la vez (§2):
   - repetir la nota del pulso anterior: menor 0,39 > maestro 0,22–0,35 > pastiche 0,13;
   - cambiar de clase de altura: menor 0,57 < maestro 0,60–0,75 < pastiche 0,83;
   - movimiento directo con la melodía: menor 0,19 < maestro 0,24–0,38 < pastiche 0,32;
   - movimiento oblicuo: menor 0,55 > maestro > pastiche;
   - `estructura`.

   Ninguno de los dos negativos está en el centro: el menor se queda de más y el LLM se mueve de más.
2. **Lo que el maestro hace más que los dos negativos:**
   - va por grado: 0,44 frente a 0,32 del menor y 0,38 frente a 0,26 del pastiche (en la dirección, sin significación sola);
   - pone menos 8.as y 5.as con la melodía: 0,28–0,34 frente a 0,35–0,41;
   - el bajo tiene una figura que vuelve: `motivo_propio` 0,52 frente a 0,38 y 0,20.

   **Lo que el pastiche hace y el maestro no:**
   - salta por tritonos, 6.as y 7.as: 0,19 frente a 0,09 (8/30);
   - cadencia más a menudo: 5/22;
   - toma el 5 por ♭6 o ♯4 cromáticos en el 22 % de sus cadencias, frente al 8 %;
   - prefiere el movimiento contrario en la estructura: 0,44 frente a 0,30;
   - no hace ningún pedal: 14 de 15 pares.
3. **Nuestras obras**:
   - tienen el bajo con menos grados (0,21) y más terceras (0,20) que el maestro, y casi sin figura propia (0,12);
   - en cinco obras abusan de la **progresión lineal de plantilla** en el compás (lamento, bajada por grados): el maestro
     la usa una vez, no como esquema de cada frase.
4. **El esqueleto de dos voces conserva lo que mide la máquina, no lo que valora el juez** (§3).
   - Con un relleno neutro igual para todos, el modelo de pares pone el dúo del maestro (EM) a la altura del original
     (6 de 6) y por encima del del pastiche (6 de 6).
   - Pero los jueces LLM a ciegas prefieren el dúo del **pastiche** en 9 de 12 juicios, con confianza 3,8.
   - Sus razones son siempre las mismas: «el bajo se queda clavado», «pedal», «sin dirección». Es decir, la quietud del
     maestro.
5. **El método acerca el bajo al del maestro en las medidas, y el juez no lo premia** (§4).
   - En 6 fragmentos, el bajo compuesto con el método queda más cerca del maestro que el compuesto a la manera de hoy,
     en las 16 medidas de banda: 6 de 6, distancia media 0,59 frente a 0,78.
   - Con el modelo de pares, mejora en 4 de 6 y empata en otro.
   - Ninguno de los dos coincide nota a nota con el bajo real (0,30 frente a 0,31 de pulsos con la misma clase de altura).
   - Los jueces eligen la versión con el método en 5 de 12: azar. Castigan sus errores de conducción (5.as, falsas
     relaciones) y, otra vez, sus bajos quietos.
6. **Consecuencia.** El juez LLM no sirve para juzgar el bajo. Premia el movimiento, que es el sesgo del compositor LLM:
   es el `juez-circular` de la memoria, visto en la capa en que más importa. Si el método entra en la skill, debe
   validarse con las bandas (y con el oído), no con el crítico (§5).

## 1. Teoría (detalle y fuentes en `bajo-como-linea/teoria/fuentes.md`)

| Escuela | Lo que dice del bajo | Lo que confirma el corpus |
|---|---|---|
| Fux (contrapunto de dos voces) | nota contra nota; el oblicuo y el contrario, frente al directo hacia perfectas; disonancia preparada (4.ª especie); tras un salto, vuelta por grado | el retardo sobre un bajo que baja (BWV 1017); el oblicuo separa del pastiche |
| Schenker (el **Außensatz**) | las voces externas como dúo que sostiene la pieza; pocas notas prolongadas | quieto en el pulso, con dirección en el compás (Dvořák op. 75/1, Händel HWV 370) |
| Aldwell y Schachter | primero el marco; muchas 10.as; perfectas al empezar y en la cadencia | menos 8.as y 5.as en el maestro que en los dos negativos; las 10.as en tiradas cortas, no en largas |
| Partimento y regla de la octava (Fenaroli; Gjerdingen; Sanguinetti) | el bajo **genera** la armonía; cada grado, su acorde, distinto al subir y al bajar | es el procedimiento del método (paso 3) |
| Esquemas galantes | Romanesca, Prinner, Fonte, Monte, Do-Re-Mi y Quiescenza se definen por su bajo | el maestro usa un tipo por frase y lo cambia; nuestras obras repiten la bajada por grados |
| Schoenberg (según Caplin, 2008) | el bajo como «segunda melodía» | sí, con techo: el bajo que se mueve como una melodía en cada pulso es el del LLM |
| Romanticismo (lecturas propias) | bajo compuesto (línea con nota intercalada); bajo cromático bajo una melodía tenida (Chopin); violonchelo que canta en el bajo (Fauré) | — |

**Lo que la teoría de manual dice y los datos no.** «Prefiere el movimiento contrario» es la regla que el LLM aplica, y por
eso lo delata: en la estructura, el pastiche usa el contrario en el 44 %, y el maestro, en el 30 %. La regla del maestro es
la de Fux completa: **contrario u oblicuo**. Y el oblicuo es justo lo que el LLM no hace.

## 2. Anatomía en el corpus (`anatomia.py`, `medidas_bajo.py` → `datos/anatomia*.json`, `datos/anatomia-tablas.md`)

**Grupos.** Las medidas se toman sobre el bajo por pulso (la nota más grave del pulso, como en armonía y capas) y sobre el
pulso estructural (medio compás en 4/4; un compás en 3/4 y 6/8).

| Grupo | Fragmentos |
|---|---|
| maestro–menor | 32 pares de `bueno-frente-a-simple` |
| maestro–pastiche | 30 pares de `discriminador-armonia-capas`, con la misma melodía |
| maestro (resto del corpus) | 168 fragmentos, para la banda |
| menor | 51 |
| nuestras | 35 fragmentos de 10 obras, en la versión de git |

**Pares (signos; en negrita, p < 0,05)**

| Medida | M > menor | med. M · menor | M > pastiche | med. M · pastiche | ¿Banda? |
|---|---:|---|---:|---|---|
| `b_repite` (repite la nota en el pulso) | **7/29** | 0,22 · 0,39 | **22/30** | 0,35 · 0,13 | **sí** |
| `b_cambia_pc` | **21/30** | 0,75 · 0,57 | **5/30** | 0,60 · 0,83 | **sí** |
| `m_directo` (con la melodía) | **26/31** | 0,38 · 0,19 | **6/30** | 0,24 · 0,32 | **sí** |
| `m_oblicuo` | **9/30** | 0,30 · 0,55 | 19/30 | 0,43 · 0,31 | **sí** |
| `estructura` | 22/32 (p = 0,05) | 0,80 · 0,62 | **8/29** | 0,90 · 1,16 | **sí** |
| `iv_grado` (por grado, de los cambios) | 20/30 | 0,44 · 0,32 | 19/30 | 0,38 · 0,26 | más que los dos |
| `v_perfecta` (8.ª/5.ª con la melodía) | 10/30 | 0,28 · 0,35 | **7/29** | 0,34 · 0,41 | menos que los dos |
| `ambito_4c` (ámbito por período) | **23/31** | 12,5 · 8,5 | 11/30 | 11 · 12 | más que el menor |
| `iv_otro` (tritono, 6.ª, 7.ª…) | 16/31 | 0,10 · 0,07 | **8/30** | 0,09 · 0,19 | menos que el pastiche |
| pedales (`pedal_n8`, `pedal_frac`) | 9/16 | 0,15 · 0 | **14/15** | 0,15 · 0 | más que el pastiche |
| `cad_n8` (cadencias 5→1 por 8 c.) | 11/30 | 0,67 · 1,00 | **5/22** | 0,89 · 1,13 | menos que el pastiche |
| `motivo_propio` (figura del bajo que vuelve) | 14/32 | 0,27 · 0,36 | 18/26 (p = 0,08) | 0,56 · 0,20 | — |
| `e_repite` (bajo estructural que se queda) | 10/29 | 0,22 · 0,30 | **17/23** | 0,19 · 0,07 | sí (débil) |
| `e_oblicuo` (estructural) | 11/29 | 0,24 · 0,30 | **18/23** | 0,28 · 0,16 | sí (débil) |
| `e_contrario` (estructural) | 15/29 | 0,35 · 0,30 | 10/30 (p = 0,10) | 0,30 · 0,44 | el LLM, más |
| `m_contrario`, `v_imperfecta`, `intercambio`, `imita`, `decimas` | — | — | — | — | no separan |

Los nombres completos y las definiciones de cada medida están en el docstring de `medidas_bajo.py`.

**Preparación de la cadencia** (lo que precede al 5 en las llegadas 5→1; en el corpus entero)

| | 1 (6/4 o I–V–I) | 2 (ii) | 4 (IV) | 6 o ♭6 | ♯4 | otro |
|---|---:|---:|---:|---:|---:|---:|
| Maestro (465 cadencias) | 0,34 | 0,15 | 0,14 | 0,08 | 0,05 | 0,24 |
| Menor (155) | 0,30 | 0,14 | 0,19 | 0,05 | 0,01 | 0,31 |
| Pastiche (103) | 0,17 | 0,15 | 0,14 | **0,19** | **0,09** | 0,26 |
| Nuestras (86) | 0,19 | 0,13 | 0,14 | 0,09 | 0,03 | **0,42** |

- El maestro prepara el 5 sobre todo desde la tónica, con el 6/4 cadencial o con I–V–I.
- El pastiche lo prepara por cromatismo (♭6, ♯4): la sexta aumentada y la dominante secundaria en cada cadencia.
- Nuestras obras llegan al 5 «desde otro sitio» (saltos de 3.ª o de 7.ª) en el 42 %.

**Nuestras obras frente a la banda** (medianas de cada obra fuera del p10–p90 del maestro):

| Obra | Fuera de la banda |
|---|---|
| Largo en do | grados 0,63 (alto); progresión lineal en el pulso y en el compás |
| Arioso en re | progresión en el pulso; bajo estructural casi sin grados (0,04) y casi sin imperfectas (0,13) |
| El camino alto | progresión lineal de compás 0,75 (el lamento); 0,70 de grados estructurales |
| Primera luz, Humoresque, Rondó | progresión de compás (0,25–0,33); Primera luz y El camino alto, saltos «otros» 0,24–0,30 |
| Romanza en sol, Csárdás | terceras 0,30–0,31 |
| En vela | pedal de 6 compases |
| Tarantela | nada |

En conjunto (medianas de los 35 fragmentos):
- `iv_grado` 0,21, frente a 0,37 del maestro;
- `iv_tercera` 0,20, frente a 0,12;
- `motivo_propio` 0,12, frente a 0,52;
- `e_imperfecta` 0,38 y `v_perfecta` 0,39, frente a 0,33 (más 8.as y 5.as con la melodía que el maestro).

**Lectura a fondo.** Ocho bajos (`bajo-como-linea/fichas/lecturas-del-bajo.md`):
- de cuerda y piano: Bach BWV 1017/1, Dvořák op. 75/1, Fauré Sicilienne, Händel HWV 370/1 y Mozart K. 379;
- de piano: Brahms op. 118/2, Schubert D 899/3 y Chopin op. 28/4.

Lo común:
- **un tipo de línea por frase**, y otro en la siguiente;
- **una voz se queda mientras la otra se mueve** (el retardo sobre un bajo que baja; la melodía tenida sobre las terceras
  que bajan; el pedal bajo un violín que arpegia);
- las 10.as en tiradas cortas que se rompen;
- el cromatismo de aproximación, **una vez y en la cadencia**;
- la repetición del período repite el bajo con un solo cambio hacia la meta;
- quieto en el pulso y con dirección en el compás.

El bajo que «camina por las inversiones» no está en ninguno.

## 3. El esqueleto de dos voces (`experimento.py`, prueba «esqueleto»)

**Diseño.**
- Seis fragmentos de 8 compases de los pares de armonía y capas:
  - Händel HWV 370/3;
  - Schumann op. 15/4;
  - Chaikovski op. 39/1;
  - Mozart K. 387/2 y K. 421/1 (cuarteto);
  - Chaikovski op. 59.
- Cada uno tiene la melodía real y dos acompañamientos, el del maestro y el del pastiche LLM.
- De cada versión se queda solo el dúo, con un **relleno neutro idéntico**:
  - el bajo por pulso, con las repeticiones ligadas;
  - dos voces interiores tenidas, sacadas de los acordes estimados de esa versión.
- Así, EM (el dúo del maestro) y EP (el del pastiche) solo difieren en el bajo y en la armonía.
- Kit a ciegas: transportado, en los dos órdenes, con un juez nuevo por juicio y las instrucciones de `sencillez-justa`.

| | EM frente a EP |
|---|---|
| Juez LLM: elige EM | **3/12** (confianza media 3,8; nadie reconoce las obras) |
| Por fragmento (EM/2) | F1 1 · F2 0 · F3 **2** · F4 0 · F5 0 · F6 0 |
| Modelo de pares (LOO): EM > EP | **6/6**; EM queda a 0–1,0 puntos del original O, y EP, a la altura del pastiche completo |
| Distancia a la banda: fuera de p10–p90 | EM, de 0 a 7 medidas; EP, de 1 a 4 |

**Lectura.**
- **Para la máquina, el dúo lo es todo.** El modelo de armonía y capas da lo mismo al dúo del maestro con relleno neutro
  que a su original: la firma del maestro está en el bajo y en la armonía, no en la figuración.
- **Para el juez LLM, el dúo del maestro es peor.** Los nueve juicios en contra dicen lo mismo:
  - «pedal de sol con silencios a destiempo» (Chaikovski op. 59, c. 1–3);
  - «se queda clavado en un acorde de la mayor cuatro compases» (Schumann op. 15/4, c. 5–8);
  - «la mano izquierda calla y la derecha repite [re–si] cuatro compases» (K. 387).

  Premian el bajo que cambia en cada pulso, que es el del pastiche.
- **Parte es defecto de la reducción.** En los cuartetos (F4, F6), el bajo de Mozart a veces calla o sube al registro de la
  viola: aligera la textura. El bajo por pulso lo convierte en una «mano izquierda» en la octava 4, y el relleno neutro no
  tiene las voces interiores que se mueven y que en el original justifican la quietud del bajo.
  - Es lo que decía `sencillez-justa.md`: si la estructura está quieta, la textura lo justifica como color.
- **Respuesta.** Las frases del maestro se reducen bien a dos voces **cuando el bajo es una línea** (F3: Chaikovski op. 39/1,
  2/2). No se reducen cuando el bajo se queda y la vida va por dentro: pedal, bordón, bajo que calla.
  - El dúo no es «del que sale todo lo demás».
  - Es la mitad del contrapunto. La otra mitad es **qué capa se mueve cuando el bajo se queda**.

## 4. El método puesto a prueba (`metodo-dos-voces.md`; `experimento.py`, prueba «método»)

**Diseño.**
- Los mismos seis fragmentos, sin el bajo ni la armonía.
- Cuatro compositores (subagentes nuevos, dos por condición, tres fragmentos cada uno) con la misma plantilla y el mismo
  plan de carácter:
  - **con método** (EC): el borrador de `metodo-dos-voces.md`, con bandas calibradas en el corpus;
  - **sin método** (ES): el procedimiento de la skill de hoy (F4: cifrado → bajo resultante → revisión).
- Las dos versiones pasan por el mismo relleno neutro, y se comparan a ciegas EC frente a ES.
- Dos compositores reconocieron K. 421 y dicen no haber copiado. El bajo de los dos coincide con el de Mozart en
  0,38–0,39 de los pulsos, como en el resto de fragmentos.

| | EC | ES |
|---|---:|---:|
| Distancia al dúo del maestro (media de 16 medidas, en IQR del corpus) | **0,59** (gana en 6/6) | 0,78 |
| Modelo de pares (LOO), media | −10,4 | −11,2 |
| Modelo de pares: EC > ES | **4/6** (F6 empata, F1 al revés) | |
| Pulsos con la misma clase de altura que el bajo del maestro | 0,30 | 0,31 |
| Medidas fuera de p10–p90, total en 6 fragmentos | **3** | 23 |
| Juez LLM: elige EC | 5/12 (confianza 3,2) | 7/12 |
| Por fragmento (EC/2) | F1 **2** · F2 0 · F3 **2** · F4 0 · F5 1 · F6 0 | |

**Lectura.**
- **El método hace lo que promete en las medidas.** Pone el bajo dentro de la banda: 3 medidas fuera, frente a 23. Sin
  método, el bajo sale del lado del LLM (cambia en cada pulso, contrario de más, sin oblicuo) o del lado del menor (en
  F4, que repite 0,74).
- **No reproduce el bajo del maestro.** Ninguno de los dos se acerca nota a nota: hay muchos bajos buenos para una melodía,
  y la banda no elige uno.
- **El juez no lo premia.** Donde pierde EC, el juez nombra:
  - errores de conducción: 5.as paralelas y un la contra la♭ en la cadencia (F6);
  - bajos quietos: el pedal de F2, «clavado en do4» en F4.

  El método añade restricciones de banda, pero no enseña a **esconder** la quietud: no dice qué capa se mueve mientras el
  bajo se queda (§3). Y el relleno neutro no la tiene.
- **¿Acerca el bajo al del maestro?** En el perfil, sí, claramente: 6/6. En el juicio del LLM, no: tampoco prefiere el bajo
  del propio maestro (§3). No se puede saber con este juez si el oído lo preferiría.

## 5. Propuesta para la skill (sin aplicar)

**Lo que proponemos cambiar.**
1. **F4 pasa a «dúo primero»** (el método, pasos 1–3).
   - En cada sección del plan se añade `[[secciones]].bajo`: una línea por frase con la salida, la meta, el tipo de línea
     (catálogo del paso 1) y el punto grave.
   - Se añade también `duo`: la melodía estructural y el bajo, una nota por pulso estructural.
   - El cifrado se **lee** del dúo con la regla de la octava; deja de ser la entrada.
2. **F5**: los candidatos de tema se escriben **sobre el dúo**. Se escribe la melodía estructural y se disminuye; el bajo ya
   está. Es lo que el modo modelo ya pedía («la línea primero»), hecho general y con bandas.
3. **F6–F7: la quietud se justifica.** Si el bajo se queda (pedal, nota repetida, bajo que calla), la textura debe decir qué
   capa se mueve:
   - una voz interior por grados;
   - la figura del acompañamiento;
   - el contracanto.

   Es la lección del §3, y lo que el método aún no tiene.

**`validar_plan.py`** (errores y avisos sobre `bajo` y `duo`):
- error si una frase no tiene meta o tipo;
- aviso si dos frases seguidas tienen el mismo tipo;
- aviso si hay más de un 5 cromático (♯4/♭6) por período;
- aviso si las 6 medidas estructurales del dúo quedan fuera de p10–p90.

**`analizar.py`** (avisos de banda, como los de H9, con umbrales del p10–p90 del corpus y señalando la sección):

| Aviso | Mide | Avisa si | Lado |
|---|---|---|---|
| `[bajo inquieto]` | `b_cambia_pc` | > 0,89 | el del LLM |
| `[bajo inquieto]` | `b_repite` | < 0,05 | el del LLM |
| `[bajo clavado]` | `b_repite` | > 0,60 | el del menor |
| `[bajo clavado]` | `b_cambia_pc` | < 0,31 | el del menor |
| `[bajo saltarín]` | `iv_otro` | > 0,23 | el del LLM |
| `[bajo saltarín]` | `iv_grado` | < 0,10 | — |
| `[dúo de manual]` | contrario estructural | > 0,53 con oblicuo < 0,07 | el del LLM |
| `[pedales]` | pedales | > 1 por cada 8 compases, o ninguno en toda la obra | los dos |
| `[plantilla de bajo]` | progresión lineal de compás | > 0 en más de una sección | nuestro defecto |
| `[cadencia cromática]` | 5 por ♭6/♯4 | > 1 por período | el del LLM |

**Cómo validarlo sin el juez LLM.**
1. Trasplantar el bajo compuesto a la textura **del maestro** (con `con_capas`, como en las lesiones), en lugar del relleno
   neutro. Así se aísla el bajo sin quitarle la capa que justifica la quietud.
2. Medirlo con el modelo de pares y con el evaluador de banda (`evaluador-banda/`).
3. Si el juez LLM se usa, que sea con la pregunta de capas obligatoria de `sencillez-justa.md` («qué capa se mueve cuando la
   otra se sostiene»). Sin ella, este estudio muestra que premia el bajo que se mueve, el del LLM.
4. El oído del usuario, si llega, decide. Este estudio no lo ha pedido.

## Límites

- **Pocos juicios.** 24, uno por subagente, sobre 6 fragmentos de 8 compases. Lo robusto es la dirección de las medidas en
  6 de 6, no los porcentajes del juez.
- **El relleno neutro no es neutro para todos.** Penaliza los bajos que se quedan, porque les quita la voz interior que se
  movía (§3). Y crea artefactos en los cuartetos (bajo en la octava 4).
- **El método se escribió antes de la prueba con las bandas del corpus, y lo probó el mismo modelo que lo aprende.** Los
  compositores con método cuentan a mano las medidas. En F6, uno escribió 5.as paralelas que el método prohíbe.
- **Pocas medidas sobreviven solas a Holm** (sobre las 43, en cada comparación):
  - `m_directo` frente al menor (p Holm = 0,008);
  - `b_cambia_pc` (0,014) y los pedales (0,04) frente al pastiche;
  - `m_directo` frente al pastiche se queda en 0,06.

  Lo que sostiene la banda es que cinco medidas distintas ponen al maestro entre los dos negativos con los mismos signos.
- **El bajo por pulso**, como en armonía y capas, lee el bajo de Alberti y los arpegios de mano izquierda por su nota más
  grave por pulso. Con el Alberti en corcheas puede inventar saltos.
- Los pares maestro–menor son de piano casi todos, y los maestro–pastiche, de piano y cuarteto. De cuerda y piano solo hay
  lecturas.

## Reproducir

```powershell
python -I -B docs/investigacion/bajo-como-linea/anatomia.py medir        # → datos/anatomia.json (~3 min)
python -I -B docs/investigacion/bajo-como-linea/anatomia.py tabla        # → tablas; datos/anatomia-resumen.json
python -I -B docs/investigacion/bajo-como-linea/dos_voces.py <id> a b    # reducción a dos voces para leer
python -I -B docs/investigacion/bajo-como-linea/experimento.py preparar  # plantillas de los compositores
python -I -B docs/investigacion/bajo-como-linea/experimento.py comprobar <con-metodo|sin-metodo> <F>
python -I -B docs/investigacion/bajo-como-linea/experimento.py montar    # kits a ciegas (kit/juicios, clave.b64)
#   un subagente nuevo por juicio: kit/instrucciones-juez.md → kit/respuestas/
python -I -B docs/investigacion/bajo-como-linea/experimento.py revelar   # → datos/experimento-juez.json
python -I -B docs/investigacion/bajo-como-linea/experimento.py medir     # → datos/experimento-medidas.json
```

| Fichero | Qué es |
|---|---|
| `comun_bajo.py` | carga de los grupos (importa sin escribir de `bueno-frente-a-simple` y `discriminador-armonia-capas`) |
| `medidas_bajo.py` | las 43 medidas del bajo y del dúo (definiciones en su docstring) |
| `anatomia.py`, `dos_voces.py` | grupos, pares, banda y reducción para leer |
| `experimento.py` | relleno neutro, plantillas, kits, revelado y medidas de las pruebas |
| `metodo-dos-voces.md` | el borrador del método (referencia candidata) |
| `teoria/fuentes.md` | las fuentes y lo que se toma de cada una |
| `fichas/lecturas-del-bajo.md` | las ocho lecturas |
| `kit/compositores/` | planes, plantillas y lo que escribió cada compositor |
| `kit/juicios/`, `kit/respuestas/`, `kit/clave.b64` | el kit a ciegas, las 24 respuestas y la clave |
