# Cuaderno de bocetos: `obras/2026-12-14-tarantela-en-mi/bocetos.ly`

Generado por `python -m herramientas.cuaderno` (ver su docstring). Ninguna medida de esta página predice el enganche: los filtros quitan lo que está mal hecho y la diversidad elige 3 candidatos distintos; **el enganche lo decide el oyente**.

- Plan: `obras/2026-12-14-tarantela-en-mi/plan.toml`; armonía: c. 5–12 del plan.
- Copia: frente a 69 modelos. Estilo: medidas de melodía frente a `dvorak-lirico`.
- IC alto (pico): ≥ 5,34 bits (percentil 90 del corpus). z: frente al corpus a igual número de notas.
- Oficio de melodía (filtro): 3.as por encima del percentil 95 y células que vuelven por debajo del percentil 5 de los temas de autor (`repertorio/temas/`) con el mismo número de notas, y la escalera del analizador. Los avisos [melodía] del analizador, calibrados con obras enteras (≤ 25 % de 3.as, ≥ 40 % de células, culminante único), quedan como diagnóstico.

## Filtros duros

| Candidato | Compases | Errores | Avisos de melodía | Copia | IC STM z (≤ +1) | Cadencias (nota, IC) | Pasa |
|---|---|---:|---|---|---:|---|:-:|
| c01 salto de 4.ª y notas repetidas | 1–8 | 0 | — | aviso: bach-brandenburgo1-adagio (1×6), handel-cara-sposa (1×6) | **+1,03** | c. 8 SC:V: Si5 7,7 **abierta** | **no** |
| c02 síncopa | 9–16 | 0 | — | **sí**: bach-air (1×6), bach-brandenburgo1-adagio (1×6) | +0,08 | c. 8 SC:V: Fa♯5 4,3 | **no** |
| c03 hemiolia en la cabeza (5–♭6–5) | 17–24 | 0 | — | **sí**: vivaldi-rv356-largo (1×6), vivaldi-rv356-nachez (1×6) | -0,08 | c. 8 SC:V: Si5 4,0 | **no** |
| c04 golpeteo de notas repetidas | 25–32 | 0 | — | aviso: mozart-k545-i (1×6) | +0,71 | c. 8 SC:V: Mi♭6 3,9 | sí |
| c05 negra-corchea con salto de 6.ª | 33–40 | 0 | — | no | +0,54 | c. 8 SC:V: Fa♯6 4,6 | sí |
| c06 entrada a contratiempo (silencio en la parte fuerte) | 41–48 | 0 | — | aviso: handel-cara-sposa (1×6) | +0,87 | c. 8 SC:V: Mi♭5 2,6 | sí |
| c07 cuerda Sol, grave | 49–56 | 0 | — | **sí**: mozart-k545-i (2×6) | +0,91 | c. 8 SC:V: Si4 3,1 | **no** |
| c08 llamada: notas repetidas y caída de 6.ª | 57–64 | 0 | — | aviso: mozart-k545-i (1×6) | **+1,29** | c. 8 SC:V: Mi♭6 4,0 | **no** |
| c09 suspiro (apoyatura en parte fuerte) | 65–72 | 0 | — | aviso: mozart-k545-i (1×6) | **+1,17** | c. 8 SC:V: Mi♭6 3,3 | **no** |
| c10 bordadura de semitono y caída de 5.ª | 73–80 | 0 | — | **sí**: bach-brandenburgo1-adagio (1×6), handel-cara-sposa (3×6) | +0,25 | c. 8 SC:V: Si5 7,4 **abierta** | **no** |
| c11 hemiolia y bordadura en disminución | 81–88 | 0 | — | no | +0,29 | c. 8 SC:V: Si5 0,7 | sí |
| c12 hemiolia que se comprime a negra-corchea | 89–96 | 0 | — | no | **+1,04** | c. 8 SC:V: Si5 1,1 | **no** |

## Diagnóstico (no filtra)

