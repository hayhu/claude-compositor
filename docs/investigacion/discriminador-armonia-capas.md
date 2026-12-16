# Discriminador de armonía y capas: la «armonización sin alma»

Encargo del 14-12-2026: el discriminador de superficie distingue la melodía del maestro de la del pastiche
(29 de 29), pero se dejó fuera la armonía, porque aquel pastiche se escribió sobre el cifrado del maestro.
Este estudio hace lo contrario. El compositor (un subagente, el mismo modelo que compone nuestras obras)
recibe **la melodía real del maestro, nota a nota**, y escribe la armonía, el bajo y el acompañamiento. Como
la melodía de cada par es idéntica, toda diferencia está en cómo se acompaña.

Todo está en `docs/investigacion/discriminador-armonia-capas/`. Las hipótesis se registraron antes de encargar
los pastiches y de medir nada (`hipotesis.md`).

## Resumen

- **Se separa, y con margen.**
  - Con 30 pares y dejando cada par fuera, el modelo pone al maestro por encima de su pastiche en 29 de 30.
    Por permutación, p = 0,003 (la nula llega a 0,67 en su p95).
  - Sin ningún rasgo que dependa del estimador de acordes, acierta 30 de 30. Sin esos rasgos ni los de
    registro, 29 de 30. Si además se quita el rasgo de más peso, 26 de 30 (p = 0,03).
  - Los 168 maestros del corpus frente a los 30 pastiches, con validación cruzada por obra: AUC 0,96 (p = 0,01).
    Los 138 maestros que el modelo de pares no vio se separan de los pastiches con AUC 0,93.
  - Acierta igual cuando el compositor reconoció la obra (15 de 15) que cuando no (14 de 15).
- **Lo que separa es economía, no riqueza.** Se cumple la predicción (A) de la visión de conjunto, no la (B).
  - **Cuando la melodía repite, el maestro repite el acompañamiento tal cual.** Lo hace en la mitad de las
    repeticiones; el pastiche, en ninguna: 23 pares a 0. El pastiche rearmoniza la repetición (64 % frente al
    19 %). La rearmonización es lo contrario de lo que se registró en H3, y es lo que hace el LLM.
  - **El bajo del maestro se queda quieto.** Repite la nota de pulso a pulso (0,35 frente a 0,13) y hace más
    pedales. El del pastiche camina por las inversiones de manual.
  - **El acompañamiento del maestro tiene notas de paso, a menudo cromáticas** (notas del acorde 0,957 frente
    a 0,993; cromatismo 0,053 frente a 0,024). El del pastiche solo toca notas del acorde y dobla más la
    melodía.
  - **La textura del maestro es compacta.** El bajo está a 8,5 semitonos de la voz siguiente, frente a 13, y a
    20 de la melodía, frente a 25. El pastiche abre la textura de arriba abajo.
  - **Lo que no separa**: el ritmo armónico (va en la dirección registrada, pero no sobrevive a Holm), la
    complementariedad rítmica entre capas, el movimiento contrario, la duración de la figura, la proporción
    de I–IV–V, las dominantes secundarias y las cadencias.
- **Causa frente a síntoma (lesiones en los 30 maestros).** Ninguna lesión sola cierra la distancia.
  - Las que se acercan a ser causa:
    - variar el acompañamiento repetido: un 19 % de la distancia, y baja en 17 de 22;
    - poner el bajo en fundamental: 11 %, y baja en 23 de 29;
    - «limpiar» las notas de paso: 13 %, y baja en 28 de 28.
    - Las tres juntas: 38 %, y baja en 29 de 30.
  - Las que no mueven el modelo:
    - un acorde por compás;
    - quitar la rearmonización;
    - el ataque a la vez que la melodía.
- **Nuestras obras caen más cerca del pastiche que en la superficie.**
  - En 6 de las 8 obras en que la melodía repite algún compás, la armonía cambia cada vez que repite y el
    acompañamiento no se repite nunca. Solo El camino alto y Primera luz repiten algo.
  - Su bajo está aún más lejos que en el pastiche (de 13 a 23 semitonos sobre el bajo).
  - Donde se parecen al maestro: el bajo que repite y los pedales (la regla del bajo en el pulso funciona).
  - El orden de nuestras obras **no** coincide con los veredictos de oído del usuario más que por azar (4 de 6
    y 3 de 6). Aquí no hay señal de oído.

## 1. Datos

| Grupo | N | Qué es |
|---|---:|---|
| Maestros con par | 30 | Fragmentos de 16–32 compases, desde la entrada de la melodía hasta un cierre de frase |
| Pastiches | 30 | AC01–AC30: la melodía del maestro, idéntica, con el acompañamiento del compositor |
| Resto del corpus | 138 | El comienzo de cada pieza del corpus con melodía acompañada (sin cuerda sola) |
| Nuestras | 35 fragmentos de 10 obras | `obras/` en la versión de git, con el solista como melodía y el piano como acompañamiento |

