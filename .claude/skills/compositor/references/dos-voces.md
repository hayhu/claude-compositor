# Dúo primero: melodía y bajo como contrapunto de dos voces

Cuándo leerlo: **F4 y F5** (el tema y la particella), F6 (qué capa se mueve cuando el bajo se queda) y F8
(los avisos de bajo). Es la referencia de `duo.primero` y de las reglas `bajo.*`; la tabla de bandas (§3 y §5) es
la única del proyecto. Sustituye al viejo F4, que cifraba compás a compás y sacaba el bajo «resultante».

Por qué: el bajo es la capa que más separa al maestro de los dos rivales, y la que menos cuidábamos.
- Contra el pastiche de LLM, el bajo del maestro **se queda**: repite nota y hace pedales; no camina por las
  inversiones (`docs/investigacion/discriminador-armonia-capas.md` §5).
- Contra el compositor menor, el bajo del maestro **se mueve con el canto**: `m_directo`, el mejor rasgo solo,
  25 de 32 pares (`bueno-frente-a-simple.md`).
- Es causa en los dos sentidos: pasar a fundamentales el bajo de Mozart lo baja; darle al menor un bajo por
  grados lo sube (`sencillez-justa.md` §3).
- El maestro está **en una banda**, entre los dos (`bajo-como-linea.md` §2). Con este método, el bajo queda más
  cerca del maestro en 6 de 6 fragmentos, con 3 medidas fuera de banda frente a 23 sin él (§4 del mismo estudio).

**Nuestro defecto tiene dos caras, según el carácter** (`vision-de-conjunto.md`, tercera revisión §3):
- en lo rápido, el bajo **inquieto** (cambia cada pulso, salta, del lado del LLM);
- en lo lento, el bajo **clavado** (pedal larga, nota repetida sin línea, del lado del menor).

Y en todas: pocos grados (0,21 frente a 0,37 del maestro), muchas terceras (0,20 frente a 0,12), casi sin figura
propia (0,12 frente a 0,52) y la misma bajada por grados como plantilla de cada frase.

## 1. La idea

No se cifra para sacar el bajo después. Se escribe primero el **dúo**: la melodía y el bajo, nota contra nota en
el **pulso estructural** (medio compás en 4/4 y 2/2; un compás en 3/4, 6/8 y 3/2). La armonía se **lee** en el
dúo, como en el partimento (§4). Solo después vienen las voces interiores y la figuración (F6–F7).

El dúo no es «del que sale todo»: es la mitad del contrapunto. La otra mitad es **qué capa se mueve cuando el bajo
se queda** (§6).

## 2. El plan del bajo, sección a sección (`plan.toml`)

Antes de las notas, cada sección declara su bajo en `[secciones.bajo]`:

```toml
[secciones.bajo]
salida = "re3"      # de dónde sale (1, 3 = I6, o un pedal de 1)
meta = "la2"        # adónde llega: 5 en el antecedente; 1 por 4–5–1, 2–5–1 o 1–5–1 (6/4) en el consecuente
grave = "fa2"       # su nota más grave; lo normal es tocarla en la cadencia, no al principio
tipo = "grados"     # grados | pedal | arpegio | cromatico | saltos | mixto
duo = "décimas con el canto en c. 1–2; oblicuo en c. 3–4: el bajo se queda en 1 y el canto gira; retardo 7–6 sobre el bajo que baja en c. 5–6"
repite_de = "A1"    # opcional: la sección cuyo bloque (melodía + bajo + armonía) se repite aquí
```

**El tipo de línea.** Uno por sección (o por frase, anotado en `duo`), y que **cambie de una sección a la
siguiente**: el maestro usa un tipo por frase y lo cambia; nuestras obras repiten la bajada por grados
(`[plantilla de bajo]`).

