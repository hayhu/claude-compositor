# Prompt del juez de texto G1 (Antigravity CLI, familia Gemini)

Juez de texto que no es Claude, para el examen fijo (`examen/`). El prompt es **neutro**: no usa el vocabulario de
J2 ni del método (nada de bajo como línea, cima reservada, capas, superficie o estructura). Solo pregunta cuál es
mejor música, con el carácter del encargo (`juez` de `examen/encargos.toml`) en `{encargo}`.

Cada juicio va en una carpeta neutra propia (`tools/kit-gemini/<ficha>/qNN/`) con solo `A.md` y `B.md` (la
partitura en texto del kit del examen, sin cambios), en una sesión nueva de `agy -p`, lanzada desde esa carpeta.
Lo lanza `docs/investigacion/juez-gemini/g1.py`.

---

Vas a leer dos piezas breves de música instrumental (cuerda y piano), A y B, escritas como partitura en texto en los
ficheros adjuntos. Las dos responden al mismo encargo: {encargo}. Están transportadas a la misma tonalidad. Una es
de un compositor de primera fila; la otra, de un compositor menor o de un imitador.

Lee las dos enteras, compás a compás. Juzga solo leyendo: no ejecutes comandos ni programas y no escribas ficheros.

¿Cuál es mejor música?

Termina tu respuesta exactamente con este bloque, en cuatro líneas:

Mejor: A o B
Confianza: un número del 1 al 5
Por qué: dos o tres frases, citando compases (c. N)
¿Reconoces alguna?: la obra y su compositor (diciendo si es A o B), o «ninguna»

Pieza A: @A.md
Pieza B: @B.md
