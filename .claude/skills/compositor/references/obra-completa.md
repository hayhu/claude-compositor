# La obra completa: manual de oficio, en el orden en que se compone

Cuándo leerlo: **de consulta**, cuando el paquete de lectura lo nombra (`paquetes/lento.md`, `paquetes/rapido.md`).
Es el tratado de la forma global: reúne las pruebas medidas en obras reales de donde salen las reglas. Las demás
referencias (`forma.md`, `enganche.md`, `composicion-global.md`, `caracteres.md`, `piano.md`) dan el detalle.
**Las cifras normativas están en el canon** (`reglas.toml`), con el id que se cita aquí entre comillas
invertidas; las que quedan en este manual son las medidas del corpus que las respaldan. Si una cifra de aquí
difiere del canon, manda el canon, que guarda la más reciente y mejor medida. La historia de las versiones del
método está en `docs/investigacion/integracion-metodo-2.md`.

Por qué existe: nuestras obras eran correctas frase a frase, pero como obra no eran redondas. El anclaje a
ciegas (3,9 frente a 4,0–4,5 de Beethoven) y siete estudios coincidieron en las mismas causas:
- estrenamos material sin parar;
- no dejamos que el tema vuelva igual;
- cambiamos la figura del piano cada compás;
- los regresos y las codas se llenan de novedades.

Y al corregirlas, el método se pasó al lado contrario (el Scherzo del reloj): repetición anidada, regresos sin
cambio debajo y superficie pobre. El principio que queda es **identidad reconocible, capas que cambian debajo**
(§4) y **vocabulario rico dentro de su banda** (§12.3), cada regla a su escala (`escalas.md`).

**Cómo leer cada principio.** Cada uno tiene cuatro apartados:
- **Regla**: lo que hay que hacer, con el id del canon (la cifra objetivo, allí);
- **Por qué**: la evidencia y el estudio de donde sale;
- **Cómo**: la receta;
- **Se comprueba**: la herramienta o la pregunta que lo verifica.

La solidez se marca así:
- **[S] sólido**: lo confirman dos o más estudios independientes;
- **[H] hipótesis**: un solo estudio, muestra pequeña o inferencia nuestra.

**Fuentes** (en `docs/investigacion/`):

| Clave | Estudio | Qué mide |
|---|---|---|
| [Co] | [anatomia-obras-redondas-corpus.md](../../../../docs/investigacion/anatomia-obras-redondas-corpus.md) | 13 obras clásicas y románticas del corpus, frente a nuestras 4 de H9 |
| [Su] | [anatomia-obras-redondas-suzuki.md](../../../../docs/investigacion/anatomia-obras-redondas-suzuki.md) | 14 piezas de repertorio para violonchelo, medidas; no se cita ninguna nota |
| [Fo] | [oficio-forma-global.md](../../../../docs/investigacion/oficio-forma-global.md) | 37 técnicas de forma (Caplin, Hepokoski y Darcy, Rothstein, Schoenberg) |
| [Es] | [oficio-escucha-global.md](../../../../docs/investigacion/oficio-escucha-global.md) | Lo que percibe el oyente de una obra entera |
| [Gé] | [oficio-modelos-de-genero.md](../../../../docs/investigacion/oficio-modelos-de-genero.md) | 30 piezas breves célebres de cuerda y piano y sus plantillas por género |
| [Pr] | [oficio-proceso-compositores.md](../../../../docs/investigacion/oficio-proceso-compositores.md) | El proceso de los maestros y la pedagogía de la obra completa |
| [Má] | [oficio-estructura-maquina.md](../../../../docs/investigacion/oficio-estructura-maquina.md) | La composición por máquina y la estructura a gran escala |
| [H9] | [calibracion-h9.md](../../../../docs/investigacion/calibracion-h9.md) | Umbrales de los avisos de oficio y globales, medidos en el corpus |
| [M21] | [metodo-2-1.md](../../../../docs/investigacion/metodo-2-1.md) | 22 maestros rápidos frente a 20 menores: densidad de repetición, qué capa cambia en cada regreso, vocabulario; tres particellas a ciegas |

El flujo propuesto y las herramientas por construir están en
[sintesis-oficio-obra-completa.md](../../../../docs/investigacion/sintesis-oficio-obra-completa.md).

---

## Orden del proceso

| Paso | Principios | Fase actual |
|---|---|---|
| 1. Elegir el género y una obra real como andamio | §1, §13 | F1 |
| 2. Fijar la economía: cuántas ideas y cuánto dura cada una | §2 | F2–F3 |
| 3. El tema y su bajo, como dúo, cuadrado y protagonista | §3, §14, `dos-voces.md` | F4–F5 |
| 4. El mapa de repetición: qué bloque vuelve, cuántas veces y qué capa cambia debajo; densidad y asimetría | §4 | F3 |
| 5. La forma por funciones, las costuras, los regresos que menguan | §5, §6 | F3 |
| 6. El plan tonal y la jerarquía de llegadas | §7, §8 | F2–F3 |
| 7. El clímax, que crece con el tema | §9 | F2 |
| 8. La coda y el final | §10 | F3 |
| 9. 2–3 particellas enteras con mapas distintos; se elige una y se pule en pasadas | §14, `elegir-versiones.md` §7 | F6 |
| 10. La textura: el piano sostiene una figura o hace de socio | §11, §12 | F6–F7 |
| 11. La superficie: rica y repetida, con los suelos de vocabulario | §12.3 | F6–F7 |
| 12. Elegir entre versiones, no pulir | §14, `elegir-versiones.md` | F5, F7, F10 |

---

## 1. Una obra real como andamio

**Regla [S]** (`proc.andamio`). Antes de planificar, elige una obra real del mismo género, de duración parecida
(`caracteres.md`, `repertorio/`, [Gé]). De ella se toman cuatro cosas:
- la plantilla de forma y sus proporciones;
- el plan tonal;
- dónde caen el clímax y la coda;
- **su mapa de repetición**: qué compases vuelven literales, cuáles variados y cuáles son nuevos.

No se toma ni una nota.

**Por qué.** La composición por máquina que mejor resuelve la forma no la inventa: toma prestado de
una obra real el esqueleto de repeticiones (Racchmaninof, MorpheuS, C-RBM; [Má], tesis 2). Mozart
aprendió de Haydn así [Pr]. Cuando modelamos la forma de una obra concreta, como en H8, el oyente no
distinguió nuestras imitaciones de los modelos (2 de 4).

**Cómo.**
1. En F1 ejecuta `esqueleto.py` sobre el modelo y anota sus proporciones.
2. Ejecuta `anatomia.py` (`docs/investigacion/anatomia-corpus/`) para sacar la clase de cada compás:
   literal, transportado, variado o nuevo.
3. Copia al `plan.toml` la secuencia de clases sección a sección, con los porcentajes. Por ejemplo:
   «A2: 8 c. literales + 4 c. de cadencia nueva».
4. Si te apartas del mapa, que sea a propósito y anotado.

**Se comprueba.** El plan lleva el mapa. Tras escribir, `anatomia.py` sobre nuestra obra debe dar
clases a menos de 15 puntos de las del modelo. La comparación se automatizará con
`autosimilitud.py modelo`, todavía por construir.

## 2. Economía: pocas ideas que duran

**Regla [S]** (`forma.economia`, `forma.materiales`).

| Medida | Obras reales | Nosotros (H9) | Objetivo |
|---|---|---|---|
| Ideas nuevas por minuto | 1,2 [Co]; 1,1 (0,4–1,9) [Su] | 2,0–2,5 | `forma.economia` |
| Segundos por idea nueva | 51 (27–120) [Co] | 24 (17–28) | `forma.economia` |
| Secciones por minuto | 1,6 [Co]; rápidos 4,6 (2,5–8,3), lentos 1,9 [calibracion-forma] | 3,2 | no se limita: lo que cuenta son los materiales que vuelven (`forma.materiales`; §15) |
| Bloques de la obra | 3–4 de unos 56 s (30–92) [Su] | 25–40 s | 3–4 bloques de ≥ 45 s |
| Ideas en toda la pieza breve | 2 en 20 de las 30 piezas [Gé] | 5–7 | 2–3 temas y una coda derivada |

