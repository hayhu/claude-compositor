# Perfil fuera de banda: dónde caen nuestras obras frente a los maestros de su carácter

Estudio del 16-12-2026, rama `h9`. Repite en todas las dimensiones medibles el método de
[repeticion-frente-a-maestros.md](repeticion-frente-a-maestros.md): cada obra nuestra se sitúa en la distribución de los
maestros de su carácter, medida por medida. No es una nota: el evaluador de banda se invierte frente al compositor menor.
El resultado es la **lista ordenada de los próximos estudios**. No se han cambiado herramientas, reglas ni obras. Tampoco se ha lanzado
ningún juez.

## Respuesta corta

- **Globalmente no somos raros.** Cada obra nuestra cae fuera de P10–P90 en el 8–27 % de las ~180 medidas. Cada maestro, medido
  frente a los demás de su carácter, cae fuera en una mediana del 15–20 % (P90 del 27–32 %). Lo que nos delata no es
  cuánto nos salimos, sino que **nos salimos en las mismas medidas en casi todas las obras y siempre hacia el mismo lado**.
- **Metahallazgo.** Lo que tiene regla y aviso está en banda:
  - las bandas del dúo (`b_cambia_pc`, oblicuo, `iv_otro`);
  - las apoyaturas por gramática;
  - las inversiones, la voz interior y la línea larga;
  - los ritmos por 8 c. y la célula dominante.

  Lo que queda fuera no tiene ninguna regla que lo vigile, o la regla empuja en la dirección equivocada (§6).
- **Las cinco dimensiones que más nos separan**, por cuánto y en cuántas obras:
  1. **Regreso y repetición** (A): debajo cambia y la melodía se queda. Afecta a 28 de 29 obras y a los dos caracteres. Los tramos
     que vuelven llevan otro patrón y otro bajo: P0 en la mediana; los maestros, 0,76–0,83 de patrón igual. En lo rápido, además,
     rearmonizamos 0,33–1,0 de los pasajes repetidos (P90 del maestro, 0,34). Lo lento ya está estudiado y la m31 del violín lo
     arregla en su objetivo. Falta lo rápido.
  2. **Economía motívica en lo moderado y lo rápido** (B), el hallazgo nuevo más fuerte. Reaparece el 46–74 % de las
     células de 4 notas, frente al 92–95 % de los maestros (P0 en 11 de 12 obras). Pasa igual con los maestros del mismo
     tamaño y con los de cuerda y piano, y los menores están en banda. En lo lento estamos en banda.
  3. **Cadencias demasiado variadas** (C). En lo lento, 13 de 17 obras usan demasiadas fórmulas y llegadas distintas
     (entropía en la mediana de P97). En lo rápido no repetimos nunca una cadencia literal: 0 %, frente al 69–91 %.
  4. **Superficie de la melodía lenta sin disminución** (D). Fuera en 17 de 17 obras lentas: casi ninguna nota de ≤ ¼ de
     pulso (0–7 %, frente al 51 %), casi ningún salto de 7.ª u 8.ª, demasiado grado conjunto y rachas en una dirección.
  5. **Disonancia en el pulso** (E), en lo lento y sobre todo en el violín. Hay demasiados pulsos con retardo, apoyatura o roce
     (11 de 17 obras). Los roces largos con el piano llegan al 29–32 % de los compases en el violín m29–m31, frente a un
     P90 del 6,8 %.

  Detrás vienen el bajo de saltos de 4.ª y 5.ª, que empeora versión a versión (F), el hueco grave en lo rápido (G) y la cima
  única alcanzada en escalera (H).
- **A y D son dos caras de lo mismo.** En el regreso, el maestro deja el acompañamiento y adorna la superficie de la melodía.
  Nosotros dejamos la melodía y cambiamos lo de debajo. El estudio que más promete es el del **regreso por disminución**.

## 1. Material y método

**Maestros.** Son las 168 piezas de `repertorio/corpus.toml` con melodía acompañada (se excluye la cuerda sola), agrupadas por su
etiqueta `caracter`: lento 60, moderado 42 y rápido 66. Se miden «como el corpus»:
- sin plan; solo `{"obra": {"unidad_tempo": pulso}}`;
- la melodía, la línea superior del pentagrama melódico (en el piano solo, la de la m.d.);
- el bajo, la línea inferior;
- el tempo y la tonalidad de la partitura.

**Nuestras obras.** Son 29, medidas igual (la melodía es el solista y el bajo, `piano-izq`), sin el plan.

| Grupo | Obras | Carácter |
|---|---|---|
| Examen lento | m24–m31 de `lento-chelo` y `lento-violin` (16) | lento |
| Examen moderado | m24 y m29 de `vals` y `neoclasico` (4) | moderado |
| Examen rápido | m24 y m29 de `rapido-brillante` y `danza-compuesta` (4) | rápido |
| Obras completas | Nocturno de las dos orillas v2 | lento |
| | Vals del último baile v4, Humoresque en fa | moderado |
| | Rondó brillante, Tarantela en mi menor | rápido |

En el examen solo se tomaron las m24 y las m29 de los encargos moderados y rápidos. Las m30 y m31 solo tocan los lentos.

**Medidas.** Son todas las que guardan las calibraciones con el corpus:
- `calibrar_bajo` (bajo.*) y `calibrar_forma` (forma.*);
- `analisis_gramatica` (gram.*) y las paralelas de `calibrar_paralelas` (paral.*);
- `calibrar_figura` (figura.*) y `analisis_repeticion` (rep.*);
- `calibrar_escritura` (escr.*, % de compases con cada caso) y `calibrar_oficio` (oficio.*);
- `calibrar_global` (global.*) y `calibrar_economia` (eco.*);
- `calibrar_caracter` (car.*) y `perfil_estilo` (estilo.*).

Son unas 180 medidas por obra. Quedan fuera:
- los recuentos brutos, la longitud, las marcas de tempo y las dinámicas;
- las medidas `estilo.exp_*`;
- las redundantes.

Con el aviso **procedencia**, que no cuenta para las conclusiones, van:
- lo que se divide por minuto (`_min`);
- `largo_medio_s` y `bajo_min`;
- las medidas `escr.*` de formato;
- `oficio.encima`, que en el piano solo vale 0 por construcción.

**Percentil.** Los empates cuentan la mitad. Las piezas del examen son cortas (32–60 c.) y los maestros rápidos, largos, y eso
sesgaba los recuentos. Por eso el percentil principal se toma frente a los maestros del mismo carácter **con ×½–×2 compases**:
- si son menos de 12, se amplía a ×⅓–×3;
- si siguen siendo pocos, todo el grupo.

Se guardan además tres comprobaciones:
- el percentil sin control de longitud;
- el percentil frente a **solo los maestros de cuerda y piano**, que comprueba el formato: 13 lentos, 15 rápidos y solo 4
  moderados;
- la dirección del **compositor menor**: la mediana del percentil de las 51 piezas pedagógicas de `corpus-pedagogico.toml`
  frente a los maestros de su longitud.

Si la medida separa al menor del maestro en la misma dirección que a nosotros, es «oficio de menor». Si va al revés, cuidado:
ahí se invierte el evaluador.

**«Sistemático».** Se distinguen tres casos:
- en lo lento, las 16 obras son 2 encargos × 8 versiones, que no son independientes. Por eso se cuentan aparte el violonchelo,
  el violín y el Nocturno;
- en lo moderado y lo rápido, las 12 son 4 encargos × 2 versiones más 4 obras completas;
- una medida es «de una obra» si solo cae fuera una obra o un encargo.

