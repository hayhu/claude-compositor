# Cuaderno de bocetos: `obras/2026-12-14-humoresque-en-fa/bocetos.ly`

Generado por `python -m herramientas.cuaderno` (ver su docstring). Ninguna medida de esta página predice el enganche: los filtros quitan lo que está mal hecho y la diversidad elige 3 candidatos distintos; **el enganche lo decide el oyente**.

- Plan: `obras/2026-12-14-humoresque-en-fa/plan.toml`; armonía: sección A1 del plan (c. 3–12).
- Copia: frente a 69 modelos. Estilo: medidas de melodía frente a `dvorak-lirico`.
- IC alto (pico): ≥ 5,34 bits (percentil 90 del corpus). z: frente al corpus a igual número de notas.
- Oficio de melodía (filtro): 3.as por encima del percentil 95 y células que vuelven por debajo del percentil 5 de los temas de autor (`repertorio/temas/`) con el mismo número de notas, y la escalera del analizador. Los avisos [melodía] del analizador, calibrados con obras enteras (≤ 25 % de 3.as, ≥ 40 % de células, culminante único), quedan como diagnóstico.

## Filtros duros

| Candidato | Compases | Errores | Avisos de melodía | Copia | IC STM z (≤ +1) | Cadencias (nota, IC) | Pasa |
|---|---|---:|---|---|---:|---|:-:|
| c01 salto de 6.ª y guiño cromático | 1–10 | 0 | — | no | -0,10 | c. 10 SC:V: Do4 2,1 | sí |
| c02 notas repetidas | 11–20 | 0 | — | no | -1,04 | c. 10 SC:V: Do4 4,7 | sí |
| c03 lombardo | 21–30 | 0 | — | no | +0,26 | c. 10 SC:V: Do4 3,2 | sí |
| c04 picado saltarín | 31–40 | 0 | 1: arpegio | no | +0,42 | c. 10 SC:V: Do4 4,0 | **no** |
| c05 síncopas | 41–50 | 0 | — | no | +0,40 | c. 10 SC:V: Do4 2,8 | sí |
| c06 descenso desde lo alto | 51–60 | 0 | — | no | -0,68 | c. 10 SC:V: Do4 2,8 | sí |
| c07 grupeto | 61–70 | 0 | — | **sí**: mozart-alla-turca (2×6) | -0,62 | c. 10 SC:V: Do4 2,1 | **no** |
| c08 cuerda Sol, legato | 71–80 | 0 | — | aviso: grieg-troldtog (1×6) | +0,24 | c. 10 SC:V: Do4 1,6 | sí |
| c09 tresillos | 81–90 | 0 | — | no | +0,89 | c. 10 SC:V: Do4 3,1 | sí |
| c10 pregunta con silencio | 91–100 | 0 | 1: arpegio | no | **+1,45** | c. 10 SC:V: Do4 5,4 **abierta** | **no** |

## Diagnóstico (no filtra)

