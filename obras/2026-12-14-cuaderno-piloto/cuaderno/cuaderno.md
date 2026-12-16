# Cuaderno de bocetos: `obras/2026-12-14-cuaderno-piloto/bocetos.ly`

Generado por `python -m herramientas.cuaderno` (ver su docstring). Ninguna medida de esta página predice el enganche: los filtros quitan lo que está mal hecho y la diversidad elige 3 candidatos distintos; **el enganche lo decide el oyente**.

- Plan: `obras/2026-12-14-cuaderno-piloto/plan.toml`; armonía: sección Tema del plan (c. 1–8).
- Copia: frente a 69 modelos. Estilo: medidas de melodía frente a `dvorak-lirico`.
- IC alto (pico): ≥ 5,34 bits (percentil 90 del corpus). z: frente al corpus a igual número de notas.
- Oficio de melodía (filtro): 3.as por encima del percentil 95 y células que vuelven por debajo del percentil 5 de los temas de autor (`repertorio/temas/`) con el mismo número de notas, y la escalera del analizador. Los avisos [melodía] del analizador, calibrados con obras enteras (≤ 25 % de 3.as, ≥ 40 % de células, culminante único), quedan como diagnóstico.

## Filtros duros

| Candidato | Compases | Errores | Avisos de melodía | Copia | IC STM z (≤ +1) | Cadencias (nota, IC) | Pasa |
|---|---|---:|---|---|---:|---|:-:|
| c01 salto de 6.ª y suspiro | 1–8 | 0 | — | no | +0,14 | c. 4 SC:V: Re5 1,1; c. 8 CAP:I: Mi♭5 3,1 | sí |
| c02 suspiros (apoyaturas que caen) | 9–16 | 0 | — | no | +0,03 | c. 4 SC:V: Si♭4 2,2; c. 8 CAP:I: Mi♭5 3,5 | sí |
| c03 puntillo tras silencio | 17–24 | 0 | — | no | -0,00 | c. 4 SC:V: Re5 0,7; c. 8 CAP:I: Mi♭5 1,7 | sí |
| c04 arpegio que se rompe en grados | 25–32 | 0 | 1: arpegio | no | +0,35 | c. 4 SC:V: Fa5 4,4; c. 8 CAP:I: Mi♭5 3,2 | **no** |
| c05 giro (bordaduras) | 33–40 | 0 | — | no | +0,01 | c. 4 SC:V: Re5 3,3; c. 8 CAP:I: Mi♭5 2,8 | sí |
| c06 cuerda Sol, grave y por grados | 41–48 | 0 | — | no | +0,51 | c. 4 SC:V: Re4 3,3; c. 8 CAP:I: Mi♭4 2,3 | sí |
| c07 síncopas | 49–56 | 0 | — | no | -0,19 | c. 4 SC:V: Re5 2,0; c. 8 CAP:I: Mi♭5 1,1 | sí |
| c08 tresillos | 57–64 | 0 | — | no | -0,40 | c. 4 SC:V: Re5 4,7; c. 8 CAP:I: Mi♭5 2,1 | sí |
| c09 descenso desde lo alto | 65–72 | 0 | — | no | +0,13 | c. 4 SC:V: Re5 3,3; c. 8 CAP:I: Mi♭5 2,6 | sí |
| c10 notas repetidas | 73–80 | 0 | — | no | -1,49 | c. 4 SC:V: Fa5 3,1; c. 8 CAP:I: Mi♭5 1,9 | sí |
| c11 ondas en secuencia | 81–88 | 0 | — | aviso: vivaldi-rv356-largo (1×6), vivaldi-rv356-nachez (1×6) | -0,12 | c. 4 SC:V: Re5 4,5; c. 8 CAP:I: Mi♭5 1,7 | sí |
| c12 notas largas | 89–96 | 0 | — | no | +0,59 | c. 4 SC:V: Fa5 3,5; c. 8 CAP:I: Mi♭5 3,0 | sí |

## Diagnóstico (no filtra)