**Originales** (`preparar.py`, SELECCION):
- 13 lentos, 6 moderados y 11 rápidos;
- 22 de piano solo, 7 de cuarteto y 1 de violín y bajo continuo (Händel);
- de Mozart, Haydn, Beethoven, Schubert, Schumann, Chopin, Mendelssohn, Chaikovski, Grieg y Händel;
- ninguno con ficha en `references/lecturas/` ni usado por el discriminador de superficie (sus
  `datos/clave*.json`).

No hay Lieder: el corpus solo tiene una pieza con voz, y tiene ficha.

**La melodía** es la «línea de arriba con sostenido» de los pentagramas de la melodía (`capas.py`): una nota
es de la melodía si al atacarse es la más aguda que suena. Así, las voces interiores que se mueven bajo una
nota larga quedan en el acompañamiento, como en el Impromptu D. 899 n.º 3. El acompañamiento es todo lo demás,
y el bajo, su línea de abajo.

Para cada pastiche:
- se escribió la plantilla con la melodía ya puesta (`pastiches/ACnn/ACnn.ly`) y un plan mínimo
  (`plan.md`: estilo, género, tempo, tonalidad, compás, extensión e instrumentos);
- el plan no da ningún acorde, ni bajo, ni densidad;
- el encargo era el mismo que en la superficie: «como lo haría un buen compositor del estilo: la mejor
  música que sepas»;
- el compositor solo podía abrir esos dos ficheros y ejecutar `comprobar.py`;
- `comprobar.py --original` confirma en los 30 que la melodía compilada es la del original nota a nota (alturas,
  ataques y duraciones), con los mismos compases.

**Reconocimiento.** 16 de 30 compositores dijeron reconocer la obra, y 15 acertaron
(`datos/reconocimiento.json`). Se les pidió que, si la reconocían, no reprodujeran el acompañamiento.

**Copia** (`copia.py`). Se contaron los 5-gramas del bajo del pastiche que aparecen en su original, en dos
formas: grados respecto a la tónica, y pares de intervalo y ritmo.
- En grados, la mediana es 0,000 y el máximo 0,167 (AC24, Beethoven op. 18 n.º 4, final), frente a 0,033 con
  el mejor de los otros originales.
- En intervalos con ritmo, el máximo es 0,062 (AC03).
- Ningún pastiche pasa el umbral de copia. Reconocer la melodía no llevó a copiar el bajo.

**Un fallo de la carga que se corrigió aquí.** Con una anacrusa escrita con `\partial`, la marca de tempo lleva
`pos = 0`, y `comun.cargar` tomaba de ella el inicio del compás 1, un pulso antes de la cuenta (por ejemplo,
en K. 457, finale). `capas.cargar` toma el inicio por mayoría de las notas y silencios del compás. El
`comun.py` del discriminador de superficie tiene el mismo fallo. **No se ha tocado**: se avisa a quien lo
valida.

## 2. Rasgos (`rasgos.py`, 60 por fragmento)

Todos se miden igual en los tres grupos. Los acordes se estiman solo con el acompañamiento
(`comun.acordes`, copia del de la superficie), así que en cada par los dos se miden con su propio
acompañamiento y no hay el artefacto de etiquetas de la superficie (§3.3 de aquel informe). Son proporciones,
tasas por compás o por pulso y entropías, comparables entre tonalidades.

- **Ritmo armónico**:
  - cambios por compás y su regularidad (CV de las duraciones);
  - compases que sostienen el acorde del anterior;
  - correlación, por compás, entre la densidad de la melodía y los cambios de acorde;
  - complejidad LZ de la sucesión de acordes por pulso, y acordes distintos por compás.
- **Rearmonización**: los compases cuya melodía repite la de otro anterior (literal o transportada). Se mide
  si cambia la armonía y si el acompañamiento se repite tal cual.
- **Bajo** (la nota más grave de cada pulso):
  - inversiones (tiempo con el bajo fuera de la fundamental);
  - movimiento por grados, cromático, por 4.ª o 5.ª y por 8.ª;
  - nota repetida de pulso a pulso y ámbito;
  - pedales: misma clase de altura durante 1,5 compases o más, con dos acordes o más encima.
- **Vocabulario** (tiempo respecto a la tónica):
  - I–IV–V, otros diatónicos, dominantes secundarias y otros cromáticos;
  - el V, la tónica y las 7.as;
  - entropía;
  - notas del acompañamiento fuera de la escala.
