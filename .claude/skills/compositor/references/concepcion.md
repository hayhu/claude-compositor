# Concepción: cinco técnicas para la primera versión (P1–P5)

Salen de los defectos que el juez G1 (Gemini) repitió en 10 críticas de nuestras obras
(`docs/investigacion/defectos-recurrentes-g1.md`) y son técnicas de los maestros románticos, no gustos del juez.
Probadas en el examen (m29, 16-12-2026: obras nuevas desde cero, lo único distinto de m28 eran estas técnicas): m29 gana
a m28 4–0 con G1 en los dos lentos, +1,7 y +1,5 en la escala; el juez Claude aislado no lo confirma (ver
`docs/investigacion/examen-m24-linea-base.md`). Solidez H: probadas en lo lento; en lo rápido, por comprobar.
Los ejemplos con compases son de obras del examen anteriores (m26–m28): sirven para reconocer el defecto, no como modelo.

Dónde entra cada una: P3 en F5 (tema), P5 en F4 (dúo y regreso), P1 y P2 en F6 (textura y B), P4 en F2 y F6 (clímax).

Criterio: técnicas de oficio del repertorio, no reglas para agradar a G1. Ninguna entra en el canon sin pasar el
examen fijo (`examen/`), con la escala y los jueces de siempre.

### P1. El piano en tres planos, con el centro lleno (C1, C2 y C7) · F6

**Qué hace el compositor.** En `textura`, cada sección declara tres planos con su registro, no solo la figura:
- el bajo, como línea;
- el relleno armónico en el registro medio (Do3–Do5), con voces reales que conducen: notas comunes tenidas y
  semitonos;
- la línea: la voz interior o el halo.

Técnicas con nombre:
- la textura en tres planos de la canción sin palabras: canto, figura quebrada en el centro y bajo;
- la disposición abierta, con la 10.ª en la m.i. (Schumann, Brahms);
- las notas tenidas en las voces interiores mientras la figura se mueve.

Y la regla de oficio que falta en `tex.figura`: **la figura llega a la cadencia y cambia en la costura, no antes.** La
cadencia se escribe dentro de la figura, que se ensancha. No pasa a negras y blancas. Es `forma.frontera` llevada al
compás.

**Cómo se comprueba.**
- Un detector nuevo, «hueco medio»: más de dos octavas vacías entre la voz superior del piano y la cuerda, o entre dos
  capas del piano, durante un pulso o más. Umbral: el P90 de los lentos de cuerda y piano del corpus, por carácter
  (no el vals, donde el hueco es el género).
- «Voces reales»: la mediana de alturas distintas que suenan por pulso entre Do3 y Do5.
- «Figura cortada»: compases de cadencia en los que la m.i. deja la figura por valores de blanca o más.

Las tres se miden con los eventos de `salida/` y se calibran con `calibrar_escritura.py` o un primo suyo.

**Riesgos.**
- `piano.registro` y `piano.md` §6, que piden no tapar a la cuerda. El relleno va **por debajo** del violín y **en
  disposición abierta, sin la octava del solista** con el violonchelo.
- `[grave cerrado]`: el relleno no baja de Do3 con terceras.
- La sobrecarga: tres planos no son cuatro voces en cada pulso; la mediana del maestro manda.

### P2. La cuerda también canta en la B (C3) · F3–F6

**Qué hace el compositor.** El encargo dice «la cuerda canta». Cuando la B da el tema al piano (`forma.b-lento`,
opción 3), la cuerda no hace notas largas. Hay tres maneras, todas del dúo romántico:
1. **Diálogo por miembros:** el piano canta un miembro de 2 c. y la cuerda responde con el siguiente (pregunta y
   respuesta).
2. **Imitación:** la cuerda entra con la cabeza del tema de la B a la 8.ª o a la 10.ª, a un compás de distancia; en
   la segunda frase se cambian los papeles (*Stimmtausch*).
