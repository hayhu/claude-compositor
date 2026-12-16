# Cuaderno de bocetos: `obras/2026-12-14-rondo-brillante/bocetos.ly`

Generado por `python -m herramientas.cuaderno` (ver su docstring). Ninguna medida de esta página predice el enganche: los filtros quitan lo que está mal hecho y la diversidad elige 3 candidatos distintos; **el enganche lo decide el oyente**.

- Plan: `obras/2026-12-14-rondo-brillante/plan.toml`; armonía: c. 1–8 del plan.
- Copia: frente a 69 modelos. Estilo: medidas de melodía frente a `dvorak-lirico`.
- IC alto (pico): ≥ 5,34 bits (percentil 90 del corpus). z: frente al corpus a igual número de notas.
- Oficio de melodía (filtro): 3.as por encima del percentil 95 y células que vuelven por debajo del percentil 5 de los temas de autor (`repertorio/temas/`) con el mismo número de notas, y la escalera del analizador. Los avisos [melodía] del analizador, calibrados con obras enteras (≤ 25 % de 3.as, ≥ 40 % de células, culminante único), quedan como diagnóstico.

## Filtros duros

| Candidato | Compases | Errores | Avisos de melodía | Copia | IC STM z (≤ +1) | Cadencias (nota, IC) | Pasa |
|---|---|---:|---|---|---:|---|:-:|
| c01 repetidas + salto de 6.ª + suspiro (promesa en el c. 7) | 1–8 | 3 | — | no | +0,37 | c. 8 SC:V: La♭4 1,3 | **no** |
| c02 puntillo saltarín | 9–16 | 0 | — | no | **+1,30** | c. 8 SC:V: La♭4 5,8 **abierta** | **no** |
| c03 síncopas | 17–24 | 0 | 1: arpegio | no | **+1,24** | c. 8 SC:V: La♭4 3,7 | **no** |
| c04 golpeteo de semicorcheas repetidas | 25–32 | 0 | — | no | -2,09 | c. 8 SC:V: La♭4 5,9 **abierta** | **no** |
| c05 arpegio (control) | 33–40 | 0 | 1: arpegio | no | +0,67 | c. 8 SC:V: La♭4 4,6 | **no** |
| c06 escala que sube y cae | 41–48 | 0 | — | aviso: brahms-vals-10 (1×6) | -0,16 | c. 8 SC:V: Mi4 2,2 | sí |
| c07 trino y bordadura (galante) | 49–56 | 0 | — | no | +0,14 | c. 8 SC:V: La♭4 2,0 | sí |
| c08 salto de 4.ª y suspiro largo | 57–64 | 0 | — | no | +0,90 | c. 8 SC:V: La♭4 4,0 | sí |
| c09 entrada en la parte débil | 65–72 | 0 | 1: arpegio | no | +0,69 | c. 8 SC:V: La♭4 4,3 | **no** |
| c10 la célula en disminución, dos veces por compás | 73–80 | 1 | — | aviso: bach-air (1×6), bach-air (1×6) | **+1,04** | c. 8 SC:V: La♭4 5,1 | **no** |
| c11 c01 repetido (control del recorte) | 81–88 | 0 | — | no | +0,37 | c. 8 SC:V: La♭4 1,3 | sí |

## Diagnóstico (no filtra)