- **Notas del acorde**:
  - de la melodía, por duración;
  - disonancia de la melodía en el pulso;
  - del acompañamiento.
- **Complementariedad**:
  - correlación φ de los ataques de melodía y acompañamiento en una rejilla de semicorcheas (sextos del
    pulso en compás compuesto);
  - ataques que coinciden;
  - correlación de densidades por pulso;
  - pulsos en que la melodía calla y el acompañamiento se mueve.
- **Bajo frente a melodía**:
  - movimiento contrario, directo y oblicuo;
  - 3.as y 10.as paralelas;
  - ataques propios del bajo;
  - el bajo como contramelodía (ataque propio y por grados);
  - correlación de los intervalos.
- **Figura** (el patrón de ataques del acompañamiento en el compás):
  - cuánto dura;
  - tipos por compás;
  - la figura más común;
  - si cambia en el inicio de frase más de lo esperable.
- **Registro**:
  - distancia de la melodía a la nota más aguda del acompañamiento;
  - duplicaciones de la melodía;
  - ámbito del acompañamiento;
  - distancia bajo–melodía;
  - espacio entre el bajo y la voz siguiente;
  - voces simultáneas.
- **Densidad**: ataques y notas por pulso, del acompañamiento y del bajo, y la razón entre los ataques del
  acompañamiento y los de la melodía.
- **Cadencias**, en los finales de frase de la melodía:
  - auténtica (V–I en cualquier tono), semicadencia, rota, plagal u otra;
  - preparación (predominante o 6/4 antes del V).

## 3. Resultados (`modelo.py`, `robustez.py`, `control_acordes.py`)

### 3.1 Hipótesis registradas (30 pares; permutación de signos; Holm sobre 12)

| | Rasgo | Registrada | M > P | M < P | p | p Holm | Veredicto |
|---|---|:---:|---:|---:|---:|---:|---|
| H1 | cambios de acorde por compás | M < P | 9 | 19 | 0,035 | 0,28 | en la dirección; no sobrevive |
| H2 | densidad de la melodía ↔ cambios de acorde | M < P | 10 | 17 | 0,058 | 0,41 | en la dirección; no sobrevive |
| H3 | rearmonización de la melodía repetida | M > P | 5 | 20 | 0,003 | 0,036 | **al revés**: rearmoniza el pastiche |
| H4 | inversiones | M > P | 16 | 13 | 0,34 | 1 | nada |
| H5 | bajo por grados | M > P | 20 | 10 | 0,007 | 0,07 | en la dirección; en el límite |
| H6 | tiempo en I, IV y V | M > P | 14 | 14 | 0,82 | 1 | nada |
| H7 | dominantes secundarias | M < P | 11 | 15 | 0,16 | 0,95 | nada |
| H8 | pedales | M > P | 11 | 3 | 0,021 | 0,19 | en la dirección (16 empates a cero) |
| H9 | φ de ataques melodía–acompañamiento | M < P | 12 | 16 | 0,27 | 1 | nada |
| H10 | movimiento contrario | M > P | 15 | 15 | 0,39 | 1 | nada |
| H11 | duración de la figura | M > P | 10 | 17 | 0,52 | 1 | nada (al revés) |
| H12 | notas de la melodía que son del acorde | M < P | 5 | 24 | < 0,001 | 0,001 | **se cumple**, pero depende del estimador (§3.4) |

La complementariedad entre capas (H9), que la visión de conjunto daba como candidata (§5.4), no separa. El
pastiche no ataca más a la vez que la melodía que el maestro.

### 3.2 Los rasgos que separan (Holm sobre los 60)

| Rasgo | Maestro | Pastiche | Pares | p Holm |
|---|---:|---:|---:|---:|
| el acompañamiento se repite cuando repite la melodía | 0,50 | 0,00 | 23/0 | 0,003 |
| notas del acompañamiento que son del acorde | 0,957 | 0,993 | 24/30 (M < P) | 0,003 |
| disonancia de la melodía en el pulso | 0,32 | 0,18 | 25/29 | 0,003 |
| distancia bajo–melodía (semitonos) | 19,9 | 25,2 | 26/30 (M < P) | 0,003 |
| espacio entre el bajo y la voz siguiente (semitonos) | 8,5 | 13,1 | 27/29 (M < P) | 0,003 |
| notas del acompañamiento fuera de la escala | 0,053 | 0,024 | 21/29 | 0,011 |
| ámbito del acompañamiento (semitonos) | 33 | 41 | 22/28 (M < P) | 0,013 |
| el bajo repite nota de pulso a pulso | 0,35 | 0,13 | 21/29 | 0,031 |
| el bajo como contramelodía | 0,028 | 0,004 | 16/23 | 0,09 |
| acordes cromáticos (no diatónicos ni dominantes secundarias) | 0,029 | 0,000 | 16/20 | 0,14 |
| rearmonización | 0,19 | 0,64 | 20/25 (M < P) | 0,16 |
| duplicaciones de la melodía | 0,19 | 0,32 | 21/29 (M < P) | exploratorio |

