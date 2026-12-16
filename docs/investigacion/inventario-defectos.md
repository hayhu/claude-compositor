# Inventario de defectos recurrentes (14-12-2026)

Se ha leído todo lo que señalaron:
- las 13 críticas F9 (`obras/*/critica-*.md`);
- las rondas del falsificador (`obras/*/falsificador/ronda-*.md`);
- `references/autenticidad.md`;
- las tres escuchas a ciegas (`docs/evaluacion-h6`, `-h8`, `-h8b`);
- la memoria (`memoria/errores-frecuentes.md`, `perfil-gusto.md`).

El objetivo es convertir en comprobación automática del analizador todo lo que se pueda medir. Así el
compositor lo ve mientras escribe, en vez de esperar a que lo descubra el crítico, un juez o el oyente.

Obras: ARI = Arioso en re, LUZ = «Primera luz», CAM = «El camino alto», LAR = Largo en do,
RSOL = Romanza en sol, VELA = «En vela». Fuentes: cN = `critica-N.md`, rN = `falsificador/ronda-N.md`.

Las veces de cada fila son las fuentes que lo señalan. En el estado: «parcial» = lo comprueba en
parte el analizador de H5; «no» = nada lo comprueba.

## Bajo y armonía (conducción)

| # | Defecto | Veces | Estado | Métrica y umbral |
|---|---|---|---|---|
| 1 | 8.as y 5.as paralelas con una **voz interior** del piano, o por movimiento contrario | ≈13 (las 6 obras) | parcial: solo voces externas y movimiento directo | separar las voces del acorde y revisar cada par; umbral: 0 |
| 2 | **7.ª o sensible duplicada**, durante todo el acorde | ≈12 | parcial: solo la sensible, en el 1.er tiempo | contar las clases de altura de la 7.ª y de la sensible (una octava de la misma mano cuenta como una voz); umbral: > 1 |
| 3 | **7.ª que sube y sensible abandonada en voces interiores**; la 6/4 del Cad64 que no baja | ≈11 | parcial: solo voces externas | enlace por cercanía en cada voz; umbral: 0 |
| 4 | El acorde cifrado suena **incompleto**: V7 sin sensible, 7.ª ausente, 6/4 sin su 4.ª | ≈9 | parcial: solo el bajo y la 3.ª | durante el acorde deben sonar la 7.ª, la sensible de las dominantes y la 4.ª del 6/4 |
| 5 | **Bajo en rejilla**: blancas de raíz, ritmo armónico fijo, pocas inversiones (21 % frente a ≈ 43 % en Dvořák) | ≈10, casi todo del falsificador | solo como medida de estilo (`perfil_estilo`) | por sección: % de acordes en fundamental y % de bajos de la misma duración |
| 6 | Notas largas siempre consonantes, sin retardos | 3 | solo medida de estilo | 0 retardos en 16 compases |

## Acompañamiento y textura

| # | Defecto | Veces | Estado | Métrica y umbral |
|---|---|---|---|---|
| 7 | **La misma figura de acompañamiento** durante muchos compases («plantilla», «mecánico») | ≈14 | no | racha de compases con el mismo patrón (ataques e intervalos sobre el bajo); umbral: > 4 compases |
| 8 | El piano **dobla al solista al unísono**, va por encima de él o se cruza | ≈11 | no | por pulso; umbral: > 10 % de los pulsos, o 2 tiempos fuertes seguidos |
| 9 | La textura **cambia en cada compás** («muestrario») | 2 | no | > 5 patrones distintos cada 8 compases |
| 10 | La sección B **no contrasta** en ritmo ni en textura | 4 | no | similitud de histogramas > 0,8 |

## Forma y repetición

| # | Defecto | Veces | Estado | Métrica y umbral |
|---|---|---|---|---|
| 11 | **Forma cuadrada**: 4+4 y cadencias plenas cada pocos compases | ≈9 | parcial: en el plan | frases y cadencias medidas en las notas |
| 12 | **Una estrofa o un regreso calca otro**: el mismo bajo y la misma armonía | ≈8 (unánime en RSOL r8) | parcial: solo la melodía, compás a compás | comparar las secuencias de bajo entre tramos; umbral: similitud ≥ 0,8 |
| 13 | **Escalera mecánica**: el mismo compás transportado | 5 | no | ≥ 3 eslabones con el mismo patrón |
| 14 | **Catálogo** de recursos de color en fila | ≈8 | no | > 2 recursos de color cada 8 compases |
| 15 | La coda repite células en vez de liquidar | 3 | no | ≥ 3 células idénticas seguidas |

## Melodía