| `tipo` | Bajo (grados) | Melodía típica encima | Ejemplo del corpus | Riesgo |
|---|---|---|---|---|
| `grados` | bajada o subida: 1–7–6–5, 4–3–2–1 (Prinner), 1–2–3–4–5, la regla de la octava | notas tenidas que forman retardos; 10.as y 6.as alternas; contrario | Bach BWV 1017/1, c. 1–4; Dvořák op. 75/1, c. 1–6 | la plantilla: la misma bajada en cada frase |
| `pedal` | 1 (o 5) tenido o repetido 1,5–4 compases, con la armonía que cambia encima | se mueve | Händel HWV 370/1, c. 1–2; Mozart K. 545, II, c. 1–4 | `[bajo clavado]` si dura más o no hay capa que se mueva |
| `arpegio` | el bajo deletrea el acorde (terceras que bajan 1–6–4–2–5, Alberti, arpegio de m. i.) | tenida: oblicuo | Schubert D 899/3, c. 1–4 | su **nota más grave por pulso** es el bajo, y tiene que hacer una línea |
| `cromatico` | 1–♯7–♮7–6–♭6–5, o por semitonos | quieta | Chopin op. 28/4 | una vez en la obra, y su ♭6 o ♯4 → 5 en la cadencia |
| `saltos` | fundamentales por 4.ª y 5.ª (cadencia, marcha, bordón de danza) | la que sea | las cadencias; el bordón de la danza (`gramatica-tanda2.md` T34) | `[bajo clavado]` (I–V del menor) o `[bajo saltarín]` (tritonos, 6.as, 7.as del LLM) |
| `mixto` | dos tipos encadenados; el orden va en `duo` | — | K. 545, II: pedal (c. 1–4) y subida B2–C3–D3 a la semicadencia (c. 6–8) | que sea un tipo nuevo cada compás |

Una secuencia (Monte, Fonte, quintas) toma el tipo de su bajo: anótalo en `duo`.

**El ámbito** (`bajo.plan`). El del menor es de 8,5: demasiado estrecho.

**Las cadencias** (465 cadencias del maestro, `bajo-como-linea.md` §2):
- el maestro prepara el 5 sobre todo **desde la tónica**: el 6/4 cadencial o I–V–I (34 %), y después ii o IV;
- el 5 tomado por cromatismo (♭6 o ♯4), **muy poco** (`bajo.cadencias`): el pastiche lo hace en el 22 % de sus
  cadencias, el maestro en el 8 %;
- nuestras obras llegan al 5 «desde otro sitio» (saltos de 3.ª o de 7.ª) en el 42 %: evítalo;
- la primera cadencia, débil (V invertido, la melodía en 3̂, semicadencia); la fuerte, solo la última
  (`sencillez-justa.md`, cadencias graduadas).

## 3. El dúo en el pulso estructural (nota contra nota)

Una nota de melodía (la del tiempo, o la resolución de su apoyatura) y una de bajo en cada pulso estructural.
Bandas de los 168 maestros del corpus: el **objetivo** es su p25–p75; el **suelo** y el **techo**, su p10 y p90.

| Medida (pulso estructural) | Suelo | Objetivo | Techo | Menor | Pastiche |
|---|---:|---:|---:|---:|---:|
| bajo que repite nota (`e_repite`) | 0,05 | 0,10–0,35 | 0,50 | 0,30 | **0,07** |
| bajo por grado, de los cambios (`e_grado`) | 0,10 | 0,20–0,45 | 0,60 | 0,34 | 0,38 |
| 3.as, 6.as y 10.as (`e_imperfecta`) | 0,15 | 0,25–0,45 | 0,57 | 0,40 | 0,33 |
| 8.as y 5.as (`e_perfecta`) | — | 0,25–0,50 | 0,62 | 0,35 | 0,39 |
| movimiento contrario (`e_contrario`) | 0,10 | 0,20–0,43 | 0,53 | 0,30 | **0,44** |
| movimiento oblicuo (`e_oblicuo`) | 0,07 | 0,16–0,46 | 0,64 | 0,30 | **0,16** |

