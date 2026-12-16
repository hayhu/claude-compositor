# Detector de esquemas de frase: ¿nuestra sintaxis se parece a la de los maestros? (H9, 14-12-2026)

Los jueces expertos detectan nuestras imitaciones por tres cosas: «el bajo no conduce», «cifrado
realizado» y «frases cuadradas». La idea era medirlas con los esquemas galantes y de partimento del
catálogo (`references/esquemas-de-frase.md`, §5.2). Para eso se construyó un detector, que encuentra
en la partitura la Romanesca, el Prinner, el Fonte, las cadencias, etc. Con él se midieron las 21 obras
reales y nuestras 6 obras (más 13 versiones).

**Resultado: negativo.** El detector funciona razonablemente. En la revisión a mano acierta en la
mayoría de los casos, y encuentra el 75 % de los ejemplos comprobados del repertorio. Pero ninguna de
sus medidas separa nuestras obras de las reales:
- la cobertura de esquemas;
- los esquemas por cada 8 compases;
- el bajo por grado conjunto;
- la cuadratura.

Solo hay una tendencia: nuestras obras románticas cierran con cadencias de manual más a menudo que
Dvořák y Fauré. Ni siquiera eso cumple el criterio, y está contaminado por un fallo conocido del
detector (§6). **No se propone ningún aviso para el analizador.**

```
python -m herramientas.esquemas detectar <obra.ly | manifiesto.toml> [--notas]
python -m herramientas.esquemas perfil   <obra.ly | manifiesto.toml> [--azar 10]
python -m herramientas.esquemas calibrar [--azar 10] [--salida tabla.md]
python -m herramientas.pruebas.test_esquemas
```

## 1. Método

**Reducción.** La pieza se lee como en `perfil_estilo.py`:
- la melodía es la nota más aguda de sus pentagramas, y el bajo, la más grave de los suyos;
- el corpus da los pentagramas en `corpus.toml`, y nuestras obras, en `[estilo]` del plan;
- si el pentagrama del bajo calla, se toma la nota más grave del resto, y si calla la melodía, la más aguda.

Así, el ritornello de Händel o el Verano de Vivaldi, cuyo chelo calla, no quedan vacíos.

**Pulsos y niveles.** Se miden tres niveles a la vez:
- **estructural:** medio compás en 4/4, y un compás en 3/4 y 6/8;
- **pulso:** la negra;
- **lento:** el doble del estructural.

En cada pulso se toman tres cosas:
- **el bajo:** la nota que suena; si en la 1.ª mitad del pulso salta más de un tono hacia abajo
  (arpegio, octava), se toma la grave;
- **la voz superior:** si disuena con el bajo (2.ª, 4.ª, 7.ª; el tritono no) y resuelve por grado en la
  1.ª mitad del pulso, cuenta la resolución, como en `esqueleto.py fidelidad`;
- **las voces interiores y la sonoridad:** las clases de altura del acompañamiento en la 1.ª mitad del pulso.

Los pulsos seguidos con el mismo bajo forman un evento: el V de una *cadenza composta* dura 2
unidades, y el de una *doppia*, 4 o más.

En el nivel lento, un pulso solo vale si el bajo se mantiene (o va a su 5.ª) en su 2.ª mitad. Sin este
filtro, tomar una nota de cada dos convertía cualquier bajo por saltos en uno por grados: la prueba
negativa daba un lamento cromático en 2 de cada 200 bajos aleatorios.

**Tono local.** Krumhansl-Kessler en el compás y sus vecinos, solo entre el tono principal y sus seis
tonos vecinos. Cada esquema se prueba en los tonos locales de sus compases y en el principal, y se
queda el mejor. Fonte, Monte, lamento y quintas se buscan por transporte, sin tono.

**Esquemas** (grados del catálogo, §1.1 y §2):