| Candidato | Notas | IC medio (z) | IC STM (z) | Picos de IC (compás, pulso, nota) | % 3.as (umbral) | % células: vuelven (umbral) / exactas | Ámbito | Culminación | Dist. estilo | Otros avisos | Anomalías (memorabilidad) |
|---|---:|---|---|---|---:|---:|---|---|---:|---|---|
| c01 | 40 | 3,36 (+0,4) | 4,03 (+1,0) | c2 p2,3 Si4, c4 p1,3 Sol5, c4 p2,3 Si4, c6 p1,3 La5, c8 p1 Si5 | 10 (36) | 84 (21) / 21 | 16 (Sol4–Si5) | Si5 c. 8 (89 %) | 0,03 | melodía 1, paralelas 1, ritmo 1, sensible 2 | entropía de duraciones 0,44 (p2); nPVI de los IOI 6,84 (p3); notas por pulso 2,62 (p96) |
| c02 | 35 | 2,79 (-1,1) | 3,70 (+0,1) | c4 p2 Si4, c5 p1,3 Si5 | 14 (34) | 76 (20) / 27 | 13 (Si4–Do6) | Do6 c. 6 (66 %) | 0,02 | armonía 1, melodía 1, paralelas 1, ritmo 1, sensible 1 | — |
| c03 | 36 | 2,87 (-0,8) | 3,62 (-0,1) | c2 p2 Mi♭5, c3 p1 Fa♯5, c4 p2 Si5 | 6 (35) | 79 (20) / 35 | 13 (Mi♭5–Mi6) | Mi6 c. 5 (58 %) | 0,17 | armonía 1, paralelas 1, ritmo 1 | grados conjuntos 0,83 (p96); nPVI de los IOI 5,71 (p2) |
| c04 | 41 | 3,32 (+0,3) | 3,87 (+0,7) | c1 p2,3 Fa♯5, c2 p2,3 La5, c4 p1,7 Si5, c4 p2 Mi6, c5 p2,3 Si5, c6 p1 Do6, c6 p2,7 Mi5, c7 p1,3 Si5 | 20 (36) | 74 (20) / 23 | 12 (Mi5–Mi6) | Mi6 c. 4 (45 %) ×2 | 0,18 | apoyatura 1, melodía 2, paralelas 1, ritmo 1, sensible 3 | entropía de duraciones 0,44 (p2); nPVI de los IOI 7,50 (p4); notas por pulso 2,68 (p100) |
| c05 | 31 | 3,73 (+0,7) | 4,08 (+0,5) | c1 p2 Do6, c3 p2 Mi♭6, c5 p1 La♭5 | 23 (32) | 76 (16) / 34 | 15 (Mi♭5–Fa♯6) | Fa♯6 c. 8 (89 %) | 0,16 | melodía 1, paralelas 1, ritmo 1, sensible 3, séptima 1 | — |
| c06 | 30 | 3,63 (+0,5) | 4,27 (+0,9) | c2 p1,3 Fa♯4, c5 p1,3 La♭4, c5 p1,7 Re5, c6 p1,3 La4 | 20 (33) | 64 (16) / 0 | 15 (Fa♯4–La5) | La5 c. 3 (30 %) | 0,03 | apoyatura 1, armonía 1, melodía 1, ritmo 1, sensible 3, séptima 1 | — |
| c07 | 35 | 3,60 (+0,7) | 4,08 (+0,9) | c3 p1 Mi♭4, c5 p1,3 La♭4, c6 p1,3 Mi5, c6 p1,7 La4 | 31 (34) | 55 (20) / 12 | 17 (Si3–Mi5) | Mi5 c. 6 (66 %) | 0,02 | melodía 2, paralelas 1, ritmo 1, sensible 4 | — |
| c08 | 35 | 3,60 (+0,7) | 4,26 (+1,3) | c1 p2 Sol5, c2 p1 Fa♯6, c6 p2 Mi5, c7 p1 Do♯6 | 23 (34) | 70 (20) / 9 | 14 (Mi5–Fa♯6) | Fa♯6 c. 2 (13 %) | 0,02 | apoyatura 1, melodía 1, paralelas 2, ritmo 1, sensible 3 | ganancia del STM, 2.ª mitad (F6) -0,16 (p4) |
| c09 | 29 | 3,76 (+0,7) | 4,43 (+1,2) | c2 p2,3 La4, c4 p1 Sol5, c6 p2,7 Mi5 | 23 (32) | 79 (16) / 0 | 23 (Fa♯4–Fa6) | Fa6 c. 5 (51 %) | 0,08 | apoyatura 3, melodía 1, paralelas 1, ritmo 1, sensible 3 | pendiente entre puntos de giro 13,19 (p96) |
| c10 | 35 | 3,32 (+0,1) | 3,78 (+0,2) | c1 p2 Mi5, c2 p2 Mi♭5, c6 p2 Mi5, c8 p1 Si5 | 14 (34) | 85 (20) / 39 | 17 (Si4–Mi6) | Mi6 c. 5 (53 %) | 0,20 | melodía 1, ritmo 1, sensible 1 | — |
| c11 | 36 | 3,26 (-0,0) | 3,79 (+0,3) | c2 p2 Fa♯5, c4 p2 Si4, c5 p1 La♭5, c5 p2 Re6, c7 p2 Si♭5 | 19 (35) | 91 (20) / 41 | 21 (Sol4–Mi6) | Mi6 c. 5 (62 %) | 0,12 | armonía 1, paralelas 2, ritmo 1, sensible 1, séptima 1 | IC del cierre de frase (F5) 1,69 (p3); nPVI de los IOI 5,71 (p2) |
| c12 | 32 | 3,33 (-0,1) | 4,27 (+1,0) | c2 p1,3 Mi♭6, c4 p2 Si5 | 22 (34) | 73 (15) / 7 | 13 (Mi♭5–Mi6) | Mi6 c. 5 (58 %) ×2 | 0,14 | armonía 1, melodía 1, ritmo 1, sensible 1, séptima 1 | — |