Reglas (Fux; Aldwell y Schachter para las voces externas):
- **El contrario no es la regla por defecto.** «Prefiere el movimiento contrario» es la regla del manual, y por eso
  delata al LLM: en la estructura, el pastiche usa el contrario el 44 %; el maestro, el 30 %. La regla de Fux
  completa es **contrario u oblicuo**, y el oblicuo es justo lo que el LLM no hace.
- **Una de cada tres o cuatro veces, una voz se queda mientras la otra se mueve**: la melodía tenida sobre un bajo
  que baja, o el bajo tenido bajo una melodía que se mueve.
- Las 10.as paralelas, en tiradas de 2–4 notas; después, un contrario o un oblicuo.
- **Disonancia en el pulso estructural solo como retardo preparado** (4–3, 7–6, 9–8 arriba; 2–3 en el bajo): la
  melodía tiene la nota y el bajo baja por grado debajo (la cuarta especie). Es la cadena de BWV 1017.
- Sin 5.as ni 8.as paralelas, ni directas con salto en la melodía. Las 8.as y 5.as, sobre todo al empezar y en la
  cadencia: el maestro pone menos que los dos rivales.
- Tras un salto de 4.ª o más en el bajo, vuelve por grado en dirección contraria, salvo el 5–1 de la cadencia.

## 4. La armonía, leída en el dúo (la regla de la octava)

Cada nota del bajo, con su grado, da el acorde (Fenaroli, en la versión de *Open Music Theory*):
- 1 y 5: 5/3;
- 3, y 6 cuando baja: 6;
- 2: 6/4/3 si sube y 6 si baja;
- 4: 6/5 si sube y 4/2 si baja;
- 7: 6/5.

La melodía decide entre los acordes que caben. El cifrado que sale se escribe en `armonia` de cada sección
(`armonia.md` §8) y se valida (`validar_plan.py --fase armonia`). Ya no es la entrada: es la lectura.
- **Si la melodía repite, el bajo repite.** Rearmonizar es una decisión colocada, no lo normal (§7).
- El bajo tenido o repetido con la armonía que cambia encima (pedal, nota común) es el caso del maestro: no le
  pongas un bajo nuevo a cada acorde.
- Que la nota de la melodía no esté siempre en el acorde de debajo: retardos y apoyaturas sobre el bajo.

## 5. El bajo en el pulso (la disminución)

Rellena el dúo con el ritmo del bajo. Bandas en el pulso:

| Medida (pulso) | Suelo | Objetivo | Techo | Menor | Pastiche |
|---|---:|---:|---:|---:|---:|
| repite la nota del pulso anterior (`b_repite`) | 0,05 | 0,16–0,48 | 0,60 | 0,39 | **0,13** |
| cambia de clase de altura (`b_cambia_pc`) | 0,31 | 0,47–0,77 | 0,89 | 0,56 | **0,83** |
| por grado, de los cambios (`iv_grado`) | 0,10 | 0,24–0,48 | 0,60 | 0,31 | 0,26 |
| tritono, 6.ª, 7.ª o compuestos (`iv_otro`) | — | 0,05–0,15 | 0,23 | 0,07 | **0,19** |
| directo con la melodía (`m_directo`) | 0,12 | 0,16–0,35 | 0,47 | **0,20** | 0,32 |
| oblicuo con la melodía (`m_oblicuo`) | 0,14 | 0,25–0,53 | 0,68 | **0,50** | 0,31 |
| 8.as y 5.as con la melodía (`v_perfecta`) | — | 0,24–0,41 | 0,58 | 0,36 | 0,41 |

- **La figura del bajo vuelve.** Si el bajo tiene ritmo propio (corcheas, marcha, nota repetida), una sola figura
  por bloque, repetida. No cambies de figura cada compás (`motivo_propio`: maestro 0,52; pastiche 0,20; nosotros
  0,12).