| Candidato | Notas | IC medio (z) | IC STM (z) | Picos de IC (compás, pulso, nota) | % 3.as (umbral) | % células: vuelven (umbral) / exactas | Ámbito | Culminación | Dist. estilo | Otros avisos | Anomalías (memorabilidad) |
|---|---:|---|---|---|---:|---:|---|---|---:|---|---|
| c01 | 43 | 3,07 (-0,2) | 3,70 (+0,4) | c1 p2 Fa♯4, c5 p1 La3 | 9 (35) | 63 (21) / 22 | 21 (La♭3–Fa5) | Fa5 c. 7 (84 %) | 0,08 | armonía 2, comentario de compás 1, melodía 1, sensible 1 | notas por pulso 2,84 (p100) |
| c02 | 30 | 3,90 (+1,0) | 4,48 (+1,3) | c2 p2,5 La3, c6 p2 Mi♭5, c8 p2,5 La♭4 | 33 (33) | 50 (16) / 0 | 20 (La♭3–Mi5) | Mi5 c. 7 (81 %) | 0,10 | armonía 1, comentario de compás 1, melodía 2, paralelas 1, ritmo 1 | — |
| c03 | 15 | 3,69 (+0,2) | 4,56 (+1,2) | c5 p1,5 Fa♯4, c7 p1,5 Mi5 | 47 (40) | 38 (0) / 0 | 15 (Do♯4–Mi5) | Mi5 c. 7 (77 %) | 0,33 | armonía 2, comentario de compás 1, melodía 2, paralelas 1, ritmo 1 | contorno global típico (F7) 0,31 (p4) |
| c04 | 42 | 2,41 (-1,7) | 2,57 (-2,1) | c1 p2 Mi4, c5 p1 Fa♯4, c7 p1 Do♯5, c8 p2 La♭4 | 26 (36) | 90 (21) / 52 | 19 (La3–Mi5) | Mi5 c. 7 (84 %) | 0,09 | armonía 3, comentario de compás 1, paralelas 1, ritmo 1, séptima 1 | contorno global típico (F7) 0,11 (p0); grados conjuntos 0,21 (p4); log DF de los m-types (distintividad) -2,65 (p4); notas por pulso 2,77 (p100) |
| c05 | 29 | 3,80 (+0,8) | 4,18 (+0,7) | c3 p2,5 La♭4, c6 p1 Mi♭5 | 48 (35) | 89 (16) / 7 | 18 (La3–Mi♭5) | Mi♭5 c. 6 (65 %) | 0,37 | armonía 2, comentario de compás 1, melodía 2, paralelas 3, ritmo 1, sensible 2, séptima 1 | repetición variada (contorno y ritmo) 0,85 (p97); grados conjuntos 0,17 (p4); entropía de duraciones 0,21 (p0); nPVI de los IOI 2,38 (p1) |
| c06 | 45 | 2,72 (-1,0) | 3,43 (-0,2) | c2 p2,5 La3, c7 p1 La4 | 18 (35) | 77 (21) / 28 | 19 (La♭3–Mi♭5) | Mi♭5 c. 6 (67 %) | 0,09 | armonía 6, comentario de compás 1, melodía 1, paralelas 2, ritmo 1, sensible 1 | ganancia del STM, 2.ª mitad (F6) -0,17 (p4); notas por pulso 2,88 (p100) |
| c07 | 35 | 3,23 (-0,1) | 3,72 (+0,1) | c3 p2,5 La♭4, c6 p1 Mi♭5, c7 p1 Mi5 | 26 (34) | 79 (20) / 33 | 19 (La3–Mi5) | Mi5 c. 7 (77 %) | 0,14 | armonía 2, comentario de compás 1, melodía 2, paralelas 5, ritmo 1, sensible 2 | IC del cierre de frase (F5) 1,80 (p3) |
| c08 | 21 | 3,80 (+0,6) | 4,43 (+0,9) | c3 p1,5 Si4, c4 p2 Mi4 | 24 (36) | 63 (12) / 0 | 13 (Do♯4–Re5) | Re5 c. 5 (55 %) | 0,17 | armonía 5, comentario de compás 1, melodía 1, paralelas 1, ritmo 1, sensible 2, séptima 1 | — |
| c09 | 27 | 3,50 (+0,1) | 4,22 (+0,7) | c2 p2 Mi4, c3 p1,8 Fa♯4, c5 p2,5 Re5 | 42 (36) | 45 (17) / 0 | 20 (La♭3–Mi5) | Mi5 c. 7 (90 %) | 0,31 | armonía 2, comentario de compás 1, melodía 2, paralelas 2, ritmo 1, sensible 1, séptima 1 | — |
| c10 | 44 | 3,48 (+0,8) | 3,97 (+1,0) | c5 p1 La3, c7 p1 La4, c7 p1,5 Fa5 | 18 (35) | 71 (21) / 5 | 21 (La♭3–Fa5) | Fa5 c. 7 (81 %) | 0,04 | armonía 2, comentario de compás 1, melodía 1, paralelas 1, sensible 2 | notas por pulso 2,90 (p100); pendiente entre puntos de giro 11,75 (p96) |
| c11 | 43 | 3,07 (-0,2) | 3,70 (+0,4) | c1 p2 Fa♯4, c5 p1 La3 | 9 (35) | 63 (21) / 22 | 21 (La♭3–Fa5) | Fa5 c. 7 (84 %) | 0,08 | armonía 12, sensible 1 | notas por pulso 2,84 (p100) |