Una obra de 3 minutos tiene **3 o 4 ideas**: el tema, el contraste y quizá un tercer elemento. La coda
y las transiciones salen de ellas.

**Por qué.** La memoria tonal y la ventana de escucha cubren entre 10 y 20 s [Es]. Una idea que no
vuelve no se fija, y una idea cada 24 s no deja tiempo a reconocer nada. Los cuatro estudios de
repertorio [Co][Su][Gé][Fo] dan cifras compatibles, y en las cuatro obras de H9 encontraron el mismo
exceso. Una precisión: Mendelssohn varía mucho (9 % literal), pero el 83 % de sus pulsos repite una
sola figura. Variar mucho exige un motor único.

**Cómo.**
- En el plan, una tabla de ideas, con una fila por idea: dónde nace, cuántos segundos dura en total y
  dónde vuelve.
- La idea que suena una sola vez y dura poco se elimina o se deriva de otra; si la obra varía mucho, un
  solo motor rítmico (`forma.economia`).

**Se comprueba.** El aviso `[ideas por minuto]` (`analisis_economia.py`) y `[forma de catálogo]`
(`analisis_forma.py`).

## 3. El tema es el protagonista

**Regla [S]** (`forma.exposicion-cuadrada`, `forma.tema-pronto`, `forma.tema-veces`, `tema.perfil`).
- **Exposición cuadrada**: 4 + 4 u 8 + 8 compases. Así lo hacen las 13 obras del corpus [Co] y el
  92 % de las frases en [Su]. Las nuestras salieron de 8 + 12, 7 + 13, 4 + 8 o 3 + 3 + 2.
- **Dos veces antes del contraste.** Las 14 piezas de [Su] lo hacen. La segunda vez es la
  repetición o el consecuente, con una capa cambiada (§4).
- **Tiempo en escena y presencias** (`forma.tema-veces`, `forma.tema-pronto`): el tema ocupa el 49 % de la obra
  en [Su] y nunca menos del 20 % [Co]; con los 174 maestros de la calibración de forma, el 25–30 % con sus
  regresos parciales en obras de 1,5–3 min, y entero 2 veces de mediana (3 en lo rápido largo). [Es] pedía
  «≥ 3 veces» y [Su] «40–50 %»: manda la medida más amplia y reciente (§15).
- **Perfil** [Co][Gé] (`tema.perfil`): las nuestras usaban 10–11 clases de altura; el gancho, al principio.
- **Cierra en 1̂** al menos una vez, en su última aparición. Los nuestros nunca lo hacen [Co].

**Por qué.** El tema es lo único que el oyente reconoce a gran escala. Percibe los regresos del tema,
pero no el regreso de una tonalidad pasados 20 s [Es]. Si el tema no está cuadrado, no se fija
como unidad, y la irregularidad posterior no se percibe como tal, porque no hay regularidad contra la
que compararla (Huron, ITPRA; [Es] regla 12; [Fo] T19).

**Cómo.**
- En F4–F5, escribe el tema **con su bajo, como dúo** (§14, `dos-voces.md`), cuadrado y con cadencia.
- Haz la prueba del tráiler [Pr]: un borrador de 16–24 compases con el tema, su repetición y el
  arranque de la transición. El tema se juzga en contexto, no solo.

**Se comprueba.**
- `[catálogo]` y `[línea larga]` (H9) para el interior de la frase.
- La forma cuadrada, en el `plan.toml`: la frase del tema declara 4 + 4 u 8 + 8.
- El porcentaje de tiempo del tema, con `anatomia.py`.

## 4. Repetición: identidad reconocible, capas que cambian debajo

**Regla [S]** (`rep.proporciones`, `rep.regreso-literal`, `rep.inmediata`, `rep.regreso`, `rep.sin-cambio`,
`rep.densidad`, `forma.asimetria`). Es la diferencia más grande entre nosotros y las obras reales. Falla en las
dos direcciones: primero lo cambiábamos todo (el lado de la máquina); después el Scherzo del reloj lo repitió todo
igual (el lado del menor). Las dos son defecto.

| Medida | Obras reales | Nosotros | Objetivo |
|---|---|---|---|
| Compases literales / variados / nuevos | 35 / 33 / 30 % [Co] | 11 / 48 / 41 % | `rep.proporciones` |
| Compases de nota idéntica | 50 % (15–71) [Su] | 2–14 % | `rep.proporciones` |
| «Ya oído» (literal + variado reconocible) | 65 % [Su] | — | `rep.proporciones` |
| Regresos del tema que son literales | 71 % [Co] | 13 % | `rep.regreso-literal` |
| Regreso literal de ≥ 8 compases | 12 de 14 piezas [Su] | 0 de 4 | `rep.regreso-literal` |
| Compases nuevos en el tramo del 60–80 % | 11 % [Co] | 33 % | `rep.proporciones` |

**La repetición inmediata es del bloque entero.** Dentro del tema y en la repetición seguida (el
consecuente, la segunda vuelta del período), vuelven la melodía, el bajo y el acompañamiento juntos, y
cambia **una** cosa, hacia la meta: una nota del bajo, la cadencia, una nota de la melodía en el sitio
conocido. El maestro repite el acompañamiento cuando repite la melodía (23 pares a 0) y rearmoniza el
19 % de las repeticiones; el pastiche, el 64 % (`discriminador-armonia-capas.md`). En el plan, `repite_de`
(`dos-voces.md` §7).

**Los regresos cambian una capa debajo [S: M21, con J2 y el evaluador de acuerdo].** El
regreso conserva las notas de la melodía, que se reconoce, y **debajo** cambia al menos una capa. En los
60 regresos internos de los maestros rápidos (bloques de ≥ 4 compases que vuelven a ≤ 40), solo el 15 % no
cambia ninguna (menores, 46 %). Lo que cambia, por orden de frecuencia:
- **el bajo** (75 % de los regresos): otra línea, otro tipo (`dos-voces.md` §2), el bajo en el t. 3;
- la textura o la figura del acompañamiento (62 %);
- la armonía (58 %), **porque cambia el bajo**: un bajo nuevo que baja por grados bajo la misma melodía, no un
  acorde de color «por variar» sobre el mismo bajo;
- el transporte (32 %), el registro (13 %) o el portador (8 %): el tema pasa al piano y la cuerda le hace
  contracanto o línea de tenor.

De media cambian **2,35 capas por regreso** (menores, 1,35). Si en un regreso cambia la mayoría de los compases
**de la melodía**, ya no es un regreso [Co] (`rep.regreso-literal`).

**Las dos lecturas prohibidas.**
- **No lo cambies todo.** La melodía vuelve literal o casi; la repetición inmediata dentro del tema repite el
  bloque con su bajo y cambia una cosa hacia la meta; no se rearmoniza cada vuelta ni se estrena una figura
  por compás (el pastiche).
- **No lo repitas todo igual.** Cada regreso interno cambia al menos una capa debajo. El regreso sin ningún
  cambio, solo como repetición de signo, da capo o reexposición lejana (maestros, 31 % de las lejanas;
  menores, 62 %), y nunca dos seguidos.

**Techos de densidad y suelos de asimetría (rápidos) [S: M21].** Maestros P10 · P50 · P90; la regla, en el canon.

