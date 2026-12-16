# Medir de verdad: registro de juicios, escala Bradley–Terry y ruido de los jueces

Fecha: 15-12-2026. Es el horizonte H1 de la [revisión experta](revision-experta-sistema.md): las mejoras 1.1 (escala
con intervalos), 1.6 (ruido de los jueces) y 1.7 (tablero). Por acuerdo con la sesión que compone, todo va en
ficheros nuevos y no toca la skill, las obras ni las herramientas que ya había.

## 1. Qué se ha construido

| Pieza | Qué hace |
|---|---|
| `evaluacion/juicios.jsonl` | **Registro común**: un juicio pareado por línea, sea de J2, del juez de audio, del ancla o del banco. Esquema en el docstring de `herramientas/juicios.py` |
| `evaluacion/kits.toml` | Manifiesto de los 44 kits de juicios que ya había, cada uno en su formato, con la identificación de A y B comprobada a mano |
| `herramientas/juicios.py` | `recolectar` (rehace los juicios históricos desde el manifiesto y conserva los directos), `anotar` (añade un juicio nuevo desde su `respuesta.md`), `validar` y `resumen` |
| `herramientas/escala_bt.py` | Escala Bradley–Terry: la fuerza de cada pieza con su intervalo al 95 %, la ventaja de la posición A y el veredicto de un par (`frente`) |
| `herramientas/ruido_jueces.py` | Sesgo de posición, coherencia entre órdenes, acierto en el banco FLIP/STAY y calibración de la confianza, por juez |
| `herramientas/tablero.py` | Una tabla por obra con el analizador, las licencias por cada 100 c., las rondas del crítico y la escala, más los canarios y el ruido |
| `herramientas/pruebas/test_escala.py` | 31 comprobaciones, entre ellas la recuperación de fuerzas conocidas en datos simulados |

Salidas generadas: `evaluacion/tablero.md`, `evaluacion/ruido-jueces.md` y `evaluacion/escala-obra.md`.

### El modelo

Para cada juicio entre A y B, P(gana A) = σ(s_A − s_B + γ):
- s es la fuerza de cada pieza, en logits;
- γ es la ventaja de leerse en la posición A.

**Ajuste.**
- Se estima por máxima verosimilitud con un prior normal: N(0; 1,5²) en cada fuerza y N(0; 1) en γ. Hace falta porque casi todos los pares son 2–0, y sin el prior la fuerza se va a infinito.
- Los intervalos salen de la curvatura en el máximo (aproximación de Laplace).
- La escala solo compara piezas de un mismo **componente conexo**, es decir, unidas por una cadena de juicios.
- El cero de cada componente es la media de sus obras reales.

**Reglas de lectura.**
- «Mejor» solo si el intervalo al 95 % de la diferencia no incluye el 0.
- Si el veredicto cambia al estrechar o ensanchar el prior (τ = 1 o τ = 3), se marca como **frágil**.
- Los empates no entran.
- Los juicios descartados no entran nunca: sin respuesta, o el juez reconoce bien la obra real.
- Con `--estricto` tampoco entran los juicios en que el juez **atribuye** un nombre de obra a una pieza que no es esa obra (el protocolo del ancla).

### Validación del registro

- **Cotejo con lo documentado.** El recolector reproduce los resultados que ya estaban escritos:
  - el Vals v4 gana 2–0 a la v3 y 2–0 al Rondó;
  - frente a Brahms op. 39/15, los dos juicios con el nombre de la carpeta a la vista se descartan por reconocimiento, y los dos de `q3` los gana la v4;
  - el Scherzo v2 pierde con el Rondó en los dos órdenes;
  - el Nocturno v1 frente a Schumann op. 28/2: 0–1, con 1 descartado; las dos versiones de la v2 pierden 0–2 con Schumann y ganan 2–0 a la v1, como dice `juicios-v2/clave.json`;
  - la tabla del control del ancla (`ancla-tema.md`): Rondó 4/4, H0 lb02 0/2…
- **Montajes.** La identidad de A y B se comprobó con la clave de cada kit y, donde se pudo, con la huella del montaje (que la A de orden 1 sea la B de orden 2).
- **Reconocimiento.** La regla antigua descartaba todo juicio que nombrase una obra. Ahora se separa:
  - si nombra bien la obra real, se descarta;
  - si pone un nombre falso a una pieza nuestra (p. ej. «parece la Sonatina op. 100 de Dvořák» ante el Rondó), el juicio es válido, porque el juez no ha visto la respuesta.

  La clasificación se revisó caso a caso: 17 descartes y 18 atribuciones.