Para cada dimensión se cuenta la tasa de maestros que caen fuera con la misma regla: el mismo grupo de medidas y el mismo lado,
cada maestro frente a los demás. Es la hipótesis nula de esa dimensión.

## 2. La tasa global: no estamos fuera, estamos torcidos

| | Medidas por obra | Fuera de P10–P90 (mediana) | Mín.–máx. |
|---|---|---|---|
| Nuestras lentas (17) | ~178 | 13,8 % | 8–23 % |
| Nuestras moderadas y rápidas (12) | ~189 | 20,6 % | 10–27 % |
| Maestros lentos, cada uno frente a los demás (60) | | 15,2 % (P90 27,5 %) | |
| Maestros moderados (42) | | 19,7 % (P90 26,8 %) | |
| Maestros rápidos (66) | | 17,2 % (P90 31,5 %) | |

Ninguna obra nuestra es un atípico global. Un maestro cualquiera tiene su 15–20 % de medidas raras, pero cada uno las tiene en
sitios distintos. Nosotros las tenemos **en los mismos sitios**:
- en lo lento, la 2.ª frase con la melodía literal se sale en 16 de 17 obras, el patrón del regreso en 11 de 16 y la superficie en 17 de 17;
- en lo rápido, el patrón del regreso se sale en 10 de 12 y las células en 11 de 12.

Con p = 0,1 por lado, 10 de 12 tiene p < 10⁻⁸. Cada dimensión es un rasgo de nuestro método, no ruido de una obra.

## 3. Las tablas

**Notación.** **P** en negrita: fuera de P10–P90. †: fuera de P5–P95. ↑ y ↓: el lado hacia el que caemos. El percentil es frente a
los maestros del mismo carácter y longitud parecida. La última columna de las dos primeras tablas es el % de todas las medidas
(unas 180) fuera de P10–P90.

Las columnas de «Por medida»:
- **Maestros P10 · P50 · P90**: la banda de los maestros, por carácter;
- **Menores**: la mediana del percentil de las 51 pedagógicas;
- **Sin control de longitud**: cuántas obras caen fuera sin emparejar por tamaño;
- **Solo maestros de cuerda y piano**: cuántas caen fuera frente a ellos solos;
- **Tendencia**: el percentil de m24 → m31 (violonchelo y violín), o de m24 → m29 (vals y brillante).

La tabla «Por medida» recoge las medidas con ≥ 40 % de nuestras obras fuera del mismo lado.


### Obras lentas

| Obra | A 2.ª fr. | A patrón reg. | A bajo reg. | C fórm. ↑ | C llegada ↓ | D cortas ↓ | D ≥7.ª ↓ | D grado ↑ | E disonancia ↑ | E roce ↑ | F bajo 4.ª/5.ª ↑ | G separación ↓ | H escalón ↑ | B células | % fuera P10–P90 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| m24 lento-chelo | **P95** | P26 | P13 | P59 | P24 | P15 | **P8** | **P100**† | **P95** | **P97**† | P55 | **P5** | P28 | P40 | 8 % |
| m25 lento-chelo | **P95** | **P0**† | P14 | P74 | P25 | **P6** | P31 | P77 | P41 | P87 | P85 | **P3**† | **P92** | P15 | 9 % |
| m26 lento-chelo | **P95** | P17 | P13 | P84 | **P4**† | P14 | **P8** | **P100**† | **P95** | **P97**† | P46 | **P5** | **P92** | P35 | 12 % |
| m27 lento-chelo | **P95** | **P4**† | **P4**† | P84 | **P4**† | P14 | **P8** | **P97**† | **P95** | **P95** | P70 | **P5** | **P92** | P32 | 14 % |
| m28 lento-chelo | **P95** | **P0**† | P16 | **P94** | **P6** | **P6** | P36 | P33 | P77 | P67 | P82 | **P0**† | **P92** | P31 | 16 % |
| m29 lento-chelo | **P95** | **P0**† | P40 | **P97**† | P12 | P18 | **P8** | P72 | P64 | P32 | **P92** | **P0**† | P50 | P15 | 9 % |
| m30 lento-chelo | **P95** | P20 | P12 | **P97**† | **P6** | P23 | **P8** | P85 | P64 | P32 | **P92** | **P0**† | P50 | P13 | 10 % |
| m31 lento-chelo | **P95** | P12 | P24 | **P97**† | P12 | P20 | **P8** | P72 | P64 | P32 | **P95** | **P0**† | P50 | P13 | 12 % |
| m24 lento-violin | **P94** | **P0**† | **P6** | **P100**† | P14 | **P6** | P59 | **P100**† | **P94** | **P100**† | P79 | P33 | P32 | P52 | 17 % |
| m25 lento-violin | **P94** | — | — | **P100**† | **P7** | **P6** | P33 | P73 | P79 | **P94** | **P100**† | P24 | P84 | P21 | 13 % |
| m26 lento-violin | **P94** | **P0**† | **P6** | **P100**† | **P7** | **P6** | **P9** | **P100**† | **P94** | P68 | P79 | P33 | P32 | P36 | 21 % |
| m27 lento-violin | **P94** | **P0**† | **P6** | **P100**† | **P7** | **P6** | **P9** | **P100**† | **P91** | P68 | P88 | P30 | P32 | P36 | 20 % |
| m28 lento-violin | **P94** | **P0**† | P12 | **P100**† | **P0**† | **P6** | **P9** | **P94** | P64 | P86 | **P97**† | P39 | P31 | P36 | 14 % |
| m29 lento-violin | **P94** | **P0**† | **P6** | P71 | P26 | **P6** | **P9** | **P100**† | **P94** | **P100**† | **P97**† | P35 | **P94** | P67 | 23 % |
| m30 lento-violin | **P94** | **P0**† | **P6** | **P97**† | P14 | P18 | **P9** | **P100**† | **P94** | **P100**† | **P97**† | P36 | **P94** | P52 | 23 % |
| m31 lento-violin | P76 | P85 | P88 | **P100**† | **P7** | **P6** | P33 | **P97**† | **P91** | **P97**† | **P100**† | P42 | **P94** | P15 | 19 % |
| Nocturno v2 | **P94** | **P9** | **P3**† | P62 | P45 | **P5**† | P27 | P86 | P77 | **P93** | P72 | P14 | **P96**† | **P7** | 14 % |

### Obras moderadas y rápidas