| Esquema | Bajo | Melodía (alternativas) | Otras condiciones |
|---|---|---|---|
| Romanesca | 1–7–6–3 | 1–5–1–1 · 3–2–1–5 | sonoridad 5/3–6/3–5/3–6/3, métrica F d F d |
| Romanesca por grados | 1–7–6–5 | 3–2–1–7 · 5–5–3–2 | ídem |
| Romanesca con saltos | 1–5–6–3 | 3–2–1–7 · 1–7–6–5 | todo 5/3 |
| Prinner | 4–3–2–1 · 4–3–2–5–1 | 6–5–4–3 · 6–5–4–2–3 | 5/3–6/3–6/3–5/3 |
| Do-Re-Mi | 1–7–1 · 1–5–1 | 1–2–3 | |
| Meyer, Jupiter, Pastorella, Aprile, Sol-Fa-Mi | 1–2–7–1 · 1–2–5–1 | 1–7–4–3 · 1–2–4–3 · 3–2–4–3 · 1–7–2–1 · 5–4–4–3 | |
| Fenaroli | 7–1–2–3 | 4–3–7–1 · 2–3–7–1 | |
| Converging cadence | 3–4–♯4–5 · 4–♯4–5 | 3–2–1–7 · 2–1–7 · 4–3–2 | |
| Cadenza semplice / composta / doppia | 4, 2, 6 o 3 → 5 → 1 | 2̂, 7̂ o 4̂ sobre el V; 1̂ o 3̂ a la llegada | el V dura 1 / 2–3 / ≥ 4 unidades; llegada en parte fuerte, sin 6/3, con la voz superior a tiempo; nunca en el nivel lento |
| Passo indietro, Comma | 4–3 · 7–1 | 7–1 · 4–3 | «breves»: se detectan, no cuentan en la cobertura |
| Fonte | (x, x+1) … (x−2, x−1) | 4̂ local sobre 7̂ → 3̂ | dominante (tritono o V6) en el 1.º de cada par; se admite una nota intercalada (5–7–1) |
| Monte | (x, x+1), (x+2, x+3)… | ídem | 2 o más peldaños |
| Ponte | 5̂ tenido ≥ 2 compases | notas del V7 | sonoridad de V |
| Quiescenza | 1̂ tenido | ♭7–6–♮7–1 o 5–6–7–1 en ≤ 2 compases | notas de corchea o más largas; no en el nivel lento |
| Indugio | 4̂ tenido ≥ 1 compás → (♯4) → 5̂ | 2, 4, 6, 1 → 7, 2 | sin ♯4̂, hacen falta 2 compases de 4̂ |
| Regla de la octava | ≥ 5 grados seguidos en una dirección | — | sonoridades de la tabla §2.1 en ≥ 64 % de los eventos; no vale el unísono |
| Lamento (cromático) | 1̂ → 5̂ en menor, por grados (5–6 notas: cromático) | — | no vale el unísono |
| Quintas descendentes | ≥ 3 movimientos seguidos de 5.ª abajo | — | acordes en estado fundamental |

**Tolerancias y puntuación** (§5.2 del catálogo):

Confianza = 0,45 · bajo + 0,35 · melodía + 0,10 · métrica + 0,10 · sonoridad. Si el esquema no pide
una de las dos últimas, su peso se reparte. Umbral de detección: 0,8.

- **Bajo:** todos los eventos. En esquemas de 4 o más eventos se tolera un fallo interior, pero nunca
  el primero ni el último.
- **Melodía:** media ≥ 75 %. Cada evento puntúa así:
  - 1,0: voz superior en el pulso;
  - 0,85: otra nota del evento;
  - 0,7: una voz interior, en un evento como mucho.

  Además, la mitad de los eventos tienen que estar en la voz superior y a tiempo.
- **Métrica:** en los niveles de compás o más lentos, el hipermetro no se conoce: se toma la paridad
  de compases que mejor encaje.
- **Duración:** sin contar las cadencias, ningún evento dura más del triple que otro.
- **Unísono:** no hay esquema si más de la mitad de los eventos están al unísono o en octavas.

Las detecciones se eligen de mayor a menor confianza, en dos capas:
- las **cláusulas** (cadencias, Comma, Passo indietro), que pueden solapar el final de un esquema,
  como el Prinner que acaba en cadencia;
- los demás esquemas.

En cada capa se descarta lo que solapa más de la mitad del más corto.

**Medidas del perfil:**
- **cobertura:** % de compases con al menos la mitad dentro de algún esquema (sin breves);
- **azar:** la misma cobertura con los pulsos barajados (bajo, melodía y sonoridad juntos), media de 10
  barajados. Es el suelo de coincidencias;
- **esquemas / 8 c.**;
- **bajo por grado:** % de movimientos del bajo por 2.ª entre pulsos estructurales, por clase de
  altura (el salto de octava no es movimiento). También se da el % por 4.ª o 5.ª;
- **cadencias / 8 c.**;
- **cuadratura:** % de distancias de 4 u 8 compases exactos entre cadencias seguidas;
- **cadena típica:** el par de esquemas seguidos más frecuente;
- **inventario.**

**Pruebas sintéticas** (`herramientas/pruebas/test_esquemas.py`, do mayor, un evento por blanca). Se
detectan, en su compás:
- la Romanesca, el Prinner (también en menor) y el Fonte;
- el Monte, la cadencia compuesta y la regla de la octava al subir.