## Diversidad

Distancia total entre candidatos (0 = iguales, 1 = nada en común): media de contorno, ritmo e intervalos. En negrita, los que pasan los filtros.

| | c01 | c02 | c03 | c04 | c05 | c06 | c07 | c08 | c09 | c10 | c11 | c12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| c01 | · | 0,33 | 0,42 | 0,39 | 0,36 | 0,42 | 0,35 | 0,43 | 0,41 | 0,44 | 0,35 | 0,47 |
| c02 | 0,33 | · | 0,35 | 0,45 | 0,41 | 0,43 | 0,30 | 0,48 | 0,37 | 0,45 | 0,34 | 0,40 |
| c03 | 0,42 | 0,35 | · | 0,43 | 0,42 | 0,49 | 0,41 | 0,47 | 0,43 | 0,37 | 0,28 | 0,27 |
| **c04** | 0,39 | 0,45 | 0,43 | · | 0,43 | 0,52 | 0,45 | 0,36 | 0,35 | 0,38 | 0,50 | 0,50 |
| **c05** | 0,36 | 0,41 | 0,42 | 0,43 | · | 0,47 | 0,33 | 0,49 | 0,41 | 0,51 | 0,39 | 0,42 |
| **c06** | 0,42 | 0,43 | 0,49 | 0,52 | 0,47 | · | 0,42 | 0,58 | 0,55 | 0,51 | 0,49 | 0,54 |
| c07 | 0,35 | 0,30 | 0,41 | 0,45 | 0,33 | 0,42 | · | 0,45 | 0,45 | 0,44 | 0,34 | 0,41 |
| c08 | 0,43 | 0,48 | 0,47 | 0,36 | 0,49 | 0,58 | 0,45 | · | 0,43 | 0,35 | 0,43 | 0,47 |
| c09 | 0,41 | 0,37 | 0,43 | 0,35 | 0,41 | 0,55 | 0,45 | 0,43 | · | 0,45 | 0,44 | 0,48 |
| c10 | 0,44 | 0,45 | 0,37 | 0,38 | 0,51 | 0,51 | 0,44 | 0,35 | 0,45 | · | 0,45 | 0,40 |
| **c11** | 0,35 | 0,34 | 0,28 | 0,50 | 0,39 | 0,49 | 0,34 | 0,43 | 0,44 | 0,45 | · | 0,28 |
| c12 | 0,47 | 0,40 | 0,27 | 0,50 | 0,42 | 0,54 | 0,41 | 0,47 | 0,48 | 0,40 | 0,28 | · |

