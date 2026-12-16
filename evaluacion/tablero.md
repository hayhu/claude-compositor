# Tablero de la calidad

Generado por `python -m herramientas.tablero`. Escala: Bradley–Terry sobre `evaluacion/juicios.jsonl` (juicios de obra entera; 0 = media de las obras reales de su componente; «sin decidir» si el intervalo al 95 % incluye el 0).

| Obra | Compases | Errores | Avisos | Licencias / 100 c. | Crítico (rondas) | Escala (versiones) |
|---|---:|---:|---:|---:|---|---|
| 2026-12-13-arioso-en-re | 21 | 0 | 7 | 19.0 | 3,1 → 3,25 | — |
| 2026-12-13-intermezzo-primera-luz | 70 | 0 | 31 | 1.4 | 3,4 → 3,5 | — |
| 2026-12-13-lamento-camino-alto | 48 | 0 | 2 | 0.0 | 3,1 → 3,5 | — |
| 2026-12-13-largo-en-do | 17 | 0 | 10 | 11.8 | 2,9 → 3,4 → 3,1 | — |
| 2026-12-13-romanza-en-sol | 44 | 0 | 8 | 29.5 | 3,5 → 3,1 | — |
| 2026-12-13-romanza-en-vela | 50 | 0 | 12 | 2.0 | 3,1 → 3,25 | final: -3.4 (-6.3 a -0.4) peor |
| 2026-12-14-csardas | 129 | 0 | 0 | 2.3 | 3,6 → 3,75 | — |
| 2026-12-14-cuaderno-piloto | — | — | — | — | — | — |
| 2026-12-14-humoresque-en-fa | 88 | 0 | 1 | 5.7 | 3,6 → 3,6 | — |
| 2026-12-14-rondo-brillante | 183 | 0 | 2 | 33.9 | 3,5 → 3,6 | final: -0.2 (-2.3 a +2.0) sin decidir |
| 2026-12-14-tarantela-en-mi | 170 | 0 | 0 | 4.1 | 3,4 → 3,5 | — |
| 2026-12-15-nocturno-dos-orillas | 64 | 0 | 28 | 18.8 | 3,5 → 3,25 → 3,1 → 3,9 | v1: -2.7 (-5.1 a -0.3) peor<br>v2: -1.5 (-3.9 a +0.9) sin decidir<br>v2r1: -1.5 (-3.9 a +0.9) sin decidir |
| 2026-12-15-scherzo-del-reloj | 152 | 0 | 90 | 3.9 | 3,0 → 3,0 → 3,0 | v1: -0.9 (-3.4 a +1.6) sin decidir<br>v2: -0.4 (-2.9 a +2.1) sin decidir<br>v3: -0.8 (-3.4 a +1.7) sin decidir |
| 2026-12-15-vals-del-ultimo-baile | 100 | 0 | 4 | 4.0 | 3,4 → 3,5 → 3,1 → 3,4 → 3,25 → 3,6 | v2: -0.6 (-2.7 a +1.6) sin decidir<br>v3: +1.0 (-1.2 a +3.1) sin decidir<br>v4: +2.0 (-0.4 a +4.4) sin decidir |

Avisos que quedan en la versión actual:

- 2026-12-13-arioso-en-re: paralelas ×2, registro, sensible, registro relativo, melodía, armonía
- 2026-12-13-intermezzo-primera-luz: sensible ×9, duplicación ×8, paralelas ×7, séptima ×3, apoyatura, ritmo, melodía, registro
- 2026-12-13-lamento-camino-alto: bajo, armonía
- 2026-12-13-largo-en-do: paralelas ×3, melodía ×2, armonía ×2, registro relativo, duplicación, séptima
- 2026-12-13-romanza-en-sol: duplicación ×3, bajo ×2, armonía ×2, melodía
- 2026-12-13-romanza-en-vela: duplicación ×7, bajo ×2, melodía ×2, registro relativo
- 2026-12-14-humoresque-en-fa: registro
- 2026-12-14-rondo-brillante: fórmulas, piano socio
- 2026-12-15-nocturno-dos-orillas: armonía ×16, bajo ×4, registro, séptima, sensible, ritmo, acompañamiento, línea larga, plantilla de bajo, repetición rearmonizada
- 2026-12-15-scherzo-del-reloj: armonía ×50, sensible ×23, apoyatura ×12, registro, ritmo, bajo, regreso, línea larga
- 2026-12-15-vals-del-ultimo-baile: registro relativo, repetición rearmonizada, piano cambiante, salto de manual

## Canarios

| Pieza | Nivel | Se espera | Fuerza | IC 95 % | Estado |
|---|---|---|---:|---|---|
| lb02@h0:tema | tema | abajo | -1.71 | -4.02 a +0.59 | en su sitio |

## Ruido de los jueces (resumen)

- **J2**: gana A 78/150 = 52 % (44–60); pares coherentes 52/65 = 80 % (69–88); banco F 39/40 = 98 % (87–100); banco S 12/12 = 100 % (76–100)
- **agy**: banco F 19/56 = 34 % (23–47); banco S 34/34 = 100 % (90–100)