- **El bajo de Alberti no es un bajo.** Su nota grave sí lo es, y tiene que hacer una línea.
- **Textura compacta** (`bajo.grave`). El bajo, a ≤ una 10.ª de la voz siguiente; mejor el registro medio que el bajo profundo con
  un relleno lejano (maestro 8,5 semitonos; pastiche 13; nosotros 10,6–22,7).
- **La estructura, activa dentro de la banda.** Los cambios del bajo y del acorde por pulso (`estructura`) separan a
  los tres: menor 0,64 < maestro 0,77 < pastiche 1,08. Si la estructura se queda, la textura lo justifica (§6).
- **El ritmo del bajo tiene vocabulario** (`sup.suelos-rapido`, `bajo.ritmo`). La figura vuelve, pero el bajo no
  vive de un solo ritmo (en ritmos distintos por 16 compases, maestros P10 3,55 y P50 4,90; el Scherzo del reloj,
  2,67, con una nota por compás) y tiene alguna figura más rápida que el pulso. «Una figura por bloque» no quiere
  decir «un ritmo en toda la obra».

## 6. La quietud se justifica: qué capa se mueve

Lo que el estudio aprendió al probar el método: el bajo quieto del maestro pierde ante un juez si nada se mueve
alrededor (`bajo-como-linea.md` §3). Cuando el bajo se queda (pedal, nota repetida, bajo que calla), **otra capa
se mueve**, y la textura (F6) dice cuál:
- una voz interior por grados (el sol4 de Schumann op. 68/3 que solo baja en la cadencia; el A♯3–B3 dentro del
  Alberti de K. 545);
- la figura del acompañamiento;
- un contracanto;
- o la melodía misma, que gira mientras la armonía cambia encima.

En el dúo lento de cuerda y piano vale también al revés: cuando **el solista** se queda, se mueve la voz interior del
piano. Es la capa que le faltó al Nocturno de las dos orillas (`piano.md` §8).

**Pedales con medida** (`bajo.quietud`). El menor pone un pedal de tónica en el primer compás de cada frase; el pastiche
no pone ninguno (14 de 15 pares).

## 7. La repetición del bloque y el regreso

Dos escalas, dos reglas (`rep.inmediata`, `rep.regreso`; `escalas.md`):
- **La repetición inmediata dentro del tema** (el consecuente, la segunda vuelta de una frase). Cuando la melodía
  repite, **repite también el bajo y el acompañamiento**: el maestro lo hace en la mitad de las repeticiones; el
  pastiche, en ninguna (23 pares a 0). Rearmoniza el 64 %; el maestro, el 19 %.
  **Un solo cambio, colocado hacia la meta**: una nota del bajo en el compás 2 del consecuente (un semitono abajo
  bajo la misma melodía), o la cadencia. Es el «repetir y cambiar en el sitio conocido» de la
  melodía (`melodia-y-motivo.md` §4), aplicado al bajo.
- **El regreso interno** (el bloque de ≥ 4 compases que vuelve más adelante, a ≤ 40 compases): **el bajo es la
  primera capa que cambia** (75 % de los regresos del maestro): otro tipo de línea, el bajo en el t. 3, una bajada
  por grados en contrario bajo la misma melodía (la A′ de la particella c del Scherzo: Sol–Fa♯–Mi–Re–Do–Si–La–Re).
  La armonía que cambia con él sale del bajo; no es una rearmonización «por variar». Calcar el bajo en el regreso
  y en el siguiente es la repetición sin cambio debajo, el lado del menor.
- **Matiz del género.** En el repertorio de solista con piano (sonatas de Händel, Bach, Mozart, Beethoven), el
  diálogo hace que el maestro varíe más la repetición. Si en un regreso el tema cambia de portador, el cambio de
  acompañamiento **es** el cambio colocado, y se anota en `textura` o en `sorpresa`.