## Diversidad

Distancia total entre candidatos (0 = iguales, 1 = nada en común): media de contorno, ritmo e intervalos. En negrita, los que pasan los filtros.

| | c01 | c02 | c03 | c04 | c05 | c06 | c07 | c08 | c09 | c10 | c11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| c01 | · | 0,42 | 0,52 | 0,32 | 0,54 | 0,35 | 0,39 | 0,49 | 0,43 | 0,21 | 0,00 |
| c02 | 0,42 | · | 0,48 | 0,41 | 0,46 | 0,40 | 0,32 | 0,50 | 0,40 | 0,44 | 0,42 |
| c03 | 0,52 | 0,48 | · | 0,48 | 0,54 | 0,52 | 0,48 | 0,58 | 0,45 | 0,52 | 0,52 |
| c04 | 0,32 | 0,41 | 0,48 | · | 0,54 | 0,33 | 0,39 | 0,54 | 0,42 | 0,34 | 0,32 |
| c05 | 0,54 | 0,46 | 0,54 | 0,54 | · | 0,54 | 0,39 | 0,42 | 0,48 | 0,54 | 0,54 |
| **c06** | 0,35 | 0,40 | 0,52 | 0,33 | 0,54 | · | 0,35 | 0,56 | 0,43 | 0,35 | 0,35 |
| **c07** | 0,39 | 0,32 | 0,48 | 0,39 | 0,39 | 0,35 | · | 0,46 | 0,36 | 0,41 | 0,39 |
| **c08** | 0,49 | 0,50 | 0,58 | 0,54 | 0,42 | 0,56 | 0,46 | · | 0,48 | 0,53 | 0,49 |
| c09 | 0,43 | 0,40 | 0,45 | 0,42 | 0,48 | 0,43 | 0,36 | 0,48 | · | 0,45 | 0,43 |
| c10 | 0,21 | 0,44 | 0,52 | 0,34 | 0,54 | 0,35 | 0,41 | 0,53 | 0,45 | · | 0,21 |
| **c11** | 0,00 | 0,42 | 0,52 | 0,32 | 0,54 | 0,35 | 0,39 | 0,49 | 0,43 | 0,21 | · |

## Finalistas

**c06, c07, c08**: distancia mínima entre ellos 0,35, suma 1,36 (de 4 combinaciones de 4 candidatos válidos).

| Par | Contorno | Ritmo | Intervalos | Total |
|---|---:|---:|---:|---:|
| c06–c07 | 0,12 | 0,26 | 0,68 | 0,35 |
| c06–c08 | 0,27 | 0,63 | 0,77 | 0,56 |
| c07–c08 | 0,24 | 0,44 | 0,68 | 0,46 |

## Detalle por candidato

### c01 repetidas + salto de 6.ª + suspiro (promesa en el c. 7) (c. 1–8)

- **No pasa**: 3 error(es).
- error [longitud] Violín termina antes que el resto: en el compás 8 (las demás partes llegan al 88). Faltan 80.00 compases.
- error [longitud] Piano (m.i.) termina antes que el resto: en el compás 8 (las demás partes llegan al 88). Faltan 80.00 compases.
- error [longitud] La obra tiene 88 compases y el plan pide 8.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 50,0; % notas de ½ pulso 36,4; variedad rítmica (entropía, bits) 0,9
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [armonía] c. 4 (I6, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Re4, Si3); el plan pide Do♯–Mi–La.
- (diagnóstico) aviso [sensible] c. 6 (V65/V, La mayor): sensible duplicada (Re♯3, Re♯5).
- (diagnóstico) aviso [armonía] c. 8 (V, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯5, La4, Re5); el plan pide Mi–La♭–Si.
- (diagnóstico) aviso [melodía] Solo el 28 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c02 puntillo saltarín (c. 9–16)

- **No pasa**: IC STM z +1.30; cadencia que no cierra (c. 8).
- estilo, lo más alejado: % notas de ½ pulso 45,2; % saltos ≥ 4.ª compensados por grado contrario 40,0; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [armonía] c. 8 (V, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯5, Re5); el plan pide Mi–La♭–Si.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 75 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): ¾ + ¼ + ½ + ½ negras (6); ¾ + ¼ + ½ + ½ + ¾ + ¼ + ½ + ½ negras (1); ¾ + ¼ + 1 negras (1).
- (diagnóstico) aviso [melodía] El 32 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 6 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c03 síncopas (c. 17–24)