| Obra | A patrón reg. ↓ | A patrón tema ↓ | A rearm. ↑ | A bajo igual ↓ | B células ↓ | B células+ritmo ↓ | C fórm. común ↓ | C cad. literal ↓ | D cortas ↓ | E roce ↑ | G hueco ↑ | H cima ↓ | H escalón ↑ | materiales/min ↑ (proc.) | % fuera P10–P90 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| m24 vals | P14 | **P4**† | **P100**† | **P7** | **P0**† | **P0**† | **P9** | — | **P7** | **P100**† | **P93** | P57 | **P100**† | P64 | 24 % |
| m29 vals | **P8** | **P4**† | **P100**† | **P4**† | **P0**† | **P0**† | **P0**† | — | **P4**† | **P96**† | **P92** | P15 | P90 | P62 | 27 % |
| m24 neoclasico | **P0**† | **P2**† | **P97**† | **P7** | **P7** | **P7** | P43 | — | **P7** | **P100**† | **P93** | P13 | P15 | **P0**† | 23 % |
| m29 neoclasico | **P0**† | **P7** | P17 | P13 | **P7** | **P7** | P32 | — | **P7** | **P100**† | P87 | P13 | P15 | P33 | 21 % |
| m24 rapido-brillante | **P4**† | **P4**† | **P94** | P16 | **P0**† | P12 | P64 | **P1**† | P88 | P31 | **P94** | **P6** | P67 | **P94** | 10 % |
| m29 rapido-brillante | **P4**† | **P4**† | P84 | P38 | **P0**† | P12 | **P0**† | P33 | P81 | P69 | **P94** | **P6** | **P100**† | **P94** | 12 % |
| m24 danza-compuesta | P22 | — | **P92** | P42 | P17 | **P8** | P10 | — | P33 | P67 | P50 | **P4**† | **P95**† | **P100**† | 16 % |
| m29 danza-compuesta | **P3**† | **P4**† | **P92** | P21 | **P0**† | **P0**† | **P2**† | — | P12 | P83 | **P100**† | **P8** | **P90** | **P92** | 16 % |
| Vals v4 | **P0**† | **P2**† | **P100**† | **P6** | **P0**† | **P0**† | **P0**† | **P3**† | **P6** | **P100**† | **P94** | **P9** | P62 | P81 | 24 % |
| Humoresque | **P0**† | — | **P100**† | **P6** | **P0**† | **P0**† | **P0**† | **P0**† | P56 | P31 | **P94** | P14 | P29 | **P94** | 21 % |
| Rondó | **P0**† | **P7** | **P96**† | **P2**† | **P2**† | **P2**† | P19 | **P0**† | P76 | P32 | **P93** | **P10** | P88 | **P93** | 19 % |
| Tarantela | **P0**† | **P4**† | **P95**† | **P2**† | **P0**† | **P0**† | P29 | **P0**† | **P7** | P61 | **P93** | **P10** | **P98**† | P66 | 21 % |

### Por medida