Además:
- el Prinner da los grados 4–3–2–1 y 6–5–4–3;
- su bajo con otra melodía no se toma por un Prinner;
- 20 bajos por saltos aleatorios no dan ningún esquema.

Con 500 bajos aleatorios salen 5 cadencias falsas en 8000 eventos: 2–5–1 y 3–5–1 son saltos, y a
veces la melodía al azar encaja.

## 2. Comprobación con los ejemplos comprobados del catálogo

En el repositorio no están ni la Suite BWV 1007 ni el Canon de Pachelbel: de este solo hay una melodía,
sin bajo, en `repertorio/temas/`. Sí están tres modelos con análisis del proyecto:
- el Arioso de Bach;
- el Largo RV 356 de Vivaldi, en el original y en el arreglo de Nachéz;
- la op. 75 n.º 1 de Dvořák, citada en el §4.3.

| Obra y compases | Qué dice el análisis | Detector |
|---|---|---|
| Arioso, cc. 1–2 | Romanesca por grados (sol–fa♯–mi–re, esqueleto 3–2–(4)–3) | ✓ «Romanesca (grados)», c. 1, 0,92; melodía 3–2–1–4 |
| Arioso, c. 3.2 | cadencia imperfecta sobre 3̂ | ✓ Cadenza semplice, llega al c. 3 (6–5–1, la melodía en 3̂) |
| Arioso, cc. 4–5 | secuencia con V7 en 1.ª inversión cada compás (7–1 local) | ✗ (los dos 7–1 están en el mismo tono: no es un Fonte, y no hay plantilla para esto) |
| Arioso, c. 7 | cadencia auténtica en V | ✓ Cadenza semplice en re, cc. 6.3–7 |
| Arioso, c. 11 | cadencia de la parte B (el modelo la sitúa en vi; el bajo fa–mi–la la hace en la menor) | ✓ Cadenza semplice, «la m», cc. 10–11 |
| Arioso, cc. 11–13 | quintas D7–G7–C | ✗ (el bajo va en inversiones, fa♯–sol–mi–do, y son solo dos quintas) |
| Arioso, c. 15 | semicadencia con 4–3 y 6–5 | ✗ la lee como «Cadenza composta» hacia la reprise (error) |
| Arioso, c. 15.3 | vuelve la frase 1 | ✓ «Romanesca (grados)», c. 15.3 |
| Arioso, cc. 18–20 | rota → V7/V → V → I | ✓ cadencia final (cc. 19.3–20); la rota no se busca |
| RV 356, cc. 1–2 | bordadura sobre i y V | ✓ Do-Re-Mi (1–5–1 / 1–2–♭3) |
| RV 356, cc. 3–5 | lamento cromático re–do♯–do–si–si♭–la | ✓ Lamento cromático, cc. 2.3–6, 1,00 |
| RV 356, c. 6 | fórmula de cadencia | ✓ Cadenza semplice (♭6–5–1) |
| RV 356, cc. 8–11 | Monte de 4 peldaños | ✓ en parte: Monte de 2 peldaños, cc. 8.4–10 |
| RV 356, c. 12 | la misma fórmula | ✓ Cadenza composta |
| RV 356, c. 14 | la fórmula tras la napolitana | ✗ (el bajo calla en el c. 13) |
| op. 75 n.º 1, cc. 1–6 | el bajo baja por grados, un compás por nota (si♭–la–sol–fa–mi♭–re) | ✓ como «regla de la octava (baja)»; también en cc. 9, 17 y 25 |

**12 de 16 (75 %).** Fallan:
- los acordes en inversión: las quintas del Arioso;
- las secuencias que no cambian de tono;
- la semicadencia, que el detector confunde con una cadencia;
- los compases en que el bajo calla.

## 3. Revisión a mano: precisión

Se leyeron las notas de cada detección, con `detectar --notas` y el `.ly` cuando hizo falta. La
revisión la hizo quien construyó el detector, así que el sesgo es optimista. Hubo dos pasadas.

**1.ª pasada:** una de cada cinco detecciones del corpus (30), antes de los últimos ajustes.
- 17 aciertos (57 %), 8 dudosos (27 %) y 5 errores (17 %).
- De los 5 errores se corrigieron 4. Ahora:
  - un unísono no cuenta como sonoridad: la escala del RV 549 salía dos veces como regla de la octava;
  - una cadencia no llega a un 6/3 (Brandeburgo n.º 1, c. 19);
  - la Quiescenza se busca en notas largas dentro de 2 compases: salía en la op. 75 n.º 3, sobre un
    arpegio de tónica.
