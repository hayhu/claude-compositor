# Calibración de la repetición frente a los maestros (16-12-2026)

Lleva al analizador, **como información y no como avisos**, las medidas del estudio
[`repeticion-frente-a-maestros.md`](repeticion-frente-a-maestros.md) (su propuesta 4). No cambia ninguna regla ni
umbral: qué regla tocar se decide tras el examen fijo de m31.

## Qué hay

| Pieza | Qué hace |
|---|---|
| `herramientas/analisis_repeticion.py` | Las medidas (`medir`), la configuración de cada regreso y la tabla «Repetición frente a los maestros» del informe, con el percentil de la obra entre los maestros de su carácter. Sin avisos. Lo llama `analisis_oficio.comprobar` (al final, protegido como los demás módulos) |
| `herramientas/calibrar_repeticion.py` | Mide los 168 maestros con melodía acompañada de `repertorio/corpus.toml` (75 lentos, 93 rápidos; 36 líricos dentro de los lentos) con la misma función, y escribe las distribuciones |
| `repertorio/perfiles/repeticion-maestros.json` | Las distribuciones (valores ordenados de cada medida por grupo y reparto de las configuraciones). Versionado: el analizador lo lee; si falta, la tabla sale sin percentiles |
| `salida/_calibracion-repeticion.json` | La caché por pieza (también nuestras obras de `NUESTRAS`), no versionada |
| `herramientas/pruebas/test_repeticion.py`, `repeticion-norma.ly` | Las pruebas (también desde `test_analizar.py`) |
| `analisis_economia.Economia.tema` | Corregido el sesgo del regreso del tema (abajo) |

```powershell
python -I herramientas/calibrar_repeticion.py --rehacer      # medir el corpus (~10 s con los eventos en caché)
python -I herramientas/calibrar_repeticion.py --md <fichero>  # tablas desde la caché
python -m herramientas.pruebas.test_repeticion
```

## Las medidas

La lectura es la del estudio, ahora sin depender de `docs/`: la melodía es **siempre el solista** (si el piano
canta el tema, ese compás no cuenta como melodía); el bajo, el estructural (la nota más grave al empezar cada medio
compás); la armonía, las clases de altura sin la melodía; el patrón del acompañamiento, sus ataques. La clase de un
compás de melodía frente a otro (literal, transportado, variado, ritmo, nuevo) es la de `analisis_economia`.
Comprobado contra el JSON del estudio: las 21 medidas de m29 (violín y violonchelo) y m30 (violín) coinciden
exactamente, y las bandas de los maestros lentos son las mismas cifras de sus tablas.

| Medida (tabla del informe) | Qué es |
|---|---|
| Eco corto | % de compases cuya melodía repite o varía la del anterior (la idea básica repetida o secuenciada) |
| Ritmos distintos por 8 c. | ritmos de compás distintos en ventanas de 8 compases |
| 2.ª frase | los 8 compases que siguen al tema (desde el primer compás con melodía) frente a sus 8 primeros: % de compases de melodía literales, en los c. 1–4 y en los c. 5–8 de la frase, y % de patrón igual |
| Regreso del tema, 8 c. desde la cabeza | cada vuelta de la cabeza (sus dos primeros compases reconocibles) a ≥ 12 c. del tema, medida **siempre en 8 compases**: % literal, en los c. 1–4 y 5–8, distancia media de los compases de melodía que cambian (1 − parecido de las alturas) y patrón igual |
| Tramos que vuelven | tramos de ≥ 4 compases reconocibles a ≥ 12 c. de su original: % de la obra, melodía literal, distancia, bajo y patrón iguales, capas que cambian (de 5: melodía, bajo, armonía, patrón, registro) |
| Repetición inmediata | bloques de 8 o 4 compases cuya cabeza y la mitad de sus compases reconocen el bloque anterior: % de la obra, melodía literal, patrón igual |

