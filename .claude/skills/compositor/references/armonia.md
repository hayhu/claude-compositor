# Armonía tonal

Cuándo leerlo: F4 (plan armónico) y F7 (escritura). Conducción de voces en `conduccion-voces.md`.
Fuentes de técnica: Aldwell y Schachter, *Harmony and Voice Leading*; W. Piston, *Harmony*.

Notación de cifrados, **solo ASCII** para que la lean los scripts (también en `plan.toml`):
- mayúsculas = acorde mayor; minúsculas = menor; `o` = disminuido (`viio7`, `iio6`);
  `/o` = semidisminuido (`vii/o7`, `ii/o65`); `+` = aumentado;
- inversiones: `I6`, `I64`, `V65`, `V43`, `V42`;
- secundarias: `V/V`, `V7/IV`, `viio7/ii`;
- prestados: `bVI`, `bIII`, `bVII`, `iv` (en mayor); `b` y `#` alteran la fundamental;
- especiales: `N6` (napolitana), `It6`, `Fr6`, `Al6` (sexta aumentada italiana, francesa y
  alemana), `Cad64` (seis-cuatro cadencial).

Las notas (no los cifrados) se nombran con alteración Unicode o ASCII indistintamente: B♭3 = Bb3.

## 1. Funciones y progresión normativa

| Función | Acordes (mayor) | Acordes (menor) |
|---|---|---|
| Tónica (T) | I, vi, (iii) | i, VI, (III) |
| Predominante (PD) | IV, ii, ii6, ii65, N6, sextas aumentadas, iv y bVI prestados | iv, iio6, ii/o65, N6, sextas aumentadas, VI (antes de PD) |
| Dominante (D) | V, V7, viio6, vii/o7, viio7 (prestado), Cad64 → V | V, V7, viio6, viio7 (con la sensible elevada) |

- **Ciclo normativo: T → PD → D → T.** Puede prolongarse cada función (I–vi–IV–ii–V–I).
- La **retrogresión** D → PD (V–IV) debilita la direccionalidad. Úsala solo como color
  pasajero, nunca en una cadencia.
- En menor, la sensible **siempre elevada** en V y viio7. La escala melódica ascendente
  (6.º y 7.º elevados) sirve para la línea; la descendente es natural.
- Movimientos fuertes **de la fundamental** (no del bajo real, que puede moverse por grados
  gracias a las inversiones): 5.ª descendente (o 4.ª ascendente), 3.ª descendente,
  2.ª ascendente. Los encadenamientos por 3.ª ascendente o 2.ª descendente son más débiles
  y conviene usarlos con intención. Un bajo que baja por grados (I–V6–vi, el lamento) es
  normal y expresivo.

## 2. Ritmo armónico

- En tempo moderado: 1–2 acordes por compás. Aceleración (2–4 por compás) en la
  continuación de una oración y antes de las cadencias. Ralentización (un acorde durante
  2–4 compases, o un pedal) en introducciones, codas y momentos de suspensión.
- Un cambio de acorde en un tiempo débil que se prolonga sobre el fuerte produce síncopa
  armónica: debilita. La norma es cambiar de acorde en el tiempo fuerte.
- El cambio de ritmo armónico es uno de los motores principales de la tensión (ver
  `enganche.md`).

## 3. Cadencias

| Cadencia | Fórmula típica | Uso |
|---|---|---|
| CAP | (PD) – Cad64 – V(7) – I, soprano 2–1 o 7–1 | Cierres de sección y final |
| CAI | V – I con la 3.ª o la 5.ª en la soprano, o con viio6 | Cierres provisionales, antecedente |
| SC | … – V (también V/V – V) | Fin de antecedente, de B o de transición |
| CF (frigia) | iv6 – V en menor, el bajo baja por semitono | SC con sabor arcaico y expresivo |
| CR (rota) | V – vi (o V – bVI en mayor: más sorpresa) | Evitar la CAP esperada: extensión y sorpresa |
| PL (plagal) | IV – I, o iv – I en mayor (muy romántico) | Tras la CAP final, en la coda: «amén» |

- **Cad64**: I64 en tiempo fuerte = doble apoyatura de V (6→5, 4→3). Va siempre seguido de V.
- Picardía: terminar una pieza en menor con I mayor. Mejor si se prepara.

## 4. Color armónico (orden aproximado de intensidad)