| Medida | Maestros | Menores P50 | Scherzo v2 | Rondó | Regla |
|---|---|---|---|---|---|
| misma unidad de 4 c., idéntica en todas las capas, en 32 c. (veces) | 1 · 2 · 2,9 | 2 (P90 3) | **4** | 1 | `rep.densidad` |
| misma unidad de 8 c., idéntica en todas las capas, en 64 c. | 1 · 2 · 2 | 2 (P90 3) | **3** | 1 | `rep.densidad` |
| regresos internos sin ningún cambio | 0,01 · 0,20 · 0,43 | 0,43 | 0,18 | 0 | `rep.sin-cambio` |
| regresos de ≥ 4 c. con alguna capa distinta | 0 · 0,59 · 0,83 | 0,20 | 0,33 | 1,00 | `rep.regreso` |
| unidades que no son múltiplo de 4 | op. 69: 6 de 11 | — | 0 de 11 | — | `forma.asimetria` |

Por tipo, el P90 de la densidad de la unidad de 4: scherzo 2, minueto 2,2, rondó 3. En lo lento no está medido:
aplica el principio y usa las cifras como orientación.
- **Nada de repetición anidada.** Lo que excede el Scherzo no es el total de repetición (su proporción sin
  cambio, 0,32, está en la mediana de los maestros), sino la **densidad**: el consecuente que repite el
  antecedente durante 5 compases **y** la sección entera repetida enseguida (A2 = A1 durante 13 compases). Las
  repeticiones largas sin cambio de los maestros son de signo y de da capo.
- **La asimetría va en las costuras y en los regresos**: extensión cadencial, compresión de la reexposición,
  el atasco («el reloj atascado» de la particella b), la elisión. La primera exposición del tema puede ser
  cuadrada (`forma.md` §7).

**Por qué.**
- La familiaridad produce agrado, incluso con repetición literal (Margulis; Ollen y Huron: el 94 %
  de los pasajes vuelven) [Es].
- La fluidez de lo conocido es placentera; la novedad solo funciona sobre ese fondo (Huron) [Es].
- Los tres estudios de repertorio [Co][Su][Gé] coinciden en la cifra. También coinciden en el
  matiz: la repetición es necesaria, pero no suficiente. Rieding repite mucho y saca 3,5.
- Lo que cansa no es la melodía literal, sino **todas las capas iguales** o la célula transportada
  sin descanso. Dvořák, op. 75 n.º 4: el usuario la oyó «repetitiva» con el 24,5 % de melodía
  literal, el 45,6 % de transporte y la textura y el registro uniformes [Es].
- La medida de `perfil_estilo` (n-gramas de melodía) no ve esto: da el 36 % «literal» a la Csárdás,
  que no tiene ningún regreso literal. Sirve la medida por compás de `anatomia.py`.
- Hipótesis [Má]: un LLM evita repetir por sesgo de entrenamiento, así que hay que pedirle la
  repetición de forma explícita.
- Y al pedírsela, se pasa (M21): el Scherzo hizo sonar la misma unidad de 4 compases idéntica cuatro veces en 32,
  y en sus regresos (A3, A′) no cambió ni el bajo, ni la textura, ni la armonía, ni el portador. Los jueces
  dijeron lo mismo seis veces: «cuatro arranques idénticos sobre el mismo bajo». En el andamio, Beethoven
  repite un tema de cabeza pobre, pero en cada vuelta cambia portador, registro, textura y armonía.
  Entre tres particellas con el mismo material, J2 (en los dos órdenes) y el evaluador eligieron la misma: la
  que cambia una capa en cada regreso (c > b > a; `metodo-2-1.md` §6).

**Cómo.**
1. En el plan, cada sección declara el mapa de repetición del §1:
   - `material`: qué tema lleva;
   - `repite_de` (en `[secciones.bajo]`) o, en un regreso lejano, la sección de la que viene;
   - `cambia`: **qué capa cambia debajo** de la melodía (bajo, textura, armonía, portador, registro), y
     dónde. Si no cambia ninguna, por qué (signo, da capo, reexposición lejana).
2. Escribe el regreso **copiando** los compases de la melodía y cambiando las capas elegidas.
3. **Repetición inmediata.** En danzas, rondós y scherzos, el período del tema (≤ 16 compases) puede
   repetirse seguido, escrito, porque no hay `\repeat`; si dentro del período el consecuente ya repite el
   antecedente, la repetición seguida cambia una capa (otro portador, el tema una 8.ª arriba en el piano,
   una línea de tenor). Nunca se repite seguida una sección entera de más de 30 s con todas sus capas.
4. Cuenta la densidad (tabla de arriba) en cada ventana de 32 compases antes de cerrar F3.

**Las dos escalas, sin choque (`escalas.md`).**
- La repetición inmediata dentro del tema (frase) repite el bloque. Es la que mira `[repetición rearmonizada]`.
- El regreso interno de una sección (regreso) cambia una capa debajo, el bajo o la textura primero.

Si el aviso salta en compases de un regreso con bajo nuevo, la licencia nombra esos compases, no la obra entera. Si
salta en un consecuente, es un defecto.

**Se comprueba.**
- `[repetición rearmonizada]`: en la mayoría de las repeticiones de la melodía, el acompañamiento
  cambia de armonía. Habla de la repetición dentro del tema, no del regreso.
- El viejo aviso que castigaba repetir sin cambio la melodía y el bajo (`UMBRAL_LITERAL`) se retiró: el
  regreso literal no es un defecto. `[regreso]` sigue avisando del bajo calcado bajo **otra** melodía.
- `[regreso literal]` y `[reexposición nueva]` (`analisis_economia.py`), con los umbrales de `rep.regreso-literal`
  y `rep.proporciones`.
- `anatomia.py` da hoy la clase de cada compás. La matriz de capas por compás y la densidad, con el guion
  del estudio: `docs/investigacion/metodo-2-1/capas_m21.py matriz|bloques`.
- Preguntas para la particella: «¿la melodía vuelve igual al menos una vez, 8 compases?», «¿qué capa
  cambia debajo en cada regreso?» y «¿cuántas veces suena la misma unidad de 4 compases idéntica en 32 (`rep.densidad`)?».

## 5. Forma por funciones: lo apretado y lo suelto

**Regla [S]** (`forma.funciones`).
- Cada sección cumple una función: **inicio, medio o final** (Caplin; [Fo] T1–T3).
- Cada sección lleva al menos 3 señales de su función [Fo] T2:
  - **inicio**: prolongación de tónica, idea básica y su repetición;
  - **medio**: fragmentación, secuencia y aceleración armónica;
  - **final**: progresión cadencial y liquidación.
- **Mapa de laxitud** [Fo] T3, de 1 (apretado) a 5 (suelto):

| A | TR | B | RT | A′ | Coda |
|---|---|---|---|---|---|
| 1–2 | 3–4 | 2–4 | 4 | 1–2 | 3 |

- La tónica se establece antes del 15 % de la obra [Fo] T7.
- **El tema es lo más apretado; lo suelto va entre medias.**

**Por qué.** El oyente separa la obra en bloques por estos contrastes de estabilidad [Es]. Si todo
es igual de suelto, la obra parece una sucesión de pasajes. Si todo es igual de apretado, parece una
sucesión de canciones. Nuestras secciones salen todas en un 2–3 intermedio.

**Cómo.**
- En el plan, cada sección lleva `funcion` (inicio, medio o final) y su laxitud.
- La irregularidad de fraseo (§3, `forma.md` §7) se coloca en lo suelto:
  - la transición;
  - las extensiones cadenciales;
  - el desarrollo;
  - la coda.

**Se comprueba.** En la particella, lee solo las señales de función. Una sección que no tiene tres
señales de su función está mal definida. Es la pregunta del crítico en modo particella.

## 6. Costuras, retransición y regresos que menguan

**Regla [S]** (`forma.frontera`, `forma.retransicion`, `forma.regresos-menguan`).
- **Frontera** [Es]:
  - cambian de 2 a 4 rasgos;
  - un hilo continúa: una nota común, el ritmo o el pedal;
  - la frontera se prepara en los últimos 1–2 compases (`forma.md` §5).
