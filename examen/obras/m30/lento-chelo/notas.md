# Notas del compositor · Nocturno en re menor (m30, encargo lento-chelo)

m30 = m29 con **un solo cambio**: el regreso de A (A′, c. 31–35, y el enlace del c. 40). La introducción, A (c. 3–18),
B (c. 19–27), la retransición (c. 28–30), el clímax (c. 36–39) y la coda (c. 41–44) son los de m29, nota por nota
(`diff` frente a `examen/obras/m29/lento-chelo/lento-chelo.ly`: solo cambian los c. 31–35 y 40, y el pedal de los
c. 31–32). Sin rondas de G1, para que m30 − m29 mida solo el regreso. Concepto, P1–P5 y el resto de la obra: ver las
notas de m29.

## El problema
En las dos rondas de m29, G1 castigó el regreso: el tema entraba sobre el 6/4 de la dominante (La1, c. 31–32) y lo
leyó como «reexposición fallida» o «frustrada en cuarta y sexta», sin peso tonal. Además la melodía volvía literal
(c. 31–35) y G1, en la 2.ª ronda, pedía para el regreso «una ligera ornamentación melódica… para que suene
transformado por lo vivido en la sección central».

## Qué hace m30: la reprise romántica de lo lento
La cabeza entra literal **en la tónica** y se reconoce desde la primera nota. La melodía se transforma en los sitios
que la repetición ya ha preparado (`mel.repetir-cambiar`):
- la nota larga que cierra la segunda frase florece, como en las reprises de los nocturnos;
- la continuación sube a otra meta (esto ya estaba en m29);
- la cadencia se amplía (también de m29).

Debajo, el dúo del regreso es nuevo (P5). El bajo baja a Sol y sube por grados en lugar de subir desde Do♯. La segunda
frase cae en una rota dentro del tema (V7–VI).

### Compás a compás (violonchelo · bajo y armonía · piano)

| c. | Violonchelo | Frente a A1 | Bajo · armonía | Piano |
|---|---|---|---|---|
| 31 | La3–Re4–Fa4 (cabeza) | literal (c. 3) | **Re2, i**: el V7 de la retransición (c. 30) resuelve. Antes: La1, i64 | m.i. en 8.as quebradas Re2–Re3–Fa3–La3; la m.d. tiene Re5 y repite sobre la tónica el gesto La5–Sol5–Mi5 de la retransición (c. 29), que ahora se resuelve. Antes: Re5–Mi5–Fa5 |
| 32 | Fa4–Mi4–Re4, Mi4 tenido | literal (c. 4) | Re2 → **Sol1, i–iiø65** (el Mi4 del violonchelo es la 5.ª disminuida del acorde). Antes: i64–V sobre La | m.d. Re5/La4 → Si♭4/Sol4: prepara la 7.ª (Sol) del V7 siguiente; pedal en cada medio compás |
| 33 | La3–Do♯4–Sol4 (7.ª preparada) | literal (c. 5) | **La1, V7** en estado fundamental. Antes: Mi2, V43 | m.i. La1–Mi2–La2–Mi3, sin la sensible (ya la lleva el violonchelo); m.d. Mi5–Re5–Do♯5 sobre el Sol4 tenido |
| 34 | Sol4 (retardo 6–5)–Fa4–Mi4, y **la nota larga florece**: Fa–Sol–La–Sol–Fa–Mi en semicorcheas | **ornamentado** (c. 6) | **Si♭1, VI**: la rota. Antes: Fa2, i6 | la m.d. se queda (Re4–Si♭4–Re5) mientras el violonchelo adorna; m.i. Si♭1–Fa2–Re3–Fa3 |
| 35 | Fa4–Sol4–La4–Sol4 | literal (c. 7) | **Si♭1–Do2, iv6–V7/III**: la subida Sol–La–Si♭–Do llega al Fa del III (c. 36). Antes: Sol2–Do2 | la m.d. ya no ataca el Sol5 contra el Fa4 del violonchelo: Re5/Si♭4 y luego Sol5/Do5 |
| 36–37 | La–Si♭–Do–Si♭ · Si♭–Do–Mi♭5 ff | cambiados (m29): la continuación sube a otra meta | III–VI6 · N6 | igual que m29 |
| 38–39 | hemiolia Re5–La4–Do♯5 · Re5 | cambiados (m29): cadencia ampliada | Cad64–V–V7 · CAP | igual que m29 |
| 40 | Re5 y respiración | cambiado (m29) | **i–V65**: Do♯2 en el bajo, que lleva al Re2 de la coda. Antes: V7 con La1 | m.d. sin el Do♯5, para no duplicar la sensible |

