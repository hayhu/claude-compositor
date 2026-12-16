# ¿Qué haría falta para generar melodías que enganchen?

Pregunta del usuario (13-12-2026): «¿qué crees que se necesitaría para que nuestro compositor fuese capaz de
generar melodías que enganchen con las que suenan en las canciones que estamos trabajando como base o ejemplo?»

## Diagnóstico

Hoy el sistema mide si una melodía es **correcta** y si se parece **en estilo** (`analizar.py`,
`perfil_estilo.py`, el falsificador). No mide si **se queda en la cabeza**.

Las piezas modelo enganchan por razones que se pueden describir:
- el Arioso de Bach: una nota larga que se deshace;
- los largos de Vivaldi: un suspiro que vuelve;
- Dvořák: una célula pentatónica obstinada;
- las piezas Suzuki: canciones con frase de pregunta y respuesta.

En nuestras obras, la crítica repite «memorabilidad 3» y el analizador avisa de repetición literal o de
poca variedad rítmica.

## Lo que se sabe del enganche melódico (para contrastar)

- **Müllensiefen, FANTASTIC** (rasgos melódicos computables): contorno, ámbito, distribución de intervalos, entropía de las alturas y los ritmos y, sobre todo, lo **típico frente a lo raro** respecto a un corpus. Las melodías memorables combinan un contorno típico con algún detalle poco frecuente.
- **Jakubowski et al. (2017), sobre los *earworms***: contorno global común (sube y baja), algún intervalo o patrón poco habitual (un salto o una nota repetida) y un tempo algo vivo.
- **Del oficio (Schoenberg, Caplin)**:
  - la *oración*: idea básica de 2 compases, repetida o variada, y continuación que acelera hacia la cadencia;
  - el *periodo*: antecedente y consecuente;
  - el motivo rítmico que se reconoce aunque cambien las alturas.
- **Repetición con variación**: lo literal cansa y lo nuevo sin anclaje no se recuerda. La proporción buena ronda el 60–70 % de material reconocible.

## Lo que haría falta en el sistema

1. **Medir el enganche** (`herramientas/enganche.py`), solo sobre la melodía:
   - la recurrencia de la célula rítmica principal;
   - la proporción de repetición variada frente a la literal;
   - el tipo de frase (oración, periodo, 4+4 cuadrado);
   - el contorno y la posición de la nota culminante, y si esta es única;
   - el ámbito;
   - los grados conjuntos frente a los saltos, y si hay un «salto firma» compensado;
   - las notas largas en tiempo fuerte;
   - la «nota sorpresa»;
   - la densidad de notas.
2. **Calibrar con lo que ya enganchó**: medir las melodías del corpus de dominio público, y en local las piezas Suzuki (sin copiarlas al repositorio), frente a las nuestras. Las medidas que separan unas de otras se convierten en avisos.
3. **Generar mucho y escoger**: en F5, en vez de 3–5 candidatos, escribir 15–30. Filtrarlos con `enganche.py` y con la **prueba de la melodía sola**: sin armonía debe seguir teniendo sentido. Quedarse con 3.
4. **La escucha del usuario, en pequeño**: un kit con melodías sueltas de 8 compases (unos 15 s, sin nombre) y una sola pregunta, «¿se te queda?», del 1 al 5. Es el único juez real (Claude no oye). Con unas pocas rondas, `memoria/perfil-gusto.md` diría qué medidas predicen su gusto.
5. **Variante del falsificador para melodías**: un tema auténtico frente a uno nuestro, sin bajo. Separa «enganche» de «estilo».

Está propuesto como tarea aparte («Medir y buscar el enganche melódico»), para no mezclarlo con el reto de
los modelos.