- **Una sola cesura media en toda la obra** [Fo] T21. Es el gran silencio sobre V antes del
  contraste principal.
- **Retransición proporcional** [Fo] T14 y T22:
  - ≥ 2 compases sobre V;
  - ≥ 4 tras la sección más lejana;
  - la más larga contiene a la corta; en la *Patética* duran 4 y 14 compases;
  - ocupa el 3–7 % de la obra [Fo] T32.
- **Los regresos menguan** [Fo] T15. Cada regreso dura, respecto a la exposición:

| 1.er regreso | 2.º regreso | Último |
|---|---|---|
| 75–100 % | 50–75 % | 25–60 % |

  En la *Patética*, 17, 17, 14 y 12 compases; en Dvořák, 32, 8 y 8.
- **El primer regreso** del tema llega entre el 35 y el 60 % de la obra, tras 40–90 s [Fo] T33.

**Por qué.** Las costuras son lo que el oyente percibe de la forma [Es]. En H6, la queja más repetida
fue «algún cambio que no entendí». La compresión de los regresos es lo que permite repetir
literalmente sin cansar: el tema vuelve igual, pero cada vez más breve.

**Cómo.**
- Comprime **quitando frases enteras**, por ejemplo la repetición o el consecuente, y no reescribiendo
  la melodía.
- La retransición liquida la cabeza del tema sobre V.
- En el plan, la longitud de cada retransición se calcula según la distancia de la sección que
  cierra.

**Se comprueba.** Tabla de longitudes de exposición y regresos en el plan. `validar_plan.py` podría
comprobar la compresión: está en la lista de herramientas.

## 7. El plan tonal y la reconciliación

**Regla [S]** (`arm.regiones`).
- **Pocas regiones**: 2–3 en total ([Fo] T23; en [Su], 3 tonalidades).
- **El contraste**, en el otro modo o en una tonalidad vecina ([Su]; `caracteres.md` §3 para el
  rondó).
- **La tónica ocupa ≥ 50 %** de la duración [Fo] T32. Lo lejano, el 15–30 %.
- **Principio de sonata** [Fo] T24. Lo que se oyó fuera de la tónica vuelve en la tónica:
  - el tema de B, en la reexposición o en la coda;
  - en lo brillante, B vuelve en la coda [Gé] 4.2.

**Por qué.**
- El oyente no recuerda una tonalidad pasados 20 s [Es]. La reconciliación se oye por el
  **material**: B vuelve, ahora en casa. No se oye por la tonalidad sola.
- Las obras redondas de [Su] tienen 3 tonalidades; las nuestras acumulan 4–5. El Rondó añade además
  Fa mayor en la coda.

**Cómo.**
- En F2, una tabla de regiones con sus segundos.
- El material de B se marca para su vuelta en la tónica.
- Ninguna tonalidad nueva después del 80 % de la obra. Excepción: un acorde de color, como ♭VI o
  N6, que no se tonaliza.

**Se comprueba.** El porcentaje de tónica, con la armonía del plan; `validar_plan.py` puede sumarlo.
La vuelta de B en la tónica, en la tabla `material`, `de`, `cambia` del §4.

## 8. Jerarquía de llegadas

**Regla [S]** (`cad.jerarquia`, `cad.formula`).
- **CAP en la tónica, solo al cerrar secciones principales**. Si hay ≥ 3 CAP igual de fuertes en la
  tónica antes de la coda, es un aviso [Fo] T25.
- **La llegada más fuerte es la última**, antes de la coda: la ESC.
- **La EEC**, el cierre de la exposición en la tonalidad secundaria, es más débil.
- **La cadencia final tiene el índice de cierre más alto** de la obra: ≥ 5 de 6 [Es] §8.4.
  Los seis rasgos son:
  1. CAP con 1̂ en tiempo fuerte;
  2. una cadencia o un pedal de confirmación;
  3. dinámica final ≤ *p* o ≥ *f*, con corte limpio;
  4. *rit.* o calderón escritos;
  5. el gesto inicial reaparece;
  6. el bajo más grave, en la tónica.
- Ninguna cadencia anterior iguala el índice de la final.

**Por qué.** Si cada sección cierra con la misma fuerza, la obra «se acaba» varias veces y el final
no pesa. El oyente sí percibe el cierre y el inicio de la obra entera [Es].

**Cómo.** En el plan, cada cadencia lleva su fuerza (débil, media o fuerte). Solo hay dos fuertes
en la tónica: la ESC y la final.

**Se comprueba.** El aviso `[cadencias]` (H9) ve las fórmulas repetidas. El índice de cierre está por
construir; es barato.

## 9. El clímax crece con el tema y se prepara

**Regla [S]** (`clim.sitio`, `clim.ganar`, `clim.caracter`, `clim.registro`, `mel.cima`).
- **Dónde**:
  - lírica, al 60–80 % ([Gé]; 72 % en [Su]; 58 % en [Co]);
  - brillante, en la coda o al final [Gé];
  - lenta, en B (~40–60 %) o en el regreso del tema (~68–85 %). Si va en el regreso, la coda que lo
    descarga dura ≥ 10 % de la obra. En el corpus lento la mediana es 52 % y 8 de 53 pasan del 80 % (`escalas.md`,
    «Por carácter: lo lento»).
- **Con qué**: se construye **con el tema** o con su cabeza, no con material nuevo [Su].
- **Preparación**: una subida sostenida de ≥ 15 s o de ≥ 2 frases ([Es] §2.2; Salimpoor: la
  anticipación también da placer).
- **Ingredientes** [Es]:
  - el abanico de registro, agudo y grave a la vez (Guhn);
  - la dinámica máxima;
  - una novedad armónica, la primera de su tipo en la obra.
- **La cima puede volver** [Co]. La nota más alta pertenece al tema y vuelve con él: en el corpus
  se ataca una mediana de 2 veces (1–17) y aparece por primera vez al 54 %. Las nuestras la atacan
  una sola vez, siempre, y tarde (68 %).
- **La cima reservada** es una opción, sobre todo lírica (Fauré). No es una ley. Lo que sí es regla:
  no gastarla pronto ni rondar su zona sin el tema (Burgmüller, 2 de 2 jueces; `sencillez-justa.md` E2).
- **No corona con todo a la vez**. La única vez, en tiempo fuerte, en nota larga, al final de
  una escalera de compases iguales, en *ff* y con *rit.*: así corona el pastiche. En 19 de las 28 melodías
  célebres la nota más aguda se toca de paso o en tiempo débil, se repite como bordadura o se guarda
  para otra sección (`melodias-nota-a-nota.md`, P6).
- **Se gana con una línea que sube** hacia él: por grados durante varios compases, o con el tema
  transportado; o por sorpresa («En vela»). El clímax emocional puede ser la nota larga, el retardo o el
  intervalo cambiado, o puede ir a la armonía mientras la melodía se queda en el registro medio (Q60;
  `melodia-y-motivo.md` §3).
- **Lo que no lo gana** (crítica 3 del Scherzo y los dos J2 de la v3, «clímax sin preparar»):
  ocho compases de pedal en la cuerda y una melodía del piano que **baja**, con dos compases de
  *crescendo*; o el acompañamiento por encima de la cima (el piano en Si♭5–Re6 sobre el Fa5 del vc). La
  preparación es una línea que sube, con la capa rápida si la obra es rápida, y nada suena por encima de
  la cima.
- **La textura del clímax conserva la identidad del carácter** (mejora 1 de la crítica 2 del Vals).
  El clímax se densifica: más voces, el registro abierto, los dos temas a la vez. Pero la figura que hace
  reconocible el carácter sigue debajo:
  - en un vals, el bajo en el 1 y el acorde en el 2–3;
  - en una tarantela, el motor de corcheas;
  - en una marcha, el paso;
  - en una barcarola, el balanceo.

  En la apoteosis del Vals (c. 77–88), los bloques de blancas borraron el vals. El clímax se escribe con **2–3
  candidatos**, que difieren en cómo se densifica, y se elige con J2 en los dos órdenes (`elegir-versiones.md` §2).
