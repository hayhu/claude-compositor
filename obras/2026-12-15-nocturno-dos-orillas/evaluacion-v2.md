# Evaluación de la v2: Nocturno de las dos orillas (método 2.3, «por carácter»)

Revisión en modo autónomo de la v1 (`nocturno-dos-orillas.ly`, que no se toca) con el método 2.3.
Partitura: `nocturno-dos-orillas-v2.ly` (65 c.), plan `plan-v2.toml`. La generan
`candidatos/gen_v2_obra.py` (obra) y `candidatos/gen_v2.py` (particellas P y Q, c. 1–37) a partir de
`candidatos/v2-material.ly`. Salida: `salida/2026-12-15-nocturno-dos-orillas/` (PDF, PNG, MP3,
`informe-analisis-v2.md`, `evaluador-v2.txt`, `evaluador-v2-frente-v1.txt`, `nocturno-dos-orillas-v2.texto.md`).
Juicios: `juicios-v2/` (respuestas y `clave.json`). Críticas: `critica-v2-1.md`, `critica-v2-2.md`.

Se conservan el tema (b2), el clímax armónico con la napolitana (c. 52), el bajo como línea y la forma.

## v1 frente a v2

| Medida | v1 | v2 (final) |
|---|---|---|
| Analizador | 0 errores, 24 avisos | 0 errores, 3 avisos (registro de la cima, `[ritmo]`, `[plantilla de bajo]`); el resto, con licencia |
| Voz interior del piano (umbral lento 27 %; mediana del maestro 54 %) | **10 %** de 62 c. | **53 %** de 53 c. (particellas: P 46 %, Q 57 %) |
| Piano socio (línea propia, imitación o el tema) | 0 % | 23 % |
| `[acompañamiento]` (la misma figura) | c. 1–20 | ya no salta |
| `[repetición rearmonizada]` | 67 % de los pasajes (aviso) | 57 % en bruto; 20 % de 10 c. tras declarar los regresos (secuencia de la TR, clímax, coda) con «regreso, regla 9» |
| Evaluador de banda (z total) | −0,83 | −1,19 (`--frente-a`: «empate en la práctica»; superficie −0,50, el resto ±0,13) |
| J2, v2 frente a v1 (dos órdenes) | — | **v2 2–0** (confianza 4 y 4), y 2–0 también con la v2 de la ronda 1 |
| J2 frente a Schumann op. 28/2 (transportadas a Sol) | 0–1 (un juez lo reconoció) | **0–2** (confianza 4 y 4; nadie lo reconoce); 0–2 también en la ronda 1 |
| Crítico (`critico-musical`) | 3,5 → 3,25 (leyó una versión anterior) | **3,1 → 3,9** (la ronda 2 lee la versión final; pasa) |
| Clímax / coda | — | c. 52 (80 %), descarga en suspiros c. 53–55, coda 10 c. (15 %) |

Los cuatro J2 finales y la crítica 2 leen la misma partitura que se entrega (en la v1 no fue así).

## Cómo se eligió

1. **Particellas de textura (c. 1–37), J2 en los dos órdenes, un cambio cada vez y la notación igualada:**
   - A1: **Q, el contracanto en los huecos del vc** (Dvořák op. 75 n.º 4), gana a **P, el halo arriba a
     contratiempo con la nota que canta** (Schumann op. 28/2; Mozart K. 379): 2–0, confianza 4. Los dos jueces:
     el halo es relleno a contratiempo y pisa la cima Fa♯5 del c. 15; el contracanto dialoga y guarda su
     línea para la cima (c. 16–17).
   - B: **el vc canta y la m.d. lleva el contracanto (trío con el bajo en 8.as)** gana a **el piano canta y el
     vc en contrapunto** (Fauré, Sicilienne): 2–0, confianza 3 («el instrumento que sostiene debe llevar las
     notas largas»).
   - Sin empates: no hizo falta el juez de audio (Antigravity). Después de J2, las particellas se
     regeneraron con arreglos de conducción (c. 16, 21–24, 26–27), sin cambiar la textura elegida.