3. **Contracanto cantabile:**
   - en el registro de canto de la cuerda: violonchelo Re3–La4; violín en las cuerdas Re y La, no la Sol tenida;
   - con un gesto del tema por frase;
   - se mueve cuando el piano se queda.

La otra salida es la de los dúos reales: la cuerda canta el tema de la B y el piano toma el canto en el regreso, que
`piano.portador` ya prevé («a menudo en el 2.º regreso»).

**Corrección del canon.** `mel.contracanto` dice «más lenta que la melodía». Para la cuerda en la B debería decir:
«más lenta de media, pero con perfil: al menos un gesto del tema por frase, y nunca un compás entero de nota tenida
dos veces seguidas».

**Cómo se comprueba.** En las secciones con `melodia = piano`, la cuerda:
- % de pulsos con ataque;
- % de notas de blanca o más;
- registro mediano frente a su tesitura de canto;
- complemento: ataca cuando el piano se queda.

Se calibra con los dúos lentos del corpus donde canta el piano. `validar_plan.py` podría pedir licencia si el encargo
dice que canta la cuerda y la B entera va en el piano.

**Riesgos.**
- Perder el contraste de textura de la B (`forma.b-lento`). m25 lo perdió al «arreglarlo»: la segunda línea se queda,
  pero con perfil.
- Que la cuerda y la m.d. se pisen (`piano.registro`): el diálogo por miembros lo evita por construcción.

### P3. El tema como oración, no como cadena de compases (C5, C10 y lo que queda de C8) · F5

**Qué hace el compositor.** La célula manda en la **presentación** (idea básica de 2 c. y su repetición) y en los
regresos. La **continuación cambia de ritmo**:
- fragmentación 1 + 1 → ½ + ½;
- aceleración del ritmo armónico y de superficie;
- liquidación hacia la cadencia;
- la cadencia, con su propia figura.

Además:
- al menos una nota de la melodía cruza la barra cada dos compases (retardo, síncopa o nota tenida), para que el
  compás no cierre;
- la anacrusa enlaza los miembros;
- dentro del 8 fijo, miembros desiguales (2 + 2 + 4, 3 + 5) y, si hace falta alargar, la cadencia evitada y repetida
  («one more time»). La elisión de m27 no se oyó como forma: si se usa, la cabeza del tema entra en el mismo compás de
  llegada, con la cadencia completa.

Técnicas: la oración de Caplin (`esquemas-de-frase.md` §3), la *Fortspinnung* para la continuación, la liquidación,
el retardo sobre la barra y la frase que se expande (§4.3). En F5, cada candidato se escribe con su continuación, y
`tematico.md` dice qué cambia en el ritmo de los c. 3–4 y 7–8. El ancla de m28 ya lo dijo del candidato C: «el bloque
de 4 c. suena 4 veces sin crecer».

**Cómo se comprueba.**
- **«Molde por posición»**: la fracción de frases cuya segunda mitad repite el ritmo de la primera. Es la ventana de
  2 compases que le falta a `[ritmo]`.
- **«Cierre por compás»**: la fracción de compases en que la melodía acaba en su nota más larga y el siguiente
  empieza con un ataque nuevo, sin ligadura ni retardo que cruce la barra.
- Las dos se calibran con la voz melódica de los 75 lentos del corpus y se miden en m24–m28, que deberían salir fuera
  de la banda.
- `[línea larga]` debería dejar de contar como «cambio de figura» la nota larga que cierra cada compás.

**Riesgos.**
- `mel.motivo` («ritmo fijo»; célula en el 45–68 % de los compases): no choca si la célula vive en la presentación y
  los regresos (unos 50 % de los compases). No hay que bajarla del 45 %.
- `rep.inmediata`: no choca. Se repite el bloque, pero el bloque ya contiene su contraste.
- `forma.exposicion-cuadrada`: el 8 + 8 se queda; solo cambia la agrupación de dentro. Su `mala_lectura` ya prohíbe
  partir el período.
- El pastiche (el LLM lo varía todo): el cambio va en un sitio fijo, la continuación (`mel.repetir-cambiar`), no en
  cada compás.