- **Dos tipos de pico** [H]:
  - escalofrío: expansión, f–ff y sorpresa armónica;
  - lágrima: apoyatura y secuencia en *p*, en un regreso o en la coda (Mori e Iwanaga).

**Por qué.** El clímax que sale del tema da sentido al tema: el oyente reconoce lo que sube. La
preparación forma parte del pico. Sin el contexto previo, los mismos rasgos no provocan el
escalofrío (Bannister y Eerola) [Es].

**Cómo.**
- En F2, el `[climax]` declara tres cosas: qué forma del tema sube, desde qué compás empieza la
  subida (≥ 15 s antes) y el tipo de clímax (`enganche.md` §4, variar entre obras).
- Si la cima del tema se toca antes, debe ser **con el tema**. Lo que no puede hacer es pasar
  compases en la zona de la cima sin el tema.

**Se comprueba.**
- `[cima reservada]` (H9; > 3 compases en la zona antes del clímax). Se lee como información: si
  los compases son del tema, no es un defecto. Su texto sugiere «cimas de sección que suban en
  escalones»: se sigue solo como «cada récord de registro en un punto formal» (`gramatica.md` §18, T26), nunca
  como escalera que corona (ver arriba y `composicion-global.md` §3).
- La subida de ≥ 15 s, con la curva de tensión del plan.

## 10. La coda y el final

**Regla [S]** (`coda.duracion`, `coda.sin-novedades`, `forma.final`).
- **Duración**: la coda dura el 10–20 % de la obra. Corpus, 16 % (9–27) [Co]; [Su], 12,5 %
  (9–22); plantillas: lírica 8–10 %, brillante 12–15 %, rondó 15–20 % [Gé].
- **Sin novedades**: ni material, ni tonalidad, ni tempo nuevos.
- **Un solo escalón de *stretta*** está permitido en lo brillante: +8–15 % de tempo [Gé] 4.2.
- **Su propia forma** [Fo] T29: inicio, medio y final. La coda es un personaje [Gé], no una cola.

**La contradicción, medida.**
- [Fo] T32 dice que nuestras codas ocupan «a menudo el 3–5 %».
- [Su] mide entre el 14 y el 25 % de la obra «tras el último regreso».

Lo he medido en compases y en segundos, con los eventos del MIDI y los cambios de tempo. Dos
definiciones: todo lo que sigue al último regreso del tema, y la sección del plan que se llama
«coda».

| Obra | Tras el último regreso: compases | Tiempo | Sección «coda»: compases | Tiempo |
|---|---:|---:|---:|---:|
| Primera luz | 9 % | 10 % | 9 % | 10 % |
| El camino alto | 15 % | 16 % | 15 % | 16 % |
| En vela | 16 % | 18 % | 16 % | 18 % |
| Largo en do | 18 % | 21 % | 18 % | 21 % |
| Romanza en sol | 16 % | 17 % | 16 % | 17 % |
| Humoresque | 14 % | 15 % | 14 % | 15 % |
| Tarantela | 19 % | 20 % | 8 % | 6 % |
| Rondó | 25 % | 26 % | 19 % | 17 % |
| Csárdás | 19 % | 14 % | 19 % | 14 % |
| **Mediana** | **16 %** | **17 %** | **16 %** | **16 %** |

**Conclusiones.**
- **El 3–5 % es falso** para todas nuestras obras. Solo se acerca a él la sección final de
  martillos de la Tarantela, 14 compases con 6 % del tiempo, si se aísla del Adagio y la stretta.
- La longitud de nuestras codas es la de las obras reales: mediana 16 %, igual que el corpus.
- **El defecto es lo que las llena**:
  - Tarantela: Adagio, stretta Più presto y martillos, tres tempos en el 20 % final;
  - Rondó: cadenza, Fa mayor, B transportado y stretta; una tonalidad nueva y dos tempos nuevos en
    el 26 % final;
  - Csárdás: Vivace con stringendo hasta ♩ = 144.
- La regla, por tanto, no habla de alargar la coda, sino de **vaciarla de novedades**.

**Cómo.**
- **Recursos**:
  - liquidar la cabeza del tema;
  - pedal de tónica;
  - recordar B, ya en la tónica (§7);
  - el descenso de la línea de fondo, 2̂–1̂, que se guarda para aquí (`composicion-global.md` §3).
- **El final, cerrado** (`forma.md` §8). Una pausa *Adagio* o una cadenza cuentan como un
  *ritardando*: una como mucho, y antes de la coda, no dentro.

**Se comprueba.**
- Porcentaje de compases y de tiempo tras el último regreso: el script de esta medida pasa a ser
  parte de `autosimilitud.py`.
- Cambios de tempo y de tonalidad después del 80 % de la obra: ≤ 1 cada uno.

## 11. El piano: figura sostenida o socio

**Regla [S]** (`tex.figura`, `piano.socio`, `piano.portador`, `piano.voz-interior`).

| Medida | Corpus [Co][H9] | Nosotros | Objetivo |
|---|---|---|---|
| Compases por cambio de figura | 2,9 (lento 4,0; rápido 2,0) | 1,8 | `tex.figura` |
| Figuras que cubren el 80 % de los compases | 13 | 32,5 | `tex.figura` |
| Piano socio (contracanto, imitación, el tema) | Beethoven 25–41 % | 5–9 % | `piano.socio` |
| «Oom-pah» | Beethoven 0–9 %; Dvořák ≤ 2,5 % | 24–27 % | `piano.socio` |

**Por qué.**
- El piano que cambia de figura cada compás es «catálogo».
- El piano que repite la misma figura mecánica en toda la obra es «organillo».
- Las obras reales hacen una de dos cosas:
  - sostener una figura bien hecha durante una frase o más (el bajo es una línea y la figura se
    interrumpe en las cadencias: `caracteres.md` §0);
  - hacer del piano un socio que canta.
- Beethoven, op. 30 n.º 2, se parece a nosotros en su fragmento, pero su piano es socio el 41 % del
  tiempo [Co].
- Lo que delata al pastiche es la repetición mecánica del acompañamiento, no la de la melodía
  (`autenticidad.md`).

**La escala.** La figura y el papel del piano (socio, figura, silencio) se deciden **por sección**,
en la matriz de contraste, y cada figura se sostiene (`tex.figura`). Que el piano sea socio en una parte de los
compases (`piano.socio`) no quiere decir que cambie de papel cada compás. En el Vals lo cambiaba cada 1,6, y la crítica lo llamó
«catálogo» (aviso `[piano cambiante]`).

**Cómo.** En F6, cada sección elige una figura (o dos) y la sostiene. El piano toma el tema al menos
una vez, el 2.º regreso es el sitio natural. En los regresos del §4, la capa que cambia es a menudo
justamente la figura.

**En lo lento con cuerda.** Sostener la figura no es dejar la m.d. muda. En los dúos lentos reales
(Dvořák, op. 75; Mozart, K. 379; Fauré, op. 16 y op. 78) la m.d. calla en el 0–5 % de los compases y llena el 50–99 %
de los huecos del solista. El Nocturno de las dos orillas la dejó muda en el 61 % y perdió con Schumann justo ahí.
Cada sección dice qué hace la m.d. con una línea propia: voz interior, nota que canta en la figura, contracanto en los
huecos o el tema (`piano.md` §8; aviso `[piano sin voz interior]`).

**Se comprueba.** `[piano socio]` (`analisis_piano.py`), `[piano cambiante]` y `[acompañamiento]`
(compases por figura) y `[piano sin voz interior]`.

## 12. Tempo, registro y superficie

### 12.1 Tempo