- **No pasa**: oficio de melodía: arpegio; IC STM z +1.24.
- aviso [arpegio] el 47 % de los intervalos son 3.as: más que el 95 % de los temas de autor a igual longitud (umbral 40 %)
- estilo, lo más alejado: % notas a contratiempo que cruzan el pulso 37,5; % intervalos: 3.ª 46,7; % notas de 1 pulso 62,5
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [armonía] c. 3 (V43, La mayor): falta la 3.ª del acorde (La♭); suena Mi–Re–Si.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): silencio ½ + 1 + ½ negras (5); 1 + 1 negras (2); silencio ½ + 1 + ½ + silencio ½ + 1 + ½ negras (1).
- (diagnóstico) aviso [melodía] El 41 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 0 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [armonía] c. 3 (V43): falta la sensible (La♭): el acorde que pide el plan no suena completo.

### c04 golpeteo de semicorcheas repetidas (c. 25–32)

- **No pasa**: cadencia que no cierra (c. 8).
- estilo, lo más alejado: % intervalos: nota repetida 50,0; % intervalos: 4.ª–6.ª 2,4; % saltos ≥ 4.ª compensados por grado contrario 0,0
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [armonía] c. 3 (V43, La mayor): falta la 3.ª del acorde (La♭); suena Mi–Re–Si.
- (diagnóstico) aviso [séptima] c. 6→7 (V65/V → Cad64): la 7.ª La4 (Violín) va a Do♯5 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ¼ + ¼ + ¼ + ¼ + ½ + ½ negras (5); ¼ + ¼ + ¼ + ¼ + ½ + ½ + ¼ + ¼ + ¼ + ¼ + ½ + ½ negras (1); ¼ + ¼ + ¼ + ¼ + 1 negras (1).
- (diagnóstico) aviso [armonía] c. 2 (V65): falta la 7.ª (Re): el acorde que pide el plan no suena completo.
- (diagnóstico) aviso [armonía] c. 3 (V43): falta la sensible (La♭): el acorde que pide el plan no suena completo.

### c05 arpegio (control) (c. 33–40)

- **No pasa**: oficio de melodía: arpegio.
- aviso [arpegio] el 48 % de los intervalos son 3.as: más que el 95 % de los temas de autor a igual longitud (umbral 35 %)
- estilo, lo más alejado: % notas de ½ pulso 96,7; % intervalos: 3.ª 48,3; % intervalos: 4.ª–6.ª 34,5
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La4/La2 → Sol♯4/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Re5/Re3 → Re♯5/Re♯3 (c. 5→6).
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [sensible] c. 2 (V65, La mayor): sensible duplicada (Sol♯2, Sol♯4).
- (diagnóstico) aviso [armonía] c. 2 (I, La mayor): falta la 3.ª del acorde (Do♯); suena La–Mi.
- (diagnóstico) aviso [sensible] c. 6 (V65/V, La mayor): sensible duplicada (Re♯3, Re♯5).
- (diagnóstico) aviso [séptima] c. 6→7 (V65/V → Cad64): la 7.ª La4 (Violín) va a Do♯5 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 75 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): ½ + ½ + ½ + ½ negras (6); ½ + ½ + ½ + ½ + ½ + ½ + ½ + ½ negras (1); 1 + ½ negras (1).
- (diagnóstico) aviso [melodía] El 48 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 13 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [armonía] c. 2 (V65): falta la 7.ª (Re): el acorde que pide el plan no suena completo.

### c06 escala que sube y cae (c. 41–48)