**Qué capa cambia en cada regreso.** Para la 2.ª frase, cada regreso del tema, cada tramo que vuelve y cada
repetición inmediata, el informe da melodía (literal ≥ 80 % de compases literales, variada o nueva), bajo, armonía,
figura del piano (igual si conserva ≥ la mitad de sus compases) y registro (cambia si la melodía se mueve ≥ 7
semitonos), y la **configuración**:

| Configuración | Definición |
|---|---|
| copia (nada cambia debajo) | melodía ≥ 80 % literal y todas las capas de debajo iguales |
| melodía literal y algo nuevo debajo | melodía ≥ 80 % literal y cambia el bajo, la armonía, el patrón o el registro |
| melodía variada sobre lo mismo | melodía < 80 % literal sobre el mismo bajo y el mismo patrón |
| melodía variada y algo nuevo debajo | melodía < 80 % literal y cambia el bajo o el patrón |

El reparto de los maestros sale sin las «copias totales» (iguales en todas las capas: la repetición con signo, que
el corpus tiene desplegada), como en el estudio (§ 4.2: 165 regresos de los lentos, 73 % de melodía no literal,
6 % de «melodía literal y algo nuevo debajo», 24 % de «melodía variada sobre lo mismo»; se reproducen).

**Percentil.** P = % de los maestros del mismo carácter con un valor menor (los iguales cuentan la mitad). El
carácter de la obra es el del analizador (`analisis_global.caracter`: rápido con ♩ ≥ 100); el de los maestros, el
de su tempo de referencia, como en `calibrar_caracter.py` (coinciden en las 168 piezas). En lo lento la tabla da
también la mediana de los líricos.

## Tablas

### Maestros lentos (n = 75)

