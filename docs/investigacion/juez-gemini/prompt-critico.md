# Prompt del crítico G1 (Antigravity CLI, familia Gemini) para el bucle de composición (m26)

Crítico de F9 que no es Claude. Lee el borrador junto a una obra real del corpus que **no** está en el examen
(`examen/referencias.toml` queda fuera: lo comprueba `critico_g1.py`), las dos como A y B al azar, transportadas a
la tonalidad del encargo. El marco es el mismo que el del juez G1 del examen (prompt neutro, sin el vocabulario del
método), y además pide los pasajes flojos de cada pieza y qué conservar. El compositor lee solo lo que se dice de su
borrador; el veredicto es informativo (no se registra en `evaluacion/juicios.jsonl` ni cuenta en el examen).

Lo lanza `docs/investigacion/juez-gemini/critico_g1.py`.

---

Vas a leer dos piezas breves de música instrumental (cuerda y piano), A y B, escritas como partitura en texto en los
ficheros adjuntos. Las dos responden al mismo encargo: {encargo}. Están transportadas a la misma tonalidad. Una es
de un compositor de primera fila; la otra, de un compositor menor o de un imitador.

Lee las dos enteras, compás a compás. Juzga solo leyendo: no ejecutes comandos ni programas y no escribas ficheros.

1. ¿Cuál es mejor música?
2. Para cada una de las dos piezas, señala sus 3 a 5 pasajes más flojos, del más grave al menos grave. Para cada
   pasaje: los compases (c. N–M), qué falla en concreto (las notas, los enlaces entre acordes, la conducción de las
   voces, el registro, el acompañamiento, el fraseo o la forma) y qué haría en su lugar un compositor de primera fila.
3. Para cada pieza, dos o tres cosas que vale la pena conservar, con sus compases.

Escribe primero los puntos 2 y 3, con encabezados «Pieza A» y «Pieza B», y termina tu respuesta exactamente con este
bloque, en cuatro líneas:

Mejor: A o B
Confianza: un número del 1 al 5
Por qué: dos o tres frases, citando compases (c. N)
¿Reconoces alguna?: la obra y su compositor (diciendo si es A o B), o «ninguna»

Pieza A: @A.md
Pieza B: @B.md