| Candidato | Notas | IC medio (z) | IC STM (z) | Picos de IC (compás, pulso, nota) | % 3.as (umbral) | % células: vuelven (umbral) / exactas | Ámbito | Culminación | Dist. estilo | Otros avisos | Anomalías (memorabilidad) |
|---|---:|---|---|---|---:|---:|---|---|---:|---|---|
| c01 | 36 | 3,33 (+0,1) | 3,61 (-0,1) | c1 p2 La♭4, c2 p2,5 Mi4, c3 p1 Sol3, c5 p1,8 Si♭4, c6 p1 Mi4, c7 p1 Fa4 | 6 (35) | 71 (20) / 35 | 19 (Sol3–Re5) | Re5 c. 7 (64 %) ×2 | 0,18 | duplicación 1, melodía 1, ritmo 1, sensible 3, séptima 1 | — |
| c02 | 33 | 3,05 (-0,6) | 3,22 (-1,0) | c1 p2,5 La4, c2 p2,5 Mi4, c5 p1 Re4, c8 p1 Si♭4, c9 p2 Re4 | 28 (33) | 61 (18) / 39 | 11 (Si3–Si♭4) | Si♭4 c. 8 (74 %) | 0,14 | melodía 1, ritmo 1, sensible 2, séptima 1 | contorno global típico (F7) 0,84 (p98); grados conjuntos 0,22 (p4); entropía de intervalos 2,25 (p4) |
| c03 | 31 | 3,73 (+0,7) | 3,94 (+0,3) | c1 p2 La♭4, c3 p1 Sol3, c6 p1 Mi4, c6 p1,2 Do5, c8 p2 Re4 | 30 (32) | 46 (16) / 31 | 19 (Sol3–Re5) | Re5 c. 7 (63 %) | 0,11 | melodía 2, ritmo 1, sensible 2, séptima 1 | contorno global típico (F7) 0,87 (p98); log DF de los m-types (distintividad) -2,70 (p2); nPVI de los IOI 89,23 (p100) |
| c04 | 31 | 3,47 (+0,1) | 4,02 (+0,4) | c5 p2 Si♭4, c9 p2 Si3 | 37 (32) | 77 (16) / 8 | 17 (La3–Re5) | Re5 c. 7 (63 %) | 0,21 | melodía 2, ritmo 1, séptima 1 | nPVI de los IOI 96,50 (p100) |
| c05 | 26 | 4,03 (+1,1) | 4,08 (+0,4) | c1 p2,5 La♭4, c3 p1 Sol3, c6 p1 Mi4, c7 p2,5 La4 | 19 (36) | 79 (18) / 25 | 19 (Sol3–Re5) | Re5 c. 7 (66 %) ×2 | 0,39 | duplicación 1, melodía 1, ritmo 1, sensible 2, séptima 1 | — |
| c06 | 33 | 2,91 (-0,9) | 3,39 (-0,7) | c2 p2,5 Mi4, c7 p1 Re5, c8 p2,5 Re4 | 32 (34) | 88 (19) / 19 | 17 (La3–Re5) | Re5 c. 5 (42 %) ×2 | 0,20 | duplicación 2, melodía 3, ritmo 1, sensible 1, séptima 1 | repetición variada (contorno y ritmo) 0,88 (p97) |
| c07 | 44 | 2,83 (-0,8) | 3,26 (-0,6) | c1 p2 La♭3, c3 p1 Mi4, c7 p2,5 La4, c8 p2,5 Re4 | 21 (35) | 77 (21) / 49 | 16 (Sol♭3–Si♭4) | Si♭4 c. 8 (74 %) | 0,06 | duplicación 2, ritmo 1, sensible 2, séptima 1 | — |
| c08 | 27 | 3,07 (-0,8) | 3,99 (+0,2) | c2 p2 Sol3, c7 p2 Mi4, c8 p1 Re4 | 15 (36) | 50 (17) / 18 | 13 (Mi3–Fa4) | Fa4 c. 7 (63 %) | 0,20 | duplicación 2, melodía 1, ritmo 1, sensible 1, séptima 1 | pendiente entre puntos de giro 1,25 (p4) |
| c09 | 33 | 3,44 (+0,2) | 4,12 (+0,9) | c2 p2 Si♭4, c8 p2 Re4, c9 p2 Si3 | 25 (33) | 82 (18) / 21 | 13 (La3–Si♭4) | Si♭4 c. 2 (16 %) ×2 | 0,29 | duplicación 1, melodía 2, paralelas 2, ritmo 1, sensible 3, séptima 1 | contorno global típico (F7) 0,84 (p98) |
| c10 | 28 | 4,12 (+1,4) | 4,62 (+1,5) | c6 p1,8 Sol4, c7 p2 Fa4, c8 p2 Re4, c10 p1 Do4 | 42 (35) | 70 (16) / 0 | 16 (Si♭3–Re5) | Re5 c. 7 (67 %) | 0,15 | melodía 2, paralelas 1, ritmo 1, sensible 2, séptima 1 | entropía de intervalos 3,58 (p100) |

## Diversidad

Distancia total entre candidatos (0 = iguales, 1 = nada en común): media de contorno, ritmo e intervalos. En negrita, los que pasan los filtros.

| | c01 | c02 | c03 | c04 | c05 | c06 | c07 | c08 | c09 | c10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **c01** | · | 0,42 | 0,40 | 0,39 | 0,46 | 0,42 | 0,44 | 0,53 | 0,59 | 0,46 |
| **c02** | 0,42 | · | 0,56 | 0,48 | 0,53 | 0,40 | 0,47 | 0,57 | 0,61 | 0,47 |
| **c03** | 0,40 | 0,56 | · | 0,49 | 0,48 | 0,48 | 0,55 | 0,60 | 0,60 | 0,50 |
| c04 | 0,39 | 0,48 | 0,49 | · | 0,53 | 0,44 | 0,45 | 0,48 | 0,58 | 0,46 |
| **c05** | 0,46 | 0,53 | 0,48 | 0,53 | · | 0,53 | 0,54 | 0,48 | 0,58 | 0,51 |
| **c06** | 0,42 | 0,40 | 0,48 | 0,44 | 0,53 | · | 0,51 | 0,49 | 0,66 | 0,39 |
| c07 | 0,44 | 0,47 | 0,55 | 0,45 | 0,54 | 0,51 | · | 0,49 | 0,59 | 0,52 |
| **c08** | 0,53 | 0,57 | 0,60 | 0,48 | 0,48 | 0,49 | 0,49 | · | 0,57 | 0,46 |
| **c09** | 0,59 | 0,61 | 0,60 | 0,58 | 0,58 | 0,66 | 0,59 | 0,57 | · | 0,61 |
| c10 | 0,46 | 0,47 | 0,50 | 0,46 | 0,51 | 0,39 | 0,52 | 0,46 | 0,61 | · |