| Medida | Maestros lentos P10 · P50 · P90 | Líricos P50 | m24 vc | m27 vc | m29 vc | m30 vc | m31 vc | m24 vn | m27 vn | m29 vn | m30 vn | m31 vn | nocturno-v1 | nocturno-v2 |
|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| Eco corto: compases que repiten o varían el anterior | 0 · 11 · 26 | 13 | 3 (P15) | 3 (P15) | 5 (P27) | 5 (P27) | 11 (P49) | 0 (P6) | 0 (P6) | 3 (P19) | 3 (P19) | 16 (P64) | 13 (P55) | 15 (P59) |
| Ritmos distintos de la melodía por cada 8 c. | 3,26 · 5,05 · 6,61 | 4,64 | 4,20 (P31) | 4,55 (P36) | 5,00 (P49) | 5,21 (P53) | 5,00 (P49) | 5,50 (P65) | 5,86 (P76) | 6,28 (P83) | 6,56 (P89) | 5,53 (P65) | 3,92 (P25) | 3,85 (P21) |
| 2.ª frase: melodía literal | 0 · 0 · 88 | 25 | 75 (P81) | 75 (P81) | 50 (P76) | 50 (P76) | 50 (P76) | 75 (P81) | 62 (P78) | 100 (P95) | 100 (P95) | 38 (P72) | 50 (P76) | 50 (P76) |
| … literal en sus c. 1–4 | 0 · 0 · 100 | 0 | 100 (P94) | 100 (P94) | 100 (P94) | 100 (P94) | 100 (P94) | 100 (P94) | 100 (P94) | 100 (P94) | 100 (P94) | 50 (P73) | 100 (P94) | 100 (P94) |
| … literal en sus c. 5–8 | 0 · 0 · 100 | 0 | 50 (P71) | 50 (P71) | 0 (P34) | 0 (P34) | 0 (P34) | 50 (P71) | 25 (P68) | 100 (P92) | 100 (P92) | 25 (P68) | 0 (P34) | 0 (P34) |
| … patrón del acompañamiento igual | 0 · 38 · 100 | 50 | 100 (P91) | 0 (P19) | 0 (P19) | 0 (P19) | 25 (P45) | 12 (P39) | 0 (P19) | 0 (P19) | 0 (P19) | 100 (P91) | 100 (P91) | 62 (P63) |
| Regreso del tema, 8 c. desde la cabeza: cuántos | 0 · 0 · 2 | 1 | 2 (P81) | 2 (P81) | 2 (P81) | 2 (P81) | 2 (P81) | 2 (P81) | 1 (P61) | 1 (P61) | 1 (P61) | 1 (P61) | 2 (P81) | 2 (P81) |
| … melodía literal en los 8 c. | 25 · 56 · 100 | 50 | 44 (P39) | 44 (P39) | 31 (P22) | 25 (P14) | 12 (P8) | 44 (P39) | 50 (P46) | 88 (P76) | 50 (P46) | 50 (P46) | 56 (P50) | 56 (P50) |
| … literal en los c. 1–4 | 30 · 75 · 100 | 67 | 62 (P42) | 62 (P42) | 50 (P27) | 38 (P14) | 25 (P9) | 62 (P42) | 75 (P55) | 100 (P82) | 75 (P55) | 100 (P82) | 75 (P55) | 75 (P55) |
| … literal en los c. 5–8 | 0 · 38 · 100 | 38 | 25 (P32) | 25 (P32) | 12 (P27) | 12 (P27) | 0 (P14) | 25 (P32) | 25 (P32) | 75 (P73) | 25 (P32) | 0 (P14) | 38 (P47) | 38 (P47) |
| … distancia del compás de melodía que cambia (0–1) | 0,21 · 0,64 · 0,94 | 0,60 | 0,65 (P53) | 0,67 (P53) | 0,74 (P60) | 0,70 (P57) | 0,73 (P60) | 0,73 (P60) | 0,33 (P17) | 0,67 (P53) | 0,44 (P27) | 0,63 (P47) | 0,74 (P60) | 0,77 (P67) |
| … patrón del acompañamiento igual | 1 · 69 · 100 | 75 | 62 (P41) | 12 (P16) | 19 (P19) | 25 (P22) | 38 (P31) | 38 (P31) | 0 (P5) | 0 (P5) | 0 (P5) | 88 (P69) | 25 (P22) | 6 (P14) |
| Tramos que vuelven (≥ 4 c., a ≥ 12 c.): % de la obra | 0 · 18 · 47 | 23 | 33 (P73) | 31 (P67) | 11 (P37) | 11 (P37) | 16 (P44) | 26 (P60) | 26 (P60) | 21 (P51) | 15 (P40) | 12 (P39) | 22 (P52) | 15 (P43) |
| … melodía literal | 4 · 59 · 91 | 62 | 71 (P68) | 62 (P53) | 80 (P76) | 80 (P76) | 29 (P23) | 67 (P60) | 56 (P45) | 100 (P95) | 80 (P76) | 100 (P95) | 64 (P56) | 90 (P89) |
| … distancia del compás de melodía que cambia (0–1) | 0,19 · 0,62 · 0,92 | 0,55 | 0,60 (P47) | 0,58 (P45) | 0,25 (P20) | 0,38 (P24) | 0,48 (P33) | 0,87 (P80) | 0,33 (P20) | — | 0,29 (P20) | — | 0,69 (P65) | 0,60 (P47) |
| … bajo igual | 20 · 65 · 98 | 65 | 21 (P11) | 0 (P3) | 60 (P48) | 20 (P11) | 43 (P30) | 0 (P3) | 0 (P3) | 0 (P3) | 0 (P3) | 100 (P94) | 0 (P3) | 0 (P3) |
| … patrón del acompañamiento igual | 20 · 81 · 100 | 82 | 71 (P39) | 15 (P9) | 0 (P2) | 60 (P33) | 29 (P19) | 0 (P2) | 0 (P2) | 0 (P2) | 0 (P2) | 100 (P92) | 29 (P19) | 10 (P6) |
| … capas que cambian (de 5) | 0,00 · 1,50 · 3,00 | 1,00 | 2,00 (P59) | 3,50 (P96) | 1,00 (P38) | 2,00 (P59) | 4,00 (P97) | 3,00 (P85) | 3,00 (P85) | 3,00 (P85) | 3,00 (P85) | 0,00 (P15) | 3,00 (P85) | 2,00 (P59) |
| Repetición inmediata (bloques de 8 o 4 c.): % de la obra | 0 · 19 · 59 | 36 | 48 (P77) | 48 (P77) | 18 (P46) | 18 (P46) | 18 (P46) | 47 (P75) | 47 (P75) | 24 (P55) | 24 (P55) | 24 (P55) | 25 (P59) | 18 (P47) |
| … melodía literal | 0 · 47 · 75 | 50 | 45 (P50) | 45 (P50) | 67 (P84) | 67 (P84) | 67 (P84) | 50 (P58) | 38 (P43) | 100 (P97) | 100 (P97) | 38 (P43) | 40 (P43) | 44 (P49) |
| … patrón del acompañamiento igual | 16 · 63 · 100 | 60 | 55 (P45) | 10 (P10) | 0 (P3) | 0 (P3) | 25 (P16) | 38 (P24) | 0 (P3) | 0 (P3) | 0 (P3) | 100 (P94) | 69 (P55) | 42 (P29) |

