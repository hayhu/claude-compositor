# Crítica 1: Vals en la menor «La carta» (v1)

- Tipo: crítica independiente (agente `critico-musical`), ronda 1
- Material: `salida/vals/vals.texto.md`, PNG, `informe-analisis.md`, `evaluador.txt`, `plan.toml`
- Versión criticada: `candidatos/vals-v1.ly`

## Veredicto del crítico

- ¿Lo escribió un maestro? **No** (confianza 3); lado de la máquina, por poco. La A sola pasaría por un maestro
  menor de salón; lo delatan B y el clímax:
  1. B cambia de dibujo de corcheas en cada compás impar (c. 17, 19, 21, 26); la célula no vuelve igual; la m.d.
     borda una vez por compás sin ir a ninguna parte (el evaluador saca el tramo c. 17–32 de banda: −5,09).
  2. La cima junta todo a la vez: escala de un compás al Mi6, en tiempo fuerte, *ff*, 6 tiempos; la hemiolia solo
     en el piano.
  3. Catálogo de recursos, cada uno una vez (frigia, andaluza, cadencia evitada, 6.ª alemana, hemiolia).
- Del lado del maestro: la voz interior de la m.d. que se mueve donde el violín se queda (c. 2, 4, 8) y A′ con la
  misma melodía sobre un bajo nuevo que convierte el Fa5 en 7–6 sobre Sol (c. 34).

| Dimensión | Nota |
|---|---|
| Corrección | 4 |
| Coherencia formal | 4 |
| Memorabilidad del tema | 4 |
| Arco emocional y clímax | 3 |
| Sorpresa | 3 |
| Idiomatismo | 3 |
| Originalidad | 3 |
| Adecuación al estilo | 3 |
| **Media** | **3,4** (umbral 3,5: no lo pasa) |

### Las 3 mejoras

1. **B sin célula que insista (c. 17–25).** Fijar el c. 17 como célula; el c. 19 la secuencia una 3.ª arriba
   (Sol5 Si5 La5 Sol5 Fa5 Mi5); el c. 20 responde subiendo (Fa5 blanca, La5); en B2 el piano copia el nuevo c. 19;
   la m.d. de c. 17–22, en blancas con puntillo.
2. **El clímax se gana en un compás (c. 23–29).** El contracanto del violín de B2 sube (Sol5 → La5) con *cresc.*;
   el c. 26 sube con la célula, no con una escala; c. 27–28 en *f* con acento en cada blanca de la hemiolia;
   el *ff* se guarda para el c. 29.
3. **El violín no sale de dos cuerdas.** La coda una 8.ª abajo, *sul G*; el recuerdo de B en la m.d. por encima.

### Errores objetivos señalados

c. 32–33 (Re♯4 y Sol♯5 a silencio); c. 36–37 (V7 de la semicadencia con la 7.ª que sube); c. 31 (apoyatura con
su resolución); c. 46–47 y 21–22 (8.as en el pulso, leves); c. 24 (el contracanto dobla a la 8.ª la melodía de la
m.d.); el plan hablaba de cadencia «rota» en el c. 40 (es evitada, V7–i6) y de un consecuente en el piano.

## Respuesta del compositor

| Punto | Decisión | Qué se hizo |
|---|---|---|
| Mejora 1 | **Aceptada** | c. 19 = célula una 3.ª arriba sobre vi7 (cifrado del plan: `vi7`); c. 20 Fa5–La5; m.d. de B1 en blancas con puntillo, Sol4–Sol4–Do5–Do5–La4–Re5 (la línea de la crítica, Sol–Fa–Mi…, daba 7.ª duplicada con el Fa5 del violín y 8.as con él); B2: el piano copia el nuevo c. 19 (c. 25). |
| Mejora 2 | **Aceptada** | Violín de B2: Sol5 (c. 23–24) → La5 (c. 24–25) con < desde el c. 23; c. 26 con la célula (La5 Do6 Si5 La5 Si5 Re6); hemiolia en *f* con el Mi6 rearticulado en cada blanca (acentos); *ff* en el c. 29. |
| Mejora 3 | **Aceptada en parte** | Coda una 8.ª abajo *sul G* y las corcheas de B en la m.d. por encima. Sin dobles cuerdas en la cadencia: el método no las pide y añaden riesgo de [registro relativo]. |
| c. 32–33 | Aceptado a medias | La m.d. resuelve el Re♯4 en Mi4 en el t. 1 del c. 33. El violín no se toca: su entrada es el tema literal (`rep.regreso-literal`). |
| c. 36–37 | Rechazado | La 7.ª sube por la cabeza del tema literal; licencia anotada. |
| c. 31 | Rechazado | Es la costura elegida por J2 (2–0); licencia anotada. |
| c. 24 | Resuelto | Con la mejora 2 el violín va a Sol5–La5, ya no dobla la m.d. |
| Plan (c. 40, consecuente) | Aceptado | `concepto`, `sorpresa`, `cambia` y `duo` de A3 corregidos: cadencia evitada; el consecuente lo canta el violín. |

### Compuerta de la revisión (`eleg.compuerta-revision`)

v1 (`candidatos/vals-v1.ly`) frente a v2 (`candidatos/vals-v2.ly` = `vals.ly`), obra entera, J2 a ciegas, 3
juicios (kit `examen-m24/vals/compuerta-r1`, `juicios/compuerta-r1/`): **v2 gana 3 de 3**, confianza 4 en los
tres, en los dos órdenes. Los tres jueces dan el mismo motivo: la secuencia de la célula y la subida tenida que gana
la cima (c. 17–28), y la coda en la cuerda Sol. Analizador tras la revisión: 0 errores, 1 aviso ([bajo]
inversiones, con licencia). Evaluador `--frente-a`: empate (Δ 0,00; forma +0,43, textura −0,35).
