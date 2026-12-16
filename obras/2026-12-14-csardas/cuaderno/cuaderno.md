# Cuaderno de bocetos: `obras/2026-12-14-csardas/bocetos.ly`

Generado por `python -m herramientas.cuaderno` (ver su docstring). Ninguna medida de esta página predice el enganche: los filtros quitan lo que está mal hecho y la diversidad elige 3 candidatos distintos; **el enganche lo decide el oyente**.

- Plan: `obras/2026-12-14-csardas/plan.toml`; armonía: armonía explícita.
- Copia: frente a 69 modelos. Estilo: medidas de melodía frente a `dvorak-lirico`.
- IC alto (pico): ≥ 5,34 bits (percentil 90 del corpus). z: frente al corpus a igual número de notas.
- Oficio de melodía (filtro): 3.as por encima del percentil 95 y células que vuelven por debajo del percentil 5 de los temas de autor (`repertorio/temas/`) con el mismo número de notas, y la escalera del analizador. Los avisos [melodía] del analizador, calibrados con obras enteras (≤ 25 % de 3.as, ≥ 40 % de células, culminante único), quedan como diagnóstico.

## Filtros duros

| Candidato | Compases | Errores | Avisos de melodía | Copia | IC STM z (≤ +1) | Cadencias (nota, IC) | Pasa |
|---|---|---:|---|---|---:|---|:-:|
| c01 lombardo + notas largas + giro; X' a la 4.ª | 1–4 | 0 | — | no | -1,67 | — | sí |
| c02 puntillo kuruc, sin lombardo | 5–8 | 0 | — | no | -0,71 | — | sí |
| c03 parlando: notas repetidas | 9–12 | 0 | — | no | -1,44 | — | sí |
| c04 saltos románticos | 13–16 | 0 | 1: células | no | +0,81 | — | **no** |
| c05 arpegio (control) | 17–20 | 0 | 1: arpegio | no | +0,00 | — | **no** |
| c06 lamento que baja, sin la célula | 21–24 | 0 | — | no | -0,70 | — | sí |
| c07 tresillos fluidos | 25–28 | 0 | — | no | +0,15 | — | sí |
| c08 adornado: notas de adorno, trino, grupetos | 29–32 | 0 | — | no | -0,97 | — | sí |
| c09 a contratiempo | 33–36 | 0 | — | no | -0,30 | — | sí |
| c10 de la cuerda Do a la Sol (X' grave) | 37–40 | 0 | — | no | -0,32 | — | sí |

## Diagnóstico (no filtra)

| Candidato | Notas | IC medio (z) | IC STM (z) | Picos de IC (compás, pulso, nota) | % 3.as (umbral) | % células: vuelven (umbral) / exactas | Ámbito | Culminación | Dist. estilo | Otros avisos | Anomalías (memorabilidad) |
|---|---:|---|---|---|---:|---:|---|---|---:|---|---|
| c01 | 19 | 2,59 (-2,3) | 3,27 (-1,7) | — | 11 (36) | 57 (4) / 57 | 12 (Sol2–Sol3) | Sol3 c. 3 (56 %) | 0,17 | apoyatura 1, armonía 1, paralelas 2 | contorno global típico (F7) 0,76 (p98); grados conjuntos 0,89 (p96); IC del cierre de frase (F5) 1,24 (p0); entropía de intervalos 2,04 (p2); entropía de duraciones 2,44 (p98); nPVI de los IOI 92,75 (p100) |
| c02 | 21 | 2,78 (-1,6) | 3,65 (-0,7) | c3 p4,8 Do3 | 14 (36) | 53 (12) / 47 | 12 (Sol2–Sol3) | Sol3 c. 3 (56 %) | 0,11 | apoyatura 2, armonía 1, duplicación 1, paralelas 2 | grados conjuntos 0,86 (p96); sorpresa positiva (F4) 1,00 (p100); IC del cierre de frase (F5) 1,67 (p0); nPVI de los IOI 93,29 (p100) |
| c03 | 25 | 2,76 (-1,4) | 3,13 (-1,4) | c1 p4 Si♭2 | 20 (38) | 70 (16) / 70 | 12 (Sol2–Sol3) | Sol3 c. 3 (50 %) ×3 | 0,16 | apoyatura 1, armonía 1, paralelas 1 | IC del cierre de frase (F5) 1,92 (p0) |
| c04 | 22 | 3,88 (+0,8) | 4,37 (+0,8) | c3 p1 Do4, c4 p1 Si♭2 | 19 (37) | 0 (14) / 0 | 17 (Sol2–Do4) | Do4 c. 3 (50 %) | 0,05 | apoyatura 1, armonía 1, melodía 1, paralelas 2 | — |
| c05 | 23 | 3,43 (-0,1) | 3,96 (+0,0) | — | 59 (35) | 78 (13) / 11 | 15 (Sol2–Si♭3) | Si♭3 c. 2 (31 %) ×2 | 0,34 | apoyatura 1, armonía 1, melodía 2, paralelas 2, registro relativo 1 | grados conjuntos 0,18 (p4) |
| c06 | 20 | 2,42 (-2,4) | 3,68 (-0,7) | — | 5 (38) | 60 (12) / 40 | 19 (Sol2–Re4) | Re4 c. 1 (0 %) | 0,12 | apoyatura 1, armonía 1, paralelas 2 | contorno global típico (F7) 0,11 (p2); IC del cierre de frase (F5) 1,76 (p4) |
| c07 | 24 | 3,08 (-0,8) | 3,99 (+0,1) | — | 13 (35) | 58 (13) / 32 | 12 (Sol2–Sol3) | Sol3 c. 3 (54 %) | 0,20 | apoyatura 1, armonía 1, melodía 1, paralelas 2 | — |
| c08 | 18 | 2,89 (-1,7) | 3,64 (-1,0) | c2 p4,5 Re3, c3 p4,8 Do3 | 18 (37) | 77 (0) / 69 | 12 (Sol2–Sol3) | Sol3 c. 3 (56 %) | 0,10 | apoyatura 2, armonía 1, paralelas 2 | contorno global típico (F7) 0,71 (p100); sorpresa positiva (F4) 0,50 (p97); IC del cierre de frase (F5) 1,77 (p4); nPVI de los IOI 88,49 (p100) |
| c09 | 18 | 3,08 (-1,2) | 3,93 (-0,3) | c2 p4,5 Re3, c4 p1 Si♭2 | 22 (37) | 50 (0) / 38 | 12 (Sol2–Sol3) | Sol3 c. 3 (55 %) | 0,16 | apoyatura 1, armonía 1, paralelas 2 | — |
| c10 | 19 | 3,12 (-1,0) | 3,88 (-0,3) | — | 22 (36) | 29 (4) / 29 | 12 (Re2–Re3) | Re3 c. 1 (12 %) ×2 | 0,09 | apoyatura 2, armonía 1, melodía 2, paralelas 2 | IC del cierre de frase (F5) 1,90 (p4); nPVI de los IOI 82,00 (p100) |

## Diversidad

Distancia total entre candidatos (0 = iguales, 1 = nada en común): media de contorno, ritmo e intervalos. En negrita, los que pasan los filtros.

| | c01 | c02 | c03 | c04 | c05 | c06 | c07 | c08 | c09 | c10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **c01** | · | 0,29 | 0,44 | 0,42 | 0,64 | 0,50 | 0,43 | 0,18 | 0,37 | 0,46 |
| **c02** | 0,29 | · | 0,44 | 0,40 | 0,59 | 0,47 | 0,43 | 0,20 | 0,33 | 0,43 |
| **c03** | 0,44 | 0,44 | · | 0,44 | 0,58 | 0,51 | 0,48 | 0,43 | 0,36 | 0,50 |
| c04 | 0,42 | 0,40 | 0,44 | · | 0,57 | 0,51 | 0,52 | 0,41 | 0,45 | 0,51 |
| c05 | 0,64 | 0,59 | 0,58 | 0,57 | · | 0,52 | 0,64 | 0,62 | 0,50 | 0,66 |
| **c06** | 0,50 | 0,47 | 0,51 | 0,51 | 0,52 | · | 0,55 | 0,47 | 0,48 | 0,41 |
| **c07** | 0,43 | 0,43 | 0,48 | 0,52 | 0,64 | 0,55 | · | 0,40 | 0,43 | 0,57 |
| **c08** | 0,18 | 0,20 | 0,43 | 0,41 | 0,62 | 0,47 | 0,40 | · | 0,36 | 0,41 |
| **c09** | 0,37 | 0,33 | 0,36 | 0,45 | 0,50 | 0,48 | 0,43 | 0,36 | · | 0,51 |
| **c10** | 0,46 | 0,43 | 0,50 | 0,51 | 0,66 | 0,41 | 0,57 | 0,41 | 0,51 | · |

## Finalistas

**c01, c03, c06**: distancia mínima entre ellos 0,44, suma 1,45 (de 20 combinaciones de 6 candidatos válidos).

| Par | Contorno | Ritmo | Intervalos | Total |
|---|---:|---:|---:|---:|
| c01–c03 | 0,12 | 0,59 | 0,62 | 0,44 |
| c01–c06 | 0,43 | 0,53 | 0,53 | 0,50 |
| c03–c06 | 0,52 | 0,39 | 0,63 | 0,51 |

## Detalle por candidato

### c01 lombardo + notas largas + giro; X' a la 4.ª (c. 1–4)

- **Pasa**.
- estilo, lo más alejado: % intervalos: grado conjunto 88,9; notas seguidas en la misma dirección (media) 4,5; % intervalos: 4.ª–6.ª 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c02 puntillo kuruc, sin lombardo (c. 5–8)

- **Pasa**.
- estilo, lo más alejado: % intervalos: grado conjunto 85,7; % intervalos: 4.ª–6.ª 0,0; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 3 (iv64, Sol menor): la apoyatura Fa3 (Violonchelo) suena a la vez que su nota de resolución (Mi♭4) en otra voz.
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [duplicación] c. 2 (V7): la 7.ª suena duplicada (Do3, Do4); debe ir en una sola voz.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c03 parlando: notas repetidas (c. 9–12)

- **Pasa**.
- estilo, lo más alejado: % notas a contratiempo que cruzan el pulso 7,7; % saltos ≥ 4.ª compensados por grado contrario 0,0; % notas de ½ pulso 34,6
- (diagnóstico) aviso [apoyatura] c. 4 (i, Sol menor): la apoyatura Mi♭3 (Violonchelo) suena a la vez que su nota de resolución (Re4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c04 saltos románticos (c. 13–16)

- **No pasa**: oficio de melodía: células.
- aviso [células] solo vuelve el 0 % de las células de 4 notas (por intervalos o por contorno y ritmo): menos que el 95 % de los temas de autor a igual longitud (umbral 14 %)
- estilo, lo más alejado: % saltos ≥ 4.ª compensados por grado contrario 40,0; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [melodía] Solo el 0 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c05 arpegio (control) (c. 17–20)

- **No pasa**: oficio de melodía: arpegio.
- aviso [arpegio] el 59 % de los intervalos son 3.as: más que el 95 % de los temas de autor a igual longitud (umbral 35 %)
- estilo, lo más alejado: % notas de ½ pulso 87,5; % intervalos: 3.ª 59,1; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [registro relativo] La m.d. del piano suena al unísono con el solista o por encima de él en el 17 % de los pulsos (umbral 10 %): le tapa la melodía.
- (diagnóstico) aviso [melodía] El 57 % de los intervalos de la melodía son 3.as (umbral 25 %; el repertorio ronda el 12–16 %): melodía de arpegio. Más grados conjuntos y notas de paso.
- (diagnóstico) aviso [melodía] Solo el 10 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c06 lamento que baja, sin la célula (c. 21–24)

- **Pasa**.
- estilo, lo más alejado: % intervalos: grado conjunto 84,2; % notas de ½ pulso 42,9; % intervalos: 4.ª–6.ª 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c07 tresillos fluidos (c. 25–28)

- **Pasa**.
- estilo, lo más alejado: % notas de tresillo 72,0; % intervalos: 4.ª–6.ª 0,0; % intervalos: grado conjunto 69,6
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [melodía] Solo el 36 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c08 adornado: notas de adorno, trino, grupetos (c. 29–32)

- **Pasa**.
- estilo, lo más alejado: % intervalos: grado conjunto 82,4; % intervalos: 4.ª–6.ª 0,0; % intervalos: nota repetida 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 3 (iv64, Sol menor): la apoyatura Fa3 (Violonchelo) suena a la vez que su nota de resolución (Mi♭4) en otra voz.
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c09 a contratiempo (c. 33–36)

- **Pasa**.
- estilo, lo más alejado: notas seguidas en la misma dirección (media) 4,5; % intervalos: grado conjunto 77,8; % notas de ½ pulso 42,1
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).

### c10 de la cuerda Do a la Sol (X' grave) (c. 37–40)

- **Pasa**.
- estilo, lo más alejado: notas seguidas en la misma dirección (media) 4,2; % intervalos: grado conjunto 72,2; % intervalos: 4.ª–6.ª 0,0
- (diagnóstico) aviso [paralelas] 8.as paralelas entre Violonchelo y la voz superior del piano: La2/La4 → Sol2/Sol4 (c. 4).
- (diagnóstico) aviso [apoyatura] c. 3 (iv64, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (Do4) en otra voz.
- (diagnóstico) aviso [apoyatura] c. 4 (VII, Sol menor): la apoyatura Si♭2 (Violonchelo) suena a la vez que su nota de resolución (La4) en otra voz.
- (diagnóstico) aviso [armonía] c. 4 (i, Sol menor): falta la 3.ª del acorde (Si♭); suena Re–Sol.
- (diagnóstico) aviso [melodía] Violonchelo: la nota más aguda (Re3) aparece en 2 lugares (c. 1, 3): el culminante no es único.
- (diagnóstico) aviso [melodía] Solo el 35 % de las células de 4 notas de la melodía reaparecen (umbral 40 %; Dvořák ≈ 55 %): material siempre nuevo. Haz que una célula propia vuelva transformada.
- (diagnóstico) aviso [paralelas] 8.as paralelas con una voz interior: Fa4/Fa1 → Sol4/Sol1 (c. 4).