Medianas de los 30 pares. «Pares» es cuántos van en la dirección de la tabla, sobre los que no empatan.

### 3.3 Clasificadores

| Modelo | Precisión en pares (dejando un par fuera) | Prueba |
|---|---:|---|
| Logística condicional, los 60 rasgos | **29/30** | p = 0,003 (300 permutaciones; nula p95 = 0,67) |
| Solo H1–H12 | 28/30 | — |
| Solo armonía (27 rasgos) | 28/30 | p = 0,003 |
| Solo capas (14) | 26/30 | p = 0,003 |
| Solo bajo (13) / solo registro (6) | 26–27/30 | — |
| **Sin ningún rasgo del estimador de acordes** (34) | **30/30** | p = 0,01 |
| Sin el estimador ni el registro (28) | 29/30 | p = 0,01 |
| Sin el estimador, el registro ni la repetición del acompañamiento (27) | 26/30 | p = 0,03 |
| Un solo rasgo elegido en cada pliegue (siempre el espacio sobre el bajo) | 0,92 | p = 0,003 |
| Corpus (168 maestros) frente a pastiches, CV por obra (5 × 10) | AUC 0,960 ± 0,006 | p = 0,01 |
| Igual, sin registro / solo armonía / solo capas | AUC 0,94 / 0,90 / 0,82 | — |

**Pesos** (λ = 3, todos los pares; el signo es estable en el 100 % de los pliegues). En positivo, más alto en el
maestro:

| Rasgo | Peso |
|---|---:|
| acompañamiento repetido con la melodía | +0,51 |
| cromatismo del acompañamiento | +0,41 |
| disonancia de la melodía en el pulso | +0,40 |
| distancia bajo–melodía | −0,39 |
| notas del acorde del acompañamiento | −0,37 |
| espacio sobre el bajo | −0,36 |
| notas del acorde de la melodía | −0,27 |
| cadencia auténtica | +0,21 |
| bajo que repite | +0,21 |
| ámbito | −0,20 |
| rearmonización | −0,18 |

**Por subgrupo** (modelo LOO):

| Subgrupo | Aciertos |
|---|---:|
| Lentos | 12/13 |
| Moderados | 6/6 |
| Rápidos | 11/11 |
| Piano | 21/22 |
| Cuarteto | 7/7 |
| La obra reconocida | 15/15 |
| La obra no reconocida | 14/15 |

### 3.4 Un control que cambia una lectura

La disonancia de la melodía contra el acorde (H12, y su peso en el modelo) **depende del estimador**
(`control_acordes.py`):

| Acordes estimados con | Notas del acorde, M > P / M < P | Disonancia en el pulso, M > P / M < P |
|---|---:|---:|
| solo el acompañamiento (lo de arriba) | 5 / 24 | 25 / 4 |
| toda la textura, melodía incluida | 10 / 14 | 18 / 9 |
| un acorde por compás, toda la textura | 16 / 12 | 12 / 13 |

Sin acordes, la proporción del tiempo en que el acompañamiento hace sonar la misma clase de altura que la
melodía es 0,42 en el maestro y 0,51 en el pastiche (20 de 30).

**Lectura honesta.** No está demostrado que el maestro «deje disonar» la melodía. Lo que sí está es que el
pastiche **apoya cada nota de la melodía en el acompañamiento** (la dobla o la incluye en el acorde) más a
menudo, y que el acompañamiento del maestro va más a su aire: tiene notas de paso y no sigue nota a nota a la
melodía.

Por eso el resultado central se apoya en los rasgos que no usan el estimador (30 de 30).

## 4. Causa frente a síntoma: lesiones (`lesiones.py`)

Cada lesión cambia una sola cosa del acompañamiento de los 30 maestros y deja la melodía. Se puntúa con el
modelo que no vio ese par. La caída se mide en unidades de la distancia típica maestro–pastiche (la
mediana, 3,3 puntos): 1 quiere decir que la lesión deja al maestro a la altura del pastiche.

