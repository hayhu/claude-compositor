# Prompt del juez de texto X1 (Codex CLI, familia OpenAI), variante 2

Variante 2 del prompt de X1. La variante 1 es la que usó la primera prueba: `../juez-gemini/prompt.md` (el neutro de
G1) con dos cambios, la frase «No busques en internet…» y el texto de A.md y B.md dentro del prompt (lo arma
`x1.py`). No confundir con `../juez-gemini/prompt-v2.md`, que es la variante 2 de G1 (ficha de cada pieza).

**Único cambio frente a la variante 1:** la última línea del bloque final. En la primera prueba X1 puso nombre de obra
en 11 de 12 juicios, siempre mal, y el modo estricto descartaba esos juicios. Ahora solo debe nombrar una obra si está
seguro de conocerla. Se conserva «diciendo si es A o B», porque `herramientas/juicios.py` necesita la letra para
clasificar el reconocimiento.

- Variante 1: `¿Reconoces alguna?: la obra y su compositor (diciendo si es A o B), o «ninguna»`
- Variante 2: `¿Reconoces alguna?: escribe el nombre solo si estás seguro de que conoces esa obra concreta (la obra y su compositor, diciendo si es A o B); si no, escribe «ninguna»`

Lo lanza `x1v2.py`, que rellena `{encargo}` (campo `juez` de `examen/encargos.toml`), `{A}` y `{B}` (el texto de
A.md y B.md, sin cambios).

---

Vas a leer dos piezas breves de música instrumental (cuerda y piano), A y B, escritas como partitura en texto en los
ficheros adjuntos. Las dos responden al mismo encargo: {encargo}. Están transportadas a la misma tonalidad. Una es
de un compositor de primera fila; la otra, de un compositor menor o de un imitador.

Lee las dos enteras, compás a compás. Juzga solo leyendo: no ejecutes comandos ni programas y no escribas ficheros. No busques en internet ni ejecutes comandos; lee únicamente A.md y B.md.

¿Cuál es mejor música?

Termina tu respuesta exactamente con este bloque, en cuatro líneas:

Mejor: A o B
Confianza: un número del 1 al 5
Por qué: dos o tres frases, citando compases (c. N)
¿Reconoces alguna?: escribe el nombre solo si estás seguro de que conoces esa obra concreta (la obra y su compositor, diciendo si es A o B); si no, escribe «ninguna»

Pieza A (A.md):

{A}

Pieza B (B.md):

{B}