**Regla [S para lo base, H para lo brillante]** (`tempo.base`, `tempo.techo`).
- **Un tempo base durante casi toda la obra** (`tempo.base`). 11 de las 14 piezas de [Su] tienen una sola zona de
  tempo, y las demás desvían ≤ 15 %. Las nuestras tienen 4–5 zonas, y la Csárdás, 43 cambios de
  metrónomo.
- **Como mucho, una zona contrastante**, por ejemplo un episodio *Poco meno mosso*.
- **Como mucho, un escalón final de *stretta***, como el *schneller* de Schumann por escalones.
- **Techo** (`tempo.techo`): por la escucha de la Csárdás («una locura» por encima).
- **Pocas marcas de metrónomo** en toda la obra.

**La contradicción resuelta.**
- Por un lado, el tempo único de [Su].
- Por otro, al usuario le gustan las obras brillantes: Rondó > Tarantela > Humoresque.

Las brillantes que le gustan no lo son por tener más zonas de tempo. La que más zonas tiene, la
Csárdás (5), quedó por debajo del Rondó, y la oyó «demasiado rápida». El brillo sale de la escritura
(densidad, articulación, registro) y del único escalón final. Que el gusto por lo brillante y el
tempo único sean compatibles es una **hipótesis**, con 4 obras escuchadas. Se comprueba en la próxima
obra brillante con una sola zona y un escalón.

### 12.2 Registro

- La melodía lenta canta en el registro de tenor del violonchelo, La3–La4, o en el centro del
  violín. Ninguna pieza lenta de [Su] se abre en las cuerdas Do o Sol. Al usuario no le gusta el
  lento largo en el grave (Csárdás, Humoresque).
- **El tema**, en ≤ 22 semitonos (§3).
- **La obra** se abre al abanico de registro solo en el clímax (§9). Las nuestras ya recorren 33–39
  semitonos en la melodía, y llegan al clímax sin registro libre.

### 12.3 La superficie: rica y repetida, no simple y variada

**Regla [S para la repetición, H para la riqueza]** (`sup.suelos-rapido`, `sup.capa-rapida`, `sup.riqueza-tema`, `mel.motivo`). Pon la riqueza en el material y después
repítelo. No compenses un tema simple variándolo todo.
- **Proporción melódica** (`mel.grados`): medida en [Su]. Prevalece sobre el «60–75 % de grados» sin fuente que
  decía `melodia-y-motivo.md` (§15).
- **Una célula rítmica en buena parte de los compases** es normal (`mel.motivo`; [Su] 45 %, [Co] 68 % de los
  pulsos). Lo que falla es el mismo compás repetido sin cambiar de altura ni de armonía.

**Por qué.**
- El agrado sube con la repetición cuando el material es algo complejo, y baja si es simple
  (Heyduk, la «U invertida»; [Es]). Un tema simple repetido aburre; uno simple variado sin parar
  suena incoherente.
- El usuario oye nuestros temas «aún simplones» (cuaderno piloto).
- El crítico castiga la superficie «de catálogo».
- El experimento de los ejes de riqueza quedó sin escucha, así que no sabemos qué eje enriquece
  mejor.

**Identidad reconocible y vocabulario rico** (antes «superficie quieta, estructura activa»,
[S]: `discriminador-superficie.md`, `sencillez-justa.md`, `bajo-como-linea.md`, [M21]). Lo que se queda
es la **identidad**: la célula y el bloque que vuelven y se reconocen. El vocabulario (los ritmos del bajo,
cuánto cambia la armonía, los valores rápidos, las texturas) es rico, **dentro de su banda y por carácter**.
«Quieta» nunca quiere decir «pobre»: el Scherzo del reloj, con ningún valor más breve que la negra en 138
compases, un solo ritmo en el bajo y un acorde por compás, cayó del lado del menor. El compositor menor
pone la superficie llana sobre un bajo clavado; el pastiche lo mueve todo a la vez: arpegia, varía cada
compás y pasea el bajo.

**Suelos de vocabulario, por cada 16 compases (rápidos: scherzos, minuetos, rondós) [S: M21].**

| Rasgo | Maestros P10 · P50 · P90 | Menores P50 | Scherzo v2 | Rondó | Suelo o techo |
|---|---|---|---|---|---|
| ritmos distintos del bajo | 3,55 · 4,90 · 6,02 | 4,05 | **2,67** | 4,38 | `sup.suelos-rapido` |
| ritmos distintos, todas las voces | 4,85 · 6,05 · 7,70 | 5,0 | **4,61** | 7,62 | `sup.suelos-rapido` |
| compases con cambio de armonía | 0,79 · 0,96 · 1,00 | 0,95 | **0,70** | 0,88 | `sup.suelos-rapido` |
| tramos dominados por la misma figura | 0,19 · 0,46 · 0,63 | 0,50 | **0,70** | 0,42 | `sup.suelos-rapido` |
| inversiones (`ac_inversiones`) | 0,21 · 0,30 · 0,40 | 0,23 | **0,06** | 0,41 | `sup.suelos-rapido` |
| ámbito de la melodía (semitonos) | 20 · 25 · 31 | 21 | **13** | 25 | `sup.suelos-rapido` |

Y una **capa más rápida que el pulso escrito** en algún sitio (en 3/4, corcheas o tresillos; en 2/4,
semicorcheas), al menos en la preparación del clímax: los dos J2 y el crítico de la v3 señalaron los «138
compases de negras». En lo lento, las cifras no están medidas: el principio vale, los números no.
- **La forma no arregla el vocabulario.** La particella c del Scherzo ganó la forma (evaluador +0,69 en
  «forma», en banda) y siguió con la superficie y el bajo del lado del menor (2,88 ritmos de bajo; 0,74 de
  cambio armónico). Hay que escribirlo, en F6–F7.
- **En lo rápido, la sorpresa va en la forma, no en la nota.** Los maestros rápidos son *menos*
  sorprendentes nota a nota que los menores (entropía 2,10 frente a 2,69): su sorpresa son los bloques
  irregulares, los silencios y los regresos con otra capa (`enganche.md` §6).
- **Las bandas son por carácter.** Con las bandas de todo el corpus, el propio andamio del Scherzo queda
  fuera en ~13 rasgos (nota repetida 0, ámbito 10): copiar el andamio no garantiza la banda, y la banda
  global lo castiga.

**Cómo.** El tema lleva su riqueza de nacimiento, sin fórmulas de catálogo:
- un acorde de color en su cadencia;
- una voz interior que se mueve;
- un giro rítmico propio en la célula;
- en lo rápido, una figura más rápida que el pulso en alguna capa (el bajo, la voz interior, el piano).

Esa riqueza es la que vuelve (§4), con una capa cambiada debajo en cada regreso.

## 13. Plantillas de género

Cifras de [Gé] §4, con [Su] y [Co]. Son puntos de partida; el modelo real del §1 manda.

| Género | Tempo | Compases | Forma | Clímax | Coda | Notas |
|---|---|---|---|---|---|---|
| Lírica de salón | ♩ 76–92 | 56–80 | intro–A–A′–B–A″–coda | 60–80 % | 8–10 % [Gé]; corpus 16 % | A′ es el tema repetido con una capa nueva; A″, abreviada |
| Brillante | ♩ 126–138 (`tempo.techo`) | 150–190 | arranque–A–puente–B *cantabile*–RT–A′–coda | en la coda | 12–15 % | A′ más corto; B vuelve en la coda en la tónica; un escalón de +8–10 %; frenazo antes de la coda |
| Danza (vals, mazurca) | según la danza | vals 120–200 | A (16 + 16)–B–A–trío–A + coda | trío o coda | 8–10 % | El período se repite seguido, escrito; la vuelta, abreviada |
| Rapsódica (csárdás) | lassú ♩ 66–76; friss 120–132, último bloque bajo el techo | — | lassú (≤ 30 %) + friss | en el friss final | 12–15 % | Lassú en el registro medio y agudo; el friss, un tempo y un escalón, sin oleadas de metrónomo |
| Rondó | ♩ 126–138 | 170–210 | A–B–A′–C–A″–(B′ en I)–coda | dos picos: C y coda | 15–20 % | 2.º estribillo corto; la melodía del estribillo vuelve literal y cambia su capa |
| Scherzo o *caprice* | ♩. 80–92 o ♩ 126–138 | — | intro–A–trío–A′–cadencia–coda | cadencia y coda | 15 % con la cadencia | A′ recortado; la coda cita la introducción |