### Cuánto cambia
- **Por compás, frente a A1: 6 de 10 compases de la melodía del regreso cambian, el 60 %.** Son el c. 34
  (ornamentado) y los c. 36–40 (la meta y la cadencia, como en m29). Quedan literales 4: los c. 31–33 y 35. En m29
  cambiaban 5 de 10 (50 %); el que se añade es el c. 34. El tope del encargo (60 %) se alcanza con un solo
  ornamento, porque el clímax y la cadencia ya ocupaban 5 compases. Por eso no se adornó también el Mi4 del c. 32.
- **Clases del analizador** (`analisis_economia.clasificar`):
  - literales: c. 31, 32, 33 y 35;
  - variados: c. 36, 37 y 38;
  - transportado: c. 39;
  - «nuevos»: c. 34 y 40.

  El c. 34 sale «nuevo» porque añade 5 notas a 4 y el parecido de alturas (0,61) no llega al 0,75 que pide la medida.
  Ver «Fricciones».
- En la obra: 23 % de compases literales, 39 % variados y 39 % nuevos (m29: 25 / 39 / 36). Compases nuevos entre el
  60 y el 80 % de la obra: 11 %, como las obras reales (umbral 61 %): `[reexposición nueva]` no salta.

### Por qué la entrada ya no suena fallida
1. **Llega a la tónica.** La retransición se queda sobre la dominante tres compases (Sol♯–La, pedal de La, V7 con
   poco rit.). Su V7 resuelve en Re2 en estado fundamental justo cuando entra la cabeza, a tempo (c. 31). El
   analizador lo cuenta ahora como cadencia auténtica (c. 31, en «Cadencias auténticas en las notas»). Ya no hay 6/4
   de dominante ni «bajo anclado en La».
2. **Lo nuevo viene después de que el tema se ha reconocido.** El primer compás es el de A1 (cabeza, tónica, figura
   de la m.i. en el mismo registro). El bajo empieza a cambiar en el 2.º compás (Sol1), como prevé P5: «a menudo basta
   cambiarlo desde el 3.er compás del regreso».
3. **El cambio de la melodía cae donde se espera y con sentido.** En A, la versión en dominante cerraba en i6. Aquí
   la 7.ª preparada (Sol4) cae en la rota V7–VI, y la nota larga se abre en una fioritura que dibuja ya la
   continuación (Fa–Sol–La–Sol). Es «el mismo tema, más vivido», y no la rearmonización «por variar»: el bajo tiene
   tipo y meta. Sube por grados Sol–La–Si♭–Do hasta el Fa del III (c. 36), en contrario a la línea de la m.d.
   (Re5–Si♭4–La4).

## Analizador y plan
- `analizar.py --plan`: **0 errores, 1 aviso**, el `[tocabilidad piano]` de los c. 11–15, que viene de m29 y tiene
  licencia. Escritura (G1): todos los detectores al 0 %. Correlación de tensión con el plan: 0,75 (m29: 0,78).
- Comprobado también **sin licencias**. En el regreso solo quedan los dos avisos de armonía de los c. 34 y 35, que
  forman parte del diseño del tema y tienen licencia.
- Por el camino aparecieron y se corrigieron tres problemas:
  - 8.as paralelas violonchelo–m.d. en el c. 31 (Re/Re → Fa/Fa, con el eco Fa–Mi–Re de la m.d.);
  - la sensible duplicada en el c. 33 (Do♯3 en la m.i.);
  - la apoyatura Fa4 del violonchelo contra el Sol5 de la m.d. en el c. 35.

  También salió `[bajo]` (28 % de acordes invertidos, por debajo del 30 %). Se arregló con iv6 en el c. 35 y V65 en
  el c. 40; las dos inversiones sirven a la línea del bajo.
