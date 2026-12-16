# Bialek, Abdallah–Plumbley e Itti–Baldi frente a la «ley del aprendizaje jerárquico»

Lectura crítica y comprobación matemática (16-12-2026). Objeto: las dos afirmaciones de la ley:

- **(a)** A = Σ_t D_KL(p(θ|x≤t) ‖ p(θ|x<t)) vale cero en el azar y en la repetición literal y tiene un máximo
  intermedio (con η = A / Σ_t IC_t como «fracción de la sorpresa que se vuelve aprendizaje»).
- **(b)** En esperanza, la suma de sorpresas bayesianas equivale a la información predictiva de Bialek.

**Veredicto corto.** (b) es **cierta con condiciones precisas**: E[A] = I(Θ; X₁..N) por la regla de la cadena,
pero la esperanza se toma bajo la *predictiva a priori del propio aprendiz*, y la igualdad con la I_pred de
Bialek vale solo en la parte divergente (difieren en un término acotado). (a) es **falsa** para cualquier
aprendiz que no conozca los parámetros: A crece como (K_ef/2)·ln N, donde K_ef cuenta las probabilidades
de transición no nulas de la fuente, así que **A es máxima en el azar uniforme**, finita (no cero) en la
repetición literal y sin U invertida. η tampoco tiene U: tiende a 0 en todas las fuentes y su orden cambia
con el prior α y con N. La medida de la familia que sí vale cero en los dos extremos es la **PIR con
parámetros conocidos** (b_μ), y la identidad de la sección 4.3 muestra que A es justamente la parte que
hay que *quitarle* a la PIR de un aprendiz para que valga cero en el azar.

---

## 0. Qué se leyó y qué no

| Texto | Estado |
|---|---|
| Bialek, Nemenman y Tishby (2001), arXiv physics/0007070v3, 53 pp. | **Completo** (todas las páginas, incluidas las referencias) |
| Abdallah y Plumbley, «A measure of statistical complexity based on predictive information», arXiv:1012.1890v1, 4 pp. (versión corta de Phys. Lett. A 376, 2012) | **Completo**. La versión de revista («…with application to finite spin systems») **no** se leyó |
| Abdallah y Plumbley, «Predictive information rate in discrete-time Gaussian processes», arXiv:1206.0304v2, 8 pp. | **Completo** |
| Itti y Baldi, «Bayesian surprise attracts human attention», NIPS 18 (2005/2006), 8 pp. | **Completo**. Es la versión de congreso del artículo de *Vision Research* 49 (2009), con la misma definición y las mismas cifras (72 % y 84 %) |
| Itti y Baldi (2009), *Vision Research* | **No leído** (el certificado del servidor de iLab estaba caducado). Se usa la versión NIPS |
| Baldi e Itti (2010), «Of bits and wows», *Neural Networks* (PMC2860069) | **Parcial e indirecto**: ~83 % del texto, a través de la herramienta de lectura, que resume; las fórmulas no se cotejaron literalmente |
| Ekeus, Abdallah, Plumbley y McOwan (2012), «The Melody Triangle», MUME/AIIDE, 8 pp. | **Completo** |
| Ekeus, Abdallah, McOwan y Plumbley (2013), «How predictable do we like our music?», SMC 2013, 6 pp. | **Completo** |
| Abdallah y Plumbley (2009), «Information dynamics…», *Connection Science* 21(2–3) | **No leído**: CORE devuelve 403 y Taylor & Francis es de pago. Lo que se dice de él aquí sale de las citas en los textos anteriores. Sus fórmulas para cadenas de Markov se **rederivan** abajo, no se citan |
| Abdallah et al. (2012), «Cognitive music modelling…», CIP; informe técnico C4DM-TR-10-10 | No leídos |

---

## 1. Lo que dicen los textos (solo lo necesario)

### 1.1 Bialek, Nemenman y Tishby (2001)

- **Definición** (ec. 4–6): I_pred(T,T′) = ⟨log₂ P(x_fut|x_past)/P(x_fut)⟩ = S(T) + S(T′) − S(T+T′). Con
  S(T) = S₀T + S₁(T), la parte extensiva se cancela, e I_pred(T) = lim_{T′→∞} I_pred(T,T′) = S₁(T) (ec. 9).