| Medida | Obras | Fuera P10–P90 (lado) | Fuera P5–P95 | Maestros P10 · P50 · P90 | Mediana nuestra | Menores (mediana) | Sin control de longitud | Solo maestros de cuerda y piano | Tendencia |
|---|---|---|---|---|---|---|---|---|---|
| 2.ª frase: melodía literal en sus c. 1–4 | lentas | 16/17 (↑) | 0 | len. 0,00 · 0,00 · 0,75 | P94 | P59 | 16/17 | 16/17 | vc 95→95, vn 94→76 |
| Tramos que vuelven: patrón del acompañamiento igual | lentas | 11/16 (↓) | 10 | len. 0,19 · 0,83 · 1,00 | P0 | P88 | 10/16 | — | vc 26→12, vn 0→85 |
| Variedad de fórmulas cadenciales (entropía) | lentas | 11/17 (↑) | 10 | len. 0,00 · 1,00 · 2,04 | P97 | P50 | 7/17 | 10/17 | vc 59→97, vn 100→100 |
| Fórmulas cadenciales distintas | lentas | 11/17 (↑) | 7 | len. 1,00 · 2,00 · 4,10 | P92 | P55 | 7/17 | 7/17 | vc 50→92, vn 98→98 |
| Intervalos de la melodía ≥ 7.ª (%) | lentas | 11/17 (↓) | 0 | len. 0,00 · 3,35 · 11 | P9 | P28 | 11/17 | 11/17 | vc 8→8, vn 59→33 |
| Regresos «melodía literal, debajo nuevo» (%) | lentas | 9/15 (↑) | 9 | len. 0,00 · 0,00 · 36 | P98 | P44 | 9/15 | — | vc 98→48, vn 50→— |
| Intervalos de la melodía por grado (%) | lentas | 10/17 (↑) | 9 | len. 30 · 54 · 68 | P97 | P50 | 10/17 | 10/17 | vc 100→72, vn 100→97 |
| Notas de la melodía ≤ ¼ de pulso (%) | lentas | 10/17 (↓) | 1 | len. 2,10 · 51 · 87 | P6 | P40 | 13/17 | 17/17 | vc 15→21, vn 6→6 |
| Cadencias con la fórmula más común | lentas | 10/17 (↓) | 4 | len. 0,33 · 0,50 · 1,00 | P9 | P49 | 4/17 | 4/17 | vc 31→18, vn 0→9 |
| Llegadas cadenciales distintas | lentas | 9/17 (↑) | 5 | len. 1,00 · 2,00 · 4,00 | P95 | P53 | 2/17 | 2/17 | vc 54→95, vn 97→86 |
| Cadencias con la llegada más común | lentas | 9/17 (↓) | 3 | len. 0,39 · 0,67 · 1,00 | P7 | P46 | 9/17 | 9/17 | vc 24→12, vn 14→7 |
| Compases con roce largo (%) | lentas | 9/17 (↑) | 6 | len. 0,00 · 0,00 · 6,81 | P93 | P32 | 9/17 | 9/17 | vc 97→32, vn 100→97 |
| Pulsos con disonancia en la melodía (%) | lentas | 9/17 (↑) | 0 | len. 5,13 · 13 · 27 | P91 | P50 | 9/17 | 12/17 | vc 95→64, vn 94→91 |
| Retardos por 8 c. | lentas | 8/17 (↑) | 4 | len. 0,00 · 0,40 · 1,26 | P90 | P48 | 8/17 | 4/17 | vc 92→79, vn 97→82 |
| Síncopas de la melodía (%) | lentas | 8/17 (↑) | 6 | len. 0,00 · 0,00 · 2,62 | P90 | P31 | 9/17 | 6/17 | vc 100→90, vn 38→100 |
| Bajo: saltos de 4.ª o 5.ª (%) | lentas | 8/17 (↑) | 5 | len. 8,70 · 19 · 36 | P88 | P43 | 8/17 | 14/17 | vc 55→95, vn 79→100 |
| Melodía sobre el acompañamiento (semitonos) | lentas | 8/17 (↓) | 5 | len. 1,94 · 12 · 26 | P14 | P69 | 5/17 | 5/17 | vc 5→0, vn 33→42 |
| Escalón: cuándo se alcanza la cima previa al clímax (0–1) | lentas | 8/17 (↑) | 1 | len. 0,02 · 0,45 · 0,94 | P84 | P32 | 8/17 | 8/17 | vc 28→50, vn 32→94 |
| Notas de la melodía ≥ 2 pulsos (%) | lentas | 8/17 (↑) | 7 | len. 0,00 · 1,20 · 8,48 | P78 | P57 | 8/17 | 0/17 | vc 78→62, vn 97→97 |
| Tramos que vuelven: bajo igual | lentas | 7/16 (↓) | 2 | len. 0,22 · 0,71 · 1,00 | P12 | P69 | 7/16 | — | vc 13→24, vn 6→88 |
| Repetición inmediata: patrón igual | lentas | 7/17 (↓) | 7 | len. 0,01 · 0,60 · 1,00 | P11 | P75 | 5/17 | — | vc 41→16, vn 18→91 |
| Regreso del tema: bajo igual | lentas | 7/17 (↓) | 2 | len. 0,00 · 0,50 · 1,00 | P12 | P36 | 7/17 | — | vc 12→16, vn 5→75 |
| Notas seguidas en la misma dirección | lentas | 7/17 (↑) | 6 | len. 1,36 · 1,80 · 2,18 | P88 | P53 | 8/17 | 6/17 | vc 86→56, vn 98→97 |
| Notas de la melodía por pulso | lentas | 7/17 (↓) | 0 | len. 0,99 · 1,99 · 3,65 | P14 | P50 | 8/17 | 0/17 | vc 14→33, vn 9→9 |
| Regreso del tema: patrón igual | lentas | 7/17 (↓) | 6 | len. 0,01 · 0,72 · 1,00 | P16 | P62 | 6/17 | — | vc 35→32, vn 30→68 |
| Regreso del tema: patrón igual | mod. y ráp. | 10/10 (↓) | 8 | mod. 0,25 · 0,59 · 1,00; rap. 0,09 · 0,62 · 1,00 | P4 | P62 | 7/10 | 5/5 | vals 4→4, brill. 4→4 |
| Células de 4 notas (intervalos) que reaparecen (%) | mod. y ráp. | 11/12 (↓) | 9 | mod. 81 · 95 · 99; rap. 80 · 92 · 99 | P0 | P64 | 12/12 | 5/6 | vals 0→0, brill. 0→0 |
| Cadencias repetidas literalmente (%) | mod. y ráp. | 5/6 (↓) | 5 | mod. 33 · 91 · 100; rap. 25 · 69 · 100 | P1 | P60 | 5/6 | 3/4 | brill. 1→33 |
| Células de 4 notas (intervalo y duración) que reaparecen (%) | mod. y ráp. | 10/12 (↓) | 7 | mod. 65 · 89 · 98; rap. 61 · 86 · 99 | P1 | P65 | 12/12 | 4/6 | vals 0→0, brill. 12→12 |
| Tramos que vuelven: patrón del acompañamiento igual | mod. y ráp. | 10/12 (↓) | 9 | mod. 0,31 · 0,82 · 0,96; rap. 0,29 · 0,76 · 0,95 | P1 | P88 | 12/12 | 6/6 | vals 14→8, brill. 4→4 |
| Pasajes repetidos rearmonizados | mod. y ráp. | 10/12 (↑) | 7 | mod. 0,00 · 0,15 · 0,34; rap. 0,00 · 0,15 · 0,34 | P96 | P50 | 10/12 | 0/6 | vals 100→100, brill. 94→84 |
| Compases con hueco grave (%) | mod. y ráp. | 10/12 (↑) | 1 | mod. 0,00 · 0,00 · 11; rap. 0,00 · 1,13 · 5,97 | P93 | P38 | 9/12 | 4/6 | vals 93→92, brill. 94→94 |
| Repeticiones «melodía variada, debajo nuevo» (%) | mod. y ráp. | 8/11 (↑) | 0 | mod. 0,00 · 60 · 100; rap. 0,00 · 69 · 100 | P92 | P24 | 9/11 | 0/5 | vals 93→92, brill. 94→94 |
| Repeticiones con el bajo igual | mod. y ráp. | 8/12 (↓) | 7 | mod. 0,42 · 0,77 · 0,92; rap. 0,35 · 0,70 · 0,90 | P2 | P76 | 7/12 | 0/6 | vals 0→0, brill. 6→25 |
| Piano que enmascara (%) | mod. y ráp. | 4/6 (↓) | 3 | rap. 28 · 44 · 63 | P3 | — | 4/6 | 4/6 | brill. 80→7 |
| Compases de regreso con bajo calcado (%) | mod. y ráp. | 8/12 (↓) | 6 | mod. 7,00 · 34 · 55; rap. 5,38 · 32 · 50 | P5 | P78 | 6/12 | 3/6 | vals 0→0, brill. 25→31 |
| Regreso del tema: bajo igual | mod. y ráp. | 6/10 (↓) | 4 | mod. 0,10 · 0,62 · 1,00; rap. 0,12 · 0,50 · 1,00 | P5 | P36 | 5/10 | 2/5 | vals 0→4, brill. 1→42 |
| Regresos «melodía literal, debajo nuevo» (%) | mod. y ráp. | 7/12 (↑) | 7 | mod. 0,00 · 0,00 · 20; rap. 0,00 · 0,00 · 24 | P100 | P44 | 7/12 | 4/6 | vals 100→44, brill. 100→100 |
| M.d. por encima del solista (%) | mod. y ráp. | 7/12 (↑) | 6 | mod. 0,00 · 0,00 · 0,00; rap. 0,00 · 0,00 · 32 | P96 | P45 | 6/12 | 0/6 | vals 100→100, brill. 75→75 |
| Compases de regreso con el mismo bajo (%) | mod. y ráp. | 7/12 (↓) | 3 | mod. 2,25 · 30 · 50; rap. 1,15 · 27 · 46 | P7 | P69 | 8/12 | 4/6 | vals 7→4, brill. 16→38 |
| Tramos que vuelven: bajo igual | mod. y ráp. | 7/12 (↓) | 2 | mod. 0,32 · 0,64 · 0,95; rap. 0,21 · 0,62 · 0,92 | P8 | P69 | 9/12 | 4/6 | vals 7→8, brill. 15→38 |
| Veces que suena la nota culminante | mod. y ráp. | 7/12 (↓) | 1 | mod. 1,00 · 3,00 · 11; rap. 1,00 · 4,00 · 20 | P10 | P50 | 10/12 | 5/6 | vals 57→15, brill. 6→6 |
| Compases variados (%) | mod. y ráp. | 6/12 (↑) | 5 | mod. 12 · 22 · 41; rap. 17 · 29 · 42 | P91 | P30 | 5/12 | 2/6 | vals 100→100, brill. 81→88 |
| Cadencias con la fórmula más común | mod. y ráp. | 6/12 (↓) | 5 | mod. 0,24 · 0,43 · 1,00; rap. 0,25 · 0,38 · 1,00 | P10 | P49 | 2/12 | 0/6 | vals 9→0, brill. 64→0 |
| Notas de la melodía ≤ ¼ de pulso (%) | mod. y ráp. | 6/12 (↓) | 1 | mod. 0,63 · 29 · 79; rap. 0,00 · 40 · 73 | P10 | P40 | 7/12 | 2/6 | vals 7→4, brill. 88→81 |
| Compases literales (%) | mod. y ráp. | 6/12 (↓) | 4 | mod. 28 · 54 · 73; rap. 22 · 51 · 63 | P13 | P65 | 3/12 | 0/6 | vals 0→0, brill. 19→25 |
| Materiales por minuto | mod. y ráp. | 6/12 (↑) | 1 | mod. 0,82 · 1,41 · 2,49; rap. 0,92 · 1,90 · 3,59 | P86 | P23 | 6/12 | 5/6 | vals 64→62, brill. 94→94 |
| Regreso del tema: literal en los c. 5–8 | mod. y ráp. | 5/10 (↓) | 1 | mod. 0,11 · 0,50 · 1,00; rap. 0,00 · 0,43 · 1,00 | P19 | P45 | 4/10 | 2/5 | vals 29→8, brill. 8→30 |
| Materiales que suenan una vez, por minuto | mod. y ráp. | 6/12 (↑) | 3 | mod. 0,00 · 0,47 · 1,72; rap. 0,00 · 0,54 · 2,36 | P77 | P41 | 6/12 | 5/6 | vals 57→62, brill. 94→94 |
| Repetición inmediata: patrón igual | mod. y ráp. | 5/11 (↓) | 5 | mod. 0,21 · 0,50 · 0,85; rap. 0,25 · 0,56 · 0,88 | P12 | P75 | 4/11 | 2/5 | vals 36→0, brill. 23→38 |
| Escalón: cuándo se alcanza la cima previa al clímax (0–1) | mod. y ráp. | 5/12 (↑) | 4 | mod. 0,19 · 0,80 · 0,99; rap. 0,08 · 0,54 · 0,96 | P89 | P32 | 4/12 | 1/6 | vals 100→89, brill. 67→100 |
| Fórmulas cadenciales distintas | mod. y ráp. | 5/12 (↑) | 3 | mod. 0,10 · 3,50 · 7,00; rap. 1,00 · 5,00 · 9,50 | P88 | P55 | 2/12 | 0/6 | vals 93→100, brill. 56→84 |
| Cadencias con la llegada más común | mod. y ráp. | 5/12 (↓) | 4 | mod. 0,33 · 0,50 · 1,00; rap. 0,31 · 0,50 · 1,00 | P15 | P46 | 0/12 | 0/6 | vals 3→6, brill. 50→21 |
| Obra en tramos que vuelven (%) | mod. y ráp. | 5/12 (↓) | 3 | mod. 0,14 · 0,39 · 0,61; rap. 0,11 · 0,41 · 0,60 | P17 | P46 | 1/12 | 0/6 | vals 0→0, brill. 41→31 |
| Plantilla de bajo | mod. y ráp. | 5/12 (↑) | 1 | mod. 0,00 · 0,00 · 0,16; rap. 0,00 · 0,04 · 0,14 | P78 | P41 | 2/12 | 1/6 | vals 93→100, brill. 34→34 |
| Compases con roce largo (%) | mod. y ráp. | 5/12 (↑) | 5 | mod. 0,00 · 0,59 · 9,65; rap. 0,00 · 1,15 · 9,19 | P76 | P32 | 5/12 | 0/6 | vals 100→96, brill. 31→69 |
| Bajo: notas por pulso | mod. y ráp. | 5/12 (↓) | 2 | mod. 0,77 · 1,51 · 2,39; rap. 0,90 · 1,67 · 2,49 | P24 | P38 | 2/12 | 0/6 | vals 7→8, brill. 16→62 |
| Notas de la melodía ≥ 2 pulsos (%) | mod. y ráp. | 5/12 (↑) | 3 | mod. 0,00 · 1,25 · 5,90; rap. 0,00 · 1,35 · 9,65 | P75 | P57 | 5/12 | 0/6 | vals 100→100, brill. 69→56 |
| Notas de la melodía por pulso | mod. y ráp. | 5/12 (↓) | 4 | mod. 1,12 · 1,64 · 3,14; rap. 0,93 · 1,90 · 2,81 | P42 | P50 | 5/12 | 0/6 | vals 0→0, brill. 75→56 |
| Regreso del tema: literal en 8 c. | mod. y ráp. | 4/10 (↓) | 3 | mod. 0,24 · 0,62 · 1,00; rap. 0,18 · 0,55 · 1,00 | P27 | P50 | 3/10 | 1/5 | vals 58→38, brill. 3→45 |
| Tramos que vuelven: distancia del compás que cambia | mod. y ráp. | 4/10 (↓) | 0 | mod. 0,33 · 0,70 · 0,88; rap. 0,44 · 0,80 · 0,93 | P59 | P55 | 4/10 | 2/5 | brill. 61→6 |