- También se quitaron 3 dudosos: dos Indugios de un solo compás y una Quiescenza del nivel lento.

**2.ª pasada:** 20 detecciones al azar (semilla 2026) con el detector final: 12 esquemas y 8 cadencias.
- 18 aciertos, 1 dudoso y 1 error.
- Las 8 cadencias, bien.

**Estimación:**

| Tipo de esquema | Precisión aproximada | Casos revisados |
|---|---|---|
| Cadencias | ~90 % | |
| Movimientos del bajo y secuencias (lamento, quintas, Fonte, Monte, Ponte) | ~80 % | |
| Esquemas galantes con melodía (Romanesca, Prinner, Do-Re-Mi) | la mitad seguros | unos 10: 5 seguros, 4 dudosos y 1 error |

**Exhaustividad:** el 75 % de los ejemplos comprobados (§2). En la op. 75 n.º 1, el detector encuentra
4 de unas 8 cadencias. Se le escapan estas:
- las que llegan con 5̂ arriba (cc. 16 y 32);
- las que resuelven tarde, con retardo sobre la llegada (cc. 52 y 60).

**5 aciertos:**
1. **Bach, *Air* BWV 1068, cc. 3.3–5: Fonte.** Bajo re♯–mi | do♯–re, melodía la–sol | sol–fa♯: 4–3
   en mi menor y 4–3 en re mayor.
2. **Bach, *Arioso*, cc. 1–2 (y 15.3): Romanesca por grados.** Bajo sol–fa♯–mi–re bajo si–la–sol–(do),
   con 5/3 y 6/3 alternos.
3. **Vivaldi, RV 356, cc. 3–5: lamento cromático** re–do♯–do–si–si♭–la. Y en los cc. 8.4–10, un Monte:
   fa♯–sol (V6 de iv → iv) | sol♯–la (V6 de V → V).
4. **Vivaldi, RV 578, cc. 22–28: quintas descendentes** la–re–sol–do–fa–si♭, cada acorde en estado
   fundamental.
5. **Vivaldi, *Verano*, Adagio, cc. 11–12: Indugio.** 4̂ (do) un compás entero bajo mi♭–do–sol, ♯4̂
   (do♯) y 5̂ (re).

**5 dudosos:**
1. **Händel, «Cara sposa», cc. 5–7, 25–27 y 58–60: «Monte».** Bajo do♯–re | re♯–mi en mi menor:
   V6/♭VII → ♭VII → V6 → i. Tiene la forma de un Monte de dos peldaños, pero no la función galante
   (IV → V).
2. **Bach, *Arioso*, cc. 14.4–15.3: «Cadenza composta».** El bajo mi–re–sol llega al I, pero es la
   semicadencia del c. 15, y la reprise empieza sobre el I.
3. **Bach, *Air*, cc. 9.3–10: Prinner en si menor.** El bajo mi–re–do♯–si está bien, pero en la
   melodía (sol–fa♯–la♯–re) el 3.er evento es la♯, no el 4̂ (mi).
4. **Dvořák, Sinfonía n.º 9, Largo, cc. 10–15: «Indugio».** El IV (sol♭) se sostiene cinco compases
   antes del V. Es una demora en la subdominante, sin el 6/5 ni el ♯4̂ del Indugio galante.
5. **Dvořák, op. 75 n.º 1, cc. 9–13: «regla de la octava (baja)».** El bajo por grados es el del
   catálogo, pero:
   - las sonoridades son 6/3 paralelas, no las de la regla;
   - el tono local sale sol menor, y los grados (♭3–2–1–♭7–♭6) quedan en el tono equivocado: en si♭
     mayor serían 1–7–6–5–4.

**Error que queda:** Brandeburgo n.º 1, Adagio, cc. 1–8, «Romanesca» la–sol–re–do. Se aprovecha el
fallo tolerado del bajo: re en lugar de fa.

## 4. Calibración: el corpus frente a nuestras obras

`python -m herramientas.esquemas calibrar --azar 10`. Obras nuestras en negrita; las versiones `-vN`
son las que tienen `plan-vN.toml`. Entre paréntesis, tras la cuadratura, el número de distancias entre
cadencias en que se basa.