- **Curva universal de aprendizaje** (ec. 11–14): ℓ(N) = −⟨log P(x_{N+1}|x₁..N)⟩ = S(N+1) − S(N) y
  Λ(N) = ℓ(N) − S₀ ≈ ∂I_pred/∂N. La integral de la curva de aprendizaje es la información útil acumulada.
- **Información entre datos y parámetros.** En la pág. 12 dicen que la información mutua entre los datos y
  los parámetros «es fácil de demostrar» que es igual a la información predictiva sobre todo el futuro, y
  que es la «cumulative information gain» de Haussler et al. (1994). La sección 4.2 la calcula: con
  P(x₁..N) = ∫dα P(α) Π Q(x_i|α) (ec. 43), S₁⁽ᵃ⁾(N) = −∫dᴷᾱ P(ᾱ) log₂ ∫dᴷα P(α) e^{−N D_KL(ᾱ‖α)} (ec. 51),
  y para K parámetros «sound» (Clarke–Barron), S₁⁽ᵃ⁾ → (K/2) log₂ N (ec. 63), **independiente del prior en
  primer orden**. Con procesos correlacionados (sec. 4.3), el resultado se mantiene si, conocido α, la
  entropía es N·S₀ + O(1) (ec. 65): «all of the long range predictability is associated with learning the
  parameters».
- **Condiciones y patologías** (sec. 4.2–4.4): el coeficiente es la dimensión de espacio de fases d (ec. 64),
  no K, si el Fisher degenera; la asintótica vale solo para N ≫ d_VC; con d_VC = ∞ las fluctuaciones pueden
  impedir llegar nunca (ejemplo de la ec. 79). Con número de parámetros que crece con N, ley de potencias
  N^{μ/(μ+1)} (ec. 84; N^{1/2} en el ejemplo de teoría de campos, ec. 97).
- **Complejidad** (sec. 5): proceso periódico → I_pred(T→∞) = constante (log del periodo, en esencia);
  Markov con J fijo → constante; la medida propuesta es la **parte divergente** de I_pred, invariante frente
  a transformaciones locales (sec. 5.3). Insisten en que es una propiedad del **conjunto** (ensemble), no
  de una cadena concreta: «we shall search for measures of complexity that are averages over the
  distribution P[x(t)]» (pág. 40).

### 1.2 Abdallah y Plumbley: PIR y binding information

- Medidas de proceso estacionario (arXiv:1012.1890, ec. 1–11; arXiv:1206.0304, ec. 1–4):
  h_μ = H(X_t|pasado), ρ_μ = I(X_t; pasado) = H(X_t) − h_μ, **b_μ = I(X_t; futuro | pasado)** (la PIR),
  r_μ = H(X_t | pasado, futuro), con h_μ = r_μ + b_μ y H(X_t) = ρ_μ + r_μ + b_μ.
- **Binding information** (ec. 12–15): B(X₁..N) = Σ_t I(X_t; X_{t+1..N} | X_{1..t−1}) = H(X₁..N) − Σ_t H(X_t|resto).
  Es cero para variables independientes y para variables de entropía nula; sus maximizadores son los
  procesos de **paridad** (módulo K), que son «pseudo-independientes»: cualquier subconjunto de menos de N
  variables parece azar.
- Afirman que la PIR es baja en lo ordenado y en lo desordenado sin ser «over-universal», y en la Discusión
  rebaten a Bialek: la invariancia por transformaciones **no** exige subextensividad (B es invariante y
  extensiva).
- **Patologías en procesos gaussianos** (arXiv:1206.0304): para AR(N), b_μ = ½ log(1 + Σψ_k²) (ec. 26); en
  AR(1) normalizado, b_μ → ½ bit cuando ψ₁ → ±1 (movimiento browniano); los maximizadores son procesos
  **muy suaves** (polos múltiples en frecuencia cero), «counter-intuitive». Para MA(N), b_μ = −½ log(1 − b₁²)
  en MA(1): **la PIR no está acotada**, una sola observación puede dar información infinita sobre el futuro.
  Lo atribuyen a la precisión infinita y proponen ruido de observación (un modelo oculto de Markov).

### 1.3 Itti y Baldi (NIPS 2005) y Baldi e Itti (2010)