- **Pasa**.
- copia: brahms-vals-10: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, 1, 2, 2, 1]]
- estilo, lo más alejado: % intervalos: grado conjunto 80,0; % intervalos: 4.ª–6.ª 0,0; % intervalos: nota repetida 2,2
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Si3/Si2 → Do♯4/Do♯3 (c. 3→4).
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [armonía] c. 1 (I, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Re4, Si3); el plan pide Do♯–Mi–La.
- (diagnóstico) aviso [armonía] c. 3 (V43, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯4, La3); el plan pide Re–Mi–La♭–Si.
- (diagnóstico) aviso [armonía] c. 4 (I6, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Fa♯4, Re4); el plan pide Do♯–Mi–La.
- (diagnóstico) aviso [armonía] c. 5 (IV, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Si4, Sol♯4); el plan pide Re–Fa♯–La.
- (diagnóstico) aviso [sensible] c. 6 (V65/V, La mayor): sensible duplicada (Re♯3, Re♯5).
- (diagnóstico) aviso [armonía] c. 7 (Cad64, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Re5, Si4); el plan pide Do♯–Mi–La.
- (diagnóstico) aviso [armonía] c. 8 (V, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Fa♯4, La4); el plan pide Mi–La♭–Si.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 3 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 100 % (umbral 65 %): ¼ + ¼ + ¼ + ¼ + ½ + ½ negras (5); ¼ + ¼ + ¼ + ¼ + 1 negras (2); ¼ + ¼ + ¼ + ¼ + ½ + ½ + ¼ + ¼ + ¼ + ¼ + ½ + ½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 35 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c07 trino y bordadura (galante) (c. 49–56)

- **Pasa**.
- estilo, lo más alejado: % notas de ½ pulso 55,6; % saltos ≥ 4.ª compensados por grado contrario 50,0; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y la voz superior del piano: La3/La2 → Si3/Si2 (c. 2→3).
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La4/La2 → Sol♯4/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La3/La2 → Si3/Si2 (c. 2→3).
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Re5/Re3 → Re♯5/Re♯3 (c. 5→6).
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [sensible] c. 2 (V65, La mayor): sensible duplicada (Sol♯2, Sol♯4).
- (diagnóstico) aviso [armonía] c. 4 (I6, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Fa♯4, Sol♯4); el plan pide Do♯–Mi–La.
- (diagnóstico) aviso [sensible] c. 6 (V65/V, La mayor): sensible duplicada (Re♯3, Re♯5).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ¼ + ¼ + ½ + ½ negras (5); ½ + ¼ + ¼ + ½ + ½ + ½ + ¼ + ¼ + ½ + ½ negras (1); ½ + ¼ + ¼ + 1 negras (1).
- (diagnóstico) aviso [melodía] El 28 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 37 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [armonía] c. 2 (V65): falta la 7.ª (Re): el acorde que pide el plan no suena completo.

### c08 salto de 4.ª y suspiro largo (c. 57–64)

- **Pasa**.
- estilo, lo más alejado: % notas de ½ pulso 81,8; variedad rítmica (entropía, bits) 0,7; % intervalos: 4.ª–6.ª 28,6
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [sensible] c. 2 (V65, La mayor): sensible duplicada (Sol♯2, Sol♯4).
- (diagnóstico) aviso [armonía] c. 3 (V43, La mayor): falta la 3.ª del acorde (La♭); suena Mi–Si.
- (diagnóstico) aviso [armonía] c. 6 (V65/V, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯5, Re5); el plan pide Mi♭–Fa♯–La–Si.
- (diagnóstico) aviso [sensible] c. 2 (V65 → I): la sensible Sol♯4 (Violín) va a Mi4 en vez de subir por semitono.
- (diagnóstico) aviso [séptima] c. 6→7 (V65/V → Cad64): la 7.ª La4 (Violín) va a Mi4 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 38 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ½ + 1 negras (3); ½ + ½ + ½ + ½ negras (2); ½ + ½ + ½ negras (2).
- (diagnóstico) aviso [melodía] Solo el 15 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [armonía] c. 2 (V65): falta la 7.ª (Re): el acorde que pide el plan no suena completo.
- (diagnóstico) aviso [armonía] c. 3 (V43): falta la 7.ª (Re): el acorde que pide el plan no suena completo.
- (diagnóstico) aviso [armonía] c. 3 (V43): falta la sensible (La♭): el acorde que pide el plan no suena completo.

### c09 entrada en la parte débil (c. 65–72)

