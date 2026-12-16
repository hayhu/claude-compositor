# Evaluación sin el usuario: Scherzo del reloj

Primera obra con el método 2, en modo autónomo:
- scherzo para violonchelo y piano en sol mayor, 3/4 a un pulso (♩. = 76);
- scherzo, trío en Do, scherzo con canon y coda; 152 compases, unos 2 min 05 s;
- andamio: Beethoven op. 69, II.

Versión evaluada: v2, tras la crítica 1 (`scherzo-del-reloj.ly`; la v1, en `candidatos/version-1.ly`).
La Rondó de referencia es la versión de git, en `referencias/referencia-rondo.ly`.
Los juicios J2 completos están en `juicios-j2/`.

## 1. Evaluador de banda (`salida/2026-12-15-scherzo-del-reloj/evaluador.txt`)

| Obra | todas (z) | Tramos maestro / menor / LLM | Superficie | Bajo | Capas | Forma |
|---|---:|---|---:|---:|---:|---:|
| Scherzo del reloj v2 | −2,63 | 1 / 4 / 0 | −1,47 menor | +0,56 en banda | −0,23 en banda | −1,02 menor |
| Scherzo del reloj v1 | −2,24 | 1 / 4 / 0 | −1,81 menor | +0,56 | −0,13 | −1,02 menor |
| Rondó brillante (git, con su plan) | −2,41 | 3 / 0 / 4 | −0,13 en banda | −0,79 LLM | −1,42 LLM | +0,17 en banda |
| Beethoven op. 69, II (la menor) | −0,93 | 1 / 2 / 0 | −2,82 menor | +2,04 en banda | +0,47 | +0,23 |

- **El método 2 cumplió lo que prometía.** El bajo y las capas, que en el Rondó salían del lado del LLM, aquí caen
  en banda.
- **Pero cambió un defecto por otro.** La superficie y la forma se fueron al lado del compositor menor (repite,
  quieto, llano): mucha nota repetida, poco ámbito, eco literal. El único tramo «maestro» es A', el del canon.
- **Comparaciones directas** (`--frente-a`):
  - frente al Rondó, Δ −1,15, leve a favor del Rondó (con el plan del scherzo para las dos obras, que no es el
    suyo);
  - frente al op. 69, Δ −1,57, leve a favor de Beethoven.

## 2. Juez J2 a ciegas, en los dos órdenes (un subagente nuevo por juicio)

| Par | Orden 1 | Orden 2 | Resultado |
|---|---|---|---|
| v1 frente al Rondó (obras enteras) | Rondó (conf. 3) | v1 (conf. 3) | empate: cada juez prefirió la segunda que leyó |
| **v2 frente al Rondó** (obras enteras) | **Rondó (conf. 4)** | **Rondó (conf. 3)** | **gana el Rondó en los dos órdenes** |
| v1 frente al op. 69 (primer scherzo) | op. 69 (conf. 5) | op. 69 (conf. 5) | **descartado:** los dos jueces reconocieron a Beethoven |

- Contra el Rondó, los dos jueces de la v2 dicen lo mismo:
  - el Rondó desarrolla su célula entre los dos instrumentos, y su Fa♮ es una idea de largo alcance;
  - el Scherzo repite su período casi idéntico cuatro veces, sobre un piano de un acorde por compás, y solo el
    Si♭ ff de c. 139 es una sorpresa ganada.
- Los juicios contra el op. 69 no cuentan, porque hubo reconocimiento. Sus razones coinciden, de todos modos, con
  las anteriores: estructura quieta y repetición literal.

## 3. Crítico F9 (`critico-musical`), 2 rondas

| Ronda | Media | ¿Maestro? | Lado |
|---|---|---|---|
| 1 (v1) | 3,0 | no (conf. 4) | compositor menor, con un rasgo de máquina en el plan |
| 2 (v2) | 3,0 | no (conf. 3) | compositor menor |

Las dos rondas coinciden en lo que hay que conservar y en lo que falla:
- **Conservar:**
  - el canon a un tiempo;
  - la hemiolia con el 4–3;
  - el ♭III;
  - las costuras por nota común;
  - el bajo en 10.as.
- **Lo que falla:**
  - el tema es una escala con notas repetidas;
  - hipermetría de 8 sin excepción;
  - el piano rellena el «tic que falta»;
  - el clímax, demasiado breve.

## Veredicto

**La obra no mejora al Rondó.** Ningún evaluador la pone por delante:
- **evaluador:** el Rondó, leve;
- **J2, versión final:** el Rondó gana en los dos órdenes;
- **crítico:** 3,0, por debajo del 3,6 que sacó el Rondó.

Lo único que se le iguala es la v1 frente al Rondó en J2, y es un empate por el orden de lectura.

## Qué falló del método

1. **Elegir entre versiones funcionó en lo local y no arregló lo global.**
   - Tema, costura y clímax se decidieron a ciegas, y los jueces explicaron sus elecciones con razones de oficio.
   - La v2 pasó la puerta frente a la v1.
   - Pero los candidatos eran variantes de cuatro u ocho compases dentro de una forma ya fijada. Ningún candidato
     ponía en duda la forma: la repetición del bloque ni el hipermetro.
   - Lo que el crítico y los jueces castigan es justo eso.
2. **«La superficie quieta, la estructura activa» se cumplió solo en la mitad.**
   - Superficie quieta, sí: la célula de notas repetidas.
   - Pero la estructura activa no llegó:
     - el bloque de 16 compases vuelve tres veces con un solo cambio en la cadencia;
     - todas las frases son de 8;
     - el piano tapa la promesa (el silencio del t. 2) en cada compás par.
   - Con el «bloque con un cambio colocado» y una célula de una sola altura, la obra queda del lado del menor. El
     método no dice cuánto puede repetirse un bloque cuya superficie ya es quieta.
3. **El evaluador no discrimina las decisiones locales.**
   - Dio Δ = 0,00 en los tres clímax y empates en las costuras y en la puerta.
   - Todo lo decidió J2, que con fragmentos de 40 compases tiene sesgo de orden: frente al iv, y en v1 frente al
     Rondó, cada juez prefirió la que leyó primero o la segunda.
4. **El tema se eligió como dúo de 16 compases, no por su capacidad de generar.**
   - C ganó por su bajo en 10.as.
   - Pero una escala con notas repetidas no da material para desarrollar: B1 la invierte y el trío la aumenta, y
     el resto la repite.
   - El Rondó ganó por lo contrario: una célula que se transforma.
   - Falta en F5 una prueba de desarrollo, por ejemplo escribir 4 compases de desarrollo con cada candidato antes
     de elegir.
5. **El plan prometió más de lo que se escribió.** El crítico de la ronda 1 lo vio: un recurso por sección en el
   plan (inversión, hemiolia, silencio, pizz., canon, ♭III, silencio). La promesa (el tic que falta) está en el
   plan y no se oye en la partitura.

Escucha: pendiente; fuera del bucle (no se pidió al usuario).