### Por dimensión

| | Dimensión | Lentas fuera (≥ 1 medida · ≥ 2) | Maestros lentos fuera (misma regla) | Mod. y ráp. fuera (≥ 1 · ≥ 2) | Maestros mod. y ráp. fuera | Peor percentil (mediana) |
|---|---|---|---|---|---|---|
| A | Regreso y repetición: cambia lo de debajo, la melodía se queda | 16/17 · 14 | 43 % | 12/12 · 12 | 43 % | lentas P0; mod. y ráp. P0 |
| B | Células de 4 notas que vuelven (economía motívica) | 2/17 · 1 | 13 % | 12/12 · 9 | 15 % | lentas P30; mod. y ráp. P0 |
| C | Cadencias: variedad de fórmulas y llegadas | 13/17 · 10 | 20 % | 10/12 · 4 | 25 % | lentas P3; mod. y ráp. P0 |
| D | Superficie de la melodía: sin notas rápidas ni saltos grandes, por grados | 17/17 · 11 | 32 % | 8/12 · 5 | 36 % | lentas P3; mod. y ráp. P6 |
| E | Disonancia en el pulso: retardos, apoyaturas y roces | 11/17 · 10 | 28 % | 6/12 · 3 | 24 % | lentas P6; mod. y ráp. P12 |
| F | Bajo de saltos de 4.ª y 5.ª | 10/17 · 4 | 30 % | 1/12 · 0 | 31 % | lentas P8; mod. y ráp. P32 |
| G | Registro: hueco grave y melodía dentro del piano | 9/17 · 0 | 20 % | 10/12 · 1 | 19 % | lentas P5; mod. y ráp. P7 |
| H | La cima: una sola vez y alcanzada en escalera | 8/17 · 0 | 23 % | 8/12 · 4 | 19 % | lentas P16; mod. y ráp. P9 |

## 4. Las dimensiones, ordenadas

El orden sale de la tabla «Por dimensión», con tres criterios:
- cuántas obras caen fuera, frente a la tasa de los maestros con la misma regla;
- lo lejos que caemos (el peor percentil en la mediana);
- si los menores van al otro lado o están en banda. Si están en banda, el rasgo es nuestro y no del oficio de menor.

| Puesto | Dimensión | Por qué ahí |
|---|---|---|
| 1 | A. Regreso y repetición | 28/29 obras fuera, 26 en ≥ 2 medidas; P0 en la mediana; los menores, al otro lado (patrón del regreso en P88) |
| 2 | B. Economía motívica (moderado y rápido) | 12/12 fuera frente al 15 % de los maestros; P0; los menores en P64, en banda; se mantiene frente a la cuerda y piano |
| 3 | C. Cadencias variadas | 13/17 lentas y 10/12 rápidas frente al 20–25 %; menores en P50 |
| 4 | D. Superficie melódica lenta | 17/17 frente al 32 %; también frente a la cuerda y piano (17/17 en notas cortas); menores en P40–50 |
| 5 | E. Disonancia en el pulso (lento) | 11/17 frente al 28 %, y 10 en ≥ 2 medidas; menores en P48 |
| 6 | F. Bajo de 4.ª y 5.ª (lento) | 10/17 frente al 30 %; **empeora** de m24 a m31 (ρ = +0,59) |
| 7 | G. Registro | 10/12 rápidas con hueco grave; en lo lento ya se corrigió desde m28 |
| 8 | H. La cima | 8/17 y 8/12; los menores, al otro lado en el escalón (P32) |

### A. Regreso y repetición: debajo cambia, la melodía se queda (estudiado; falta lo rápido)

- **Lento.** Ya descrito en el estudio de la repetición. La 2.ª frase repite la melodía literal en sus c. 1–4 en 16 de 17 obras
  (P94; el maestro, mediana 0). Los tramos que vuelven llevan el patrón igual en P0 (11 de 16) y el bajo igual en P12. Los
  regresos «melodía literal, debajo nuevo» están en P98.
- **La m31 del violín** es la única versión que entra: patrón P85, bajo P88, 2.ª frase P76. El arreglo funciona sobre su
  objetivo.
- **Moderado y rápido**, sin estudiar:
  - patrón del regreso, P1 (10 de 12) y patrón del tema, P4 (10 de 10); también frente a los maestros de cuerda y piano (6 de 6 y 5 de 5);
  - **pasajes repetidos rearmonizados**: 0,33–1,0 en 10 de 12, frente a un P90 de 0,34 (P96 en la mediana);
  - compases de regreso con el mismo bajo, P7.

  La m29 corrigió el rearmonizado del neoclásico (P97 → P17), pero el vals sigue en P100.
- **Los menores van al revés** (patrón P88, bajo P69–78). Esto es lo que explica que el evaluador se invierta. La meta es la
  banda: «más literal debajo», sin pasarse al calco del menor.

### B. Economía motívica de la melodía en lo moderado y lo rápido (nuevo)