| Candidato | Notas | IC medio (z) | IC STM (z) | Picos de IC (compás, pulso, nota) | % 3.as (umbral) | % células: vuelven (umbral) / exactas | Ámbito | Culminación | Dist. estilo | Otros avisos | Anomalías (memorabilidad) |
|---|---:|---|---|---|---:|---:|---|---|---:|---|---|
| c01 | 23 | 3,58 (+0,2) | 4,02 (+0,1) | c3 p2 La♭5, c5 p1 Si♭4, c6 p4 La♭5, c7 p4 Re5 | 17 (35) | 33 (13) / 10 | 14 (Si♭4–Do6) | Do6 c. 7 (77 %) | 0,17 | apoyatura 2, armonía 1, duplicación 2, melodía 1, ritmo 1, sensible 3 | — |
| c02 | 25 | 3,61 (+0,3) | 3,91 (+0,0) | c2 p1 Sol5, c3 p1 La♭5, c5 p1 La♭5, c6 p1 Si♭5 | 28 (38) | 65 (16) / 13 | 14 (Si♭4–Do6) | Do6 c. 6 (71 %) | 0,26 | apoyatura 4, armonía 1, duplicación 2, melodía 2, ritmo 2, sensible 4 | contorno global típico (F7) 0,70 (p96) |
| c03 | 24 | 3,32 (-0,3) | 3,91 (-0,0) | c5 p2 Si♭4, c6 p2 Sol5, c7 p2 Fa5 | 33 (35) | 69 (13) / 31 | 14 (Si♭4–Do6) | Do6 c. 6 (70 %) | 0,05 | armonía 1, duplicación 3, melodía 2, ritmo 2, sensible 3 | nPVI de los IOI 118,43 (p100) |
| c04 | 27 | 3,33 (-0,2) | 4,05 (+0,3) | c2 p2,5 Re5, c6 p1 Sol5 | 44 (36) | 32 (17) / 16 | 14 (Si♭4–Do6) | Do6 c. 6 (71 %) | 0,11 | armonía 1, melodía 2, ritmo 1, sensible 4 | — |
| c05 | 32 | 3,18 (-0,4) | 3,77 (+0,0) | c2 p2 Fa5, c3 p3 Sol♭5, c3 p4 Mi♭5, c5 p1 Sol5, c7 p4 Re5 | 17 (34) | 62 (15) / 33 | 10 (Re5–Do6) | Do6 c. 6 (68 %) ×2 | 0,23 | armonía 2, duplicación 2, melodía 1, ritmo 1, sensible 2 | — |
| c06 | 22 | 3,41 (-0,2) | 4,23 (+0,5) | c2 p1 Re4, c5 p1 Sol3, c6 p1 Sol4 | 14 (37) | 45 (14) / 0 | 17 (Sol3–Do5) | Do5 c. 6 (71 %) | 0,10 | armonía 1, duplicación 2, melodía 1, registro relativo 1, ritmo 1, sensible 3 | — |
| c07 | 26 | 2,98 (-0,9) | 3,76 (-0,2) | c6 p1,5 Si♭5, c6 p4 Do6 | 35 (36) | 71 (18) / 25 | 14 (Si♭4–Do6) | Do6 c. 6 (74 %) | 0,08 | armonía 1, duplicación 3, melodía 2, ritmo 1, sensible 2 | nPVI de los IOI 95,78 (p100) |
| c08 | 33 | 2,61 (-1,5) | 3,51 (-0,4) | c4 p1 Sol5, c6 p1 Si♭5 | 6 (33) | 45 (18) / 39 | 12 (Do5–Do6) | Do6 c. 6 (71 %) | 0,25 | apoyatura 2, armonía 2, duplicación 2, melodía 1, paralelas 1, ritmo 2, sensible 1 | grados conjuntos 0,85 (p98); pendiente entre puntos de giro 0,07 (p0) |
| c09 | 21 | 2,95 (-1,2) | 4,06 (+0,1) | c5 p1 Si♭5, c6 p1 Do6 | 10 (36) | 53 (12) / 11 | 14 (Si♭4–Do6) | Do6 c. 6 (62 %) | 0,23 | armonía 1, duplicación 2, melodía 1, ritmo 1, sensible 2 | notas por pulso 0,69 (p4) |
| c10 | 29 | 2,99 (-0,9) | 3,08 (-1,5) | c1 p4 Si♭5, c2 p1 Fa5, c2 p3 Re5, c6 p3 Do6 | 25 (35) | 46 (16) / 33 | 10 (Re5–Do6) | Do6 c. 6 (71 %) | 0,16 | armonía 1, duplicación 2, melodía 1, ritmo 1, sensible 1 | grados conjuntos 0,14 (p4); entropía de intervalos 2,28 (p4); log DF de los m-types (distintividad) -2,61 (p4); pendiente entre puntos de giro 1,35 (p4) |
| c11 | 37 | 3,01 (-0,5) | 3,59 (-0,1) | c1 p4 Si♭4, c2 p1 Re5, c4 p1 Fa5, c6 p1 Sol5, c6 p3 Do6 | 16 (34) | 69 (21) / 23 | 17 (Sol4–Do6) | Do6 c. 6 (71 %) | 0,13 | armonía 1, duplicación 2, melodía 1, paralelas 1, ritmo 1, sensible 2 | — |
| c12 | 14 | 3,62 (-0,1) | 4,35 (+0,6) | c3 p1 Sol5 | 29 (43) | 0 (0) / 0 | 10 (Re5–Do6) | Do6 c. 6 (69 %) | 0,10 | armonía 1, duplicación 2, melodía 2, ritmo 1, sensible 4 | notas por pulso 0,47 (p2) |