## Finalistas

**c11, c04, c06**: distancia mínima entre ellos 0,49, suma 1,50 (de 4 combinaciones de 4 candidatos válidos).

| Par | Contorno | Ritmo | Intervalos | Total |
|---|---:|---:|---:|---:|
| c11–c04 | 0,63 | 0,17 | 0,70 | 0,50 |
| c11–c06 | 0,55 | 0,23 | 0,68 | 0,49 |
| c04–c06 | 0,59 | 0,22 | 0,74 | 0,52 |

## Detalle por candidato

### c01 salto de 4.ª y notas repetidas (c. 1–8)

- **No pasa**: IC STM z +1.03; cadencia que no cierra (c. 8).
- copia: bach-brandenburgo1-adagio: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, -2, -1, 1, 2]]
- copia: handel-cara-sposa: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, -2, -1, 1, 2]]
- copia: vivaldi-rv356-largo: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, -2, -1, 1, 2]]
- copia: vivaldi-rv356-nachez: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, -2, -1, 1, 2]]
- estilo, lo más alejado: variedad rítmica (entropía, bits) 0,4
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y la voz superior del piano: Mi5/Mi4 → Sol5/Sol4 (c. 6→7).
- (diagnóstico) aviso [sensible] c. 5 (V65/iv, Mi menor): sensible duplicada (Sol♯2, Sol♯4).
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯5).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ½ + ½ + ½ + ½ + ½ negras (5); ½ + ½ + ½ + 1 + ½ + ½ + ½ negras (1); ½ + ½ + ½ + 1 + ½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 20 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c02 síncopa (c. 9–16)

- **No pasa**: copia de vivaldi-rv356-largo, vivaldi-rv356-nachez, vivaldi-rv549-largo.
- copia: bach-air: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, -2, 2, 1]]
- copia: bach-brandenburgo1-adagio: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2]]
- copia: handel-cara-sposa: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, -2, 2, 1]]
- copia: vivaldi-rv356-largo: 2 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2], [-2, -1, -2, 2, 1]]
- copia: vivaldi-rv356-nachez: 2 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2], [-2, -1, -2, 2, 1]]
- copia: vivaldi-rv549-largo: 2 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2], [-2, -1, -2, 2, 1]]
- copia: bach-air: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, -2, 2, 1]]
- copia: haydn-himno-emperador: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, -2, 2]]
- copia: mozart-k545-ii: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, 1, -1, -2]]
- estilo, lo más alejado: variedad rítmica (entropía, bits) 0,9; % saltos ≥ 4.ª compensados por grado contrario 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Mi5/Mi2 → Si4/Si1 (c. 4).
- (diagnóstico) aviso [sensible] c. 2 (V65, Mi menor): sensible duplicada (Re♯2, Re♯5).
- (diagnóstico) aviso [armonía] c. 7 (V, Mi menor): en el 1.er tiempo suenan notas ajenas al acorde (La5, Sol5); el plan pide Mi♭–Fa♯–Si.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 75 % (umbral 65 %): ½ + 1 + ½ + ½ + ½ negras (4); ½ + 1 + ½ + ½ + ½ + ½ + ½ negras (1); ½ + ½ + ½ + 1½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 25 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c03 hemiolia en la cabeza (5–♭6–5) (c. 17–24)