- Se declara con `repite_de`. `[repetición rearmonizada]` avisa cuando, en la mayoría de los compases en que la
  melodía repite, el acompañamiento cambia de armonía. Una rearmonización deliberada va en `[[licencias]]`, y
  también el regreso con un bajo nuevo declarado en `cambia`, si el aviso salta en él.

## 8. Lista de comprobación del dúo (antes de F6)

- [ ] Cada sección tiene `[secciones.bajo]` (salida, meta, grave, tipo, dúo), y el tipo cambia entre secciones.
- [ ] El dúo, solo, se canta: la dirección del bajo cabe en una frase («baja una octava en cuatro compases»;
      «se queda en 1 y luego sube a 5 por grados»).
- [ ] Las medidas de §3 y §5 están dentro de suelo–techo; las que salen del objetivo se justifican.
- [ ] Hay al menos un retardo preparado o una nota tenida sobre un bajo que se mueve.
- [ ] El contrario no domina: hay oblicuo (1 de cada 3–4 pulsos estructurales) y alguna tirada corta de 10.as.
- [ ] Cada quietud del bajo tiene escrita en `textura` la capa que se mueve.
- [ ] La cadencia del antecedente y la del consecuente se preparan distinto; el cromatismo al 5, una vez.
- [ ] Las 5.as y 8.as entre el bajo y cada voz, y las falsas relaciones con la sensible de la melodía, revisadas:
      las bandas no sustituyen a la conducción.

## 9. Cómo se comprueba

Los avisos están en `herramientas/analisis_bajo.py`, con umbrales por carácter (lento o rápido) sacados de los
maestros del corpus (`python -m herramientas.calibrar_bajo`).

| Aviso de `analizar.py` | Lado | Qué mide |
|---|---|---|
| `[bajo inquieto]` | máquina | el bajo cambia de clase de altura en demasiados pulsos, o casi nunca repite, o va en contrario de manual casi sin oblicuo |
| `[bajo clavado]` | menor | el bajo repite la nota de más, o casi no cambia: sin línea. No cuentan las secciones con `tipo = "pedal"` |
| `[bajo saltarín]` | máquina | demasiados tritonos, 6.as, 7.as o compuestos (la 8.ª no). No cuentan las secciones con `tipo` «saltos» o «arpegio» |
| `[plantilla de bajo]` | nuestro | la misma progresión lineal por grados (la bajada del lamento, o la subida) en casi todas las frases distintas. Las frases que repiten la melodía de otra no cuentan: repetir el bloque es de maestro |
| `[repetición rearmonizada]` | máquina | en la mayoría de las repeticiones de la melodía, el acompañamiento cambia de armonía |

El tipo declarado exime de un aviso, no de la banda: un `pedal` que dura toda la sección sigue siendo un bajo
clavado (§6).

El viejo aviso que castigaba repetir sin cambio la melodía y el bajo se retiró (`UMBRAL_LITERAL`, en
`analisis_oficio.py`): repetir el bloque es de maestro. `[regreso]` sigue avisando del bajo calcado **bajo otra
melodía** (la plantilla de bajo de nuestras obras).

Además, la familia «bajo» de `herramientas/evaluador.py` (`elegir-versiones.md`).

**No lo valides con el crítico LLM sin la pregunta de capas.** Con dos voces solas, los jueces prefirieron el dúo
del pastiche en 9 de 12 juicios: «el bajo se queda clavado», «pedal», «sin dirección». Es la quietud del maestro.
Con la partitura completa y la pregunta de capas, el sesgo no aparece (`evaluador-banda.md` §4).

Fuentes: `docs/investigacion/bajo-como-linea.md` (§1 teoría, §2 anatomía, §4 la prueba),
`bajo-como-linea/metodo-dos-voces.md` (el borrador de este método), `bajo-como-linea/fichas/lecturas-del-bajo.md`
(ocho bajos leídos), `sencillez-justa.md` y `discriminador-armonia-capas.md`.