- **Definición formal** (NIPS, ec. 2): S(D,𝓜) = KL(P(M|D), P(M)) = ∫ P(M|D) log [P(M|D)/P(M)] dM, la media
  respecto al **posterior**. Es la misma dirección que usa la ley (posterior ‖ previo).
- Baldi e Itti (2010) usan la dirección contraria, K(P(M) ‖ P(M|D)), por comodidad algebraica, y señalan
  (lectura indirecta) que la media de esa sorpresa sobre los datos es la información mutua «permutada»
  K(P(D)P(M) ‖ P(D,M)), no la información mutua, mientras que con la dirección posterior ‖ previo la media sí
  es la información mutua. También dan que, en aprendizaje estacionario, la sorpresa por dato decae como
  1/N y que, con un factor de relajación ζ del prior, no se anula aunque los datos sean estacionarios.
- Ejemplo cualitativo (NIPS, pág. 5): una lluvia de píxeles de colores aleatorios «rapidly becomes
  unsurprising». Vale porque su modelo por posición es de dimensión baja (tasas de Poisson): K pequeño frente
  a N. En melodía con n-gramas es al revés (sección 3).

### 1.4 Melody Triangle: la PIR frente a oyentes

- El triángulo (cadenas de Markov de 8 estados, muestreadas con Dirichlet jerárquico) tiene esquinas
  «periodicidad», «ruido» y «repetición»; la PIR alta queda en el centro. La **hipótesis** era que los
  usuarios se quedarían en las zonas de PIR alta.
- **Piloto de laboratorio (2012), 6 personas**: «We have not been able to detect any systematic
  across-subject preference for any particular region of the triangle»; la hipótesis «was not confirmed».
  Los 4 músicos entrevistados usaron más la mitad periódica y predecible.
- **App (2013), 173 configuraciones «me gusta» a 9-6-2013**: sin análisis completo; ya se ve que se prefiere
  la mitad **predecible** (entropía baja, redundancia alta), no la franja de PIR alta.
- Conclusión: en lo leído no hay ninguna validación de la PIR como predictor del gusto. No se encontró un
  análisis posterior de esos datos (no se buscó a fondo más allá de 2013).

---

## 2. Afirmación (b): E[Σ KL] = I(Θ; X₁..N)

Notación: el aprendiz tiene un prior π₀(θ) y una verosimilitud p(x_t | x_<t, θ); su posterior es
π_t(θ) = p(θ | x≤t). Defino KL_t = D_KL(π_t ‖ π_{t−1}) e IC_t = −ln p(x_t | x_<t), con
p(x_t|x_<t) = ∫ p(x_t|x_<t,θ) π_{t−1}(θ) dθ (predictiva del aprendiz).

**Paso 1 (identidad puntual).** Por Bayes, π_t(θ)/π_{t−1}(θ) = p(x_t|x_<t,θ) / p(x_t|x_<t). Luego

  KL_t = E_{π_t}[ln p(x_t|x_<t,θ)] − ln p(x_t|x_<t) = **IC_t − E_{π_t}[−ln p(x_t|x_<t,θ)]**.

Sumando: Σ IC_t = A + R, con R = Σ_t E_{π_t}[−ln p(x_t|x_<t,θ)] ≥ 0 (la sorpresa que queda aun con el modelo
ya actualizado). En alfabeto discreto, 0 ≤ A ≤ Σ IC y η = 1 − R/Σ IC ∈ [0,1]. Esta identidad vale para
**cualquier** secuencia, sin esperanzas.

**Paso 2 (esperanza de un paso).** Fijado el pasado x_<t, si x_t se distribuye según la predictiva del
aprendiz, E_{x_t}[KL(π(·|x_<t,X_t) ‖ π(·|x_<t))] es, por definición, la información mutua
I(Θ; X_t | X_<t = x_<t). (Es la forma «KL esperado del posterior al previo» de la información mutua; con la
dirección previo ‖ posterior sale otra cosa: Baldi e Itti, 2010.)

**Paso 3 (regla de la cadena).** E[A_N] = Σ_t I(Θ; X_t | X_<t) = **I(Θ; X₁..N)**. La misma esperanza tiene
KL(π_N ‖ π₀), porque E[KL(π_N‖π₀)] = I(Θ; X₁..N) también. Pero A y KL(π_N‖π₀) son variables distintas
(el KL no es aditivo a lo largo del camino), y en la simulación ordenan las piezas de forma opuesta
(sección 5.3).