1. **Dominantes secundarias** (V/x, V7/x, viio7/x) justo antes de su acorde objetivo:
   V/V–V, V7/IV–IV, V/vi–vi, V/ii–ii. Dan dirección y color sin salir de la tonalidad.
2. **Intercambio modal** (en mayor, acordes del menor homónimo): iv, bVI, bIII, bVII,
   ii/o7, iv6. Dan melancolía súbita. El iv–I final es muy expresivo.
3. **Napolitana (N6 = bII6)**: predominante intensa, sobre todo en menor. N6 → (Cad64) → V.
4. **Sextas aumentadas** (sobre b6 en el bajo, resuelven a V con el intervalo aumentado
   abriéndose a la octava): It6 (b6, 1, #4), Fr6 (b6, 1, 2, #4), Al6 (b6, 1, b3, #4).
   La Al6 → Cad64 → V evita las quintas paralelas de Al6 → V. En mayor, la Al6 que va al
   Cad64 se escribe con #2 en lugar de b3 (4.ª doblemente aumentada), porque resuelve
   subiendo a la 3.ª del Cad64.
5. **Cromatismo romántico**:
   - Mediantes cromáticas: I → bVI, bIII, III, VI (acordes a distancia de 3.ª con una nota
     en común). Mejor en momentos de sorpresa o de transición entre secciones.
   - viio7 como pivote enarmónico: cada acorde disminuido puede funcionar como viio7 de
     4 tónicas distintas (cada una en mayor o en menor).
   - Al6 ≡ V7 enarmónico: pivote para modular medio tono.
   - Bajo descendente cromático (lamento) con armonías cambiantes.
   - Pedal (tónica o dominante) con armonías que cambian encima: tensión con estabilidad.

**Dosificación**: el color funciona por contraste con un fondo diatónico. Orientativo para
una pieza romántica: al menos un 60 % de los compases con armonía diatónica funcional.
Cada recurso fuerte (N6, Al6, mediante cromática) se usa 1–3 veces y en un lugar
importante.

## 5. Modulación

- **Tonalidades vecinas** (comparten la armadura o difieren en una alteración): relativa,
  dominante, subdominante y sus relativas. Planes típicos:
  - Mayor: I → V (forma clásica) · I → vi · I → IV · I → bVI o III (romántico, mediantes).
  - Menor: i → III (relativa) · i → v · i → iv · i → VI.
- **Métodos**:
  1. *Acorde pivote* (por defecto): un acorde común a las dos tonalidades, reinterpretado.
     Por ejemplo, de Do a Sol: vi en Do = ii en Sol → V7 → I en Sol.
  2. *Cromática*: una voz se mueve por semitono y convierte un acorde en la dominante de
     la nueva tonalidad.
  3. *Nota común*: entre mediantes cromáticas, se mantiene una nota y cambia el resto.
  4. *Directa*: tras una cadencia, empieza la frase siguiente en la nueva tonalidad. Va
     bien al comenzar la sección B.
- **Confirmación**: una modulación solo existe si la nueva tonalidad se confirma con una
  cadencia (V–I en ella). Si no, es una tonicización pasajera.

## 6. Secuencias

| Secuencia | Esquema | Efecto |
|---|---|---|
| Quintas descendentes | I–IV–viio–iii–vi–ii–V–I (o con séptimas, o con secundarias V7/x) | Inevitabilidad, impulso hacia la cadencia |
| Terceras descendentes | I–vi–IV–ii… o con acordes 6/3 paralelos | Descenso suave y lírico |
| 5–6 ascendente | I–vi6–ii–viio6–iii… | Elevación gradual, intensificación |
| Ascendente por grados con secundarias | V/ii–ii–V/iii–iii… | Clímax, *crescendo* |
| Bajo de lamento | i–v6–iv6–V (bajo diatónico que baja de la tónica a la dominante), o cromático: en La menor, A–G♯–G–F♯–F–E | Duelo, melancolía |

**Eslabón** = cada aparición del modelo, incluida la primera.
**Regla: 2–3 eslabones como máximo** y salida con un gesto distinto, que suele ser la
cadencia. Una secuencia de 4 eslabones o más suena mecánica. Excepción: la cadena completa
de quintas (4 eslabones) solo hacia una cadencia importante, y anotada en el registro de
licencias.

## 7. Notas extrañas: el material de la expresividad

| Tipo | Definición | Valor expresivo |
|---|---|---|
| Nota de paso | Entre dos notas del acorde, por grado, en tiempo débil | Fluidez |
| Bordadura | Sale y vuelve a la misma nota por grado | Ornamento, ondulación |
| **Apoyatura** | Disonancia **en tiempo fuerte**, a la que se llega por salto (o sin preparar), que resuelve por grado | **El gesto más emotivo**: suspiro, anhelo |
| **Retardo** | Preparación (consonante) → suspensión (disonante, en tiempo fuerte, nota ligada) → resolución por grado descendente (4-3, 7-6, 9-8; 2-3 en el bajo) | Tensión dulce, nostalgia |
| Anticipación | La nota del acorde siguiente llega antes, en tiempo débil | Impulso hacia la cadencia |
| Escapada | Sale por grado y resuelve por salto en la dirección contraria | Ligereza |
| Nota pedal | Nota sostenida (normalmente en el bajo) mientras cambian los acordes | Tensión estable |

**Regla de verticalidad**: en un tiempo fuerte, una nota ajena al acorde de ese momento debe
ser una apoyatura, un retardo, o una nota de paso o bordadura acentuada que **resuelva por
grado**. Se aplica a las notas de valor ≥ corchea en tempo lento, o ≥ negra en tempo
rápido. Si la nota no resuelve, es un error de armonía, no una disonancia expresiva. La
línea base lb02 tiene un caso: un Fa en el violín sobre un acorde de Mi mayor, por un
desfase entre partes.

**Regla de la nota de resolución**: mientras suena una apoyatura o un retardo, **ninguna
otra voz toca su nota de resolución** (salvo el bajo en el retardo 9–8). Es el error más
típico al escribir apoyaturas: por ejemplo, el piano tocando la 3.ª del acorde mientras el
violín hace 4–3.

## 8. Cómo se escribe el plan armónico (F4–F5)

**Método 2: la armonía se lee en el dúo.** Primero se escriben el plan del bajo y el dúo
nota contra nota (`dos-voces.md` §2–§3). Después cada nota del bajo, con su grado, da el
acorde por la **regla de la octava** (`dos-voces.md` §4): 1 y 5, 5/3; 3 y el 6 que baja, 6;
2, 6/4/3 si sube y 6 si baja; 4, 6/5 si sube y 4/2 si baja; 7, 6/5. La melodía decide entre
los que caben. El cifrado es la **lectura** del dúo, no su origen: si un cifrado da un bajo que
no canta, se cambia el bajo del dúo, no se maquilla el cifrado. Si la melodía repite, el
cifrado repite (`dos-voces.md` §7).

En `plan.toml`, un acorde por medio compás o por compás, separados por `|` (barras de
compás). Por ejemplo, un antecedente en Re menor:
```
A1: "i V65 | i iv | V7/III III | iv SC:V"
```
(Bajo resultante: D–C♯–D–G–C–F–G–A. Comprueba siempre la línea del bajo: por ejemplo,
iv6 → V65 en Re menor daría B♭–C♯, una 2.ª aumentada.)
- Marca las cadencias con su abreviatura (`CAP:`, `SC:`, `CR:`…) delante del acorde de llegada.
- **Reparto en el compás.** El analizador reparte los acordes de un compás en partes iguales
  de pulso. Si no es exacto, el primero se queda el resto: en 3/4, `vi ii6` es 2 + 1. Para
  otro reparto, escribe un acorde por pulso con `%` («se mantiene el anterior»): en una
  hemiolia de 3/4 cuyo Cad64 entra en el 3.er tiempo del compás anterior, el compás siguiente
  se escribe `% V7 %` (Cad64 en el 1.er tiempo y V7 en el 2.º y el 3.º).
- Marca los colores especiales con una nota breve: `N6 (clímax)`, `bVI (sorpresa)`.
- Comprueba: ciclo T–PD–D en cada frase, cadencias coherentes con `forma.md` §8, ruta
  de modulaciones confirmada, color dosificado (§4).
- Comprueba también lo que el cifrado esconde: el bajo de cada acorde tiene que ser la nota
  del dúo; el pedal se declara en `[secciones.bajo]` (`tipo = "pedal"`, y en `duo` sus
  compases), con los acordes de encima en el cifrado (`I | IV64 | V65 | I`);
  no se le pone un bajo nuevo a cada acorde; el 5 de la cadencia llega desde la tónica (6/4,
  I–V–I), ii o IV, y por cromatismo (♭6 o ♯4), como mucho una vez por período.
