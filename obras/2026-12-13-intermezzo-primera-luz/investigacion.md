# Investigación: Intermezzo «Primera luz»

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca**
> se copian temas ni pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`. Rasgos que aplican a esta obra:
  - intermezzo como pieza de carácter íntima, con armonía rica sobre base funcional;
  - B en la relativa o en una mediante;
  - apoyaturas en las voces superiores y cromatismo por semitonos en las interiores;
  - pedal largo en la introducción y la coda;
  - diálogo real: el tema pasa del violonchelo al piano.

## Tres rasgos técnicos que emularemos

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Hemiolia en las cadencias principales**: los dos compases de 3/4 antes de la cadencia se acentúan como tres de 2/4 (blancas ligadas sobre la barra en el violonchelo y acordes cada dos negras en el piano). Ensancha el cierre sin escribir *rit.* | intermezzi y piezas tardías de Brahms | Cadencia final de A (c. 17–18), de C antes del clímax y de A' |
| 2 | **Cambio de modo del tema en el regreso**: el tema de A vuelve en si mayor con el mismo perfil. Cambian las 3.as y 6.as, y se reharmonizan 1–2 compases con iv y bVI prestados para que la sombra no desaparezca del todo | Schubert (alternancia mayor/menor), lied romántico | A' (c. 55–64) |
| 3 | **Acompañamiento de piano en «bajo y acorde» con síncopa suave en A** (bajo en el 1.º tiempo, acorde en el 2.º y el 3.º, la voz interior moviéndose por semitonos), que se convierte en **arpegios amplios de más de una 10.ª con pedal** en C | intermezzi románticos (Brahms, Fauré) | A (bajo y acorde), C (arpegios), A' (combinación con contracanto) |

Rasgo de apoyo: **apoyatura de tiempo fuerte en el culminante de cada frase** (resuelve en el
2.º tiempo). Une el motivo «suspiro» con la imagen de la debilidad que cede.

## Búsquedas adicionales (si el encargo pide algo específico)

- Ninguna: el encargo no pide nada que no esté en la base de conocimiento.

## Errores frecuentes que vigilar en esta obra

De `memoria/errores-frecuentes.md`:
- **Cambios de tonalidad en todos los pentagramas.** Esta obra tiene 4 tonalidades (si menor,
  re mayor, sol mayor, si mayor): cada `\key` va en la variable de sección de **cada**
  instrumento, incluidas las dos manos del piano.
- Una parte con un compás de más: escribir por secciones, con `% c. N` y `analizar.py` tras
  cada una.
- Acompañamiento idéntico de principio a fin: una figura por sección (plan F6).
- Regreso de A copiado: A' cambia de modo, de registro y de acompañamiento.
- *Crescendo* de un compás hacia el clímax: la subida de C dura al menos 8 compases.
- Final sin contenido: la coda liquida el motivo y la última palabra es del violonchelo.
- Agógica en texto plano y reguladores sobre notas tenidas (MIDI).
- Frases siempre de 4 compases: al menos una elisión o extensión cada 16–24 compases.

De `memoria/perfil-gusto.md`: sin valoraciones de escucha todavía; solo las preferencias
declaradas (cuerda y piano, romántico, 2–3 min, enganchar).