## 14. El proceso: cómo se compone una obra redonda

**Regla [S] para melodía y bajo y para la particella; [H] para el juez a ciegas** (`proc.arriba-abajo`, `duo.primero`,
`proc.particellas`, `proc.pasadas`).

1. **La melodía y el bajo nacen juntos.** Así trabajaban:
   - Brahms: leía solo la línea de arriba y la de abajo;
   - Mozart: borradores de partitura con la voz y el bajo;
   - Chaikovski;
   - el partimento.

   Método 2: F4 es el **dúo** (`dos-voces.md`). El cifrado se **deduce** del dúo con la regla de la
   octava, no al revés [Pr].
2. **La particella es el centro de la obra**, no un trámite. Primero se **elige entre 2–3
   particellas** enteras con el mismo material y mapas distintos (repetición, asimetrías, qué capa
   cambia en cada regreso): es la elección que más pesa, y la única en la que el evaluador y J2
   coinciden ([M21] §6; `elegir-versiones.md` §7). Después, la elegida se hace en varias
   pasadas [Pr]:
   - **v1**: toda la obra, coda incluida, de un tirón, aunque sea tosca (las alternativas son v1);
   - **v2**: proporciones y costuras (§5–§6), y la expansión de Koch donde haga falta;
   - **v3**: el final y el clímax (§9–§10).

   Entre pasadas, una **lectura en frío**, al día siguiente o por otro agente. El esfuerzo pasa a
   ~35 % del total en la particella y su revisión.
3. **La prueba de Brahms.** Con solo la melodía y el bajo, ¿se sostiene la obra? Tres preguntas:
   - ¿se oyen la forma, el tema que vuelve y el clímax?
   - ¿las ideas por minuto son ≤ 2?
   - ¿el mapa de repetición se cumple?

   Si la particella no convence, la textura no la salvará.
4. **La idea germinal se prueba por fecundidad** [Pr]. Debe dar al menos tres ideas derivadas antes
   de adoptarla.
5. **Revisar eligiendo, no puliendo** [Pr][Má]. Los maestros revisaban con cinco tipos de cambio:
   - cortar;
   - alargar o rehacer el final;
   - soldar costuras;
   - restaurar el carácter;
   - cambiar el medio o la proporción.

   Para las frases clave (tema, respuesta, clímax, costura del regreso), se escriben 3–5 candidatos
   y se elige con el juez J2 en los dos órdenes (el evaluador no distingue decisiones locales: Δ 0,00 en
   los tres clímax del Scherzo; sirve para descartar el lado del LLM); cada revisión pasa la
   compuerta de tres comparaciones a ciegas, con una lista de lo protegido (lo que gustó y no se
   toca). Todo en `elegir-versiones.md`.
6. **El esfuerzo, donde se oye**: el tema reconocible en dos segundos, sus regresos, las costuras, el
   comienzo y el final. Lo sutil, al final (`elegir-versiones.md` §1).
7. **La revisión es global antes que local.** Las tres mejoras del crítico van primero a la forma, el
   tema y la repetición. El detalle lo vigila el analizador.

**Se comprueba.** La particella pasa sus preguntas (`composicion-global.md` §6) y la prueba de
Brahms antes de F7. El crítico en modo particella y el juez comparativo están en la lista de
herramientas de la síntesis.

---

## 15. Contradicciones resueltas

| Contradicción | Resolución | Solidez |
|---|---|---|
| La duración de la coda: «3–5 %» [Fo] frente a «14–25 %» [Su] | Medida (§10): la mediana es 16 %, como en el corpus. El 3–5 % no se cumple en ninguna obra. Falla el contenido: tempos, tonalidades y material nuevos | [S] |
| Repetición literal frente a «nunca literal» (`forma.md` §6), «literal < 20 %» (`enganche.md` §6) y el anticliché «A′ = A» | La melodía vuelve literal (`rep.proporciones`, `rep.regreso-literal`) y cambia al menos **una** capa debajo (`rep.regreso`). Lo que se evita es repetir todas las capas a la vez, o una sección entera de > 30 s. Las tres reglas antiguas eran criterio nuestro, sin medida, y apuntaban al revés que las obras reales | [S] |
| El tempo único [Su] frente al gusto por lo brillante | Un tempo base, una zona contrastante como mucho y un escalón final de *stretta* (`tempo.base`), bajo el techo (`tempo.techo`). El brillo sale de la escritura, no de las zonas | Lo base, [S]; lo brillante, [H] |
| Tema cuadrado frente a «evitar lo cuadrado» (`forma.md` §7) | El tema se expone cuadrado, 4 + 4 u 8 + 8. La irregularidad va en las transiciones, las extensiones, los regresos y la coda, como mucho una por tema | [S] |
| Cima única y reservada frente a la cima que vuelve dos veces en el corpus | La cima pertenece al tema y puede volver con él (mediana de 2 ataques). Lo que se evita es tocarla sin el tema. La reservada es una opción lírica | [S] |
| El estribillo «variado cada vez» (`caracteres.md`) y «en las líricas, nunca vuelve igual» ([Gé] §3) frente a los datos del propio [Gé] (*Liebesleid*: cada tema vuelve «casi literal»; *Après un rêve*: dos estrofas iguales) y del corpus | La melodía del estribillo vuelve literal; cambia su acompañamiento, su instrumento o su final, y los regresos menguan (§6). Lo que el usuario castiga es la repetición **sin ningún cambio** de capa | [S] |
| La «misma célula en la mayoría de compases» como vicio frente a la célula en el 45–68 % de las obras reales | La célula repetida es normal. El vicio es el compás repetido sin cambiar la altura ni la armonía, o el motor único sin variación de contorno | [S] |
| «Una capa, como mucho dos» y «el bloque vuelve con su acompañamiento» frente a los regresos del maestro, que cambian 2,35 capas de media | Dos escalas distintas. La **repetición inmediata dentro del tema** repite el bloque con su bajo y cambia una cosa hacia la meta. Cada **regreso interno** cambia al menos una capa debajo, el bajo primero; la melodía se reconoce (`rep.regreso`). Techo de densidad (`rep.densidad`) | [S] (M21, con J2 y el evaluador de acuerdo) |
| «Superficie quieta, estructura activa» leído como «superficie pobre» | La identidad (la célula, el bloque) es lo que se queda; el vocabulario es rico dentro de su banda (`sup.suelos-rapido`, `sup.capa-rapida`; §12.3) | [S] (M21) |
| «Más sorpresa» (`enganche.md`) frente a los maestros rápidos, menos sorprendentes nota a nota que los menores | En lo rápido, la sorpresa va en la forma (bloques irregulares, silencios, regresos con otra capa), no en la nota | [S] (M21 §4) |
| «Una figura por sección» frente a nuestro cambio de figura cada 1,8 compases | Una figura por frase o sección, sostenida (`tex.figura`); o el piano socio (`piano.socio`) | [S] |
| La regla 9 («cambia una capa en cada regreso») frente al aviso `[repetición rearmonizada]` (el Vals: 62 %, con licencia en bloque) | Dos escalas (`escalas.md`): el aviso mira la repetición inmediata dentro del tema, que repite el bloque; la regla 9, cada regreso interno de una sección, con el bajo o la textura primero. La licencia, por compases | [S] |
| La matriz de contraste (por sección) y el piano socio leídos compás a compás (el Vals: el piano cambia de papel cada 1,6 c.) | Una fila por material y sección (`rep.matriz`); cada figura sostenida (`tex.figura`); el cambio, en las costuras y los regresos | [S] (el corpus: 2,9 c.; `[piano cambiante]`) |
| «La textura más densa en el clímax» frente al carácter (el Vals: bloques de blancas en la apoteosis) | Se densifica conservando la figura del carácter; 2–3 candidatos y J2 | [H] (una obra, la crítica y los J2) |
| «Movimiento contrario predominante» (`conduccion-voces.md`, `melodia-y-motivo.md` §7) frente al dúo del maestro | Contrario **u oblicuo**, sin preferir el contrario: el pastiche usa el contrario el 44 % de la estructura y el maestro el 30 %; lo que le falta al pastiche es el oblicuo (`dos-voces.md` §3) | [S] |
| «Salto de 6.ª con recuperación por grado» (`melodia-y-motivo.md`, `estilos/romantico.md`) frente al salto de los maestros | El salto del maestro es amplio (5.ª–8.ª), a contratiempo, a nota breve y vuelve al centro; el de 6.ª en el tiempo a nota larga, rellenado bajando, es el del pastiche (38 pares, `teoria-melodia.md` §3.3) | [S] |
| Reharmonizar la repetición para darle interés (`forma.md` §6, `melodia-y-motivo.md` §6) frente a la repetición del maestro | Cuando la melodía repite, repite el bloque; la rearmonización es un cambio colocado, una vez (23 pares a 0; 64 % frente a 19 %). Matiz: en solista con piano, el cambio de portador ya es el cambio | [S] |
| Escalera de cimas de sección (`composicion-global.md` §3, el texto de `[cima reservada]`) frente a la cima que no corona | El techo puede subir por secciones si cada récord cae en un punto formal, a menudo con la cima del tema en otra octava (`gramatica.md` §18, T26). La cima no se gasta pronto ni se ronda sin el tema, y no corona con todos los medios a la vez ni por una escalera de compases iguales; se gana con una línea o con sorpresa (§9) | [S] |
| El crítico castigaba el regreso literal (`rubrica.md`, «el regreso transforma») | El regreso literal es lo normal (71 % del corpus); se pide un cambio audible y colocado, no una transformación | [S] |
| El techo de tempo (♩ ≈ 144) frente a los tempos de `caracteres.md` (tarantela ♩. = 132–168, rondó 120–152, moto perpetuo 126–152) | Manda el techo (`tempo.techo`: escucha del usuario y umbral de `[tempo]`); las tablas de `caracteres.md` se recortan a él | [H] (escucha) |
| El tema «entero ≥ 3 veces» y «el 40–50 % de la obra» ([Es], [Su], `enganche.md`) frente a la calibración de forma (174 maestros) | Entero ≥ 2 veces (3 en lo rápido largo) y el 25–30 % con sus regresos parciales, nunca < 20 % (`forma.tema-veces`) | [S] |
| «≤ 2 secciones por minuto» (§2) frente a los rápidos del maestro (4,6 por minuto) | No se limitan las secciones sino los materiales que no vuelven (`forma.materiales`, `forma.vuelve`) | [S] |
| «Grado conjunto ≈ 60–75 %» (`melodia-y-motivo.md`, sin fuente) frente a [Su] (55 / 30 / 10 %) | Manda la medida (`mel.grados`) | [S] |