| Lesión | Aplicable | Caída mediana | Bajan | Lo que más baja |
|---|---:|---:|---:|---|
| L1 un acorde por compás | 27 | −0,05 | 10/27 | — (sube un poco) |
| L2 quitar la rearmonización | 17 | −0,05 | 7/17 | — |
| L3 bajo en fundamental | 29 | **+0,11** | 23/29 | inversiones, bajo por grados, cromatismo |
| L4 ataques a la vez que la melodía | 30 | −0,07 | 10/30 | φ (sube), pero pesa poco |
| L5 variar el acompañamiento repetido (control) | 22 | **+0,19** | 17/22 | repetición del acompañamiento |
| L6 limpiar las notas de paso (control) | 28 | **+0,13** | 28/28 | notas del acorde, cromatismo |
| L3 + L5 + L6 | 30 | **+0,38** | 29/30 | |
| todas (L1–L6) | 30 | +0,28 | 21/30 | |

**En los 8 de detalle** (caída sobre la distancia típica):

| Par | Obra | L1 | L3 | L4 | L5 | L6 | L3+L5+L6 |
|---|---|---:|---:|---:|---:|---:|---:|
| AC27 | Haydn, op. 76 n.º 3, II | −0,08 | −0,11 | +0,05 | +0,56 | +0,37 | +0,85 |
| AC03 | Mozart, K. 545, II | +2,45 | +2,52 | +2,32 | +0,47 | +0,05 | +3,01 |
| AC29 | Schubert, D. 899 n.º 3 | −0,27 | −0,02 | −0,02 | +0,22 | +0,08 | +0,25 |
| AC10 | Chopin, op. 27 n.º 2 | −0,05 | +0,13 | −0,15 | — | +0,68 | +0,81 |
| AC14 | Beethoven, op. 18 n.º 4, I | −0,43 | +0,17 | −0,69 | — | +0,11 | +0,28 |
| AC21 | Schumann, op. 68 n.º 16 | −0,08 | +0,08 | +0,07 | +0,25 | +0,07 | +0,21 |
| AC26 | Chaikovski, op. 59 | +0,03 | +0,19 | −0,41 | +0,54 | +0,13 | +0,75 |
| AC20 | Beethoven, op. 13, II | −0,05 | +0,04 | +0,14 | — | +0,12 | +0,14 |

(«—» = no aplicable: no hay repeticiones literales).

En K. 545 cualquier lesión rompe la repetición literal del bajo de Alberti, y por eso todas bajan mucho. Es
el mismo rasgo visto por otro lado.

**Qué es causa (para el modelo).**
1. **La repetición literal del acompañamiento.** Variarla con la misma armonía y el mismo ritmo, invirtiendo
   el orden de las alturas, ya baja al maestro: es la lesión sola que más baja (19 % de la distancia, 47 % en
   los 8 de detalle).
2. **El bajo que no está en fundamental** (pedal, nota común, inversión).
3. **Las notas de paso del acompañamiento.**

Ninguna lesión llega sola a un 25 % de la distancia, y las tres juntas al 38 %. **El resto está en el
registro** (el bajo cerca) **y en elegir acordes que no contengan la nota de la melodía**. Ninguna lesión toca
eso, porque se conservan los acordes del maestro.

**Qué es síntoma o nada.**
- El ritmo armónico lento (L1) no es lo que hace maestro a un acompañamiento: igualarlo a un acorde por
  compás no lo acerca al pastiche.
- Quitar la rearmonización (L2) tampoco. Ni siquiera la complementariedad (L4).
- Son rasgos que en los pares apenas separan (H1, H3 al revés, H9).

**¿Se ve al leer?** Sí, en L3 y L5; casi no, en L1.
- **L3, K. 545, c. 3 y 5.** El pedal de sol bajo do/sol se convierte en do en el bajo, y el re7/la del c. 5
  pierde el la–do del bajo. Es una lectura «de manual», más plana.
- **L5, Haydn, c. 5–7.** La vuelta del tema ya no es la de los c. 1–3: aparecen do♯dim7 y sol maj7 donde
  estaba la misma armonía. Se lee como «variación», justo lo que el LLM tiende a hacer.
- **L1.** Cambia pocas notas (las del acorde secundario de cada compás) y apenas se nota en texto.

`python -I docs/investigacion/discriminador-armonia-capas/lesiones.py --ver AC03 L3 1 6`

## 5. Patrones: «lo correcto haría X; el maestro hace Y»

Los ejemplos salen de `python -I docs/investigacion/discriminador-armonia-capas/ejemplos.py ACnn a b [--notas]`.
Los compases son los del fragmento; `*` marca una nota de la melodía fuera del acorde estimado.

1. **Repetir el acompañamiento cuando repite la melodía.**
   - Lo correcto: a la vuelta de la frase, otra armonía o el mismo acorde en otra inversión, para «no
     repetirse».
   - El maestro: la misma armonía, el mismo bajo y la misma figura.
   - Ejemplos:
     - Schubert, D. 899 n.º 3, c. 5 = c. 1: fa♯ con el bajo fa♯2 repetido. El pastiche (AC29) pone fa♯/la♯ y
       re♯m;
     - Haydn, op. 76 n.º 3, c. 5–8 = c. 1–4, nota por nota. El pastiche (AC27) cambia el bajo del c. 5
       (sol/si);
     - Mozart, K. 545, c. 4 = c. 2, el mismo Alberti. El pastiche mete sol, si m y la m en el c. 4.
   - Es el mismo principio que el de la superficie («repetir cuando la armonía se repite»), visto desde el
     acompañamiento.