- **No pasa**: oficio de melodía: arpegio.
- aviso [arpegio] el 42 % de los intervalos son 3.as: más que el 95 % de los temas de autor a igual longitud (umbral 36 %)
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 100,0; % notas de ½ pulso 57,1; % intervalos: 3.ª 42,3
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La3/La2 → Sol♯3/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [sensible] c. 2 (V65, La mayor): sensible duplicada (Sol♯2, Sol♯3).
- (diagnóstico) aviso [séptima] c. 6→7 (V65/V → Cad64): la 7.ª La4 (Violín) va a Do♯5 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 6 ritmos de compás distintos en 8 compases. El más frecuente cubre el 38 % (umbral 35 %) y los tres más frecuentes el 62 % (umbral 65 %): ½ + ½ + silencio ½ + ¼ + ¼ negras (3); silencio ½ + ¼ + ¼ + ½ + ½ + ½ + silencio ½ + ¼ + ¼ + ½ negras (1); ½ + silencio ½ + ¼ + ¼ + ½ negras (1).
- (diagnóstico) aviso [melodía] El 37 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 7 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [armonía] c. 2 (V65): falta la 7.ª (Re): el acorde que pide el plan no suena completo.
- (diagnóstico) aviso [armonía] c. 3 (V43): falta la 7.ª (Re): el acorde que pide el plan no suena completo.

### c10 la célula en disminución, dos veces por compás (c. 73–80)

- **No pasa**: 1 error(es); IC STM z +1.04.
- error [longitud] Piano (m.i.) termina antes que el resto: en el compás 80 (las demás partes llegan al 88). Faltan 8.00 compases.
- copia: bach-air: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2]]
- copia: bach-air: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2]]
- copia: verdi-traviata-valzer: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2]]
- estilo, lo más alejado: % intervalos: 4.ª–6.ª 29,5; variedad rítmica (entropía, bits) 1,0; % notas ≤ ¼ de pulso 71,1
- (diagnóstico) aviso [comentario de compás] 1 línea con notas sin comentario «% c. N».
- (diagnóstico) aviso [paralelas] 8 unísonos seguidos entre la voz superior del piano y el bajo del piano: La2/La2 → Sol♯2/Sol♯2 (c. 1→2).
- (diagnóstico) aviso [armonía] c. 4 (I6, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Re4, Si3); el plan pide Do♯–Mi–La.
- (diagnóstico) aviso [sensible] c. 6 (V65/V, La mayor): sensible duplicada (Re♯3, Re♯5).
- (diagnóstico) aviso [sensible] c. 6→7 (V65/V → Cad64): la sensible Re♯4 (Violín) va a La4 en vez de subir por semitono.
- (diagnóstico) aviso [melodía] Solo el 17 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [armonía] c. 3 (V43): falta la 7.ª (Re): el acorde que pide el plan no suena completo.

### c11 c01 repetido (control del recorte) (c. 81–88)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 50,0; % notas de ½ pulso 36,4; variedad rítmica (entropía, bits) 0,9
- (diagnóstico) aviso [armonía] c. 1 (I, La mayor): falta la 3.ª del acorde (Do♯); suena Fa♯–La–Mi.
- (diagnóstico) aviso [armonía] c. 2 (V65, La mayor): el bajo da Mi4 y el plan pide La♭.
- (diagnóstico) aviso [armonía] c. 2 (V65, La mayor): falta la 3.ª del acorde (La♭); suena Do♯–Mi–Re–Si.
- (diagnóstico) aviso [armonía] c. 2 (I, La mayor): el bajo da Do♯4 y el plan pide La.
- (diagnóstico) aviso [armonía] c. 3 (V43, La mayor): el bajo da Sol♯3 y el plan pide Si.
- (diagnóstico) aviso [armonía] c. 4 (I6, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Re4, Si3); el plan pide Do♯–Mi–La.
- (diagnóstico) aviso [armonía] c. 5 (IV, La mayor): el bajo da La3 y el plan pide Re.
- (diagnóstico) aviso [armonía] c. 6 (V65/V, La mayor): el bajo da Fa♯4 y el plan pide Mi♭.
- (diagnóstico) aviso [armonía] c. 7 (Cad64, La mayor): el bajo da La4 y el plan pide Mi.
- (diagnóstico) aviso [armonía] c. 8 (V, La mayor): el bajo da Re5 y el plan pide Mi.
- (diagnóstico) aviso [armonía] c. 8 (V, La mayor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯5, La4, Re5); el plan pide Mi–La♭–Si.
- (diagnóstico) aviso [sensible] c. 3→4 (V43 → I6): la sensible Sol♯3 (Violín) va a Do♯4 en vez de subir por semitono.
- (diagnóstico) aviso [armonía] c. 2 (V65): falta la sensible (La♭): el acorde que pide el plan no suena completo.