## 16. Lo sólido y lo que aún es hipótesis

**Sólido** (coinciden dos o más estudios independientes):
- pocas ideas, que duran ≥ 40 s;
- el regreso literal del tema y una capa nueva;
- el tema cuadrado en su exposición, dos veces antes del contraste;
- los regresos que menguan;
- la coda sin novedades, del 10–20 %;
- el clímax con el tema y preparado;
- el piano con figura sostenida o socio;
- la melodía y el bajo juntos, como dúo en banda (más cerca del maestro en 6 de 6 fragmentos,
  con 3 medidas fuera de banda frente a 23 sin el método; `bajo-como-linea.md` §4);
- la repetición del bloque entero cuando la melodía repite, **dentro del tema**;
- en cada regreso interno, al menos una capa cambiada debajo, el bajo primero (M21: 85 % de los regresos de
  los maestros; tres particellas, J2 y evaluador de acuerdo);
- el techo de densidad de la repetición y los suelos de vocabulario de lo rápido (M21, 22 maestros frente a
  20 menores);
- el salto de maestro frente al del manual;
- elegir entre particellas enteras; la particella en varias pasadas.

**Hipótesis** (un estudio, pocas obras o inferencia nuestra):
- el sesgo anti-repetición de los LLM, como causa de nuestro defecto;
- que `autosimilitud.py` discrimine nuestras obras de las reales (H1–H4 preregistradas en [Má]);
- que el usuario prefiera obras con más repetición literal (solo hay 4 obras escuchadas y la «En
  vela», la más repetitiva, fue su favorita en H6);
- que el gusto por lo brillante sea compatible con el tempo único (§12.1);
- los dos tipos de pico (escalofrío y lágrima);
- el motor único en ≥ 75 % de los pulsos, como sustituto de la repetición literal (Mendelssohn);
- que el juez a ciegas por pares elija mejor que el crítico con su rúbrica: lo mide
  `docs/calibracion-discriminacion/`.
- que `evaluador.py` sirva para escoger entre candidatos del lado del compositor menor (5 de 10 pares:
  ahí decide J2); entre decisiones locales no distingue (Δ 0,00 en tres clímax); entre particellas
  enteras, sí, en un solo caso (el Scherzo);
- las cifras de densidad y de vocabulario en lo lento (solo se midió lo rápido);
- que el potencial de desarrollo del tema (alturas distintas de la cabeza, ρ +0,73) prediga la obra: no
  separa a los maestros de nuestros temas;
- que el dúo en banda suba la obra en la escucha: el método se validó con medidas, no con un juez
  (el juez LLM tiene sesgo de movimiento con dos voces).

## 17. Comprobaciones: las que hay y las que faltan

| Principio | Hoy | Por construir |
|---|---|---|
| §2 Economía | `[ideas por minuto]`, `[forma de catálogo]` | — |
| §4 Repetición | `anatomia.py` (por compás); `[repetición rearmonizada]`, `[regreso literal]`, `[reexposición nueva]`; densidad y capas por regreso con `docs/investigacion/metodo-2-1/capas_m21.py` | `autosimilitud.py`; un aviso de densidad y de regreso sin cambio debajo |
| §12.3 Vocabulario | la familia «superficie» de `evaluador.py`; a mano, por tramos de 16 c. | suelos por carácter en el analizador |
| Dúo (`dos-voces.md`) | `[bajo inquieto]`, `[bajo clavado]`, `[bajo saltarín]`, `[plantilla de bajo]`; la familia «bajo» de `evaluador.py` | — |
| §6 Regresos que menguan | Plan | Comprobación en `validar_plan.py` |
| §7 Tónica ≥ 50 % | Plan | Suma en `validar_plan.py` |
| §8 Llegadas | `[cadencias]`; `[cadencia de fórmula]` | Índice de cierre |
| §9 Clímax | `[cima reservada]`; a mano, la figura del carácter en el clímax | Subida ≥ 15 s; abanico de registro; la figura del carácter en el clímax |
| §3 El tema | El ancla (`elegir-versiones.md` §8); `[salto de manual]`, `[sin apoyaturas]` | Control positivo del ancla |
| §10 Coda | La medida de este manual | En `autosimilitud.py`: lo que sigue al último regreso; tempos y tonalidades tras el 80 % |
| §11 Piano | `[piano socio]`; `[piano cambiante]` (compases por figura) | Figuras que cubren el 80 % |
| §12 Tempo | — | `[tempo]`: zonas, marcas y techo |
| §14 Proceso | Las preguntas de la particella; `evaluador.py --frente-a`; J2 y la compuerta de revisión (`elegir-versiones.md`) | Crítico en modo particella |