| Pieza | comp. | cobertura % | azar % | esquemas / 8 c. | bajo por grado % | bajo 4.ª/5.ª % | cadencias / 8 c. | cuadratura % (n) | cadena típica | inventario |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| arioso-bach | 20 | 65 | 15 | 3.6 | 50 | 21 | 2.4 | 40 (5) | Romanesca (grados) → Cadenza semplice (1) | Cadenza semplice 4, Romanesca 2, Cadenza composta 2, Lamento 1 |
| bach-air | 19 | 37 | 5.2 | 1.26 | 24 | 15 | 0 | — (0) | Prinner → Lamento (1) | Fonte 1, Prinner 1, Lamento 1 |
| bach-brandenburgo1-adagio | 39 | 56 | 5.9 | 1.44 | 59 | 28 | 0.41 | — (1) | Lamento → Regla de la octava (sube) (1) | Lamento 2, Cadenza composta 2, Romanesca 1, Regla de la octava 1, Do-Re-Mi 1 |
| handel-cara-sposa | 81 | 53 | 8.1 | 1.48 | 60 | 31 | 0.69 | 0 (6) | Cadenza semplice → Monte (1) | Monte 3, Cadenza composta 3, Cadenza semplice 3, Ponte 2, Prinner 1, Lamento cromático 1, Quintas descendentes 1, Cadenza doppia 1 |
| vivaldi-rv356-largo | 14 | 71 | 14 | 2.86 | 58 | 32 | 1.14 | — (1) | Do-Re-Mi → Lamento cromático (1) | Do-Re-Mi 1, Lamento cromático 1, Cadenza semplice 1, Monte 1, Cadenza composta 1 |
| vivaldi-rv356-nachez | 14 | 71 | 21 | 2.86 | 52 | 29 | 1.14 | — (1) | Do-Re-Mi → Lamento cromático (1) | Do-Re-Mi 1, Lamento cromático 1, Cadenza semplice 1, Monte 1, Cadenza composta 1 |
| vivaldi-invierno-largo | 18 | 78 | 43 | 2.67 | 42 | 58 | 0.89 | — (1) | Do-Re-Mi → Romanesca (grados) (1) | Do-Re-Mi 1, Romanesca 1, Cadenza composta 1, Quintas descendentes 1, Cadenza doppia 1, Ponte 1 |
| vivaldi-rv519-largo | 12 | 17 | 7.5 | 0.67 | 69 | 12 | 0.67 | — (0) | — | Cadenza doppia 1 |
| vivaldi-rv549-largo | 43 | 46 | 3.3 | 1.12 | 45 | 34 | 0.74 | 33 (3) | Cadenza composta → Cadenza semplice (1) | Cadenza semplice 3, Cadenza composta 1, Regla de la octava 1, Indugio 1 |
| vivaldi-rv578-larghetto | 48 | 48 | 8.6 | 1.5 | 23 | 58 | 0.67 | 67 (3) | Do-Re-Mi → Regla de la octava (sube) (1) | Cadenza composta 3, Quintas descendentes 3, Do-Re-Mi 1, Regla de la octava 1, Converging cadence 1 |
| vivaldi-rv310-largo | 32 | 44 | 16 | 1.25 | 33 | 57 | 1 | 0 (3) | Cadenza semplice → Quintas descendentes (1) | Cadenza semplice 3, Quintas descendentes 1, Cadenza composta 1 |
| vivaldi-primavera-largo | 39 | 36 | 8.5 | 0.62 | 21 | 67 | 0.62 | 50 (2) | Cadenza composta → Cadenza composta (1) | Cadenza composta 2, Cadenza semplice 1 |
| vivaldi-verano-adagio | 22 | 32 | 5.5 | 1.09 | 52 | 24 | 0.36 | — (0) | — | Cadenza semplice 1, Indugio 1, Lamento 1 |
| dvorak-op75-1 | 80 | 46 | 7.3 | 1.1 | 63 | 23 | 0.4 | 0 (3) | Regla de la octava (baja) → Cadenza composta (2) | Regla de la octava 4, Cadenza composta 3, Indugio 2, Cadenza semplice 1, Lamento 1 |
| dvorak-op75-2 | 77 | 10 | 8.7 | 0.31 | 16 | 34 | 0.1 | — (0) | Cadenza semplice → Quintas descendentes (1) | Ponte 1, Cadenza semplice 1, Quintas descendentes 1 |
| dvorak-op75-3 | 47 | 4.3 | 14 | 0.17 | 28 | 72 | 0.17 | — (0) | — | Cadenza doppia 1 |
| dvorak-op75-4 | 40 | 32 | 1.5 | 0.8 | 19 | 52 | 0.2 | — (0) | Cadenza composta → Quintas descendentes (1) | Quintas descendentes 2, Cadenza composta 1, Lamento cromático 1 |
| dvorak-op96-lento | 97 | 0 | 5.8 | 0 | 31 | 34 | 0 | — (0) | — | — |
| dvorak-sinf9-largo | 127 | 8.7 | 4.7 | 0.38 | 29 | 30 | 0.25 | 0 (3) | Cadenza semplice → Indugio (1) | Cadenza semplice 3, Indugio 1, Cadenza doppia 1, Romanesca 1 |
| berceuse-faure | 111 | 25 | 8.2 | 0.79 | 32 | 32 | 0.5 | 17 (6) | Cadenza semplice → Lamento (1) | Cadenza semplice 7, Lamento 1, Regla de la octava 1, Do-Re-Mi 1, Quintas descendentes 1 |
| sicilienne-faure | 86 | 31 | 5.9 | 1.3 | 25 | 12 | 0.84 | 0 (8) | Cadenza semplice → Lamento (4) | Cadenza semplice 9, Lamento 5 |
| **arioso-en-re** | 21 | 24 | 7.6 | 1.14 | 26 | 26 | 1.14 | 100 (2) | — | Cadenza composta 1, Cadenza semplice 1, Cadenza doppia 1 |
| **arioso-en-re-v1** | 22 | 54 | 8.2 | 2.55 | 51 | 31 | 1.45 | 0 (2) | Cadenza composta → Cadenza composta (1) | Cadenza composta 2, Cadenza semplice 2, Quintas descendentes 1, Monte 1, Fonte 1 |
| **arioso-en-re-v2** | 21 | 24 | 10 | 1.14 | 40 | 23 | 0.76 | — (1) | Cadenza doppia → Ponte (1) | Cadenza composta 1, Cadenza doppia 1, Ponte 1 |
| **intermezzo-primera-luz** | 70 | 33 | 7 | 0.8 | 52 | 30 | 0.46 | 33 (3) | Cadenza doppia → Ponte (1) | Cadenza doppia 3, Lamento 1, Cadenza composta 1, Ponte 1, Lamento cromático 1 |
| **lamento-camino-alto** | 48 | 40 | 9.2 | 1.33 | 51 | 33 | 1 | 0 (5) | Lamento → Cadenza semplice (2) | Cadenza semplice 5, Lamento 2, Cadenza composta 1 |
| **largo-en-do** | 17 | 94 | 11 | 3.29 | 57 | 36 | 0.94 | — (1) | Lamento → Lamento (1) | Lamento 3, Quintas descendentes 1, Monte 1, Cadenza doppia 1, Cadenza composta 1 |
| **largo-en-do-v4** | 17 | 76 | 11 | 3.76 | 54 | 36 | 1.41 | 0 (2) | Lamento → Cadenza semplice (1) | Lamento 2, Cadenza semplice 2, Quintas descendentes 1, Do-Re-Mi 1, Monte 1, Cadenza composta 1 |
| **largo-en-do-v5** | 17 | 88 | 11 | 2.82 | 54 | 36 | 0.94 | — (1) | Lamento → Lamento (1) | Lamento 2, Quintas descendentes 1, Monte 1, Cadenza doppia 1, Cadenza composta 1 |
| **romanza-en-sol** | 44 | 32 | 12 | 1.45 | 24 | 38 | 1.27 | 25 (4) | Cadenza semplice → Cadenza composta (2) | Cadenza semplice 4, Cadenza composta 2, Ponte 1, Cadenza doppia 1 |
| **romanza-en-sol-v1** | 44 | 27 | 14 | 0.91 | 40 | 34 | 0.55 | 50 (2) | Lamento → Cadenza composta (1) | Cadenza composta 2, Lamento 1, Cadenza semplice 1, Ponte 1 |
| **romanza-en-sol-v3** | 44 | 30 | 10 | 0.91 | 38 | 18 | 0.36 | — (1) | Prinner → Cadenza composta (1) | Prinner 1, Cadenza composta 1, Lamento 1, Cadenza doppia 1, Ponte 1 |
| **romanza-en-sol-v5** | 44 | 18 | 5.9 | 0.91 | 16 | 31 | 0.55 | 0 (2) | Quintas descendentes → Cadenza semplice (1) | Quintas descendentes 1, Cadenza semplice 1, Cadenza composta 1, Ponte 1, Cadenza doppia 1 |
| **romanza-en-sol-v6** | 44 | 34 | 20 | 0.73 | 35 | 52 | 0.36 | — (1) | Cadenza semplice → Do-Re-Mi (1) | Cadenza semplice 1, Do-Re-Mi 1, Cadenza doppia 1, Ponte 1 |
| **romanza-en-sol-v7** | 44 | 41 | 12 | 1.64 | 18 | 41 | 1.45 | 33 (6) | Cadenza semplice → Cadenza composta (2) | Cadenza composta 4, Cadenza semplice 3, Ponte 1, Cadenza doppia 1 |
| **romanza-en-sol-v8** | 44 | 32 | 11 | 1.45 | 24 | 38 | 1.27 | 25 (4) | Cadenza semplice → Cadenza composta (2) | Cadenza semplice 4, Cadenza composta 2, Ponte 1, Cadenza doppia 1 |
| **romanza-en-sol-v9** | 44 | 30 | 11 | 1.27 | 32 | 30 | 1.09 | 25 (4) | Cadenza semplice → Cadenza composta (2) | Cadenza composta 3, Cadenza semplice 2, Ponte 1, Cadenza doppia 1 |
| **romanza-en-vela** | 50 | 50 | 12 | 1.28 | 31 | 34 | 0.96 | 40 (5) | Cadenza semplice → Fonte (1) | Cadenza semplice 6, Fonte 1, Ponte 1 |