**Condiciones exactas.** La esperanza es bajo la mezcla m(x₁..N) = ∫ π₀(θ) Π_t p(x_t|x_<t,θ) dθ, es decir,
suponiendo que la secuencia se genera sacando θ del **prior del aprendiz** y luego los datos de su
verosimilitud. «Modelo bien especificado» no basta: hace falta también que el prior sea la distribución real
de θ. Si la fuente real es q (por ejemplo, una θ* fija, o una obra que no sale de ningún n-grama),
E_q[A] ≠ I(Θ;X₁..N) en general, y lo que vale es la asintótica de Clarke–Barron para θ* fija (sección 3).

**Relación con la I_pred de Bialek.** Si el futuro infinito identifica Θ (consistencia), Θ es función de
X_fut y

  I_pred(N) = I(X₁..N; X_fut) = I(X₁..N; X_fut, Θ) = I(X₁..N; Θ) + I(X₁..N; X_fut | Θ).

El segundo término es la información predictiva del proceso con θ conocida; con la condición (65) de Bialek
está acotado (en una cadena de Markov de orden 1, ≤ ln k). Así que **E[A_N] = I_pred(N) − O(1)**: coinciden
en la parte divergente, (K/2) ln N, que es la que Bialek propone como medida de complejidad. Si, conocida θ,
los datos son i.i.d., el término acotado es 0 y la igualdad es exacta: E[A_N] = S₁(N). Además,
E[KL_{N+1}] = I(Θ; X_{N+1}|X₁..N) = ℓ(N) − S₀ = **Λ(N)**: la sorpresa bayesiana esperada en cada paso es la
curva universal de aprendizaje de Bialek (ec. 13–14). La comprobación numérica está en 5.2.

**Lo que (b) no dice.** Es un enunciado sobre medias de conjunto. No dice nada del A de *una* obra concreta,
que no se muestrea del prior del aprendiz. Bialek lo advierte expresamente (sec. 5.3). Y la I_pred
«del proceso» que interesa para hablar de azar frente a estructura es la de la fuente con sus parámetros
(i.i.d. fija: I_pred = 0), no la del conjunto «θ desconocida» (I_pred ≈ (K/2) log N). **La ley mezcla los
dos objetos**: atribuye a A las propiedades del primero (cero en el azar) cuando A estima el segundo.

---

## 3. Afirmación (a): A en el azar, en la repetición y en medio

### 3.1 Aprendiz de bigramas con Dirichlet simétrico: fórmula cerrada

Fila r = x_{t−1}, parámetros actuales b = c_r + α (vector de k = 12), b₀ = Σ b, símbolo observado j. Como el
posterior nuevo es Dir(b + e_j):

  KL_t = ln b₀ − ln b_j + ψ(b_j + 1) − ψ(b₀ + 1),  IC_t = ln b₀ − ln b_j,

y se ve la identidad del paso 1: E_{Dir(b+e_j)}[−ln θ_j] = ψ(b₀+1) − ψ(b_j+1).

**Primera visita a una fila** (b = α·1): KL = ln k − ψ(kα+1) + ψ(α+1). Con k = 12: 0,382 nats si α = 1 y
1,52 nats si α = 0,1. Aunque la nota sea la «esperada», la primera observación de cada contexto
siempre deja aprendizaje O(1).

**Asintótica por fila.** Con ψ(x+1) = ln x + 1/(2x) + O(x⁻²), si la fila lleva n visitas y b_j ≈ nθ_j:

  KL_t ≈ 1/(2b_j) − 1/(2b₀) ≈ (1/θ_j − 1)/(2n).

Media sobre j ~ θ: **E[KL_t] ≈ (k₊ − 1)/(2n)**, donde k₊ = número de sucesores con θ_j > 0. Sumando en n:
**A_fila ≈ ((k₊ − 1)/2) ln n + O(1)**: es el (K/2) ln N de Bialek con K = k₊ − 1 parámetros libres por fila.
Es el resultado de Clarke–Barron para θ* interior en la cara del símplex que forma su soporte.