## Diversidad

Distancia total entre candidatos (0 = iguales, 1 = nada en común): media de contorno, ritmo e intervalos. En negrita, los que pasan los filtros.

| | c01 | c02 | c03 | c04 | c05 | c06 | c07 | c08 | c09 | c10 | c11 | c12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **c01** | · | 0,45 | 0,48 | 0,40 | 0,53 | 0,43 | 0,53 | 0,54 | 0,48 | 0,51 | 0,53 | 0,49 |
| **c02** | 0,45 | · | 0,55 | 0,44 | 0,45 | 0,49 | 0,57 | 0,52 | 0,38 | 0,48 | 0,47 | 0,46 |
| **c03** | 0,48 | 0,55 | · | 0,45 | 0,58 | 0,53 | 0,57 | 0,55 | 0,57 | 0,58 | 0,59 | 0,56 |
| c04 | 0,40 | 0,44 | 0,45 | · | 0,47 | 0,43 | 0,51 | 0,50 | 0,42 | 0,38 | 0,44 | 0,46 |
| **c05** | 0,53 | 0,45 | 0,58 | 0,47 | · | 0,52 | 0,45 | 0,49 | 0,48 | 0,39 | 0,41 | 0,53 |
| **c06** | 0,43 | 0,49 | 0,53 | 0,43 | 0,52 | · | 0,52 | 0,46 | 0,53 | 0,51 | 0,41 | 0,45 |
| **c07** | 0,53 | 0,57 | 0,57 | 0,51 | 0,45 | 0,52 | · | 0,53 | 0,63 | 0,50 | 0,46 | 0,52 |
| **c08** | 0,54 | 0,52 | 0,55 | 0,50 | 0,49 | 0,46 | 0,53 | · | 0,46 | 0,53 | 0,50 | 0,49 |
| **c09** | 0,48 | 0,38 | 0,57 | 0,42 | 0,48 | 0,53 | 0,63 | 0,46 | · | 0,48 | 0,51 | 0,48 |
| **c10** | 0,51 | 0,48 | 0,58 | 0,38 | 0,39 | 0,51 | 0,50 | 0,53 | 0,48 | · | 0,44 | 0,50 |
| **c11** | 0,53 | 0,47 | 0,59 | 0,44 | 0,41 | 0,41 | 0,46 | 0,50 | 0,51 | 0,44 | · | 0,53 |
| **c12** | 0,49 | 0,46 | 0,56 | 0,46 | 0,53 | 0,45 | 0,52 | 0,49 | 0,48 | 0,50 | 0,53 | · |