- **Las cifras.**
  - Células de 4 notas (intervalos) que reaparecen: el 46–74 % de nuestras obras, frente a la mediana del 92 % (rápido) y
    el 95 % (moderado) de los maestros. Es P0 en 11 de 12 y 9 bajo P5. Contra los maestros de cuerda y piano, 5 de 6.
  - Con el ritmo (intervalo y duración): el 8–55 % frente al 86–89 %, P1 (10 de 12).
- **No es la longitud.** Sale igual con los maestros de ×½–×2 compases y con los de todo el grupo (12/12).
- **No es procedencia.** Los cuerda y piano rápidos van del 64 % al 99,9 % (mediana del 90 %). Los menores, P64–65, en banda.
- **Es la versión, no la obra.** No mejora de m24 a m29: P0 → P0 en el vals y en el brillante.
- **En lo lento estamos en banda:** el maestro lento reutiliza menos (mediana del 58 % con el ritmo). Pero el violonchelo baja
  versión a versión (52 → 20 %) y el Nocturno está en P7.
- **Las medidas vecinas:**
  - la nota culminante suena una sola vez en casi todas (P10; maestros rápidos, mediana 4);
  - eco: más compases variados (P91) y menos literales (P13);
  - el idiolecto de la melodía (`idiolecto.py`, sin carácter) cae bajo la mediana de los maestros pedagógicos en 25 de 29
    obras (mediana P28). Es una señal débil, pero va en el mismo sentido.
- **Lectura.** El maestro rápido escribe con 2–3 células que se repiten, se transportan y se encadenan; casi toda la línea es
  reaparición. Nosotros inventamos la línea compás a compás. El ritmo sí vuelve (la célula rítmica dominante y los ritmos por
  8 c. están en banda), pero cambia el perfil de intervalos.

### C. Cadencias demasiado variadas

- **Lento.**
  - Entropía de fórmulas: P97 (11 de 17; 10 de 17 contra la cuerda y piano).
  - Fórmulas distintas: P92 (11 de 17); llegadas distintas, P95.
  - Cadencias con la llegada más común: el 29–50 % de las nuestras, frente a una mediana de 0,67 (P7, 9 de 17).
  - Empeora en el violonchelo: la entropía pasa de P59 en m24 a P97 en m31.
- **Moderado y rápido.**
  - Cadencias repetidas literalmente: **0 %** en 5 de 6 (P1), frente a la mediana del 69–91 %.
  - Fórmula más común: P10 (6 de 12).
- **Los menores, en P50**: es un rasgo nuestro.
- **Lectura.** Los maestros lentos cierran casi todas las frases con la misma fórmula y la misma llegada:
  - Chopin op. 27/2: 2 de 2;
  - Dvořák op. 75/4: 3 de 4;
  - Beethoven op. 13/2: V7–I en 6 de 9;
  - Schumann op. 28/2 y Mendelssohn op. 19/6: 2 de 3.

  En lo rápido, la cadencia vuelve literal con el tema. La jerarquía se hace con la posición y la fuerza, no con la fórmula.

### D. Superficie de la melodía lenta: sin disminución, por grados, en una dirección

- **Notas de ≤ ¼ de pulso.** El 0–7 % en nuestras obras, frente a la mediana del 51 % (P6). Caen fuera 10 de 17 frente a los
  maestros de su longitud, 13 de 17 frente a todo el grupo y **17 de 17 frente a la cuerda y piano** (mediana del 57 %, P10 ≈ 9 %).
  No es formato: es lo que más se sostiene de todo el estudio.
- **Saltos de ≥ 7.ª:** 0 % en casi todas, frente a la mediana del 3,4 % (P9, 11 de 17).
- **Grado conjunto:** el 63–84 % frente al 54 % (P97, 10 de 17).
- **Notas por pulso:** bajas (P14). **Notas de ≥ 2 pulsos** y **rachas en una dirección:** altas (P78–88; el violín, 7–8 de 8).
- **Síncopas:** altas (P90, 8 de 17).
- **Los menores**, en P40–50 (saltos, P28): no es oficio de menor; es nuestro.
- **En lo moderado y lo rápido**, el vals, el neoclásico y la Tarantela tienen un 0 % de notas cortas (6 de 12).
- **Lectura.** Nuestra melodía lenta es una línea de notas de pulso y más largas, por grados, hacia una meta. Es lo que piden
  `mel.olas` y `mel.duracion`, sin la capa de disminución (paso, bordadura, grupeto, *fioritura*) que el maestro pone encima.
  Esa capa es justo lo que el maestro varía en el regreso: Mozart K 379, Beethoven op. 13/2, Chopin op. 27/2 o el Bach de la
  BWV 1017/1.

### E. Disonancia en el pulso (lento, sobre todo el violín)

- **Las cifras.**
  - Pulsos con disonancia en la melodía: P91 (9 de 17; 12 de 17 contra la cuerda y piano).
  - Retardos por 8 c.: P90 (8 de 17).
  - Apoyaturas por 8 c.: alto en el violín (6 de 17).
- **Compases con roce largo** (`calibrar_escritura`): el violín m29–m31 llega al 29–32 % de los compases, frente a un P90 del
  6,8 %. En total, 9 de 17.
- **La tendencia.** Mejora en el violonchelo (disonancia P95 → P64; roce P97 → P32). En el violín, no.
- **Moderado y rápido:** el vals y el neoclásico tienen roces en P96–100.
- **Los menores**, en P48: no van a ningún lado.
- **Lectura.** Coincide con el defecto C de G1, «choques sin preparar», que aparece en 10 de 10 de sus críticas. Los maestros lentos de
  disonancia baja la concentran en la cadencia y el clímax: Schubert D 899/3 (1,2 %), Dvořák op. 75/4 (1,7 %), Schumann op. 28/2
  (3,6 %). En los de disonancia alta (Field H 37, Chaikovski op. 37/1 y Chopin op. 27/2, 23–26 %), hay que ver si va en notas
  cortas, de paso, o en notas largas como la nuestra; Chopin op. 27/2 tiene el 74 % de notas cortas.

### F, G y H (para después)

- **F. Bajo de saltos de 4.ª y 5.ª en lo lento.**
  - De m28 a m31 está en P82–100 (38–43 %, frente a la mediana del 18,5 %), con el bajo por grado y las fundamentales por grado
    bajos. Es la única dimensión que **empeora con las versiones** (ρ = +0,59).
  - Hipótesis: el dúo «melodía y bajo en el pulso estructural» empuja a un bajo de fundamentales que saltan. Hay que comprobarlo
    antes de proponer nada.
  - En lo rápido: la plantilla de bajo, alta en 5 de 12, y las notas del bajo por pulso, bajas en 5 de 12.
- **G. Registro.**
  - Hueco grave en 10 de 12 obras moderadas y rápidas (el 10–45 % de los compases, frente a un P90 del 6–11 %; 4 de 6 contra la
    cuerda y piano).
  - Separación entre melodía y acompañamiento baja en todas las versiones del violonchelo (P0–P5; P0 desde m28): el violonchelo
    canta dentro del piano.
  - El hueco grave lento ya se corrigió desde m28. Coincide con el defecto C2 de G1 (huecos de registro, 9 de 10).
- **H. La cima.**
  - Escalón alto: la cima previa al clímax se alcanza tarde, subiendo por escalones (lento 8 de 17; rápido 5 de 12).
  - Nota culminante una sola vez: P10 en lo moderado y lo rápido, frente a una mediana de 3–4 ataques.
  - Los menores, al otro lado (escalón P32): aquí la banda es estrecha y se puede invertir.

## 5. Los estudios que se proponen