- **Fila determinista** (k₊ = 1, θ_j = 1): b_j = n+α, b₀ = n+kα, y KL_t ≈ (k−1)α/(2n²): **sumable**. A_fila
  converge a una constante, no a cero. En cambio, IC_t ≈ (k−1)α/n, de modo que Σ IC ≈ (k−1)α ln n diverge.
- **Fila uniforme** (k₊ = 12): A_fila ≈ (11/2) ln n. Doce filas visitadas dan **A ≈ 66 ln N** nats.

### 3.2 Consecuencias

1. **En el azar, A no es cero: es máxima.** Para un aprendiz que no conoce los parámetros, la secuencia
   i.i.d. uniforme de 12 símbolos es el problema de aprendizaje *más difícil* entre las fuentes de bigramas:
   las 12 filas usadas y con soporte completo, K_ef = 132. A ≈ (K_ef/2) ln N crece sin cota. Solo es cero
   para un aprendiz que **ya conoce** θ, y ese aprendiz da A ≡ 0 en *todas* las secuencias, también en la
   música.
2. **En la repetición literal, A no es cero: es finita.** Constante (una nota) ≈ 1,4–1,9 nats; motivo de 8
   alturas distintas ≈ 11–15 nats (8 filas deterministas). Por nota, A/N → 0, eso sí.
3. **Repetición literal ≠ determinismo para un modelo de memoria corta.** Un motivo con alturas repetidas
   (do-re-mi-fa-sol-fa-mi-re) es periódico, pero para el bigrama las filas re, mi y fa tienen dos sucesores:
   son filas estocásticas, con k₊ = 2. A crece como 3·(1/2) ln N (pendiente medida: 1,57; teórica: 1,5).
   El aprendiz de memoria corta **no ve la repetición como repetición**. Si la ley usa bigramas, la
   «repetición literal» de casi cualquier melodía real no tiene A acotada.
4. **No hay U invertida.** A depende, en primer orden, del número de transiciones con probabilidad no nula
   (k₊ de cada contexto visitado) y es monótona en él. La variación musical tiene un K_ef intermedio, así que
   su A queda **entre** la repetición y el azar, nunca por encima del azar. Y, asintóticamente, A ni siquiera
   distingue una fila (0,98; 0,01; 0,01) de una uniforme de 3: cuenta el soporte, no lo predecible.
5. **Régimen real de una obra.** Con bigramas sobre 12 alturas, K = 132; con trigramas, 1 584; con
   4-gramas, 19 008. Una pieza tiene N ≈ 200–1 000 notas: en el azar casi cada paso es la primera visita de
   un contexto, y A ≈ 0,38·N o 1,5·N (según α), **extensiva**. La frase de Itti y Baldi («rapidly becomes
   unsurprising») vale para N ≫ K, no aquí.
6. **η no arregla nada.** Asintóticamente η → 0 para *toda* fuente: con h > 0, A ~ ln N frente a
   Σ IC ~ N·h; con h = 0, A finita frente a Σ IC ~ (k−1)α ln N. A N finito, su orden depende de α
   (sección 5.1): con α = 1 y N ≤ 1 024 crece monótonamente hacia el azar; con α = 0,1 y N = 4 096 el máximo
   es la **repetición literal** del motivo determinista (η = 0,21 frente a 0,046 del azar). En esperanza,
   η es la fracción epistémica de la incertidumbre: E[KL_t] = I(Θ;X_t|x_<t) frente a E[IC_t] = H(X_t|x_<t),
   con E[R_t] = E_{π_{t−1}}[H(X_t|θ)], la parte aleatoria. Mide cuánto queda por aprender del modelo, no
   la calidad de la estructura.

---

## 4. Qué medidas de la familia valen cero en los dos extremos

### 4.1 Tabla (proceso estacionario de alfabeto finito; «periódico» = periodo p > 1, con θ conocida salvo que se diga)