## Finalistas

**c03, c07, c09**: distancia mínima entre ellos 0,57, suma 1,77 (de 165 combinaciones de 11 candidatos válidos).

| Par | Contorno | Ritmo | Intervalos | Total |
|---|---:|---:|---:|---:|
| c03–c07 | 0,14 | 0,80 | 0,78 | 0,57 |
| c03–c09 | 0,38 | 0,73 | 0,62 | 0,57 |
| c07–c09 | 0,38 | 0,76 | 0,74 | 0,63 |

## Detalle por candidato

### c01 salto de 6.ª y suspiro (c. 1–8)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 75,0; % notas de 1 pulso 54,2
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [apoyatura] c. 4 (V, Mi♭ mayor): la apoyatura Sol5 (Violín) suena a la vez que su nota de resolución (Fa4) en otra voz.
- (diagnóstico) aviso [apoyatura] c. 6 (V43/IV, Mi♭ mayor): la apoyatura Fa5 (Violín) suena a la vez que su nota de resolución (Mi♭4) en otra voz.
- (diagnóstico) aviso [sensible] c. 2→3 (V6 → vi): la sensible Re5 (Violín) va a Do5 en vez de subir por semitono.
- (diagnóstico) aviso [sensible] c. 4→5 (SC:V → I): la sensible Re5 (Violín) va a Si♭4 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 75 % (umbral 65 %): 1 + 2 + 1 negras (4); 1 + 3 negras (1); 1 + ½ + ½ + 2 negras (1).
- (diagnóstico) aviso [melodía] Solo el 10 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re2, Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c02 suspiros (apoyaturas que caen) (c. 9–16)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 80,0; % notas de 1 pulso 84,6; variedad rítmica (entropía, bits) 0,7
- (diagnóstico) aviso [apoyatura] c. 1 (I, Mi♭ mayor): la apoyatura La♭5 (Violín) suena a la vez que su nota de resolución (Sol4) en otra voz.
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [apoyatura] c. 2 (V6, Mi♭ mayor): la apoyatura Sol5 (Violín) suena a la vez que su nota de resolución (Fa4) en otra voz.
- (diagnóstico) aviso [apoyatura] c. 3 (vi, Mi♭ mayor): la apoyatura La♭5 (Violín) suena a la vez que su nota de resolución (Sol4) en otra voz.
- (diagnóstico) aviso [sensible] c. 4 (V, Mi♭ mayor): sensible duplicada (Re4, Re5).
- (diagnóstico) aviso [apoyatura] c. 5 (I, Mi♭ mayor): la apoyatura La♭5 (Violín) suena a la vez que su nota de resolución (Sol4) en otra voz.
- (diagnóstico) aviso [sensible] c. 2→3 (V6 → vi): la sensible Re5 (Violín) va a La♭5 en vez de subir por semitono.
- (diagnóstico) aviso [sensible] c. 6 (V43/IV → IV): la sensible Sol5 (Violín) va a Do6 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): 1 + 1 + 1 + 1 negras (4); 1 + 1 + 2 negras (3); 3 negras (1).
- (diagnóstico) aviso [ritmo] 2 compases de la melodía repiten literalmente (alturas y ritmo) uno anterior (25 %; umbral 20 %).
- (diagnóstico) aviso [melodía] El 28 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 13 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 6 (V43/IV): la sensible suena duplicada (Sol4, Sol5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c03 puntillo tras silencio (c. 17–24)

- **Pasa**.
- estilo, lo más alejado: % intervalos: nota repetida 0,0; % intervalos: 3.ª 33,3; % notas con puntillo 44,0
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [sensible] c. 2→3 (V6 → vi): la sensible Re5 (Violín) va a Do5 en vez de subir por semitono.
- (diagnóstico) aviso [sensible] c. 4→5 (SC:V → I): la sensible Re5 (Violín) va a Si♭4 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): silencio 1 + ¾ + ¼ + 2 negras (4); ¾ + ¼ + 3 negras (2); ¾ + ¼ + 1 + ¾ + ¼ + 1 negras (1).
- (diagnóstico) aviso [ritmo] 2 compases de la melodía repiten literalmente (alturas y ritmo) uno anterior (25 %; umbral 20 %).
- (diagnóstico) aviso [melodía] El 33 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 21 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 6 (V43/IV): la sensible suena duplicada (Sol4, Sol5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la 7.ª suena duplicada (La♭4, La♭5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c04 arpegio que se rompe en grados (c. 25–32)

- **No pasa**: oficio de melodía: arpegio.
- aviso [arpegio] el 44 % de los intervalos son 3.as: más que el 95 % de los temas de autor a igual longitud (umbral 36 %)
- estilo, lo más alejado: % intervalos: 3.ª 44,4; % intervalos: 4.ª–6.ª 0,0; % saltos ≥ 4.ª compensados por grado contrario 0,0
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [sensible] c. 4 (V, Mi♭ mayor): sensible duplicada (Re4, Re5).
- (diagnóstico) aviso [sensible] c. 6 (V43/IV, Mi♭ mayor): sensible duplicada (Sol4, Sol5).
- (diagnóstico) aviso [sensible] c. 7 (V7, Mi♭ mayor): sensible duplicada (Re4, Re5).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 6 ritmos de compás distintos en 8 compases. El más frecuente cubre el 38 % (umbral 35 %) y los tres más frecuentes el 62 % (umbral 65 %): 1 + 1 + 1 + ½ + ½ negras (3); 1½ + ½ + 2 negras (1); 2 + 2 negras (1).
- (diagnóstico) aviso [melodía] El 44 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 16 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c05 giro (bordaduras) (c. 33–40)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 100,0; % notas de ½ pulso 54,5; % intervalos: grado conjunto 70,0
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [sensible] c. 4 (V, Mi♭ mayor): sensible duplicada (Re4, Re5).
- (diagnóstico) aviso [armonía] c. 6 (IV, Mi♭ mayor): en el 1.er tiempo suenan notas ajenas al acorde (La5, Si♭5); el plan pide Do–Mi♭–La♭.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): 1 + ½ + ½ + ½ + ½ + 1 negras (4); 3 negras (2); 1 + 2 negras (1).
- (diagnóstico) aviso [melodía] Solo el 29 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la 7.ª suena duplicada (La♭4, La♭5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c06 cuerda Sol, grave y por grados (c. 41–48)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 50,0; % intervalos: grado conjunto 72,7; notas seguidas en la misma dirección (media) 3,5
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [sensible] c. 6 (V43/IV, Mi♭ mayor): sensible duplicada (Sol4).
- (diagnóstico) aviso [sensible] c. 4→5 (SC:V → I): la sensible Re4 (Violín) va a Sol3 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): 1 + 1 + 2 negras (4); 1½ + ½ + 2 negras (2); 1½ + ½ + 1 + 1 negras (1).
- (diagnóstico) aviso [registro relativo] La m.d. del piano suena al unísono con el solista o por encima de él en el 84 % de los pulsos (umbral 10 %): le tapa la melodía.
- (diagnóstico) aviso [melodía] Solo el 0 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re2, Re4); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la 7.ª suena duplicada (La♭4); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c07 síncopas (c. 49–56)

