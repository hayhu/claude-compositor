# Crítica 1: Lamento «El camino alto»

- Tipo: crítica independiente (agente `critico-musical`)
- Ronda: 1
- Material revisado: partitura en texto, PNG, `informe-analisis.md`, `plan.toml`

## Puntuación (1–5)

| Dimensión | Nota | Comentario breve | Referencia más cercana |
|---|---|---|---|
| Corrección | 3 | Armonía fiel al plan (54/54) y 7.as casi siempre resueltas. Pero el salto característico del motivo va en 8.as con el bajo (c. 3, 6, 8, 42), y hay dos 7.as mal llevadas (c. 28–29, c. 45). | Bréval; Bach, corales |
| Coherencia formal | 4 | Buenas proporciones (clímax al 62 %); B sale del motivo; el regreso se transforma de verdad (mayor, canon, piano al frente). Las uniones son yuxtaposiciones y la coda repite cabezas en vez de liquidar. | Squire; Fauré, *Élégie* |
| Memorabilidad del tema | 3 | El salto de 5.ª tras la caída da perfil, pero el ritmo de siciliana se repite en 6 de 8 compases. Tema «de catálogo». | Fauré, *Sicilienne* |
| Arco emocional y clímax | 3 | El clímax suma ejes, pero el registro no sube: Si♭5 a un semitono del La5 de a', y en doble cuerda estática. Descarga en un solo compás. | Bruch, *Kol Nidrei*; Fauré, *Élégie* |
| Sorpresa | 3 | El corte del c. 27 y el *ff* súbito funcionan pero son de manual; lo mejor, la apertura a re mayor y la cadencia rota a ♭VI. | Schubert, Dvořák |
| Idiomatismo | 3 | Tocable. El violín no usa la cuerda Sol ni el agudo en el clímax; en c. 3–4 coincide al unísono con la voz superior de los acordes. | Bréval, Squire |
| Originalidad | 3 | Tópicos bien aplicados (siciliana, lamento, N6, picardía); el canon del regreso es el gesto propio. | Fauré |
| Adecuación al estilo | 3 | Más topos barroco-galante con color romántico que romántico vivo. | Fauré, *Sicilienne*; Schumann |
| **Media** | **3,1** | No alcanza el umbral (≥ 3,5). | |

## Las 3 mejoras de más impacto (resumen)

1. **c. 28–32, clímax:** que la cima sea una nota cantada y nueva (Mi♭6 sobre la N6), con la
   subida cantada en el c. 29 y la bajada audible después; o, si no, bajar los culminantes de a'.
2. **c. 3–10 y c. 42, 8.as en el salto del motivo:** el bajo salta raíz → 5.ª a la vez que la
   melodía. Mover la segunda negra con puntillo del bajo a la 3.ª y bajar los acordes de la m.d.
   por debajo del violín.
3. **c. 8 y coda:** escribir la 6.ª que el motivo promete (Si♭4 → Sol5, apoyatura sobre el VI) y
   liquidar de verdad en la coda (cabeza, solo la caída, solo el salto que se queda arriba).

## Qué conservar

El regreso en re mayor con canon; N6 → Cad64 → V7 → I; el iv6 prestado y la cadencia rota a
♭VI; la sección B derivada del motivo con el bajo que sube por semitonos; el final en La5.

## Errores objetivos señalados

| Compás | Error | Comprobado |
|---|---|---|
| 3, 6, 8 | 8.as paralelas violín–bajo en el salto del motivo | **Sí.** El analizador no las veía: su bajo «con pedal» mantenía la raíz todo el compás. Regla nueva en `analisis_musical.py` (ver abajo). |
| 7 | 8.as por movimiento contrario (Re5→La4 / Re2→La2) | Sí. |
| 42 | 8.as paralelas (Re5→La5 / Re2→La2) | Sí (el La2 estaba en un acorde <La2 Re3>). |
| 3–4 | Unísono del violín con la voz superior de la m.d. | Sí. |
| 12 | Sol5 abandonado por salto | Sí, como nota de paso no resuelta (el plan dice V6, no V7). |
| 28→29 | La 7.ª del V7/iv (Do4) sube a Re4 | Sí. |
| 34 | La4 del violín atacado por salto y abandonado hacia arriba | Sí, pero es la voz del canon (copia la m.d. una 8.ª más grave): se conserva. |
| 45 | 7.ª duplicada en el V7/IV y la de la m.d. sube | Sí. |
| 8 (plan) | El plan habla de «salto de 7.ª» y es una 5.ª | Sí: el plan describía mal la música. Corregido con la nueva 6.ª. |

## Respuesta del compositor

- **Mejora 1: aceptada.** c. 29: Si♭5–Sol5–Re6–Do6–Si♭5 (subida cantada; empieza en Si♭5 para
  no hacer 8.as con la voz superior del piano, que ahora baja La4 → Sol4). c. 30: Mi♭6 tenido,
  *ff*, la nota más aguda de la obra. c. 31: Re6 (la 4.ª de la Cad64) → Do♯6–La5–Mi5 sobre el V7,
  en *diminuendo*. No alargo la obra a 49 compases: la bajada en un compás cantado, con el
  *allargando*, basta, y el Mi♭6 ya es una cima claramente nueva, así que no hace falta bajar a'.
  La m.d. del c. 31 pierde el Do♯ (lo tiene el violín) para no duplicar la sensible.
- **Mejora 2: aceptada.** Bajo a la 3.ª en la segunda mitad de c. 3 y c. 7 (Fa2) y c. 8 (Re2);
  c. 6, La1 → La2 (la 3.ª, Do♯, duplicaría la sensible). c. 42 y 44: <Fa♯2 Re3> en lugar de
  <La2 Re3>. Los acordes de c. 3 y c. 4 bajan (Re3–Fa3–La3; Mi3–La3–Do4). La sensible del c. 2
  (Do♯4) queda en voz interior para no caer al La3 del nuevo acorde. No marco *sul G*: el plan
  no lo pide en a.
- **Mejora 3: aceptada.** c. 8: Re5–Do5–Si♭4 | Sol5 (negra) → Fa5: 6.ª hacia una apoyatura sobre
  el VI (la m.d. deja el Fa en la segunda mitad, por la regla de la nota de resolución). Coda:
  c. 42–43 cabezas completas, c. 44–45 la caída, c. 46 solo La4 → Do♯5 en negras con puntillo
  (V7), c. 47–48 el salto Re5 ↗ La5 tenido hasta el final: el intento que por fin se queda arriba.
  El bajo del c. 47 queda en Re2 todo el compás para no hacer 8.as con ese salto.
- **Errores objetivos:** corregidos todos menos el del c. 34 (canon). c. 12: Sol5 → Fa5 → Mi5 por
  grado. c. 28→29: la m.d. resuelve Do4 → Si♭3. c. 45: la m.d. sin Do (la 7.ª solo en el
  violín, que baja a Si4).
- **Para el analizador (H6):** el crítico ha encontrado 8.as que la comprobación automática no
  veía. Nueva regla en `linea_bajo`: si la nota grave duró al menos un pulso, ya terminó y entra
  otra en un pulso, sola o en octava, el bajo se mueve de verdad. La nueva regla encontró además
  5.as reales en la plantilla `violonchelo-piano` (c. 1→2), corregidas.

Tras los cambios: `analizar.py` → 0 errores, 0 avisos; 54/54 acordes; correlación de tensión
0,94. Ronda 2 lanzada.