- **No pasa**: copia de vivaldi-rv549-largo, mozart-k545-i.
- copia: vivaldi-rv356-largo: 1 célula(s) de 6 notas y 0 de 9; intervalos [[2, -2, -1, 1, 2]]
- copia: vivaldi-rv356-nachez: 1 célula(s) de 6 notas y 0 de 9; intervalos [[2, -2, -1, 1, 2]]
- copia: vivaldi-invierno-largo: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, -2, -2, 2]]
- copia: vivaldi-rv519-largo: 1 célula(s) de 6 notas y 0 de 9; intervalos [[2, -2, -2, -1, 1]]
- copia: vivaldi-rv549-largo: 3 célula(s) de 6 notas y 0 de 9; intervalos [[2, -2, -1, -2, -2], [-2, -1, -2, -2, 2], [2, -2, -1, 1, 2]]
- copia: berceuse-faure: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, -2, -2, 2]]
- copia: mozart-k545-i: 2 célula(s) de 6 notas y 0 de 9; intervalos [[2, -2, -1, -2, -2], [-2, -1, 1, 2, 2]]
- copia: pachelbel-canon: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, -2, -2, 2]]
- copia: mozart-k545-iii: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, -3, 1, 2]]
- copia: schubert-im-fruhling: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -2, -1, 1, 0]]
- estilo, lo más alejado: % notas a contratiempo que cruzan el pulso 5,4; % intervalos: grado conjunto 83,3; variedad rítmica (entropía, bits) 0,8
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y la voz superior del piano: Sol5/Sol4 → Fa♯5/Fa♯4 (c. 7).
- (diagnóstico) aviso [armonía] c. 7 (V, Mi menor): en el 1.er tiempo suenan notas ajenas al acorde (La5, Sol5); el plan pide Mi♭–Fa♯–Si.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ½ + ½ + ½ + ½ + ½ negras (5); 1 + 1 + 1 + ½ + ½ negras (1); 1 + 1 + 1 negras (1).

### c04 golpeteo de notas repetidas (c. 25–32)

- **Pasa**.
- copia: mozart-k545-i: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, 1, 2, 2]]
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 66,7; variedad rítmica (entropía, bits) 0,4; % intervalos: nota repetida 39,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La♯5/La♯2 → Si5/Si2 (c. 7).
- (diagnóstico) aviso [sensible] c. 7 (viio7/V, Mi menor): sensible duplicada (La♯2, La♯5).
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯6).
- (diagnóstico) aviso [apoyatura] c. 8 (V, Mi menor): la apoyatura Mi6 (Violín) suena a la vez que su nota de resolución (Re♯4) en otra voz.
- (diagnóstico) aviso [sensible] c. 5→6 (V65/iv → iv): la sensible Sol♯5 (Violín) va a Do6 en vez de subir por semitono.
- (diagnóstico) aviso [melodía] Violín: la nota más aguda (Mi6) aparece en 2 lugares (c. 4, 8): el culminante no es único.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ½ + ½ + ½ + ½ + ½ negras (5); ½ + ½ + ½ + ½ + ½ + ½ + ½ + ½ negras (1); ½ + ½ + ½ + 1½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 27 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c05 negra-corchea con salto de 6.ª (c. 33–40)

- **Pasa**.
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 80,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La♯5/La♯2 → Si5/Si2 (c. 7).
- (diagnóstico) aviso [sensible] c. 5 (V65/iv, Mi menor): sensible duplicada (Sol♯2, Sol♯5).
- (diagnóstico) aviso [sensible] c. 7 (viio7/V, Mi menor): sensible duplicada (La♯2, La♯5).
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯6).
- (diagnóstico) aviso [séptima] c. 5→6 (V65/iv → iv): la 7.ª Re6 (Violín) va a La5 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 6 ritmos de compás distintos en 8 compases. El más frecuente cubre el 38 % (umbral 35 %) y los tres más frecuentes el 62 % (umbral 65 %): 1 + ½ + 1 + ½ negras (3); 1 + ½ + 1 + ½ + ½ + ½ negras (1); ½ + ½ + ½ + 1 + ½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 31 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c06 entrada a contratiempo (silencio en la parte fuerte) (c. 41–48)

- **Pasa**.
- copia: handel-cara-sposa: 1 célula(s) de 6 notas y 0 de 9; intervalos [[3, -1, -2, -1, -2]]
- estilo, lo más alejado: % intervalos: nota repetida 0,0; % saltos ≥ 4.ª compensados por grado contrario 0,0; variedad rítmica (entropía, bits) 1,0
- (diagnóstico) aviso [sensible] c. 5 (V65/iv, Mi menor): sensible duplicada (Sol♯2, Sol♯4).
- (diagnóstico) aviso [armonía] c. 7 (V, Mi menor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯5, Mi5); el plan pide Mi♭–Fa♯–Si.
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯5).
- (diagnóstico) aviso [apoyatura] c. 7 (V, Mi menor): la apoyatura Mi5 (Violín) suena a la vez que su nota de resolución (Re♯4) en otra voz.
- (diagnóstico) aviso [sensible] c. 8 (V, Mi menor): sensible duplicada (Re♯4, Re♯5).
- (diagnóstico) aviso [séptima] c. 5→6 (V65/iv → iv): la 7.ª Re5 (Violín) va a La4 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 75 % (umbral 65 %): silencio ½ + ½ + ½ + 1 + ½ negras (4); silencio ½ + ½ + ½ + 1 + ½ + silencio ½ + ½ negras (1); ½ + ½ + ½ + 1½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 0 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c07 cuerda Sol, grave (c. 49–56)