| Medida | i.i.d. (θ conocida) | Periódico | ¿Cero en ambos? |
|---|---|---|---|
| Entropía rate h_μ | máx. (log k si uniforme) | 0 | no |
| Multi-information rate ρ_μ = I(X_t; pasado) | 0 | H(X_t) = log p | no |
| Excess entropy E / I_pred(∞) con θ conocida | 0 | log p (finita) | no (cero solo en el azar) |
| Complejidad estadística C_μ (estados causales) | 0 | log p | no |
| Parte **divergente** de I_pred (Bialek) con θ conocida | 0 | 0 (finita) | sí, pero también es 0 en cualquier Markov finito con θ conocida: no distingue nada dentro de esa clase |
| I_pred / I(Θ;X^N) con θ **desconocida** (lo que estima A) | (K/2) log N, **máxima** | O(1) | **no** |
| **PIR b_μ** | 0 | 0 (b_μ ≤ h_μ = 0) | **sí** |
| Residual (erasure) r_μ | h_μ | 0 | no |
| Binding information B (N variables) | 0 | H (= log p si se fija la fase) | cero en independientes y deterministas; B = H en el «giant bit» (bajo frente al máximo N−1 bits) |
| A con θ conocida | 0 | 0 | sí, trivialmente: es 0 para toda secuencia |
| A con θ desconocida (la ley) | máxima | finita > 0 | **no** |
| η = A/Σ IC | → 0 (lento) | → 0 (muy lento, 1/ln N) | asintóticamente es 0 en **todas** las fuentes; a N finito, su orden depende de α |

PIR de una cadena de Markov de orden 1 con matriz a y estacionaria π (rederivado, no copiado de *Connection
Science*): b_μ = I(X_t; X_{t+1} | X_{t−1}) = H(X_{t+1}|X_{t−1}) − H(X_{t+1}|X_t) = Σ_i π_i H((a²)_i·) − Σ_i π_i H(a_i·).
Uniforme: a² = a = uniforme, b = 0. Permutación: a² determinista, b = 0.

### 4.2 Patologías conocidas de la PIR (y de B)

1. **Continua sin techo**: MA(1) con b₁ → ±1 da b_μ → ∞ (arXiv:1206.0304, ec. 58). En AR los máximos son
   procesos suavísimos, casi brownianos, lo contrario de «interesante». Origen: la precisión infinita.
2. **Discreta**: está acotada (b_μ ≤ h_μ ≤ log k), pero sus maximizadores para N variables (binding) son los
   procesos de paridad, pseudo-independientes: ninguna parte pequeña tiene estructura visible.
3. **Es una tasa local de un proceso estacionario**: con un modelo de orden 1 no ve la forma a gran escala;
   para una obra concreta hay que estimar el modelo con la propia obra (circularidad).
4. **Sesgo de muestra pequeña**: la PIR del modelo «media a posteriori» de una secuencia aleatoria de 64
   notas sale 0,08 (α = 1) y 0,47 nats (α = 0,1), tan alta como la de las variaciones (sección 5.1).
5. **Modelo mal especificado**: la repetición literal de un motivo con alturas repetidas tiene, con bigramas,
   PIR ≈ 0,20–0,34 nats; la del proceso periódico real es 0.
6. **Sin validación con oyentes** en lo leído (Melody Triangle: piloto nulo; la app prefiere lo predecible).

### 4.3 La identidad que une PIR y sorpresa bayesiana

Para un observador que **no** conoce θ y cuyo futuro infinito identifica θ:

  I(X_t; X_fut | x_<t) = I(X_t; Θ | x_<t) + I(X_t; X_fut | Θ, x_<t) = **E[KL_t] + E_{π_{t−1}}[b_t(θ)]**.

La «PIR instantánea» de un aprendiz es la sorpresa bayesiana esperada (aprender parámetros) más la PIR con
parámetros conocidos. Sumando en t, la binding information de la mezcla bayesiana es
E[A] + Σ_t E[b_t]. En el azar, b ≡ 0 y todo lo que queda es E[A] ≈ (K/2) ln N > 0. **Para que la medida
valga cero en el azar hay que quitar exactamente el término A**, no maximizarlo. La ley propone lo
contrario de lo que haría falta para tener la U.

---

## 5. Cálculo numérico