2. **El bajo que se queda.**
   - Lo correcto: cada acorde con su bajo y una línea que camina por las inversiones (sol7/si → do m).
   - El maestro: un pedal o una nota repetida sobre la que cambia la armonía.
   - Ejemplos:
     - Beethoven, op. 18 n.º 4, I, c. 1–4: do3 en corcheas repetidas bajo i–iv6/4–V7–iv6/4. El pastiche
       (AC14): si2–fa3–sol3 | la♭2 | sol2, un bajo distinto en cada pulso;
     - K. 545, II, c. 3: sol en el bajo bajo do/sol y sol–do♯–la♯ (dim7 de paso sobre el pedal). El pastiche:
       do/mi–re/fa♯.
3. **Notas de paso en el acompañamiento.**
   - Lo correcto: el acompañamiento solo con notas del acorde (el 99,3 % del tiempo).
   - El maestro: el 4–5 % del tiempo fuera del acorde, a menudo cromático; voces interiores que se mueven
     por grados (Haydn: el do♯3 de paso del c. 3).
4. **No doblar la melodía en el acompañamiento.**
   - Lo correcto: un acorde que contiene la nota de la melodía en cada ataque, a menudo doblándola.
   - El maestro dobla menos (0,19 frente a 0,32) y deja que la melodía vaya por su cuenta contra el
     acompañamiento.
5. **Una textura compacta.**
   - Lo correcto: el bajo abajo del todo (mi2, si1) y el relleno a una 10.ª o más.
   - El maestro: el bajo a unos 8 semitonos de la voz siguiente, a menudo en el registro medio.
   - Ejemplo: Schumann, op. 68 n.º 16, c. 1–4. En el c. 1 la melodía suena sola; después, una sola línea en
     sol4–mi4 bajo ella. El pastiche (AC21) pone un arpegio de mano izquierda desde mi2 en todos los compases.
6. **Lo que no los distingue:**
   - el vocabulario (I–IV–V, dominantes secundarias);
   - las cadencias;
   - el movimiento contrario;
   - la complementariedad rítmica.

   El pastiche no es «pobre» de armonía. Es correcto, y usa tantas dominantes secundarias como el maestro.

**Respuesta a la pregunta abierta de la visión de conjunto (§6): sí hay economía en la armonía.** Pero no está
en el ritmo armónico, sino en el bajo (que se queda) y en la repetición (que no se varía).

## 6. Nuestras obras

El modelo de pares se entrenó con los 30 pares. La puntuación de cada obra es la media de sus fragmentos.
- **Con todos los rasgos**: la mediana de los maestros que el modelo no vio es −9,2, y la de los pastiches
  (LOO), −12,4.
- **Sin registro**, que es más justo para cuerda y piano porque el corpus es sobre todo de piano solo: −8,8 y
  −11,3.

| Obra | Todos | Maestros debajo | Pastiches debajo | Sin registro | Maestros debajo | Pastiches debajo |
|---|---:|---:|---:|---:|---:|---:|
| Arioso en re | −9,5 | 46 % | 97 % | −8,8 | 52 % | 97 % |
| Romanza en sol | −10,3 | 23 % | 93 % | −8,5 | 56 % | 97 % |
| Rondó brillante | −11,1 | 12 % | 83 % | −9,3 | 33 % | 97 % |
| Largo en do | −11,4 | 9 % | 77 % | −10,1 | 17 % | 80 % |
| Csárdás | −11,5 | 7 % | 77 % | −9,9 | 20 % | 87 % |
| Humoresque | −11,8 | 5 % | 70 % | −9,5 | 25 % | 93 % |
| Primera luz | −11,9 | 4 % | 60 % | −9,5 | 23 % | 93 % |
| En vela | −12,5 | 3 % | 47 % | −9,7 | 21 % | 90 % |
| El camino alto | −12,6 | 3 % | 47 % | −10,9 | 6 % | 63 % |
| Tarantela | −12,8 | 2 % | 37 % | −10,6 | 11 % | 77 % |

Frente a los 21 maestros de solista y piano, con todos los rasgos, el Arioso queda por encima del 71 %; la
Romanza, del 43 %; el Rondó, del 29 %; y las demás, del 5–19 %.

**Dónde se parecen al pastiche** (medianas):