- `validar_plan.py`: 0 errores, 1 aviso. Es el de m29: clímax al 84 % con coda del 9 %.
- Plan actualizado:
  - el texto de la narrativa y del clímax;
  - en la RT, la pedal que resuelve en Re2;
  - en A3: `funcion`, `armonia` («i | i ii/o65 | V7 | VI | iv6 V7/III | III VI6 | N6 | Cad64 V V7 | CAP:i | i V65»),
    `textura`, `sorpresa` (la rota dentro del tema), `cambia` y el bajo (salida Re2, grave Sol1);
  - las licencias de los c. 31, 34 y 35.
- Compilado con `build.py --png --sin-audio`. PNG revisados: páginas 2 y 3, c. 28–44.

## Licencias
- **c. 31, `rep.regreso-literal`** (≥ 1 regreso literal de ≥ 8 c.): el regreso literal más largo del tema es de
  3 c. (c. 31–33). Es a propósito: es lo que m30 pone a prueba. Se cumple la otra mitad de la regla: el tema ocupa
  el 27 % de la obra (mínimo 20 %), y el regreso no pasa del 70 % de compases cambiados, a partir del cual dejaría
  de serlo.
- **c. 34**: el Sol4 ligado (6–5 sobre VI) y el adorno en semicorcheas.
- **c. 35**: Fa4 y La4, de paso sobre el iv6.

## Fricciones
1. **`rep.regreso-literal` contra la reprise romántica.** La cifra (≥ 8 c. literales) y la reprise ornamentada no
   caben juntas en un tema de 8 c. con clímax en su continuación. Aquí la tirada literal más larga de la obra pasa a
   ser la repetición del consecuente (c. 11–14, 4 c.). Si el examen premia a m30, la cifra debería aceptar «cabeza
   literal ≥ 3–4 c. y transformación en los sitios conocidos ≤ 60 %» en lo lento.
2. **La medida de economía no ve el ornamento.**
   - Clasifica el c. 34 como «nuevo», no como variado.
   - Deja de contar A3 como regreso del tema: el tema pasa del 39 % al 27 % de la obra y sus regresos, de 2 a 1.
   - El propio módulo ya reconoce que «el corpus tiene regresos ornamentados que la medida ve» mal.
   - Un ornamento de ≤ 2 notas añadidas (Fa–Sol–Fa) contaría como variado, pero suena menos a nocturno. No se cambió
     la música para contentar a la medida.
3. **La licencia por compás tapa todos los avisos de ese compás.** La licencia de `rep.regreso-literal` en el c. 31
   escondía unas 8.as paralelas reales, que se encontraron al analizar sin licencias y se corrigieron. Conviene que una
   licencia de forma no oculte avisos de escritura.
4. **El 60 % llega enseguida.** Con el clímax en el regreso (P4 y el plan), la meta y la cadencia ya cambian 5 de
   10 compases. El margen para ornamentar los compases de presentación es de un solo compás. Por eso m30 − m29 mide,
   sobre todo, la entrada en la tónica, el bajo nuevo de los c. 32–35 y la rota con la nota que florece. No mide una
   ornamentación extensa.
5. **La rota dentro del tema (V7–VI, c. 33–34)** la registra el analizador como cadencia («c. 34 V7–vi»). La prepara
   la iiø65 y la 7.ª preparada, pero un lector como G1 podría oírla como desvío. P4 pide un acorde pivote para la rota
   del recurso firma, y esta no lo es. VI suena dos veces en el regreso (c. 34 y VI6 en el c. 36).
6. **Bajo del c. 31 igual que en A1 (Re2).** La entrada en la tónica lo exige. `bajo.regreso` se cumple desde el
   c. 32, y el calco no salta.

## Proceso
- Sin G1, sin J2 y sin audio, como pide el encargo.
- Durante la edición, una sustitución mal acotada sobrescribió el `.ly`. Se restauró desde la copia de m29 y se
  volvieron a aplicar los cambios; el `diff` final frente a m29 muestra solo los compases citados.
- Los juicios no se anotaron en `evaluacion/`.