- **No pasa**: copia de mozart-k545-i.
- copia: mozart-k545-i: 2 célula(s) de 6 notas y 0 de 9; intervalos [[-1, 1, 2, 2, -2], [1, 2, 2, -2, -2]]
- estilo, lo más alejado: variedad rítmica (entropía, bits) 0,9; % intervalos: 3.ª 31,4; % saltos ≥ 4.ª compensados por grado contrario 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Mi4/Mi2 → Si3/Si1 (c. 4).
- (diagnóstico) aviso [sensible] c. 3 (V7, Mi menor): sensible duplicada (Re♯4).
- (diagnóstico) aviso [sensible] c. 5 (V65/iv, Mi menor): sensible duplicada (Sol♯2, Sol♯4).
- (diagnóstico) aviso [sensible] c. 7 (viio7/V, Mi menor): sensible duplicada (La♯2, La♯4).
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯5).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 75 % (umbral 65 %): ½ + ½ + ½ + 1 + ½ negras (4); ½ + ½ + ½ + 1 + ½ + ½ + ½ negras (1); ½ + ½ + ½ + 1½ negras (1).
- (diagnóstico) aviso [melodía] El 29 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 11 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c08 llamada: notas repetidas y caída de 6.ª (c. 57–64)

- **No pasa**: IC STM z +1.29.
- copia: mozart-k545-i: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, 1, 2, 2]]
- estilo, lo más alejado: variedad rítmica (entropía, bits) 0,8; % saltos ≥ 4.ª compensados por grado contrario 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La5/La2 → Mi5/Mi2 (c. 6).
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La♯5/La♯2 → Si5/Si2 (c. 7).
- (diagnóstico) aviso [sensible] c. 3 (V7, Mi menor): sensible duplicada (Re♯4, Re♯6).
- (diagnóstico) aviso [sensible] c. 7 (viio7/V, Mi menor): sensible duplicada (La♯2, La♯5).
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯6).
- (diagnóstico) aviso [apoyatura] c. 8 (V, Mi menor): la apoyatura Mi6 (Violín) suena a la vez que su nota de resolución (Re♯4) en otra voz.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 38 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ½ + ½ + 1½ negras (3); ½ + ½ + ½ + ½ + ½ + ½ negras (3); ½ + ½ + ½ + 1½ + ½ + ½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 14 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c09 suspiro (apoyatura en parte fuerte) (c. 65–72)

- **No pasa**: IC STM z +1.17.
- copia: mozart-k545-i: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-2, -1, 1, 2, 2]]
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 50,0; variedad rítmica (entropía, bits) 0,9; % intervalos: nota repetida 3,2
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: La♯5/La♯2 → Si5/Si2 (c. 7).
- (diagnóstico) aviso [apoyatura] c. 5 (V65/iv, Mi menor): la apoyatura Fa6 (Violín) suena a la vez que su nota de resolución (Mi4) en otra voz.
- (diagnóstico) aviso [apoyatura] c. 6 (iv, Mi menor): la apoyatura Re6 (Violín) suena a la vez que su nota de resolución (Do4) en otra voz.
- (diagnóstico) aviso [sensible] c. 7 (viio7/V, Mi menor): sensible duplicada (La♯2, La♯5).
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯6).
- (diagnóstico) aviso [apoyatura] c. 8 (V, Mi menor): la apoyatura Mi6 (Violín) suena a la vez que su nota de resolución (Re♯4) en otra voz.
- (diagnóstico) aviso [sensible] c. 3→4 (V7 → i): la sensible Re♯5 (Violín) va a Sol5 en vez de subir por semitono.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 75 % (umbral 65 %): 1½ + ½ + ½ + ½ negras (4); 1½ + ½ + ½ + ½ + 1 negras (1); ½ + ½ + ½ + 1½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 0 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c10 bordadura de semitono y caída de 5.ª (c. 73–80)