### P4. El clímax se escribe en la textura (C4) · F2 y F6 (pasada v3)

**Qué hace el compositor.** Los candidatos de clímax de F6 cumplen cuatro cosas:
1. **Abanico de registro en cuña**: el bajo baja mientras la melodía sube.
2. **Más voces en el centro, no menos**: m.i. en 8.as y acordes abiertos de la m.d. por debajo del solista. Así se
   cumple `piano.registro` sin adelgazar.
3. **La figura sigue** en la cima (`clim.caracter`).
4. **Una llegada preparada por un predominante alargado**: iv6 o ii°7 de dos tiempos, y la 6.ª aumentada que resuelve
   al 6/4.

La cima del tema no se gasta en el c. 4: `[cima reservada]` ya lo vigila. La cadencia rota del «recurso firma» lleva
**un** acorde pivote. Basta uno para que se oiga como sorpresa preparada (`eng.sorpresas`) y no como «volantazo», que
es lo que G1 oyó tres veces.

**Cómo se comprueba.**
- La densidad del piano en el clímax ±2 c. (alturas distintas por pulso y ámbito total con la cuerda) ≥ P75 de la
  obra, y no menor que la de la frase anterior. Hoy `tex.curva` no se mide.
- Sin «hueco medio» (P1) en esos compases.
- Se añade al `[clímax]` de `analisis_oficio.py`.

**Riesgos.**
- `piano.md` §6 (en *f* el piano tapa al violonchelo): la densidad va en la m.i. y bajo la cima del solista; con el
  violonchelo, la m.d. no entra en su octava.
- `clim.caracter` (nada de bloques que borran la figura).
- El recurso firma: un pivote no lo borra, lo hace oír.

### P5. El regreso se compone como dúo nuevo (C6) · F4

**Qué hace el compositor.** Si el regreso cambia el bajo bajo la melodía literal (`bajo.regreso` y
`rep.regreso-literal`), F4 escribe **el dúo del regreso nota contra nota**, como el de A (`duo.primero`):
- cada nota estructural de la melodía es consonante con el bajo nuevo o es un retardo preparado;
- la armonía se lee de ese dúo con la regla de la octava;
- las voces interiores se rehacen, no se copian de A.

Es el «canto dado» de la armonía de escuela: armonizar una melodía fija con otro bajo. Si el bajo nuevo no deja
cantar la melodía, se cambia el bajo, no la melodía. A menudo basta cambiarlo desde el 3.er compás del regreso. Un bajo
diatónico por grados pide menos acordes cromáticos que un lamento cromático entero, y respeta `arm.color` (el color
firma, una vez). G1 conservó las dos veces el bajo que sube por grados.

**Cómo se comprueba.**
- `[disonancia suelta]` y `[roce largo]` **por sección**: la tasa del regreso no supera la de A.
- `duo.bandas` medido en el regreso.
- Un recuento nuevo: notas estructurales de la melodía disonantes con el bajo en el pulso estructural, sin preparar,
  en el regreso frente a A.

**Riesgos.**
- Ninguno con `rep.regreso` ni con `bajo.regreso`: la regla no cambia, se añade cómo cumplirla.
- Si el dúo del regreso se escribe con prisa, sale el pastiche que rearmoniza «por variar» (`rep.regreso`: «nunca
  “por variar”»). El bajo nuevo tiene un tipo y una meta (`bajo.plan`).

### Secundarias

- **Retransición (C9).** `forma.retransicion` ya dice «liquida la cabeza». La realización falló: la m.d. oscilaba. En
  F6, `textura` de la RT nombra los eslabones de la liquidación (2 y el 3.º roto, `mel.secuencia`) y un vecino
  armónico sobre la pedal (vii°7/V–V o 6/4–5/3). No se acorta por debajo de la cifra.
- **Cadencias (C11).** El tope de `cad.formula` se queda. Las semicadencias ganan peso con la 3.ª presente desde el
  primer tiempo y un retardo 4–3, no con un 6/4 más.