- **Pasa**.
- estilo, lo más alejado: % notas de ½ pulso 44,4; % intervalos: 3.ª 34,6; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [sensible] c. 4→5 (SC:V → I): la sensible Re5 (Violín) va a Si♭4 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 75 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): silencio ½ + ½ + 1½ + ½ + 1 negras (6); 1 + 3 negras (1); 3 negras (1).
- (diagnóstico) aviso [melodía] El 35 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 25 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 6 (V43/IV): la sensible suena duplicada (Sol4, Sol5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c08 tresillos (c. 57–64)

- **Pasa**.
- estilo, lo más alejado: % notas de tresillo 52,9; % intervalos: grado conjunto 84,8; % intervalos: 4.ª–6.ª 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Re5/Re2 → Mi♭5/Mi♭2 (c. 4→5).
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [apoyatura] c. 4 (V, Mi♭ mayor): la apoyatura Sol5 (Violín) suena a la vez que su nota de resolución (Fa4) en otra voz.
- (diagnóstico) aviso [armonía] c. 7 (V7, Mi♭ mayor): en el 1.er tiempo suenan notas ajenas al acorde (Mi♭5, Sol5); el plan pide Re–Fa–La♭–Si♭.
- (diagnóstico) aviso [apoyatura] c. 7 (V7, Mi♭ mayor): la apoyatura Sol5 (Violín) suena a la vez que su nota de resolución (Fa4) en otra voz.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 75 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): 2 + ⅓ + ⅓ + ⅓ + 1 negras (6); 1 + 1 + 2 negras (1); 3 negras (1).
- (diagnóstico) aviso [ritmo] 2 compases de la melodía repiten literalmente (alturas y ritmo) uno anterior (25 %; umbral 20 %).
- (diagnóstico) aviso [melodía] Solo el 39 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re2, Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c09 descenso desde lo alto (c. 65–72)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 100,0; % notas de 1 pulso 63,6; % intervalos: grado conjunto 76,2
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [sensible] c. 4→5 (SC:V → I): la sensible Re5 (Violín) va a Si♭5 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 75 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): 2 + 1 + 1 negras (6); 1 + 1 + 2 negras (1); 4 negras (1).
- (diagnóstico) aviso [melodía] Solo el 11 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re2, Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c10 notas repetidas (c. 73–80)

