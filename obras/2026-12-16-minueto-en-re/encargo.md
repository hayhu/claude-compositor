# Encargo: Minueto en re

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y violonchelo (dúo; desde `cuarteto-cuerda`, con los pentagramas `violin` y `cello`) | usuario (acaba de oír el Anh. 114 así arreglado) |
| Estilo | barroco tardío / galante temprano «a la manera de» el Minueto en sol BWV Anh. 114 (Petzold); ficha `references/adn/bach.md` | usuario (modo modelo) |
| Carácter / tipo | minueto (danza en 3/4); carácter del analizador: rápido (♩ ≥ 100) | usuario |
| Tonalidad | re mayor | semilla (1 de 5) |
| Compás | 3/4 | usuario (minueto) |
| Tempo | Tempo di minuetto, ♩ = 104 | criterio (encargo: 100–112; el andamio en la fuente, ♩ = 112) |
| Duración objetivo | ~30 s: 16 c. × 3 ÷ 104 = 27,7 s + el ensanche final ≈ 29 s, sin repeticiones | usuario |
| Forma | minueto binario de 16 c. (8 + 8): 1.ª parte, período (antecedente a la semicadencia, consecuente a la CAP en I); 2.ª parte, a la dominante (CAP en La, c. 12) y vuelta con la cabeza a I | usuario + andamio (las proporciones del Anh. 114 a la mitad) |
| Imagen poética | «Una lección de clave en una casa de Leipzig: la alumna toca, el maestro contesta desde el grave» | criterio (encargo: «la obra que más te evoque» el Cuaderno de Anna Magdalena) |
| Recurso firma | el bajo que contesta: cuando el violín se para en una nota larga, el violonchelo baja en corcheas por grados (ritmo complementario del andamio) | criterio (técnica del modelo) |
| Modo | autónomo | encargo |
| Versión del método | 2 (dúo primero; `[obra] version_metodo = 2`), método 2.4 | skill |

## Petición literal del usuario

> «Crea la obra que más te evoque» al Minueto en sol BWV Anh. 114, 30 segundos, para violín y violonchelo,
> «que uses nuestras técnicas de composición, no que lo hagas tú como LLM sin más».

Lo que sigue de ahí:
- **el método entero** (F0–F10, dúo primero, candidatos, ancla con J2, particella con mapa, analizador, evaluador,
  modo modelo con `perfil_estilo.py` y `no_copia.py`, crítica);
- **original** (`proc.no-copiar`): nada del tema del Anh. 114 (la cabeza 5̂–1̂ con la escala de corcheas y el
  5̂–1̂–1̂ en negras), ni de su progresión, ni de sus pasajes; se emulan sus técnicas;
- **adornos pocos y en su sitio**: mordente en la negra del tiempo fuerte y apoyatura antes de la semicadencia, como
  el modelo; nada de trinos en serie (el usuario dijo de otra obra que le sobraban «adornos parecidos a trinos»).

## Semillas tiradas y descartadas

- Tonalidad: tirada entre las del estilo y buenas para el dúo de cuerda, sin sol mayor (para no calcar el modelo):
  1 re mayor · 2 fa mayor · 3 la mayor · 4 re menor · 5 la menor → `random.randint(1, 5)` = **1 → re mayor**,
  aceptada. Re mayor es buena para los dos instrumentos (cuerdas al aire Re y La) y es la dominante del modelo:
  emparentada sin ser la misma.
- Carácter, compás y forma: fijados por el encargo (minueto, 3/4, binaria de 16 c.); no se tiran.
- Imagen y recurso firma: por criterio, porque el encargo pide evocar el modelo concreto (la tabla de recursos
  firma de `semillas.md` §6 es romántica; ninguna fila es del minueto barroco).

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, scherzo con trío, vc y piano), Vals
  del último baile (do menor, 3/4, vals por materiales, violín y piano), Nocturno de las dos orillas (fa♯ menor, 6/8,
  nocturno-barcarola, vc y piano).
- **Tonalidad**: re mayor no se repite. **Forma**: binaria de danza de 16 c., nueva en el catálogo. **Plantilla**:
  dúo de cuerda sin piano, nueva. **Recurso firma**: el bajo que contesta en corcheas, no usado (el Scherzo usó un
  canon; el Vals, la «puerta» armónica; el Nocturno, la ♭2̂).
- Compás 3/4 repetido con el Scherzo y el Vals: lo fija el encargo (minueto).

## Carácter y paquete

Rápido (♩ = 104 ≥ 100): paquete `references/paquetes/rapido.md`, leído entero. Con 16 compases, varias cifras de
obra (materiales en ~2 min, asimetría por sección de ≥ 16 c., clímax en la coda, coda 10–20 %) se leen a escala:
se anota cuáles en `plan.toml` y por qué.