Hay que leer la tabla con tres cosas en mente:
- **La cobertura supera al azar** en 19 de las 21 obras reales: de 31 puntos de mediana, y de 16 a 84
  en las nuestras. Lo que se detecta es estructura, no coincidencias. Las excepciones son la op. 75
  n.º 3 (4 % frente a 14 % al azar) y el op. 96 (0 % frente a 6 %).
- **Dvořák sale casi vacío:** 0 % en el op. 96, 9 % en el Largo de la 9.ª y 4 % en la op. 75 n.º 3. Lo
  explican en parte su armonía cromática, el tono local que cambia a cada compás y las texturas de
  cuarteto y orquesta. Es tanto un límite del detector como un rasgo de la música.
- **Los esquemas galantes propiamente dichos** (Romanesca, Prinner, Fonte, Monte, Do-Re-Mi…) son
  raros a los dos lados: el corpus no es galante. Lo que llena la cobertura son cadencias, lamentos,
  quintas y bajos que bajan por grados.

## 5. Qué discrimina

El criterio es el de `calibracion-h9.md` y `huella.py`. Cada obra nuestra actual (sin versiones) se
compara con el estilo que imita:
- el Arioso, con `barroco-cantabile`;
- el Largo, con `vivaldi-lento`;
- la Romanza en sol, con `dvorak-lirico`;
- las tres románticas sin modelo, con Dvořák y Fauré.