- **Pasa**.
- estilo, lo más alejado: % intervalos: nota repetida 57,1; % notas de ½ pulso 40,0; % intervalos: grado conjunto 14,3
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): 1 + ½ + ½ + 1 + 1 negras (4); 1 + ½ + ½ + 2 negras (2); 3 negras (2).
- (diagnóstico) aviso [melodía] Solo el 31 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re2, Re4); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c11 ondas en secuencia (c. 81–88)

- **Pasa**.
- copia: vivaldi-rv356-largo: 1 célula(s) de 6 notas y 0 de 9; intervalos [[2, 2, 1, -1, -2]]
- copia: vivaldi-rv356-nachez: 1 célula(s) de 6 notas y 0 de 9; intervalos [[2, 2, 1, -1, -2]]
- estilo, lo más alejado: % notas de ½ pulso 63,2; % intervalos: nota repetida 0,0; % intervalos: grado conjunto 70,3
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Re5/Re2 → Mi♭5/Mi♭2 (c. 4→5).
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4, Re5).
- (diagnóstico) aviso [sensible] c. 6 (V43/IV, Mi♭ mayor): sensible duplicada (Sol4, Sol5).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ½ + ½ + ½ + 1 + 1 negras (5); 2 + 2 negras (1); ½ + ½ + ½ + ½ + 2 negras (1).
- (diagnóstico) aviso [melodía] Solo el 23 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re2, Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.

### c12 notas largas (c. 89–96)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 50,0; % intervalos: nota repetida 0,0; % notas ≥ 2 pulsos 53,3
- (diagnóstico) aviso [sensible] c. 2 (V6, Mi♭ mayor): sensible duplicada (Re2, Re4, Re5).
- (diagnóstico) aviso [sensible] c. 6 (V43/IV, Mi♭ mayor): sensible duplicada (Sol4, Sol5).
- (diagnóstico) aviso [sensible] c. 2→3 (V6 → vi): la sensible Re5 (Violín) va a Sol5 en vez de subir por semitono.
- (diagnóstico) aviso [sensible] c. 6 (V43/IV → IV): la sensible Sol5 (Violín) va a Do6 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 38 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): 3 + 1 negras (3); 4 negras (3); 2 + 2 negras (1).
- (diagnóstico) aviso [melodía] El 29 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 0 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [duplicación] c. 4 (V): la sensible suena duplicada (Re2, Re4); debe ir en una sola voz.
- (diagnóstico) aviso [duplicación] c. 7 (V7): la sensible suena duplicada (Re4, Re5); debe ir en una sola voz.
- (diagnóstico) aviso [armonía] c. 7 (ii65): falta la 7.ª (Mi♭): el acorde que pide el plan no suena completo.