Piezas con regreso del tema medible (8 c. desde la cabeza): 37 de 75; con 2.ª frase de 8 c.: 71.

### Maestros rápidos (n = 93)

| Medida | Maestros rápidos P10 · P50 · P90 | vals-v4 | rondo | tarantela | humoresque |
|---|---|---|---|---|---|
| Eco corto: compases que repiten o varían el anterior | 5 · 18 · 35 | 34 (P87) | 11 (P32) | 17 (P48) | 13 (P39) |
| Ritmos distintos de la melodía por cada 8 c. | 2,84 · 4,20 · 5,73 | 3,46 (P25) | 4,69 (P71) | 3,88 (P35) | 5,14 (P78) |
| 2.ª frase: melodía literal | 0 · 0 · 88 | 38 (P74) | 25 (P69) | 50 (P77) | 0 (P33) |
| … literal en sus c. 1–4 | 0 · 0 · 75 | 75 (P84) | 50 (P73) | 0 (P35) | 0 (P35) |
| … literal en sus c. 5–8 | 0 · 0 · 100 | 0 (P35) | 0 (P35) | 75 (P80) | 0 (P35) |
| … patrón del acompañamiento igual | 0 · 12 · 88 | 0 (P23) | 0 (P23) | 0 (P23) | 0 (P23) |
| Regreso del tema, 8 c. desde la cabeza: cuántos | 0 · 1 · 5,8 | 3 (P73) | 3 (P73) | 3 (P73) | 0 (P21) |
| … melodía literal en los 8 c. | 19 · 55 · 100 | 33 (P25) | 12 (P6) | 17 (P7) | — |
| … literal en los c. 1–4 | 22 · 75 · 100 | 33 (P19) | 25 (P14) | 33 (P19) | — |
| … literal en los c. 5–8 | 2 · 47 · 100 | 33 (P41) | 0 (P6) | 8 (P15) | — |
| … distancia del compás de melodía que cambia (0–1) | 0,33 · 0,70 · 0,93 | 0,96 (P93) | 0,93 (P89) | 0,75 (P57) | — |
| … patrón del acompañamiento igual | 21 · 62 · 100 | 0 (P1) | 4 (P3) | 8 (P6) | — |
| Tramos que vuelven (≥ 4 c., a ≥ 12 c.): % de la obra | 13 · 40 · 60 | 31 (P35) | 16 (P13) | 16 (P13) | 9 (P5) |
| … melodía literal | 25 · 60 · 91 | 29 (P19) | 14 (P7) | 7 (P6) | 25 (P11) |
| … distancia del compás de melodía que cambia (0–1) | 0,32 · 0,75 · 0,89 | 1,00 (P100) | 0,83 (P68) | 0,90 (P92) | 0,62 (P36) |
| … bajo igual | 27 · 63 · 96 | 16 (P7) | 24 (P9) | 11 (P4) | 25 (P9) |
| … patrón del acompañamiento igual | 33 · 81 · 96 | 0 (P1) | 3 (P1) | 0 (P1) | 12 (P3) |
| … capas que cambian (de 5) | 0,00 · 1,86 · 3,25 | 4,00 (P98) | 4,00 (P98) | 3,80 (P97) | 2,50 (P72) |
| Repetición inmediata (bloques de 8 o 4 c.): % de la obra | 4 · 25 · 62 | 36 (P66) | 7 (P14) | 24 (P46) | 9 (P19) |
| … melodía literal | 6 · 29 · 75 | 31 (P51) | 0 (P3) | 28 (P45) | 25 (P40) |
| … patrón del acompañamiento igual | 22 · 52 · 87 | 25 (P15) | 17 (P6) | 12 (P4) | 0 (P1) |