Una medida **discrimina** si las 6 obras se desvían hacia el mismo lado y al menos 4 caen fuera del
rango de su grupo. Aparte, se da la AUC de todas las reales frente a todas las nuestras.

| Medida | Corpus (21) | Nuestras (6) | AUC | Frente a su estilo | ¿Discrimina? |
|---|---|---|---:|---|---|
| cobertura % | 0–78 (mediana 37) | 24–94 | 0,54 | Arioso por debajo (z −1,7), Largo y «En vela» por encima del máximo (94 y 50) | no |
| cobertura − azar | −10 a 58 (31) | 16–84 | 0,49 | ídem | no |
| esquemas / 8 c. | 0–3,6 (1,1) | 0,8–3,3 | 0,64 | Arioso por debajo, el resto por encima; 3 fuera | no |
| bajo por grado % | 16–69 (33) | 24–57 | 0,51 | signos mezclados; ninguna fuera | **no** |
| bajo 4.ª/5.ª % | 12–72 (32) | 26–38 | 0,56 | las 6 algo por debajo (z −0,1 a −0,3); ninguna fuera | no (diferencia nula) |
| cadencias / 8 c. | 0–2,4 (0,62) | 0,46–1,27 | 0,79 | **las 6 por encima de la media de su estilo**; fuera, 3: «Camino alto» 1,0, «En vela» 0,96 (romántico ≤ 0,84) y Romanza 1,27 (Dvořák ≤ 0,40) | tendencia (3 fuera, no 4) |
| cuadratura % | 0–67 (8) | 0–100 | 0,65 | solo hay dato en 3 de las nuestras; n ≤ 8 distancias por obra | no (pocos datos) |

**Lo que dicen los datos sobre las tres quejas de los jueces:**
- **«El bajo no conduce».** El % de movimientos por grado conjunto en los pulsos estructurales no nos
  distingue. El Air de Bach mueve el bajo por grado en el 24 % de los pulsos, menos que nuestro Arioso
  (26 %), y Dvořák va del 16 al 63 %. Si la queja es real, no está en la proporción de pasos del bajo,
  sino en su ritmo y en su función. El ritmo del bajo sí nos separaba en `calibracion-h9.md` (bajo en
  rejilla).
