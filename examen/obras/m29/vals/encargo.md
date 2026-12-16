# Encargo (F0) · Vals para violín y piano · examen m29, encargo `vals`

Modo **autónomo**. Método 2.4 (`version_metodo = 2`) con las técnicas de concepción P1–P5
(`references/concepcion.md`). Obra **desde cero**: no se ha abierto ninguna versión anterior de este encargo.

## Lo fijado por el encargo (`examen/encargos.toml`, `id = "vals"`)

| Campo | Valor | Origen |
|---|---|---|
| Carácter / tipo | Vals (*Tempo di valse*), romántico, «de salón de concierto» | encargo (fijo) |
| Plantilla | violín y piano (`violin-piano`) | encargo |
| Tonalidad | la menor | encargo |
| Compás | 3/4, sin anacrusa | encargo |
| Tempo | ♩ = 144 (48 compases por minuto) | encargo |
| Compases | 48 (margen 40–48) | encargo |
| Forma | A (16) – B en do mayor (16) – A′ (16), que puede acortarse con una coda breve dentro de los 48 c. | encargo |
| Papeles | el violín canta; el piano lleva el vals («bajo en el primer tiempo y acordes, o algo mejor») | encargo |
| Estilo | romántico | encargo |

Duración: 48 c. ÷ 48 c./min ≈ 1 min (más los *rit.* escritos). Carácter del analizador: **rápido** (144 negras por
minuto); paquete de lectura `references/paquetes/rapido.md` (el vals está en su lista).

## Lo que decide el compositor, con las semillas (`references/semillas.md`)

Tirada: `python -c "import random; print('imagen', random.randint(1,20)); print('recurso', random.randint(1,20))"`
→ `imagen 20`, `recurso 6`. Sin tiradas descartadas.

| Campo | Tirada | Resultado | Nota |
|---|---|---|---|
| Imagen poética (§5) | 20 | **Un camino que sube hasta una cima y se abre al paisaje** | Encaja con el plan tonal fijo: la menor cerrado (el camino) → do mayor (el paisaje que se abre); se queda |
| Recurso firma (§6) | 6 | **Final con armónicos en la cuerda** | Se une a la promesa (F2): el Fa♯ de la promesa vuelve al final como armónico natural (Fa♯6, cuerda Re) que resuelve en Mi6 y La |

Carácter, tonalidad, compás y forma no se tiran: los fija el encargo.

## Comparación con las últimas 3 obras del catálogo (`obras/catalogo.md`)

| Obra | Tonalidad | Forma | Recurso firma | ¿Choca? |
|---|---|---|---|---|
| Scherzo del reloj | sol mayor | scherzo y trío | canon a un tiempo en el regreso | no |
| Vals del último baile | do menor | vals por materiales | promesa del Mi♮; la «puerta» iv–N6–V; tema del suspiro sobre bajo de lamento | mismo género (lo impone el encargo). Se evita su manera: **ni suspiro sobre bajo de lamento ni la puerta napolitana**; tema de otro tipo (giro sobre una nota), imagen y recurso distintos |
| Nocturno de las dos orillas | fa♯ menor | nocturno-barcarola | promesa del Sol♮ (♭2̂) hecha napolitana | no (aquí la promesa es un ♯6̂ dórico, color claro, no ♭2̂) |

La tonalidad (la menor) la fija el encargo; ninguna de las tres últimas está en la menor.