Cada estudio sigue el modelo del de la repetición:
1. leer a mano 6–10 maestros del carácter;
2. medir lo nuevo con un script de prueba;
3. formular la hipótesis de una m32 que mueva **una sola dimensión** y comprobarla con estas mismas medidas antes de ningún juez.

### Estudio 1. Economía motívica en lo rápido (B)

**Qué leer.**
- Cuerda y piano con reutilización alta: Händel HWV 370/2 y 370/4 (99 %), HWV 361/4 (84 %), Rieding op. 35 (66 %; es el
  modelo pedagógico de nuestros encargos), Mozart K 379 *allegro* y Beethoven op. 30/2, final.
- Piano: Schumann op. 68/7 y 68/16, Mendelssohn op. 53/5, Grieg op. 12/7 y Schubert D 780/3 (84 %, con las cadencias
  literales en el 91 %).
- Como contraste, los bajos: Bach BWV 1017/2 (58 %) y Händel HWV 361/2 (48 %).

**Qué medir.**
- Cuántas células distintas dan el 80 % de la melodía (concentración).
- Cómo reaparece cada célula: igual, transportada (secuencia o eco a otra altura), invertida, o con el mismo intervalo y
  otro ritmo.
- La distancia entre reapariciones, y si la célula del tema sigue en B.
- Separar las dos cosas que confunde `mel.motivo`. «Ritmo fijo, altura móvil» puede querer decir «la misma forma a otra altura»,
  que es la economía, o «otros intervalos», que es nuestra invención compás a compás.

**Hipótesis m32** (vals y rápido-brillante). La melodía se construye con 2–3 células del tema y sus transportes; ≥ 85 % de
las células de 4 notas reaparecen. El contraste de B sigue yendo por la textura y el pie rítmico (`forma.b-pie-rapido`).
Predicción, para que la versión cuente como prueba:
- células y reutilización en banda (≥ P25);
- eco.lit sin subir del P75 y [escalera] sin saltar;
- [un solo ritmo], sin saltar.

### Estudio 2. El regreso en lo rápido y el umbral de rearmonización (A)

**Qué leer.** Los regresos y las repeticiones inmediatas de Rieding op. 35, Händel HWV 370/4, Mozart K 379 *allegro* y
K 478/1, Beethoven op. 30/2, final, y op. 69/3, y Schubert D 780/3. En cada regreso: el patrón del acompañamiento, el bajo,
la armonía y la melodía (literal, adornada o transportada).

**Qué medir.** La configuración del estudio de la repetición (`rep.config_*`), pero en lo rápido. La rearmonización, por
pasaje y por posición: antecedente frente a consecuente, regreso cercano frente a lejano.

**Hipótesis m32.** En los regresos, el patrón y el bajo literales (≥ 0,8) y la rearmonización ≤ 0,3, como hizo la m31 del
violín en lo lento. Predicción: el patrón del tema y del regreso pasan a ≥ P25 sin bajar del P10 los compases variados.

### Estudio 3. Una fórmula para casi todas las cadencias (C)

**Qué leer.** Lentos con poca variedad: Chopin op. 27/2, Dvořák op. 75/4, Beethoven op. 13/2, Schumann op. 28/2 y
Mendelssohn op. 19/6. Como contraste, Dvořák op. 75/1 (12 cadencias, entropía 2,75) y Schubert D 899/3. En lo rápido:
Schubert D 780/3, Rieding op. 35 y Schumann op. 68/7.

**Qué medir.**
- Cada cadencia: su fórmula, su llegada y su posición en la forma (fin de frase del tema, de sección, final).
- Si la fórmula repetida coincide con la melodía repetida. Si es así, la cadencia literal viene sola con el regreso literal (A).
- Cómo se gradúa la final: extensión, 6/4 cadencial, pedal o plagal añadida, en vez de otra fórmula.

**Hipótesis m32 lento** (violonchelo). Una fórmula y una llegada para todas las cadencias internas, repetida con el tema. La
final se gradúa por extensión. Predicción: la entropía y las fórmulas distintas pasan a ≤ P75 y la llegada más común, a ≥ P25,
sin que salte `validar_plan.py` (CAP seguidas).

### Estudio 4. El regreso por disminución: la superficie de la melodía lenta (D, unido a A)

**Qué leer.**
- Lentos con muchas notas cortas: Mozart K 379 *adagio* (57 %), Bach BWV 1017/1 (51 %), Dvořák op. 75/2 (57 %),
  Chopin op. 9/2 (55 %) y op. 27/2 (74 %), Beethoven op. 13/2 (95 %) y Schubert D 899/3 (97 %).
- Como contraste, los lentos de notas largas: Mendelssohn op. 19/6 (1 %), Grieg op. 46/2 (0 %) y Dvořák op. 75/1 (8 %).

**Qué medir.**
- Dónde van las notas cortas: el tipo de nota ajena (paso, bordadura, grupeto, escapada) y su sitio en la frase (antes de la
  cadencia, en la nota larga, en el regreso).
- La proporción de notas cortas en la primera exposición frente al regreso: ¿el maestro disminuye al volver?
- El salto de ≥ 7.ª: cuántos hay por obra y dónde (tras una nota larga, hacia la cima).

**Hipótesis m32 lento** (violín, sobre la m31). En el regreso del tema, el piano y el bajo literales, como la m31, y la
melodía adornada por disminución (paso, bordadura y grupetos en notas de ¼ de pulso), con un salto de 7.ª u 8.ª por sección.
Predicción:
- las notas cortas pasan de P6 a ≥ P25;
- el grado conjunto, a ≤ P90;
- [regreso literal] no salta, porque la melodía sigue reconociéndose.

Es la síntesis de A y D: el maestro varía arriba, no debajo.

### Estudio 5. Dónde va la disonancia (E)

**Qué leer.** Los mismos lentos de la tabla de C, separados por disonancia:
- baja: Schubert D 899/3, Dvořák op. 75/4 y Schumann op. 28/2;
- alta: Field H 37, Chaikovski op. 37/1, Chopin op. 27/2 y Mozart K 379 *adagio*;
- y, de la cuerda y piano, Mozart K 478/2 y Händel HWV 370/1.

**Qué medir.** Cada disonancia en el pulso:
- el tipo (retardo preparado, apoyatura, paso acentuado) y su duración en pulsos;
- su preparación y su resolución;
- la voz con la que choca: el bajo o la voz interior del piano;
- su sitio en la frase: en la cadencia o el clímax, o en cualquier sitio.

Y, aparte, los roces largos (`escr.roce largo`) entre la melodía y el piano.

**Hipótesis m32 lento** (violín). La disonancia larga solo en la aproximación a cada cadencia y en el clímax, y ningún roce
largo con la voz interior. Predicción:
- la disonancia en el pulso pasa a ≤ P75 y el roce largo, a ≤ P90;
- las apoyaturas por gramática (`gram.apoy`) siguen en banda, sin que salte [sin apoyaturas].

## 6. Medidas que se contradicen con nuestras reglas