- **«Cifrado realizado»,** entendido como frases sin esquemas: no se ve. Nuestra cobertura cae dentro
  de la del corpus. El Largo en do va al revés: **está saturado**. El 94 % de sus compases están dentro
  de algún esquema, más que en cualquier Vivaldi (como mucho, 78 %). Tiene tres lamentos 1–♭7–♭6–5 en
  17 compases (cc. 1, 3 y 14.3), es decir, la fórmula repetida.
- **«Frases cuadradas».** La cuadratura medida sobre cadencias detectadas no sirve: en casi todas las
  obras hay menos de 6 distancias. La densidad de cadencias apunta en esa dirección: las 6 obras
  cadencian más que la media de su estilo, y las románticas, por encima del máximo de Dvořák y Fauré.

## 6. Propuesta de aviso: ninguna

Ninguna medida cumple el criterio, así que no se propone ningún aviso para `analizar.py`.

Hay tres razones para no convertir en aviso la única tendencia, las cadencias por 8 compases en el
estilo romántico:
1. **No cumple el criterio:** quedan fuera del rango 3 de 6 obras, y el criterio pide 4. En barroco no
   hay desviación: el Arioso de Bach cadencia más (2,4) que cualquiera de los nuestros.
2. **El detector solo ve cadencias «de manual»:** con 1̂ o 3̂ arriba, a tiempo y sin 6.ª. Se le
   escapan las que llegan con 5̂ arriba o con retardo, unas 4 de 8 en la op. 75 n.º 1. Si Dvořák
   cadencia así y nosotros no, la medida mezcla dos cosas: que cadenciamos más y que cadenciamos «de
   libro». Lo segundo sería, de hecho, lo que los jueces llaman «cifrado realizado», pero no se puede
   separar sin mejorar el detector.
3. **No es estable entre versiones:** la Romanza va de 0,36 (v3, v6) a 1,45 (v7) según la versión,
   con la misma música de fondo.

Si se quiere seguir, el experimento es corto:
- contar también la cadencia imperfecta (5̂ arriba) y la llegada con retardo que resuelve en el
  pulso siguiente;
- volver a medir el corpus romántico y ver si la diferencia de la Romanza (z +8,7) se mantiene.

El umbral provisional de un aviso sería **> 0,9 cadencias por 8 compases en estilo romántico**, el
máximo del corpus más un margen. No se activa hasta que pase esa prueba.

## 7. Lo que sí sirve, y los límites

**Para qué sirve el detector:**
- **comprobar el plan:** el campo `esquemas` que propone el §5.1 del catálogo. `detectar` dice si la
  Romanesca o el Prinner planeados aparecen en las notas, en qué compás y con qué grados reales;
- **ver la sintaxis de una obra de un vistazo:** la cadena y el inventario;
- **avisar de una fórmula repetida,** como los tres lamentos del Largo, aunque esto es mejor juzgarlo
  a mano.

**Límites:**
- **el tono local** por Krumhansl-Kessler se equivoca en las regiones vecinas: en la op. 75 n.º 1 lee
  sol menor donde es si♭ mayor;
- **las inversiones:** las quintas con el bajo en inversión no se ven;
- **las secuencias** sin cambio de tono no tienen plantilla;
- **la semicadencia** se confunde con una cadencia;
- **el Monte en menor** (♭VII → i) se toma por un Monte galante;
- **la revisión de precisión** la hizo quien escribió el detector. Una revisión independiente (el
  crítico, o el usuario con la partitura) bajaría probablemente las cifras.

**Un fallo de la infraestructura.** Al cargar las piezas apareció un problema ajeno al detector.
`salida/<nombre>/` es la misma carpeta para `repertorio/corpus/bach-air.ly` y para
`repertorio/temas/tema-bach-air.ly`. Ahora guarda los eventos del tema, que son 6 compases de melodía sola,
y `perfil_estilo.py` volvería a medir mal el Air si se rehace el corpus. `esquemas.py` lo esquiva:
compila aparte, en `salida/esquemas/`, cuando faltan los pentagramas pedidos. Conviene arreglarlo en
`compilar.carpeta_salida`.

Ficheros:
- `herramientas/esquemas.py`;
- `herramientas/pruebas/test_esquemas.py`;
- la tabla se rehace con `python -m herramientas.esquemas calibrar --azar 10`. Los barajados usan
  semillas fijas.
- 14-12-2026: el tema se renombró a `tema-bach-air.ly` y el choque de carpetas en `salida/` quedó resuelto.