## 2. Lo que dicen los datos

Registro: **333 juicios**, de ellos 310 válidos.
- J2: 237 juicios (185 de «¿cuál es mejor?» y 52 del banco).
- Juez de audio (Antigravity, familia Gemini): 96 juicios, todos del banco.

### 2.1 Ningún veredicto de obra entera es firme todavía

En la escala de obras enteras (35 juicios válidos en modo estricto), casi ningún veredicto es firme al 95 %. Los dos que lo son, lo son por poco o dependen del prior.

| Par | Diferencia (logits) | IC 95 % | P(gana la primera) | Veredicto |
|---|---:|---|---:|---|
| Vals v4 frente a Brahms op. 39/15 | +2,85 | +0,11 a +5,59 | 0,95 | mejor, pero **frágil** (depende del prior) |
| Vals v4 frente al Rondó | +2,15 | −0,11 a +4,41 | 0,90 | sin decidir |
| Vals v4 frente a la v2 | +2,52 | −0,10 a +5,14 | 0,93 | sin decidir |
| Nocturno v2 frente a Schumann op. 28/2 | −1,54 | −3,93 a +0,85 | 0,18 | sin decidir |
| Nocturno v2 frente a la v1 | +1,15 | −1,08 a +3,38 | 0,76 | sin decidir |
| Nocturno v1 frente a Schumann op. 28/2 | −2,69 | −5,09 a −0,29 | 0,06 | peor, pero **frágil** |
| En vela frente a Schumann op. 28/2 (por la cadena En vela < Nocturno v1 < Schumann) | −3,36 | −6,29 a −0,44 | 0,03 | peor |

La dirección es coherente con lo que el proyecto ha ido concluyendo: el Vals v4 es la mejor obra, el Scherzo queda por debajo del Rondó, el Nocturno v2 mejora a la v1 y Schumann op. 28/2 sigue por encima de los dos. Pero «gana 2–0» es una señal, no una prueba.

> **Corrección.** En la primera versión de este informe, el Nocturno v2r1 salía ganando a Schumann (+1,40). Era un error del manifiesto: en `v2r1-frente-schumann` el orden 1 tiene a Schumann como A, y el manifiesto suponía lo contrario. Ahora los kits del Nocturno v2 se leen con su clave y se cotejan con el ganador que esta anota (12 de 12). Los demás kits por órdenes se comprobaron con el contenido de cada montaje: compases y tempo de A y de B, y que la A del orden 1 sea la B del orden 2.

Cuántos juicios hacen falta, con independencia entre ellos:
- para afirmar al 95 % una diferencia de P = 0,75, unos **17 juicios válidos** del par;
- para una de P = 0,9, unos **9**.

Hoy cada par tiene 2.

### 2.2 Temas frente a temas reales (ancla)

Es lo mismo a escala de tema (67 juicios): nada se separa de los reales al 95 %. El canario negativo, el tema de H0 lb02, queda el último de su componente (−1,71; IC −4,0 a +0,6) y está en su sitio, aunque sin firmeza.

El tema del Rondó (+1,88) y el tema d del Vals v3 (+1,28) quedan por encima de la media de sus reales, pero dentro del ruido.

### 2.3 Ruido de J2

- **Sesgo de posición: casi nulo.** Gana la pieza A en el 52 % (IC 44–60 %), y γ = +0,08 (IC −0,31 a +0,48). Montar los dos órdenes sigue siendo necesario, pero el sesgo no es lo que más pesa.
- **Coherencia entre órdenes: 80 %** (52 de 65 pares; IC 69–88 %). **Uno de cada cinco pares cambia de veredicto con solo invertir el orden.** En 8 de esos 13 pares, cada juicio eligió la pieza leída como A. Se concentran en las comparaciones finas entre candidatos de una misma obra (clímax, particellas, temas b/c del Vals v1) y en temas frente a reales de calidad parecida. Ahí un 1–1 es la respuesta honesta: «no se distinguen».
- **Banco FLIP/STAY: 98 % en las F** (39/40) y **100 % en las S** (12/12). J2 distingue el original de su versión estropeada casi siempre y no se inventa diferencias.
- **La confianza está calibrada.** Con confianza 4–5, el 88 % de los juicios coincide con su par; con 1–3, el 71 %. Una confianza baja es, en efecto, un aviso de ruido.

