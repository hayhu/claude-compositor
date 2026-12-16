# Resultados y pruebas

Qué se ha probado, cómo y qué ha salido, incluido lo que no funcionó. Las cifras remiten a su informe en
`docs/`; el registro completo de juicios está en `evaluacion/juicios.jsonl`.

## 1. Pruebas automáticas del código

20 suites en `herramientas/pruebas/` (`python -m herramientas.pruebas.<suite>`). Pasan las 20 en el entorno
de desarrollo (Windows 10, Python 3.12, LilyPond 2.24.4, con todas las herramientas de sonido). En un clon limpio
pasan todas salvo las dos que necesitan el corpus descargado (`test_idiolecto`, `test_cuaderno`); sin numpy fallan
además las cinco que lo usan. Detalle y requisitos de cada una en [INSTALACION.md](INSTALACION.md#7-pruebas).

Algunas cubren comportamiento musical, no solo código:

- **`test_analizar`**: partituras con errores sembrados (quintas paralelas, partes desalineadas, registros
  imposibles, bajo clavado…) que el analizador tiene que encontrar, y partituras limpias en las que no debe avisar.
- **`test_canon`**: las 128 reglas del canon frente a las herramientas: cada umbral que cita la skill es el que usa
  el código.
- **`test_banco_flip_stay`**: el banco de cambios con respuesta conocida con el que se valida cada juez.
- **`test_examen`**: que ninguna obra real del examen aparezca en lo que lee el compositor (independencia).

## 2. ¿Aporta algo el sistema? Línea base frente a obras con la skill

El primer día, Claude escribió dos piezas sin el sistema: de una vez, sin plan, sin comprobaciones
([linea-base/README.md](../linea-base/README.md)). Las dos compilan sin avisos, y aun así una tiene la mano derecha
del piano un compás desplazada durante toda la pieza; LilyPond no puede verlo porque cada compás cuadra por
separado. En las dos, el piano repite una sola figura los 32 compases.

**Escucha a ciegas H6** ([evaluacion-h6.md](evaluacion-h6.md)): cinco piezas sin nombre, dos de la línea base y tres
de la skill, puntuadas por un oyente no músico (1–5).

| Pieza | Grupo | Nota |
|---|---|---:|
| Romanza «En vela» | skill | **4,0** |
| lb02 | línea base | 2,8 |
| «Primera luz» | skill | 2,6 |
| «El camino alto» | skill | 2,6 |
| lb01 | línea base | 2,0 |

Un solo oyente: es una pista, no una prueba. Por eso el proyecto dejó de depender de la escucha para validar cada
paso (§4).

## 3. Imitaciones frente a sus modelos reales

Tres obras compuestas «a la manera de» un modelo real (Bach, Vivaldi, Dvořák), con sus técnicas y sin copiar sus
notas (`no_copia.py` lo comprueba), mezcladas a ciegas con obras auténticas ([evaluacion-h8.md](evaluacion-h8.md)):

- **Ronda 1:** el Arioso en re pasó por auténtico; la Romanza en sol y el Largo en do fueron detectados como
  imitaciones, y un Largo auténtico de Vivaldi se tomó por imitación.
- **Ronda 2** (tras reescribirlas con «la línea primero», frente a dos modelos que el oyente no conocía): el oyente
  llamó imitación a las cuatro, así que acierta 2 de 4, lo mismo que el azar. Las imitaciones sacaron de media 3,0 y
  los modelos, 2,5.

## 4. Medir sin oír: los jueces

Como Claude no oye y la escucha humana no escala, cada obra se compara **a ciegas con obras reales** del mismo
carácter: el juez lee dos partituras en texto sin nombres, en los dos órdenes, y dice cuál es mejor. Los juicios se
ordenan en una escala Bradley–Terry con intervalos de confianza (`escala_bt.py`, [escala-y-ruido.md](investigacion/escala-y-ruido.md)).
Lo más valioso del proyecto ha sido aprender a desconfiar de los jueces:

| Hallazgo | Cifra | Informe |
|---|---|---|
| El evaluador de banda separa al maestro del pastiche de LLM | 20 de 20 pares | [evaluador-banda.md](investigacion/evaluador-banda.md) |
| …pero frente al compositor menor se invierte: es diagnóstico, no nota | 5 de 10 | ídem |
| El juez J2 (Claude) acierta un banco de cambios con respuesta conocida | FLIP 39/40, STAY 12/12 | [panel-jueces.md](investigacion/panel-jueces.md) |
| …y aun así comparte el gusto del compositor Claude: frente a un juez de otra familia (Gemini), sus escalas por encargo van al revés | ρ = −0,94 | [vision-de-conjunto.md](investigacion/vision-de-conjunto.md) (6.ª revisión) |
| Un modelo pasa el anclaje maestro–menor (31 de 32)… | 31/32 | [g2-g3-validacion.md](investigacion/juez-gemini/g2-g3-validacion.md) |
| …pero entre dos versiones parecidas elige la opción A casi siempre: descartado | 24 de 25 pares | ídem |
| Escribir para el analizador (quitar avisos quitando material) empeora la obra | 0–2 frente a la versión anterior | [examen-m24-linea-base.md](investigacion/examen-m24-linea-base.md) |

Conclusiones que se aplican ya en el método:

1. **El juez que mide es de otra familia** que el compositor. Los jueces Claude sirven para encontrar defectos, no
   para medir.
2. **Todo juez pasa antes un banco con respuesta conocida** (`banco_flip_stay.py`): cambios que empeoran la obra
   (FLIP) y cambios neutros (STAY), en los dos órdenes.
3. **«A es mejor que B» solo si el intervalo del 95 % excluye el empate.** Un juicio que da por ganada una obra
   nuestra frente a un maestro se revisa con sospecha.

## 5. El examen fijo y la curva del método

El [examen](../examen/README.md) son 6 encargos fijos (lento para violonchelo, lento para violín, vals, rondó, giga y
gavota neoclásica) y obras reales que el compositor no estudia. Cada versión del método los compone y un juez externo
los compara a ciegas con maestros y con compositores menores. Una regla nueva solo entra si el examen no empeora.

Escala del juez externo en los dos encargos lentos (0 = nivel de los maestros; negativo = por debajo):

| Encargo | m24 | m26 | m27 | m28 | m29 |
|---|---:|---:|---:|---:|---:|
| Lento, violonchelo | −3,2 | −2,2 | −1,1 | −3,2 | **−1,4** |
| Lento, violín | −3,1 | −2,5 | −2,0 | −2,6 | **−1,1** |

Cada versión ganó a la anterior en los dos órdenes (12 de 12 juicios directos), aunque con 5–11 juicios por obra
ninguna pasa por separado la regla del intervalo del 95 %. m28 y m29 se compusieron **de cero**: lo aprendido al
iterar pasó a la concepción de la obra, no a un parche final.

## 6. Lo que sigue abierto

- **Riesgo de Goodhart:** el mismo juez externo es crítico, fuente de técnicas y vara de medir. Hace falta un segundo
  juez externo que confirme la curva.
- **Lo lento está medido con varias versiones; lo rápido y el neoclásico, con una.**
- **Medir cuesta más que componer:** el método produce más obras de las que la cuota del juez externo puede leer.

Lo que se ha investigado, revisión a revisión: [investigacion/vision-de-conjunto.md](investigacion/vision-de-conjunto.md);
el plan vivo: [hoja-de-ruta-maestria.md](hoja-de-ruta-maestria.md).