| Rasgo | Nuestras | Maestros | Pastiches |
|---|---:|---:|---:|
| el acompañamiento se repite con la melodía | 0,00 (6 obras de 8 con repeticiones) | 0,50 | 0,00 |
| rearmonización de la melodía repetida | 1,00 en 6 obras | 0,24 | 0,64 |
| notas del acorde del acompañamiento | 0,96–0,999 | 0,947 | 0,993 |
| espacio sobre el bajo (semitonos) | 10,6–22,7 | 9,0 | 13,2 |
| distancia bajo–melodía (semitonos) | 18–36 | 19,4 | 25,2 |

**Dónde se parecen al maestro**:
- el bajo que repite (0,20–0,57 frente a 0,32);
- los pedales (0–38 % del tiempo, mediana 0,09; la de los maestros es 0);
- las inversiones y el cromatismo del acompañamiento en el Rondó y la Romanza.

**Sin concordancia con el oído.** Con los seis veredictos del usuario que se pueden comparar (los mismos de la
superficie, §5), el orden coincide en 4 de 6 con todos los rasgos y en 3 de 6 sin registro. Es lo que daría el
azar.

Una advertencia sobre el género: los 22 maestros de solista y piano (sonatas de Händel, Bach, Mozart y
Beethoven) tienen una mediana de 0,00 en «acompañamiento repetido» y de 0,50 en rearmonización. El
diálogo entre los dos instrumentos hace que el maestro de este género también varíe la repetición. **El rasgo de
más peso es de piano solo y de cuarteto**, y en nuestra plantilla hay que leerlo con cuidado (§8).

## 7. Propuestas

**Avisos del analizador** (como avisos, nunca como errores). Umbrales provisionales, del p10–p25 de los 168
maestros:

| Medida | Avisa si | Nuestras |
|---|---|---|
| la melodía repite un compás y el acompañamiento no lo repite nunca | proporción = 0 con 2 repeticiones o más (piano solo o cuarteto) | 0,00 |
| rearmonización de la melodía repetida | > 0,6 | 1,00 |
| notas del acorde del acompañamiento | > 0,985 | 0,96–0,999 |
| espacio entre el bajo y la voz siguiente | > 13 semitonos | 10,6–22,7 |
| el bajo cambia de nota en cada pulso | repetición de pulso a pulso < 0,15 | ya bien |

Cada aviso señala el compás: el que repite la melodía de otro con un acompañamiento distinto, o el pulso
con el bajo aislado a más de una 10.ª.

**Guía para el compositor** (F5–F6, «acompañamiento»):
- **Cuando la melodía repite una frase, la primera opción es repetir el acompañamiento tal cual:** la misma
  armonía, el mismo bajo y la misma figura. La rearmonización se gana; no es la forma por defecto.
- **Que el bajo se quede.** Pedal, nota común o bajo repetido mientras la armonía cambia encima, mejor que un
  bajo distinto en cada acorde.
- **Que el acompañamiento tenga vida propia.** Notas de paso y bordaduras en las voces interiores, alguna
  cromática. No hace falta tocar la nota de la melodía en cada ataque.
- **Una textura compacta.** Que el bajo no quede a más de una 10.ª de la voz siguiente; mejor el registro
  medio que el bajo profundo con un relleno lejano.

Lo que **no** hace falta: el ritmo armónico más lento por sistema, la complementariedad rítmica forzada o
más o menos dominantes secundarias. Nada de eso separa.

**Cómo comprobarlo sin trampa**:
- pastiches nuevos de otros originales, no estos 30;
- un kit a ciegas de dos versiones de una misma obra nuestra, la actual y otra reacompañada con la guía, con
  la misma melodía. Así se aísla el efecto del acompañamiento, igual que aquí.

## 8. Limitaciones

- **Quién escribe.** Pastiches, compositor y obras nuestras son del mismo modelo. Lo aprendido es
  «acompañamiento de LLM» frente a «de maestro»; no se ha probado con armonizaciones humanas correctas, como
  las de un estudiante o un compositor menor.
- **El estimador de acordes.** Los rasgos de disonancia de la melodía dependen de él (§3.4); el resultado
  central no.
- **El reparto del corpus.**
  - 22 de los 30 pares son de piano solo.
  - En solista y piano solo hay un par (Händel), y en ese género el maestro también varía la repetición (§6).
  - El objetivo del proyecto es cuerda y piano, y para ese género el modelo es el menos fiable.
- **El registro puede ser en parte de plantilla.** El compositor escribió el bajo en un pentagrama aparte,
  y en el piano solo eso pudo animarle a ponerlo más grave. Sin el registro, el modelo sigue en 28 o 29 de 30.