### 2.4 Ruido del juez de audio (Gemini)

- **Banco F: 34 %** (19 de 56). En 29 juicios responde «iguales» ante una versión estropeada y en 8 la prefiere.
- **Banco S: 100 %** (34 de 34).
- **Su confianza no informa:** acierta el 60 % con confianza 4–5.

Es un juez conservador y poco sensible: no se inventa diferencias, pero no ve la mayoría de las que hay. Sirve de desempate solo cuando oye una diferencia; un «iguales» suyo no dice nada.

## 3. Consecuencias para el método

1. **Elegir versiones con 2 juicios es apostar.**
   - Es aceptable para decisiones baratas y reversibles (qué clímax, qué particella).
   - No lo es para afirmar que una obra «gana a un vals real».
   - Para eso hacen falta más juicios **independientes** del mismo par: otras instrucciones, otros jueces, otra familia de modelo (la mejora 1.3), más que repetir J2.
2. **Un 1–1 es un dato, no un fallo.** Hay que registrarlo como empate de facto y no desempatar con un tercer juicio del mismo juez como si fuera concluyente. En el Nocturno v1 (particellas, clímax), la respuesta-3 rompió empates que la escala no da por rotos.
3. **No poner nombres a las carpetas.** Dos juicios de la v4 frente a Brahms se perdieron porque la carpeta se llamaba `frente-brahms-op39-15`. Los kits nuevos deben usar nombres anónimos (`p01/o1`), como el ancla.
4. **Medir la confianza sirve.** En un par partido, el voto con confianza 4–5 pesa más que el de 1–3. Una ponderación así es una posible mejora de la escala, pendiente de validar.
5. **El tablero muestra deriva de licencias.**
   - Hoy, por cada 100 compases: Rondó 33,9, Romanza en sol 29,5, Arioso 19,0 y Nocturno 18,8.
   - Frente a Vals 4,0, Humoresque 5,7 y Tarantela 4,1.
   - Una obra con muchas licencias es una obra en que las reglas se apartan, no se cumplen. Merece revisar si esas reglas están bien calibradas para su carácter.

## 4. Cómo se usa a partir de ahora

```powershell
python -m herramientas.juicios anotar --kit vals/final-v5/frente-x --juez J2 --familia claude --modelo claude-opus-5-5 --pregunta mejor --nivel obra --orden 1 --a vals@v5 --b real:x --respuesta <ruta>/respuesta.md
```

```powershell
python -m herramientas.escala_bt frente vals@v5 real:x --nivel obra --estricto
```

```powershell
python -m herramientas.tablero --salida evaluacion/tablero.md
```

```powershell
python -m herramientas.pruebas.test_escala
```

Cada juicio nuevo se anota en el registro en cuanto se lee. `recolectar` solo hace falta para traer un kit antiguo: hay que añadirlo antes a `kits.toml`.

## 5. Pendiente

- **Test–retest del crítico.** Tres ejecuciones sobre la misma obra, para medir la desviación de su media; hoy cada ronda es una sola lectura.
- **Juez de otra familia** (1.3), con los dos órdenes, anotado en el registro. Es lo que más independencia añade.
- **Ponderar por confianza** y comparar con el modelo sin ponderar en los pares partidos.
- **Más canarios en el tablero**, cuando haya juicios de más piezas conocidas: otros temas H0 y las obras reales frente a reales.
- **Los conjuntos de validación de jueces** (evaluador de banda, discriminador de superficie, lesiones), al registro con `pregunta` propia.

## 6. Criterios para la bóveda (1.2), anotados el 15-12-2026

- **No repetir las referencias del examen.** La lista viva está en `examen/referencias.toml` (lo mantiene la sesión que compone).
- **Piezas poco conocidas.** En la prueba de humo del examen, J2 reconoció las famosas incluso transportadas, y descartó 15 de 22 juicios:
  - Chopin op. 9/1: 7 de 8;
  - Chopin op. 72/1: 5 de 8;
  - Field: 3 de 10;
  - A. E. Müller: 0 de 8.

  Una obra que el juez reconoce no mide nada. La bóveda debe salir de compositores menores o de obras poco grabadas.
- **Fuera de `repertorio/`, de `references/adn/` y de las anclas.** El compositor no debe haberlas leído nunca.