- **No pasa**: copia de handel-cara-sposa; cadencia que no cierra (c. 8).
- copia: bach-brandenburgo1-adagio: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, -2, -1, 1, 2]]
- copia: handel-cara-sposa: 3 célula(s) de 6 notas y 0 de 9; intervalos [[2, 1, -1, -2, -1], [1, -1, -2, -1, 1], [-1, -2, -1, 1, 2]]
- copia: vivaldi-rv356-largo: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, -2, -1, 1, 2]]
- copia: vivaldi-rv356-nachez: 1 célula(s) de 6 notas y 0 de 9; intervalos [[-1, -2, -1, 1, 2]]
- copia: mozart-k545-ii: 1 célula(s) de 6 notas y 0 de 9; intervalos [[1, -1, -2, -1, 1]]
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 80,0; % intervalos: nota repetida 0,0; % intervalos: grado conjunto 68,6
- (diagnóstico) aviso [sensible] c. 7 (V, Mi menor): sensible duplicada (Re♯4, Re♯5).
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 8 compases. El más frecuente cubre el 50 % (umbral 35 %) y los tres más frecuentes el 75 % (umbral 65 %): ½ + ½ + ½ + 1 + ½ negras (4); ½ + ½ + ½ + 1 + ½ + ½ + ½ negras (1); ½ + ½ + ½ + 1½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 36 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.

### c11 hemiolia y bordadura en disminución (c. 81–88)

- **Pasa**.
- estilo, lo más alejado: % notas a contratiempo que cruzan el pulso 5,4; % intervalos: grado conjunto 69,4; variedad rítmica (entropía, bits) 0,8
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Mi5/Mi2 → Si4/Si1 (c. 4).
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violín y el bajo del piano: Si4/Si1 → Sol♯5/Sol♯2 (c. 4→5).
- (diagnóstico) aviso [sensible] c. 5 (V65/iv, Mi menor): sensible duplicada (Sol♯2, Sol♯5).
- (diagnóstico) aviso [armonía] c. 7 (V, Mi menor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯6, La♯5); el plan pide Mi♭–Fa♯–Si.
- (diagnóstico) aviso [séptima] c. 7 (viio7/V → V): la 7.ª Sol5 (Violín) va a La♯5 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 4 ritmos de compás distintos en 8 compases. El más frecuente cubre el 62 % (umbral 35 %) y los tres más frecuentes el 88 % (umbral 65 %): ½ + ½ + ½ + ½ + ½ + ½ negras (5); 1 + 1 + 1 + ½ + ½ negras (1); 1 + 1 + 1 negras (1).

### c12 hemiolia que se comprime a negra-corchea (c. 89–96)

- **No pasa**: IC STM z +1.04.
- estilo, lo más alejado: % notas a contratiempo que cruzan el pulso 6,1; % intervalos: nota repetida 0,0; % saltos ≥ 4.ª compensados por grado contrario 0,0
- (diagnóstico) aviso [sensible] c. 2 (V65, Mi menor): sensible duplicada (Re♯2, Re♯6).
- (diagnóstico) aviso [armonía] c. 7 (V, Mi menor): en el 1.er tiempo suenan notas ajenas al acorde (Do♯6, La♯5); el plan pide Mi♭–Fa♯–Si.
- (diagnóstico) aviso [séptima] c. 7 (viio7/V → V): la 7.ª Sol5 (Violín) va a La♯5 en vez de bajar por grado.
- (diagnóstico) aviso [ritmo] Poca variedad rítmica en la melodía: 5 ritmos de compás distintos en 8 compases. El más frecuente cubre el 38 % (umbral 35 %) y los tres más frecuentes el 75 % (umbral 65 %): ½ + ½ + ½ + ½ + ½ + ½ negras (3); 1 + ½ + 1 + ½ negras (2); 1 + 1 + 1 + ½ + ½ negras (1).
- (diagnóstico) aviso [melodía] Solo el 6 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