Piezas con regreso del tema medible (8 c. desde la cabeza): 54 de 93; con 2.ª frase de 8 c.: 93.

### Configuración de los regresos y las repeticiones (sin las copias con signo)

| Grupo | Tramos | n | copia (nada cambia debajo) | melodía literal y algo nuevo debajo | melodía variada sobre lo mismo | melodía variada y algo nuevo debajo |
|---|---|---:|---:|---:|---:|---:|
| Maestros lentos | regresos del tema (8 c.) | 63 | 16 % | 6 % | 19 % | 59 % |
| Maestros lentos | tramos que vuelven | 165 | 21 % | 6 % | 24 % | 49 % |
| Maestros lentos | repeticiones inmediatas | 322 | 6 % | 5 % | 32 % | 57 % |
| Líricos | regresos del tema (8 c.) | 41 | 20 % | 5 % | 20 % | 56 % |
| Líricos | tramos que vuelven | 87 | 20 % | 5 % | 20 % | 56 % |
| Líricos | repeticiones inmediatas | 174 | 4 % | 6 % | 30 % | 59 % |
| Maestros rápidos | regresos del tema (8 c.) | 174 | 13 % | 7 % | 17 % | 63 % |
| Maestros rápidos | tramos que vuelven | 539 | 15 % | 6 % | 22 % | 57 % |
| Maestros rápidos | repeticiones inmediatas | 967 | 4 % | 3 % | 26 % | 67 % |
| Nuestras lentas | regresos del tema (8 c.) | 20 | 0 % | 15 % | 5 % | 80 % |
| Nuestras lentas | tramos que vuelven | 14 | 0 % | 50 % | 0 % | 50 % |
| Nuestras lentas | repeticiones inmediatas | 25 | 4 % | 12 % | 0 % | 84 % |

`tema_n` (regresos del tema medibles) tiene mediana 0 en los lentos: la mitad de los maestros lentos (37 de 75) no
tiene ninguna vuelta de la cabeza a ≥ 12 compases con 8 compases detrás. Las filas del regreso del tema solo
comparan con esos 37 (y 54 de 93 rápidos).

## El sesgo del regreso del tema en `Economia.tema`, corregido

El estudio (§ 4.3) señaló que `analisis_economia.Economia.tema` decidía si un regreso del tema es «literal» (≥ la
mitad de sus compases literales) **solo en el tramo que coincide**: si el maestro se aparta tras la cabeza, el tramo
se corta donde cambia y lo que queda sale literal. Ahora cada regreso se mide en los 8 compases que siguen a su
vuelta (frente a los compases del tema desde el que vuelve; menos si vuelve a mitad del tema). Lo que no cambia:
qué es un regreso, sus compases y la parte de la obra que ocupa el tema (`pct`, que usan `[regreso literal]` y
`analisis_forma`). El aviso `[regreso literal]` no depende de esta cifra (solo la cita), así que **ningún aviso
cambia**; la medida antigua queda en `literal_tramo` y `compases_literales_tramo`.

En los 49 maestros lentos con algún regreso del tema (131 regresos, `Economia.tema` con sus propias reglas: el tema
en cualquier pentagrama):