| # | Defecto | Veces | Estado | Métrica y umbral |
|---|---|---|---|---|
| 16 | **Tic rítmico**: la misma célula, a menudo en el mismo sitio del compás | ≈10 | parcial: molde de compás | células de un pulso o de medio compás; umbral: > 40 % |
| 17 | **Tema sin célula que vuelva** (Romanza 12 % frente a 55 % en Dvořák) | ≈8 | solo medida de estilo | células de 4 notas que reaparecen; umbral: < 25 % |
| 18 | **Melodía de arpegio**: demasiadas 3.as y saltos de octava como tic | 4 | solo medida de estilo | 3.as > 25 %; saltos de 8.ª > 2 cada 8 compases |
| 19 | Parecido con una cita célebre | 2 | `no_copia` (frente al corpus) | lista de íncipits famosos |

## Clímax y curva

| # | Defecto | Veces | Estado | Métrica y umbral |
|---|---|---|---|---|
| 20 | **El clímax dura un tiempo**; la descarga cabe en un compás | ≈10 | no | compases con tensión ≥ 80 % del máximo; umbral: < 2 |
| 21 | **Cima débil**: nota de paso corta, casi a la altura de picos anteriores, ejes que no coinciden | ≈9 | parcial: culminante único | la cima dura ≥ 1 pulso y cae en tiempo fuerte; la dinámica máxima, en el compás de la cima (±1) |
| 22 | Dinámica incoherente (*subito p* estando en *p*, *ff* antes de la cima) | 7 | parcial | indicaciones redundantes; umbral: 0 |
| 23 | Clímax «agudo y bajar» como fórmula entre obras | 2–3 | no | sobre todo de gusto |

## Otros

| # | Defecto | Veces | Estado |
|---|---|---|---|
| 24 | Bajo demasiado grave (si♭0, re1); final hundido | 6 | parcial: solo la tesitura |
| 25 | El plan promete lo que las notas no tienen (napolitana, textura) | 5 | parcial |
| 26 | Transiciones bruscas o secciones yuxtapuestas | 5 | no; en parte de gusto |
| 27 | Clave mal elegida (líneas adicionales) | 4 | no |
| 28 | Idiomatismo de cuerda (de pizz. a arco sin tiempo, armónicos) | 3 | parcial |

**No medible (gusto):** la originalidad, el «gesto propio», el tema «de catálogo» y si un cambio es
verosímil para la época.

## Qué se programa primero (H9, tanda 1)

Se eligen los defectos más frecuentes que el analizador no ve y los que explican lo que dijeron el
oyente y el falsificador («parece siempre lo mismo», «plantilla», «el bajo de A1 vuelve idéntico»):

| Comprobación nueva | Defectos |
|---|---|
| `[acompañamiento]` (figura idéntica en racha) | 7 |
| `[regreso]` (un tramo que calca otro anterior: bajo y melodía) | 12, y el «siempre lo mismo» del oyente |
| `[bajo]` (rejilla: % de fundamentales y ritmo fijo del bajo) | 5 |
| `[duplicación]` (7.ª o sensible en dos voces, durante todo el acorde) | 2 |
| `[armonía]` ampliada (7.ª o sensible que faltan) | 4 |
| `[registro relativo]` (unísono del piano con el solista, o por encima de él) | 8 |
| `[melodía]` ampliada (3.as, células que vuelven) | 17, 18 |
| `[clímax]` (duración de la cima y coincidencia de la dinámica) | 20, 21 |

**Tanda 2 (hecha):**
- voces interiores: paralelas (1) y 7.ª (3);
- escalera (13);
- catálogo (14);
- frases cuadradas, medidas en el plan (11);
- bajo demasiado grave (24).

**Descartada:** la dinámica redundante (22), porque el repertorio la usa: `calibracion-h9.md`.

**Pendientes:**
- la sección B que no contrasta (10);
- la textura que cambia en cada compás (9);
- la coda que repite células (15);
- el clímax medido en la curva de tensión (20);
- las transiciones bruscas (26);
- las líneas adicionales (27).

## Pendiente: paralelas que el analizador no vio (14-12-2026)

En la tarantela en mi, ronda 1, c. 7–8, el crítico encontró 8.as externas (violín Fa♯5→Mi5 sobre el
bajo Fa♯2→Mi2) que el analizador no detectó. El compositor lo atribuyó a un silencio de corchea en el
bajo. No es esa la causa: una partitura sembrada con ese mismo silencio sí da el aviso, porque
`linea_bajo` ya enlaza los silencios breves. La causa sigue sin aclarar, y el pasaje ya está
corregido. Para reproducirlo hay que reconstruir la versión de la ronda 1 de los c. 7–8, que está en
`critica-1.md` de la obra. Una hipótesis: que la melodía del violín no fuera la voz externa superior
en ese tramo, porque la m.d. iba por encima.
