# evaluacion/

El registro común de juicios y lo que se calcula con él. Explicación completa en
[docs/investigacion/escala-y-ruido.md](../docs/investigacion/escala-y-ruido.md).

| Fichero | Qué es | Cómo se rehace |
|---|---|---|
| `juicios.jsonl` | Un juicio pareado por línea (J2, juez de audio, ancla, banco) | `python -m herramientas.juicios recolectar`; los nuevos, con `anotar` |
| `kits.toml` | Manifiesto de los kits de juicios anteriores al registro | a mano |
| `tablero.md` | Una fila por obra: analizador, licencias, crítico, escala; canarios y ruido | `python -m herramientas.tablero --salida evaluacion/tablero.md` |
| `ruido-jueces.md` | Sesgo de posición, coherencia, banco y confianza de cada juez | `python -m herramientas.ruido_jueces --estricto --salida evaluacion/ruido-jueces.md` |
| `escala-obra.md` | Escala Bradley–Terry de las obras enteras | `python -m herramientas.escala_bt tabla --nivel obra --estricto --salida evaluacion/escala-obra.md` |

Regla: cada juicio nuevo se anota en cuanto se lee. Los kits nuevos llevan nombres anónimos (`p01/o1`), nunca el nombre
de la obra en la carpeta.