| Medida | En el tramo que coincide (antes) | En 8 compases desde la vuelta (ahora) |
|---|---:|---:|
| Regresos «literales» (≥ la mitad de sus compases) | 76 % | 70 % |
| Regresos con ≥ 80 % de compases literales | 50 % | 34 % |
| Compases literales de los regresos, por pieza (P25 · P50 · P75) | 52 · 75 · 100 % | 50 · 62 · 86 % |
| % de regresos literales por pieza, mediana | 100 % | 100 % |

La mediana por pieza sigue en el 100 %: con el criterio de «la mitad», casi todos los maestros tienen su (único o
doble) regreso literal en la cabeza. El sesgo estaba en lo literal de cada regreso (≥ 80 %: del 50 al 34 %, la cifra
del estudio, 28–34 %), y la medida justa del regreso, con la cabeza (c. 1–4) y la continuación (c. 5–8) por
separado, es la de la tabla nueva (maestros lentos: 75 % y 38 % de mediana). La columna `t_lit` de
`calibracion-economia-tablas.md` es de la medida antigua.

## m29 y m31 (lentos del examen)

| Medida | m29 vn | m31 vn | m29 vc | m31 vc | Maestros lentos P50 |
|---|---|---|---|---|---|
| 2.ª frase: melodía literal | 100 % (P95) | 38 % (P72) | 50 % (P76) | 50 % (P76) | 0 (líricos 25) |
| … en sus c. 1–4 · c. 5–8 | 100 · 100 % | 50 · 25 % | 100 · 0 % | 100 · 0 % | 0 · 0 |
| … patrón igual | 0 % (P19) | 100 % (P91) | 0 % (P19) | 25 % (P45) | 38 |
| Regreso del tema: literal en 8 c. | 88 % (P76) | 50 % (P46) | 31 % (P22) | 12 % (P8) | 56 |
| … en los c. 1–4 · c. 5–8 | 100 · 75 % | 100 · 0 % | 50 · 12 % | 25 · 0 % | 75 · 38 |
| … patrón igual | 0 % (P5) | 88 % (P69) | 19 % (P19) | 38 % (P31) | 69 |
| Eco corto | 3 % (P19) | 16 % (P64) | 5 % (P27) | 11 % (P49) | 11 |

- **El violín de m29** da lo del estudio: la 2.ª frase repite la 1.ª entera (100 %, P95) con otra figura de piano
  (patrón 0 %), y el regreso del tema (c. 25–32) es «melodía literal y algo nuevo debajo» (bajo 0 %, patrón 0 %).
  Las cuatro filas de su tabla «qué capa cambia» son esa configuración, que en los maestros lentos es el 5–6 %.
- **El violín de m31** baja la 2.ª frase al 38 % (P72, la cifra esperada) sobre la misma figura (patrón 100 %, P91),
  aunque con otro bajo (0 %): «melodía variada y algo nuevo debajo». Su regreso del tema es el plan del maestro: la
  cabeza literal (c. 1–4, 100 %), la continuación recompuesta (c. 5–8, 0 %; distancia 0,63) sobre el acompañamiento
  del tema (88 %): «melodía variada sobre lo mismo». El eco corto sube del 3 al 16 % (P64).
- **El violonchelo de m31** ya tenía la 2.ª frase en la norma del período paralelo (como m29) y ahora sostiene algo
  más la figura (25 %). En su regreso del tema (c. 31) solo vuelve literal la mitad de la cabeza (c. 1–4: 50 %; en
  m29, 100 %) y la continuación es nueva; con la vuelta variada de la cabeza en el c. 21 (0 %), la media es 12 %
  literal en 8 c. (P8), del lado del cambio. El tramo que vuelve (c. 30–36) cambia 4 capas de 5 (P97).

## Límites

Los del estudio (§ 9): la melodía es el solista; las escalas de repetición y de tramos solo ven lo que se parece (la
del regreso del tema lo corrige, pero solo encuentra regresos en la mitad de los maestros); pocas repeticiones por
obra nuestra (las cifras por obra son de 1–2 casos); la textura es el patrón de ataques, sin alturas. Las medidas son
información: ninguna tiene umbral ni aviso, y ninguna regla del canon cambia con ellas.