| Regla o aviso | Lo que pide | Medida que empuja fuera | Evidencia |
|---|---|---|---|
| `mel.motivo` («ritmo fijo, altura móvil») | Fijar el ritmo de la célula y mover las alturas | Células de 4 notas que reaparecen (B) | Ritmo en banda; intervalos en P0 en lo rápido |
| `sup.suelos-rapido` («ninguna figura que domine») y `forma.b-pie-rapido` | Vocabulario rico, B con otro pie | Células (B) | El maestro rápido es muy económico: células al 92 % |
| Aviso `[melodía]` células (umbral del 40 %, `analisis_oficio.py`) | | Células (B) | El umbral sale de todo el corpus (40–91 %). El P10 de los maestros rápidos es el 80 %: es un aviso flojo, como el de la rearmonización |
| `rep.inmediata`: [repetición rearmonizada] a 0,50 en lo rápido | | Pasajes rearmonizados (A) | El P90 del maestro es 0,31–0,34, y el propio comentario de `analisis_bajo.py` lo dice; con 0,50 pasan 10 de 12 obras que están fuera |
| `rep.regreso`, `bajo.regreso` («el bajo es la primera capa que cambia»; ≥ 0,6 de regresos con una capa cambiada) | Cambiar lo de debajo en el regreso | Patrón y bajo del regreso (A) | Lento P0–P12, rápido P1–P8: cambiamos más que el maestro |
| `rep.regreso-literal` (≥ 50 % de los regresos del tema literales) | La melodía literal en el regreso | 2.ª frase literal y «literal–nuevo» (A, D) | Con `bajo.regreso`, da la configuración contraria a la del maestro |
| `cad.formula` («no todas por la misma fórmula»), [cadencia de fórmula] (solo techo), [cadencias] (`cadencia_misma`) | Variar las fórmulas | Entropía y llegada común (C) | Lento P97; rápido, 0 % de cadencias literales |
| `mel.grados` (≈ 55 % de grados) y `mel.olas` (una dirección larga) | Línea por grados hacia la meta | Grado conjunto (P97) y rachas (P88) (D) | Nos pasamos de grado; la «dirección larga» sin disminución da rachas |
| `mel.salto` (del 5.ª–8.ª, uno por frase) | Salto amplio | Saltos de ≥ 7.ª (D) | La regla está, pero no se cumple: 0 % en casi todas; no hay aviso que lo cuente |
| `mel.apoyaturas` y [sin apoyaturas]; `mel.verticalidad` | Apoyatura o retardo en la nota larga de tiempo fuerte | Disonancia en el pulso y roce largo (E) | El aviso solo empuja hacia arriba; nada frena el exceso |
| `mel.cima` y `clim.registro`, [cima reservada] | La cima es opcional, «no una ley» | Nota culminante una vez y escalón (H) | El aviso salta al gastar la cima y nadie pide volver a ella: la cima reservada se ha vuelto ley de hecho |

Patrón común: **las reglas que piden variar están bien puestas contra el pastiche de LLM** (lo varía todo en la superficie). Pero
nosotros variamos donde el maestro repite: lo de debajo en el regreso, las fórmulas de cadencia y los intervalos de la célula. Y
repetimos donde el maestro varía: la superficie de la melodía.

## 7. Lo que ya está en banda (no tocar)

Están en banda en ambos caracteres y en casi todas las obras:
- las bandas del dúo melodía y bajo (`b_cambia_pc`, `e_oblicuo`, `iv_otro`; con el movimiento contrario algo alto en lo rápido,
  4 de 12);
- las apoyaturas por gramática (`gram.apoy`) y los acordes invertidos;
- la voz interior del piano en lo lento;
- la línea larga;
- los ritmos distintos por 8 c. y la célula rítmica dominante.

Las paralelas de pulso a pulso caen sobre P90 en 10 de 17 obras lentas, pero solo en 1 sin control de longitud y en 2 frente a la
cuerda y piano. Es un efecto del tamaño, no un rasgo.

Todo esto tiene regla y aviso calibrados con el corpus. El método funciona donde mide bien. Lo que falta son medidas y avisos
de B, C, D y E, y corregir el umbral de A en lo rápido.

## 8. Límites

- **Las versiones no son independientes.** Las 16 obras lentas del examen son 2 encargos; m29–m31 derivan de m29. Un 16 de 17
  es, en rigor, «los dos encargos y el Nocturno».
- **Pocos maestros de cuerda y piano**: 13 lentos, 15 rápidos y solo 4 moderados. La comprobación de formato es débil en lo
  moderado.
- **La melodía en el piano solo** es la línea superior de la m.d., que a veces incluye figuración. Por eso se compara aparte con la
  cuerda y piano; D se sostiene ahí y E también.
- **La Humoresque** se etiqueta moderada por el encargo, pero su tempo (68,6 negras por minuto) es lento.
- **El idiolecto** no está separado por carácter, y por eso solo se usa como señal de apoyo.
- **Estar en banda no es ser maestro.** El evaluador de banda se invierte frente al menor. Las dimensiones en que el menor va al
  otro lado (A y el escalón de H) son las más delicadas: hay que entrar en banda, no cruzarla.
- **Sin el plan**, lo que se mide es lo que suena, no lo que se planeó. Las cadencias salen de la detección automática de
  `analisis_gramatica`, que puede perder alguna.

## Apéndice. Código y datos

Scripts en el *scratchpad* (`<scratchpad>\perfil\`), sin tocar
`herramientas/`:

**`medir.py`.**
- Reúne las 29 obras nuestras con su `.ly` y su plan (solo para la tonalidad), los 168 maestros de `corpus.toml` y las 51
  pedagógicas.
- Mide cada pieza con las funciones públicas de las calibraciones:
  - `analisis_bajo.medir`, `analisis_forma.medir` y `analisis_gramatica.medir`;
  - `calibrar_paralelas.medir`, `calibrar_figura.medir` y `analisis_repeticion.medir` + `planas`;
  - `calibrar_escritura.resumen`, `calibrar_oficio` y `calibrar_global.medir`;
  - `calibrar_economia.medir` y `calibrar_caracter.medir_pieza`;
  - `perfil_estilo.Medidor`.
- Cada paso va aislado: un fallo deja la medida vacía, no la pieza. Salida: `medidas.jsonl` (197 piezas: 168 maestros y 29
  nuestras) y `pedagogico.jsonl` (83 piezas del corpus pedagógico, entre ellas las 51 de los menores). Unos 3 s por pieza; se lanza con `--procesos`.

**`tabla.py`.**
- Excluye recuentos, longitud, tempo, dinámicas y redundantes, y marca la procedencia.
- Calcula el percentil de cada obra frente a los maestros de su carácter y de ×½–×2 compases (con ampliaciones), sin control de
  longitud y frente a solo la cuerda y piano.
- Por medida y conjunto (lento o no lento): el lado mayoritario, k fuera, p binomial (p = 0,1 por lado), la mediana de nuestras
  obras y de los menores, la tendencia m24 → m31 y m24 → m29, y la ρ con la versión.
- Calcula también la tasa de medidas fuera de cada maestro frente a los demás.
- Salida: `percentiles.csv`, `resumen.json` y `tasas.json`.

**`dimensiones.py`.** Agrupa las medidas núcleo en las dimensiones A–H. Cuenta las obras con ≥ 1 y ≥ 2 medidas fuera por el
lado nuestro, y la tasa de maestros fuera con la misma regla. Salida: `dimensiones.json`.

**`idiolecto_todas.py`.** Pasa `herramientas/idiolecto.py` a cada obra nuestra. Salida: `idio/*.md` e `idiolecto.json`.

**`tabla_md.py`.** Genera las tablas del §3.

Regla del percentil (`tabla.py`):

```python
def pct(xs, v):            # los empates cuentan la mitad
    return 100 * (sum(x < v for x in xs) + sum(x == v for x in xs) / 2) / len(xs)

def referencia(maestros, car, n_comp):
    for f in (2, 3):       # ×½–×2; si hay < 12, ×⅓–×3; si no, todo el carácter
        xs = [m for m in maestros if m.car == car and n_comp / f <= m.n <= n_comp * f]
        if len(xs) >= 12:
            return xs
    return [m for m in maestros if m.car == car]
```