- **El tamaño.** 30 pares: los rasgos con 21–27 en la misma dirección son fiables; los de 15–19, no.
- **El reconocimiento.**
  - 15 compositores reconocieron la obra.
  - No copiaron el bajo (§1), y el modelo acierta igual con ellas.
  - Pero saber qué obra es pudo empujarles a «hacerlo distinto» del original. Si es así, sería un sesgo
    hacia la variación, y quizá exagere la rearmonización en esos 15.

## 9. Preguntas abiertas

1. ¿El rasgo de más peso es «de maestro» o «de piano solo y cuarteto»? En las sonatas de solista y piano, el
   maestro varía la repetición, porque el diálogo reparte la frase. Haría falta un par de 10–15 pastiches de
   la cámara romántica que nos importa (Fauré, Elgar, Kreisler, Popper, de OpenScore).
2. ¿Cuánto del registro compacto es oído y cuánto es la mano del pianista? Lo de la mano (una 10.ª) se puede
   separar: por ejemplo, con cuartetos, donde no hay manos, la diferencia sigue (7 de 7 aciertos), pero se
   puede medir aparte.
3. ¿Elegir acordes que no contengan la nota de la melodía es una decisión del maestro o un efecto de las
   voces interiores que se mueven? Hace falta una lesión que cambie el acorde para que contenga la melodía,
   sin tocar la textura.
4. ¿La repetición literal del acompañamiento se oye como «economía» o como «pobreza»? Es lo que el juez LLM
   llama «calco». Solo el oído del usuario lo decide: un kit A/B con la misma obra, repitiendo o variando.
5. ¿Por qué no separa la complementariedad? Quizá porque el pastiche también la hace, al ser una regla de
   manual («mueve el acompañamiento cuando la melodía sostiene»). Si es así, lo que es de manual no
   distingue; lo que distingue es lo que el manual no dice: repetir, quedarse y la nota de paso.
6. ¿El modelo de armonía y el de superficie miden lo mismo (la novedad en cada paso) a dos escalas? Se puede
   probar con un evaluador compuesto: si sus puntuaciones en nuestras obras correlacionan, es un solo eje.
7. Nuestras obras no se ordenan como las oye el usuario. ¿Es que el acompañamiento pesa poco en su juicio, o
   que el modelo, entrenado sobre todo con piano solo, no sirve para cuerda y piano?

## Reproducir

```powershell
python -I docs/investigacion/discriminador-armonia-capas/preparar.py --revisar        # candidatos
python -I docs/investigacion/discriminador-armonia-capas/preparar.py                  # planes y plantillas (no pisa los .ly)
python -I docs/investigacion/discriminador-armonia-capas/comprobar.py AC01 --original # melodía idéntica y compases
python -I docs/investigacion/discriminador-armonia-capas/copia.py                     # → datos/copia.json
python -I docs/investigacion/discriminador-armonia-capas/rasgos.py                    # → datos/rasgos.json (~3 min)
python -I docs/investigacion/discriminador-armonia-capas/modelo.py                    # → datos/resultados.json, modelo-pares.json
python -I docs/investigacion/discriminador-armonia-capas/robustez.py                  # → datos/robustez.json
python -I docs/investigacion/discriminador-armonia-capas/control_acordes.py [--apoyo] # → datos/control_acordes.json
python -I docs/investigacion/discriminador-armonia-capas/lesiones.py                  # → datos/lesiones.json
python -I docs/investigacion/discriminador-armonia-capas/lesiones.py --ver AC27 L5 1 8
python -I docs/investigacion/discriminador-armonia-capas/ejemplos.py AC29 1 6 --notas
```

| Fichero | Qué es |
|---|---|
| `hipotesis.md` | las hipótesis, registradas antes de medir |
| `comun.py` | copia sin cambios del de la superficie (acordes estimados, fragmentos, ortografía) |
| `capas.py` | carga por capas: melodía con sostenido, acompañamiento y bajo; el inicio de compás corregido |
| `preparar.py` | selección, melodía en LilyPond, plan y plantilla de cada pastiche |
| `pastiches/ACnn/` | `plan.md` y `ACnn-plantilla.ly` (lo que vio el compositor) y `ACnn.ly` (su trabajo) |
| `datos/clave.json` | qué original hay detrás de cada ACnn |
| `datos/reconocimiento.json` | si el compositor reconoció la obra |
| `comprobar.py`, `copia.py` | melodía idéntica y compases; 5-gramas del bajo |
| `rasgos.py`, `modelo.py`, `robustez.py`, `control_acordes.py`, `lesiones.py`, `ejemplos.py` | medida, aprendizaje, controles, lesiones y ejemplos |
| `nuestras/` | copia de la versión de git de cada obra |
| `salida/` | eventos compilados de los pastiches y de las obras |