Script: `abdallah_bialek_sim.py` (en esta carpeta); salida completa: `abdallah_bialek_sim_salida.txt`.
Aprendiz de bigramas, 12 símbolos, Dirichlet(α) por fila, condicionado al primer símbolo; 20 secuencias por
caso, en nats. M_DET = 8 alturas distintas (bigramas deterministas); M_MEL = do-re-mi-fa-sol-fa-mi-re;
«variaciones» = M_MEL transportado a 0, 5 o 7 semitonos con una nota cambiada ±1–2 por frase; «ruido p» =
cada nota de M_MEL sustituida al azar con probabilidad p. La PIR es la de la matriz media a posteriori al final.

### 5.1 A, Σ IC, η y PIR

α = 1:

| Caso | A (N=256) | ΣIC | η | PIR | A (N=4096) | ΣIC | η | PIR |
|---|---|---|---|---|---|---|---|---|
| constante | 1,37 | 43,7 | 0,031 | 0,116 | 1,39 | 74,0 | 0,019 | 0,018 |
| repetición M_DET | 9,93 | 179,5 | 0,055 | 0,461 | 11,01 | 410,0 | 0,027 | 0,113 |
| repetición M_MEL | 11,08 | 257,9 | 0,043 | 0,338 | 15,69 | 2 396 | 0,007 | 0,238 |
| variaciones | 42,03 | 505,4 | 0,083 | 0,272 | 144,25 | 6 910 | 0,021 | **0,422** |
| ruido p = 0,1 | 25,25 | 363,3 | 0,070 | 0,309 | 114,60 | 4 750 | 0,024 | 0,311 |
| ruido p = 0,3 | 44,62 | 512,5 | 0,087 | 0,209 | 180,14 | 7 515 | 0,024 | 0,230 |
| ruido p = 0,6 | 61,44 | 621,7 | 0,099 | 0,106 | 225,62 | 9 618 | 0,023 | 0,063 |
| i.i.d. uniforme | **70,78** | 658,8 | **0,107** | 0,091 | **243,79** | 10 343 | 0,024 | 0,014 |

α = 0,1:

| Caso | A (N=64) | η | PIR | A (N=4096) | η | PIR |
|---|---|---|---|---|---|---|
| constante | 1,92 | 0,279 | 0,073 | 1,93 | 0,168 | 0,002 |
| repetición M_DET | 14,93 | 0,403 | 0,370 | 15,46 | **0,210** | 0,017 |
| repetición M_MEL | 17,34 | 0,273 | 0,323 | 23,91 | 0,011 | 0,201 |
| variaciones | 58,16 | 0,411 | 0,463 | 314,11 | 0,046 | **0,448** |
| i.i.d. uniforme | **90,36** | **0,477** | 0,469 | **488,23** | 0,046 | 0,014 |

Lectura:

- **A es monótona** de la repetición al azar en todos los N y α. El i.i.d. uniforme siempre gana.
- **η no tiene U**: con α = 1 sube hacia el azar a N pequeño y se aplana a N grande; con α = 0,1 y
  N = 4 096 su máximo es la repetición literal del motivo determinista.
- **La PIR sí tiene U a N grande** (constante 0,002–0,018; azar 0,014; variaciones 0,42–0,45), pero con
  N = 64 y α = 0,1 el azar saca 0,47 (sesgo de muestra pequeña), y la repetición de M_MEL nunca baja de 0,2
  (modelo mal especificado).

### 5.2 Regla de la cadena y Bialek, comprobadas

Monte Carlo bajo el propio prior (θ de cada fila ~ Dir(α), 400 secuencias):

| α, N | E[A] | E[KL(π_N‖π₀)] | corr(A, KL total) |
|---|---|---|---|
| 1, 64 | 20,38 ± 0,04 | 20,24 ± 0,05 | −0,835 |
| 1, 256 | 58,44 ± 0,10 | 58,79 ± 0,12 | −0,850 |
| 1, 1024 | 124,30 ± 0,17 | 124,22 ± 0,18 | −0,838 |
| 0,1, 64 | 40,32 ± 0,43 | 40,47 ± 0,34 | +0,977 |
| 0,1, 1024 | 121,12 ± 0,89 | 121,38 ± 0,69 | +0,974 |

Las dos esperanzas coinciden dentro del error: las dos son I(Θ; X₂..N | X₁). Pendiente de A en el i.i.d.
uniforme: dA/d ln N = 65,4 (N de 1 024 a 4 096) y 65,9 (de 4 096 a 16 384), frente a la teórica
K/2 = 132/2 = 66. Es el (K/2) log N de Bialek.