## Finalistas

**c02, c08, c03**: distancia mínima entre ellos 0,56, suma 1,73 (de 20 combinaciones de 6 candidatos válidos).

| Par | Contorno | Ritmo | Intervalos | Total |
|---|---:|---:|---:|---:|
| c02–c08 | 0,55 | 0,37 | 0,80 | 0,57 |
| c02–c03 | 0,34 | 0,49 | 0,85 | 0,56 |
| c08–c03 | 0,36 | 0,68 | 0,76 | 0,60 |

## Detalle por candidato

### c01 salto de 6.ª y guiño cromático (c. 1–10)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 66,7; % intervalos: nota repetida 0,0; % intervalos: grado conjunto 69,4
- (diagnóstico) aviso [sensible] c. 3 (V43, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 6 (V, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 3→4 (V43 → I6): la sensible Mi4 (Violonchelo) va a La4 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 6 ritmos de compás distintos en 10 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 70 % (umbral 65 %): ¾ + ¼ + ½ + ½ negras (5); ¾ + ¼ + ½ + ½ + ¾ + ¼ + ½ + ½ negras (1); ¾ + ¼ + ½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 37 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 9 (V65/V): la 7.ª suena duplicada (Fa4); debe ir en una sola voz.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c02 notas repetidas (c. 11–20)

- **Pasa**.
- estilo, lo más alejado: % intervalos: nota repetida 50,0; % notas de ½ pulso 47,1; % intervalos: 4.ª–6.ª 0,0
- (diagnóstico) aviso [sensible] c. 3 (V43, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 6 (V, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 10 compases. El más frecuente cubre el 70 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): ¾ + ¼ + ½ + ½ negras (7); 1 negras (2); ¾ + ¼ + ½ + ½ + ¾ + ¼ + ½ + ½ negras (1).
- (diagnóstico) aviso [melodía] El 31 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c03 lombardo (c. 21–30)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 50,0; % intervalos: 4.ª–6.ª 30,0; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [sensible] c. 3 (V43, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 6 (V, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 10 compases. El más frecuente cubre el 40 % (umbral 35 %) y los tres más frecuentes el 80 % (umbral 65 %): ¼ + ¾ + ¼ + ¾ negras (4); ¼ + ¾ + 1 negras (2); 1 negras (2).
- (diagnóstico) aviso [melodía] El 33 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 26 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c04 picado saltarín (c. 31–40)

- **No pasa**: oficio de melodía: arpegio.
- aviso [arpegio] el 37 % de los intervalos son 3.as: más que el 95 % de los temas de autor a igual longitud (umbral 32 %)
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 66,7; % notas de ½ pulso 46,9; % intervalos: 3.ª 36,7
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 10 compases. El más frecuente cubre el 60 % (umbral 35 %) y los tres más frecuentes el 90 % (umbral 65 %): ½ + silencio ¼ + ¼ + ½ + silencio ¼ + ¼ negras (6); 1 negras (2); ½ + silencio ¼ + ¼ + ½ + silencio ¼ + ¼ + ½ + silencio ¼ + ¼ + ½ + silencio ¼ + ¼ negras (1).
- (diagnóstico) aviso [melodía] El 35 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 12 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c05 síncopas (c. 41–50)

- **Pasa**.
- estilo, lo más alejado: % notas a contratiempo que cruzan el pulso 33,3; % saltos ≥ 4.ª compensados por grado contrario 62,5; % notas de ½ pulso 63,0
- (diagnóstico) aviso [sensible] c. 3 (V43, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 6 (V, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 10 compases. El más frecuente cubre el 70 % (umbral 35 %) y los tres más frecuentes el 90 % (umbral 65 %): ½ + 1 + ½ negras (7); ½ + 1 + ½ + ½ + 1 + ½ negras (1); ½ + 1 negras (1).
- (diagnóstico) aviso [melodía] Solo el 22 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 2 (V65): la 7.ª suena duplicada (Si♭3, Si♭4); debe ir en una sola voz.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c06 descenso desde lo alto (c. 51–60)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 66,7; % notas de ½ pulso 48,6; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [sensible] c. 6→7 (V → vi): la sensible Mi4 (Violonchelo) va a Re5 en vez de subir por semitono.
- (diagnóstico) aviso [melodía] Violonchelo: la nota más aguda (Re5) aparece en 2 lugares (c. 5, 7): el culminante no es único.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 10 compases. El más frecuente cubre el 70 % (umbral 35 %) y los tres más frecuentes el 90 % (umbral 65 %): ¾ + ¼ + ½ + ½ negras (7); ¾ + ¼ + ½ + ½ + ¾ + ¼ + ½ + ½ negras (1); 1 + ½ negras (1).
- (diagnóstico) aviso [melodía] El 32 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 19 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 3 (V43): la sensible suena duplicada (Mi4); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 6 (V): la sensible suena duplicada (Mi4); debe ir en una sola voz.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c07 grupeto (c. 61–70)

- **No pasa**: copia de mozart-alla-turca.
- copia: mozart-alla-turca: 2 célula(s) de 6 notas y 0 de 9; intervalos [[2, -2, -1, 1, 4], [-2, -1, 1, 4, 1]]
- estilo, lo más alejado: % intervalos: grado conjunto 72,1; % intervalos: nota repetida 0,0; % notas de ½ pulso 35,6
- (diagnóstico) aviso [sensible] c. 3 (V43, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 6 (V, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 10 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 80 % (umbral 65 %): ½ + ¼ + ¼ + ¼ + ¼ + ½ negras (5); 1 negras (2); ½ + ¼ + ¼ + ¼ + ¼ + ½ + ½ + ¼ + ¼ + ¼ + ¼ + ½ negras (1).
- (diagnóstico) aviso [duplicación] c. 2 (V65): la 7.ª suena duplicada (Si♭3); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 9 (V65/V): la 7.ª suena duplicada (Fa4); debe ir en una sola voz.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c08 cuerda Sol, legato (c. 71–80)

- **Pasa**.
- copia: grieg-troldtog: 1 célula(s) de 6 notas y 0 de 9; intervalos [[2, 2, 1, -1, -2]]
- estilo, lo más alejado: % notas de ½ pulso 71,4; % intervalos: grado conjunto 80,8; % intervalos: 4.ª–6.ª 0,0
- (diagnóstico) aviso [sensible] c. 2 (V65, Fa mayor): sensible duplicada (Mi2, Mi3).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 10 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 90 % (umbral 65 %): 1 + ½ + ½ negras (5); 1 negras (2); ½ + ½ + ½ + ½ negras (2).
- (diagnóstico) aviso [melodía] Solo el 15 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 2 (V65): la 7.ª suena duplicada (Si♭3); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 6 (V): la sensible suena duplicada (Mi4); debe ir en una sola voz.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c09 tresillos (c. 81–90)

- **Pasa**.
- estilo, lo más alejado: % notas de tresillo 70,6; % saltos ≥ 4.ª compensados por grado contrario 60,0; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y el bajo del piano: Fa4/Fa3 → Do4/Do3 (c. 5→6).
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y el bajo del piano: Sol4/Sol3 → Re4/Re3 (c. 6→7).
- (diagnóstico) aviso [sensible] c. 2 (V65, Fa mayor): sensible duplicada (Mi2, Mi4).
- (diagnóstico) aviso [sensible] c. 3 (V43, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 6 (V, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [melodía] Violonchelo: la nota más aguda (Si♭4) aparece en 2 lugares (c. 2, 8): el culminante no es único.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 10 compases. El más frecuente cubre el 70 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): ⅓ + ⅓ + ⅓ + 1 negras (7); 1 negras (2); ⅓ + ⅓ + ⅓ + 1 + ⅓ + ⅓ + ⅓ + 1 negras (1).
- (diagnóstico) aviso [melodía] Solo el 24 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 2 (V65): la 7.ª suena duplicada (Si♭3, Si♭4); debe ir en una sola voz.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.

### c10 pregunta con silencio (c. 91–100)

- **No pasa**: oficio de melodía: arpegio; IC STM z +1.45; cadencia que no cierra (c. 10).
- aviso [arpegio] el 42 % de los intervalos son 3.as: más que el 95 % de los temas de autor a igual longitud (umbral 35 %)
- estilo, lo más alejado: % notas de ½ pulso 55,2; % intervalos: 3.ª 42,3; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y el bajo del piano: Sol4/Sol3 → Do4/Do3 (c. 9→10).
- (diagnóstico) aviso [sensible] c. 3 (V43, Fa mayor): sensible duplicada (Mi4).
- (diagnóstico) aviso [sensible] c. 9 (V65/V, Fa mayor): sensible duplicada (Si2, Si3).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 6 ritmos de compás distintos en 10 compases. El más frecuente cubre el 40 % (umbral 35 %) y los tres más frecuentes el 70 % (umbral 65 %): ¾ + ¼ + ½ + ½ negras (4); silencio 1½ + ½ negras (2); ¾ + ¼ + ½ + silencio 2 + ½ negras (1).
- (diagnóstico) aviso [melodía] El 41 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 0 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [séptima] c. 3 (V43 → I6): la 7.ª Si♭3 de una voz interior va a Do4 en vez de bajar por grado.