2. **Avisos:** paralelas, sensibles dobladas, `[acompañamiento]` en c. 46–63 (se rompe con la descarga en
   acordes c. 54–55 y la coda aligerada) y el resto, corregidos o en `[[licencias]]` con su motivo.
3. **Crítica 1 (3,1)** y revisión: la TR liquida la célula (el suspiro en secuencia Si–La | Do♯–Si | Re–Do♯
   sobre Re–Mi–Fa♯, con la m.d. que contesta); notas tenidas de la m.d. en c. 3, 5, 11 y 13; coda con la
   barcarola aligerada y el vc a mp; c. 17 sin el retardo doblado; iio6 en c. 8 y 47; la 7.ª del c. 36 baja.
   Tras la revisión se repitieron los cuatro J2 y la crítica (ronda 2: 3,9).

## Lo que enseña el método 2.3

- **Qué técnica de voz interior funcionó:** el **contracanto en los huecos** (la m.d. contesta cuando el vc
  se queda) más una **nota tenida** de la que sale la respuesta. Los seis jueces que vieron la v2 citan la
  m.d. que contesta en las notas largas como lo que la decide frente a la v1. **El halo a contratiempo
  perdió**: se lee como relleno y gasta el registro de la cima. En B, la segunda línea que canta (trío) basta
  para que no sea un coral (crítica 1: «no es un coral: pasa»).
- **El umbral tiene sentido como suelo, no como meta.** El 27 % separa bien la v1 (10 %, el piano a una mano)
  de la v2, y la subida a 53 % coincide con J2 (2–0) y con el crítico (+0,8). Pero por encima del suelo la
  medida no ve la calidad: con 53 % (≈ la mediana del maestro) la crítica 2 aún dice «la m.d. contesta con un
  molde: 14 respuestas de tres corcheas en el mismo sitio del compás; eco, no línea». La medida cuenta pasos
  por compás; no cuenta si la voz **continúa** de un compás al siguiente ni si las respuestas repiten forma.
  Propuesta (para quien lleve `herramientas/`): medir también la continuidad (tramos de ≥ 3–4 c. seguidos con
  voz) y la variedad de las respuestas; y no subir el umbral.
- **El evaluador no ve esta capa:** prefiere la v1 por poco (Δ −0,36, empate) mientras J2 elige la v2 2–0
  dos veces. Coherente con `elegir-versiones.md`: en textura decide J2.
- **Frente a Schumann sigue perdiendo (0–2):** los jueces premian su bajo en décimas con meta y castigan
  nuestra barcarola que da la fundamental cada medio compás y el tema cuadrado que vuelve sobre el mismo
  arpegio. La palanca siguiente es **el bajo de A** (el aviso `[plantilla de bajo]` que queda), no el piano.

## Pendiente para una v3 (crítica 2, no aplicada: era la última ronda)

1. B: b2 (c. 29–32) con el vc una 8.ª abajo y la m.d. una 8.ª arriba, para que las voces se crucen; dos
   compases más de cadencia en Re.
2. La m.d. como voz continua (Fa♯5 tenido c. 7–8 → Mi♯5 c. 9; en A′, sin el silencio del c. 47 ni la caída a
   Sol♯4 en el crescendo del c. 49).
3. La descarga (c. 50–55): díadas de la m.d. una 8.ª abajo, la barcarola sigue en el c. 54, una voz en el c. 50.
4. Errores menores: c. 9 (8.as por figuración), c. 21→22 (5.as en la m.i.), c. 34→35 (2.ª aumentada), c. 44
   (el plan dice «V7 i64» y suena iv64 sobre el pedal), c. 55 y 62 (3.ª doblada), c. 56 (canto de la m.d. a p).