### 5.3 Suma de KL por paso frente a KL total: el orden se invierte

| Caso (α = 1, N = 4096) | A = Σ KL_t | KL(π_N ‖ π₀) |
|---|---|---|
| constante | 1,39 | 63,0 |
| repetición M_DET | 11,01 | **323,0** |
| repetición M_MEL | 15,69 | 214,8 |
| variaciones | 143,4 | 232,3 |
| i.i.d. uniforme | **243,8** | 171,4 |

Las dos medidas del «aprendizaje total» tienen la misma esperanza bajo el prior, pero puntualmente
ordenan las obras al revés: el KL total premia la repetición (un posterior concentrado en un vértice del
símplex está «lejos» del prior uniforme) y la suma por pasos premia el azar. Con α = 0,1 las dos premian el
azar. **El ranking de las obras depende de una elección arbitraria de definición y del prior**, no de la
estructura.

---

## 6. Conclusiones para el proyecto

1. **(b) es correcta como teorema de medias**: E[A] = I(Θ;X₁..N) (regla de la cadena), con la esperanza bajo
   la predictiva a priori del aprendiz; coincide con la I_pred de Bialek salvo un término acotado (exacta si,
   conocida θ, los datos son i.i.d.), y la sorpresa esperada por paso es la curva Λ(N) de Bialek. No
   justifica nada sobre el A de una obra concreta.
2. **(a) es falsa** para el aprendiz propuesto: A ≈ Σ_contextos ((k₊ − 1)/2) ln n_contexto. Es un contador
   de **carga de aprendizaje** (cuántas probabilidades distintas de cero hay que estimar), máxima en el azar
   uniforme, finita en la repetición determinista y logarítmica en la repetición de motivos con alturas
   repetidas. No tiene U invertida. η tampoco: tiende a 0 en todas las fuentes y su orden depende de α y N.
3. **La medida de la familia con U es la PIR con parámetros conocidos** (o su versión instantánea con el
   modelo actualizado, sin el término de aprendizaje de parámetros). Por la identidad de 4.3, A es justo
   lo que hay que restarle a la PIR del aprendiz para que valga cero en el azar. Aun así, la PIR tiene
   patologías (sin techo en lo continuo, paridad en lo discreto, sesgo con N pequeño, sensibilidad al orden
   del modelo) y **ningún apoyo empírico** con oyentes en lo leído: el piloto del Melody Triangle (6
   personas) no halló preferencia por la franja de PIR alta, y la app (173 «me gusta») muestra preferencia
   por la mitad predecible.
4. **Si se quiere rescatar la idea**, las salidas defendibles serían: (i) una PIR estimada con un modelo de
   orden variable (tipo PPM/IDyOM) que vea la repetición literal como determinista, corrigiendo el sesgo de
   N pequeño, y validada contra el examen fijo antes de usarse; (ii) una A con un prior jerárquico que
   explique el azar con pocos parámetros (todas las filas iguales), lo que podría crear una U, pero entonces
   el resultado depende del prior, que es justo lo que el primer orden de Bialek no permite garantizar. Las
   dos son hipótesis, no resultados, y deben pasar la falsación antes de entrar en ninguna regla.

## Fuentes

- [Bialek, Nemenman y Tishby, arXiv physics/0007070](https://arxiv.org/abs/physics/0007070)
- [Abdallah y Plumbley, arXiv:1012.1890](https://arxiv.org/abs/1012.1890)
- [Abdallah y Plumbley, arXiv:1206.0304](https://arxiv.org/abs/1206.0304)
- [Itti y Baldi, NIPS 2005](https://proceedings.neurips.cc/paper_files/paper/2005/file/0172d289da48c48de8c5ebf3de9f7ee1-Paper.pdf)
- [Baldi e Itti, «Of bits and wows» (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2860069)
- [Ekeus et al. 2012, Melody Triangle (Zenodo)](https://zenodo.org/records/4285440)
- [Ekeus et al. 2013, SMC (Zenodo)](https://zenodo.org/records/850281)
- Abdallah y Plumbley (2009), *Connection Science* 21(2–3), 89–117, doi:10.1080/09540090902733756 (no leído)
