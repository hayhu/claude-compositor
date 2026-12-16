# Crítica 2: Vals del último baile (v3)

- Tipo: crítica independiente (subagente `critico-musical` nuevo, sin críticas anteriores)
- Ronda: 2 (la última que permite el encargo)
- Material: partitura en texto, PNG, informe del analizador, `evaluador-v3.txt` (−1,01) y `plan-v3.toml`

## ¿Esto lo escribió un maestro?

**No**, con confianza 3 (en la ronda 1, 4). Lado: la máquina en la forma, con una superficie del menor.

1. **Catálogo a escala de sección.** 10 secciones y unas 13 texturas en 2 min 05 s: la sección cambia cada ~12 s. Cada color del manual sale una vez. 3,3 ideas por minuto; en las obras reales, ≈ 1,2.
2. **Las repeticiones inmediatas cambian 3–5 capas a la vez:**
   - consecuente de A1 (c. 13–15);
   - b′ (c. 43–50).
3. **Superficie del menor:**
   - el 72 % de los compases usa tres ritmos;
   - en A1, A′ y B3 el bajo da una nota por compás;
   - la m.d. va en notas sueltas tenidas.

Evaluador: el bajo cae hacia el menor (confirmado en los c. 5–12, 51–57 y 65–68, aunque el bajo es una línea) y las capas hacia el LLM (confirmado en el clímax: un piano delgado bajo el Mi6). La hemiolia rompe la escalera hacia la cima.

## Puntuación

| Dimensión | Nota | Ronda 1 |
|---|---|---|
| Corrección | 4 | 3 |
| Coherencia formal | 3 | 3 |
| Memorabilidad del tema | 4 | 3 |
| Arco emocional y clímax | 3 | 3 |
| Sorpresa | 4 | 4 |
| Idiomatismo | 3 | 3 |
| Originalidad | 3 | 3 |
| Adecuación al estilo | 3 | 3 |
| **Media** | **3,4** | **3,1** |

No pasa el umbral (≥ 3,5).

## Las 3 mejoras (para una v4)

1. **Forma: el vals no asienta su copla.**
   - Cambiar A2 (c. 21–28) por la segunda vuelta del antecedente de A, con cambio de portador: el piano canta sobre el mismo lamento y el violín hace corcheas encima. Cambia solo la cadencia, que gira a iv hacia TR.
   - Así el tema sube del ~22 % al ~30 % y la obra tiene una idea menos.
2. **Ritmo de B.**
   - B debe tener su propio pie: notas que cruzan la barra (Mi5 ligado del c. 38 al 39, síncopa en el c. 40) y en b′.
   - Guardar el suspiro para A.
   - Un giro rítmico propio de A en el c. 9 y el c. 69 (Mi♭5 negra con puntillo, Fa5 corchea, Sol5 negra).
3. **Cuerpo del piano.**
   - Clímax:
     - bajo en octavas desde el c. 79;
     - acordes en el 2–3 en la m.d., con el suspiro doblado a la 8.ª y siempre por debajo del violín;
     - *stringendo* escrito desde el c. 73 y *allargando* en la hemiolia.
   - RT: las corcheas repetidas a la m.i.; la m.d. responde a los suspiros del violín.
   - A′: el lamento en 3.as.

## Qué conservar

- El Si tenido (c. 33–35) que abre Mi mayor, su reflejo en el Mi que se hace Do7 (c. 57–58) y el Mi5 final: «la idea más personal de la obra».
- El período A1.
- A′, con el pedal, el lamento en la m.d., el consecuente comprimido y la cadencia rota con la 6.ª francesa.
- El clímax como B en do mayor con el vals debajo, la cima en IV7 y la hemiolia.
- b′ en la cuerda Sol.
- Las asimetrías.

## Parecidos

Ninguna cita. Aire de familia con los valses en menor de Chopin, y con *Valse triste* en la intención.

## Errores objetivos

| Compás | Error | Estado |
|---|---|---|
| 1, 21, 43, 87 | Dinámicas duplicadas en el piano | Corregido después de esta crítica |
| 54→55 | 7.ª transferida al violín | Licencia |
| 81→82 | 7.ª transferida al violín | Licencia |
| 83 | Doble apoyatura | Licencia |
| 60–63 | Corcheas de la m.d. en el registro del violín | Probada la alternativa: empeora el evaluador (ver `evaluacion-v3.md`) |
| 91–93 y 96–98 | La misma cadencia iv6–V7–I dos veces | Pendiente |
| 94–96 | Secuencia de tres eslabones idénticos | Pendiente |
| Casi todas las cadencias en do | El 5 llega por cromatismo | Pendiente |

## Respuesta del compositor

No hay ronda 3: el encargo permite dos. Las mejoras 1–3 y los pendientes de la tabla pasan a `evaluacion-v3.md` como tareas de una v4.
