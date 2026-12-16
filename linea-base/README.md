# Línea base H0: piezas escritas sin skill

Dos piezas cortas escritas por Claude «a pelo» el 13-12-2026: de una vez, sin plan, sin
comprobaciones y sin las convenciones del proyecto. Sirven de **referencia** para medir lo
que aporta la skill (H6) y para descubrir los errores reales que comete. **No se corrigen.**

Hay una salvedad para interpretarlas: se escribieron con el diseño ya redactado, así que
probablemente salen algo mejor que una línea base totalmente ingenua.

| Pieza | Plantilla | Plan pedido | Escuchar |
|---|---|---|---|
| `lb01-elegia-cello-piano.ly` | Violonchelo + piano, Re menor, 4/4 | 32 compases | `salida/lb01-elegia-cello-piano/` |
| `lb02-cancion-violin-piano.ly` | Violín + piano, La menor, 3/4 | 32 compases | `salida/lb02-cancion-violin-piano/` |

## Diagnóstico

### Lo que detectan LilyPond y el analizador

| | lb01 Elegía | lb02 Canción |
|---|---|---|
| Avisos de LilyPond | 0 | 0 |
| Compases (plan: 32) | 32 | **35**: el violín y la m.i. tienen 34 y la m.d. 35 |
| Registros | Correctos | Correctos |

La conclusión más importante: **las dos compilan limpias, y aun así lb02 está mal de verdad.**
La mano derecha del piano tiene un compás de más desde el c. 3, así que toda su armonía va
desplazada un compás respecto al violín y a la mano izquierda. Por ejemplo, en el c. 7 el
violín toca Fa sobre un acorde de Mi mayor. LilyPond no puede verlo, porque cada compás
cuadra por separado. El analizador de H1 solo detecta el síntoma (las partes no terminan a
la vez). Para detectar la causa hace falta la **comprobación de armonía vertical** de H5.

### Lo que se ve leyendo la partitura

**Textura monótona.**
- lb01: el piano toca acordes en blancas, todos en el mismo registro (C4–D5), durante los 32
  compases, sobre redondas en el bajo.
- lb02: la misma figura de corcheas arpegiadas en los 32 compases.
- En ninguna de las dos el piano dialoga con la cuerda ni cambia de función.

**Ritmo cuadrado y repetitivo.**
- lb01 repite casi siempre la célula «blanca + negra + negra / negra con puntillo + corchea
  + blanca».
- lb02 usa «blanca + negra» en la mitad de los compases del violín.
- Todas las frases duran exactamente 4 compases.

**Forma por copia.** En lb01, la sección A' empieza repitiendo la primera frase de A nota
por nota, una octava más alta. No hay desarrollo de motivos.

**Armonía sin dirección.** lb01 oscila entre i, iv y V, con una breve tonicización de Fa.
Las cadencias son previsibles y no hay ninguna sorpresa armónica.

**Dinámica pobre.** Hay pocas indicaciones. El clímax de lb01 (c. 17, al 53 %) se prepara
con un regulador de un solo compás.

**Finales planos.**
- lb01 termina con dos compases de Re mantenido.
- lb02 termina con el violín en silencio dos compases mientras el piano sostiene el acorde.

**Errores de notación.** Un `\repeat unfold` con una dinámica dentro imprime la *p* dos
veces en lb02 (c. 1–2).

**Sin control de la extensión.** Se pidieron 32 compases y lb02 tiene 34–35.

## Lecciones que pasan a la skill

| Fallo observado | Respuesta en el flujo |
|---|---|
| Partes desalineadas que compilan limpias | Escritura por secciones con los mismos compases en todos los instrumentos; comprobación de longitudes (H1, hecho); armonía vertical (H5) |
| `\repeat` con dinámicas, compases sin control | Convenciones: sin repeticiones, un compás por línea con `% c. N` (H1, hecho) |
| Textura idéntica de principio a fin | Plan de textura por sección (F6) y métrica de variedad de texturas (H5) |
| Ritmo repetitivo | Identidad rítmica del tema (F5) y métrica de variedad rítmica (H5) |
| Frases siempre de 4 compases | Reglas de fraseo: oración/período, extensiones, elisiones (H2, `forma.md`) |
| Repetición literal en vez de desarrollo | Técnicas de desarrollo motívico (H2, `melodia-y-motivo.md`) |
| Clímax débil, dinámica pobre | Curva de tensión planificada (F2) y comparada con la real (H5) |
| Finales planos | Plan de coda; recursos de cierre en `enganche.md` (H2) |

## Escucha (por rellenar)

Para H6 conviene que escuches los dos MP3 y los valores del 1 al 5: ¿engancha?, ¿recuerdas
el tema?, ¿emociona?, ¿se hace larga?, ¿suena a buena música?

| Pieza | Engancha | Tema | Emoción | Duración | Calidad | Comentario |
|---|---|---|---|---|---|---|
| lb01 | | | | | | |
| lb02 | | | | | | |
