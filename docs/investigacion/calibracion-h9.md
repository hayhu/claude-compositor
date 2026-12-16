# Calibración de las comprobaciones de oficio (H9, 14-12-2026)

`herramientas/analisis_oficio.py` añade al analizador las comprobaciones de los defectos más
frecuentes del inventario (`inventario-defectos.md`). Cada umbral sale de medir las 19 obras reales
del corpus (`repertorio/corpus.toml`) y las nuestras con:

```
python -m herramientas.calibrar_oficio obras/<a>/<a>.ly ...
```

Columnas:
- **comp:** número de compases.
- **figura:** la racha más larga de la misma figura de acompañamiento, en compases. Se compara cada
  medio compás por ritmo, número de notas y contorno.
- **figura_pct:** % de compases dentro de rachas de 4 o más.
- **bajo_racha** y **bajo_comun:** la racha más larga con el mismo ritmo de bajo, y el % de
  compases con el ritmo más común.
- **regreso_bajo:** % de compases cuyo bajo calca nota a nota un tramo anterior de 4 compases.
- **regreso_igual:** la parte de *regreso_bajo* en que también se repite la melodía.
- **encima:** % de pulsos en que la m.d. del piano tapa al solista. Cuenta el unísono siempre; ir por
  encima solo cuenta si el solista es el violín.
- **terceras:** % de 3.as entre los intervalos de la melodía.
- **celulas:** % de células de 4 notas que reaparecen.
- **inversion:** % de acordes del plan en inversión. Solo hay dato en nuestras obras, porque el
  corpus no tiene plan.

En nuestras obras, la melodía se mide en el instrumento que la lleva en cada sección según el plan.

| Pieza | comp | figura | figura_pct | bajo_racha | bajo_comun | regreso_bajo | regreso_igual | encima | terceras | celulas | inversion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| arioso-bach | 20 | 3 | 0 | 5 | 55 | 0 | 0 | 42 | 20 | 51 | — |
| bach-air | 19 | 3 | 0 | 11 | 84 | 0 | 0 | 0 | 15 | 40 | — |
| bach-brandenburgo1-adagio | 39 | 3 | 0 | 8 | 49 | 0 | 0 | 0 | 12 | 74 | — |
| handel-cara-sposa | 90 | 4 | 4 | 15 | 55 | 0 | 0 | 0 | 11 | 58 | — |
| vivaldi-rv356-largo | 14 | 0 | 0 | 4 | 43 | 0 | 0 | 0 | 7 | 78 | — |
| vivaldi-rv356-nachez | 14 | 2 | 0 | 4 | 50 | 0 | 0 | 11 | 7 | 76 | — |
| vivaldi-invierno-largo | 18 | 11 | 83 | 17 | 94 | 0 | 0 | 0 | 6 | 55 | — |
| vivaldi-rv519-largo | 12 | 2 | 0 | 6 | 75 | 0 | 0 | 0 | 14 | 61 | — |
| vivaldi-rv549-largo | 43 | 7 | 28 | 3 | 36 | 9 | 9 | 0 | 14 | 82 | — |
| vivaldi-rv578-larghetto | 48 | 5 | 10 | 5 | 29 | 0 | 0 | 0 | 13 | 72 | — |
| vivaldi-rv310-largo | 32 | 4 | 12 | 4 | 53 | 0 | 0 | 0 | 17 | 54 | — |
| vivaldi-primavera-largo | 39 | 38 | 97 | 38 | 97 | 21 | 0 | 0 | 34 | 43 | — |
| vivaldi-verano-adagio | 22 | 6 | 45 | 0 | 25 | 0 | 0 | 0 | 16 | 19 | — |
| dvorak-op75-1 | 80 | 8 | 58 | 6 | 25 | 20 | 20 | 0 | 13 | 91 | — |
| dvorak-op75-2 | 77 | 4 | 10 | 6 | 23 | 5 | 5 | 0 | 12 | 72 | — |
| dvorak-op75-3 | 47 | 3 | 0 | 8 | 38 | 0 | 0 | 0 | 15 | 73 | — |
| dvorak-op75-4 | 40 | 0 | 0 | 3 | 22 | 0 | 0 | 0 | 13 | 75 | — |
| dvorak-op96-lento | 97 | 10 | 31 | 10 | 41 | 4 | 0 | 0 | 18 | 58 | — |
| dvorak-sinf9-largo | 127 | 3 | 0 | 10 | 22 | 0 | 0 | 0 | 25 | 62 | — |
| intermezzo-primera-luz | 70 | 8 | 33 | 10 | 37 | 0 | 0 | 3 | 26 | 40 | 31 |
| lamento-camino-alto | 48 | 7 | 50 | 11 | 56 | 0 | 0 | 0 | 16 | 40 | 35 |
| romanza-en-vela | 50 | 7 | 32 | 17 | 56 | 0 | 0 | 22 | 26 | 29 | 31 |
| arioso-en-re | 21 | 0 | 0 | 4 | 43 | 0 | 0 | 14 | 25 | 35 | 40 |
| largo-en-do | 17 | 4 | 24 | 4 | 59 | 0 | 0 | 20 | 28 | 37 | 31 |
| romanza-en-sol-v7 | 44 | 8 | 32 | 6 | 61 | 18 | 0 | 13 | 30 | 61 | 18 |
| romanza-en-sol-v9 | 44 | 8 | 32 | 8 | 52 | 0 | 0 | 6 | 32 | 60 | 31 |
| romanza-en-sol | 44 | 8 | 32 | 8 | 66 | 9 | 0 | 6 | 30 | 60 | 21 |

## Qué separa nuestras obras de las reales, y qué no

| Medida | Corpus | Nuestras | Umbral del aviso |
|---|---|---|---|
| Bajo con el ritmo más común (estilo no barroco) | Dvořák 22–41 % | 37–66 % | > 45 % |
| Racha con el mismo ritmo de bajo | Dvořák ≤ 10 | hasta 17 («En vela») | ≥ 12 |
| Bajo calcado nota a nota bajo otra melodía | Dvořák ≤ 4 % | Romanza 9–18 % | > 10 % |
| m.d. que tapa al violín | Dvořák 0 % | «En vela» 22 %, Romanza v7 13 % | > 10 % |
| 3.as en la melodía | 6–20 % (salvo Primavera 34 %) | 16–32 % | > 25 % |
| Células que reaparecen | 40–91 % (salvo Verano 19 %) | 29–61 % | < 40 % |
| Acordes invertidos | Dvořák ≈ 43 %, Vivaldi ≈ 29 % (`perfil_estilo`) | 18–40 % | < 30 % (barroco < 20 %) |

**Lo que no nos distingue.** La misma figura de acompañamiento durante muchos compases: Dvořák la
mantiene en el 58 % de los compases de la op. 75 n.º 1, y Vivaldi construye movimientos enteros
sobre un ostinato (Primavera, 97 %). Por eso `[acompañamiento]` solo avisa a partir de 12 compases
seguidos: es un tope, no un rasgo nuestro. Los jueces del falsificador llamaron «plantilla» a las
octavas quebradas de la Romanza v9 (6 compases), pero Dvořák hace lo mismo.

**El bajo calcado con tolerancia.** Al principio se contaba también el bajo casi igual, con un compás
retocado de cada cuatro. Con esa regla, Dvořák calca en el 9–26 % de los compases: es la variación de
la melodía sobre el mismo bajo, una técnica clásica. Nota a nota, en cambio, Dvořák no pasa del 4 % y
nosotros llegamos al 18 %. Se avisa solo del calco exacto.
Lección: **no todo lo que un juez del falsificador llama delator lo es**. Antes de convertirlo en
regla, se mide en el repertorio.

**El regreso literal** (melodía y bajo idénticos) no nos distingue: Dvořák lo hace en el 20 % de la
op. 75 n.º 1. Solo se avisa a partir del 25 %, y el oyente sigue siendo quien juzga si cansa.

## Comprobaciones sin calibrar en el corpus

El corpus no tiene plan, así que estas se validan con la prueba sembrada
(`herramientas/pruebas/oficio-sembrado.ly`) y contra las críticas:
- `[duplicación]`: la 7.ª o la sensible en dos voces, en todo lo que dura el acorde.
- `[armonía]` ampliada: falta la 7.ª o la sensible.
- `[clímax]`: la cima es una nota de paso, o la dinámica máxima no cae en el clímax.

El crítico señaló estos tres defectos unas 12, 9 y 10 veces. Por ejemplo:
- «la 7.ª doblada en las voces extremas» (RSOL r4);
- «V7 sin sensible» (RSOL c1).

## Validación con las versiones de la Romanza

| Versión | Falsificador | Avisos de oficio |
|---|---|---|
| v7 | 60 % | bajo en rejilla 61 %, 18 % de inversiones, m.d. por encima del violín 13 %, 3.as 30 %, 3 séptimas que faltan, 3 duplicaciones |
| v8 | 80 % | bajo 61 %, 21 % de inversiones, 3.as 30 %, 2 séptimas que faltan, 3 duplicaciones |
| v9 | 100 % | bajo 52 %, 3.as 32 %, 1 séptima que falta, 3 duplicaciones |

El analizador mide el oficio (lo que el crítico y el corpus permiten comprobar), no el veredicto del
falsificador. La diferencia entre un 60 % y un 80 % de acierto de los jueces es de un juez: es ruido
(`autenticidad.md`). Las tres versiones tienen los mismos defectos de fondo: el bajo en rejilla, las
pocas inversiones, la melodía de arpegio y las 7.as que faltan o se duplican. Con estos avisos, el
compositor los habría visto en F7, sin esperar al crítico.

## Tanda 2 (14-12-2026)

| Comprobación | Corpus | Nuestras obras | Umbral |
|---|---|---|---|
| 5.as y 8.as con una voz interior, por cada 100 compases | 0 en las obras originales. Con duplicaciones: arreglos (Arioso de Franko 20, Nachez 14) y reducciones orquestales (Largo de la 9.ª 20). Además, op. 75 n.º 2: 8 | «Primera luz» 4, Arioso 10, Largo 18 | cada caso |
| 7.ª de una voz interior que no baja | — (el corpus no tiene plan) | «Primera luz» 1, Largo 1 | cada caso |
| El mismo compás transportado, eslabones seguidos | como mucho 3 (op. 75 n.º 2) | ≤ 2 | ≥ 4 |
| Tipos de color distintos en 8 compases | — | ninguna ventana con 3 o más | ≥ 3 |
| Frases cuadradas (en el plan) | — | — | ≥ 80 % de distancias de 4 u 8 compases y la mitad de las cadencias, perfectas |
| Nota más grave del bajo | Dvořák, op. 75: Re1–Re♯1; Vivaldi: La1 o más alto (el Largo de la 9.ª baja a Mi0, pero es una reducción orquestal) | «Primera luz»: Si0; Romanza v8: Si♭0 | < Re1 |

**Descartada: la dinámica que repite la vigente.** Las partituras reales la repiten a menudo para
recordarla: el Largo de la 9.ª lo hace 103 veces y el RV 578, 23. La crítica se quejaba de
«subito p estando ya en p», pero eso no se distingue de una repetición normal sin leer el texto.
La función `dinamicas_redundantes` queda en el código solo para medir.

Cómo funciona la comprobación de voces interiores:
- Cada nota de un acorde sigue a la más cercana de su misma parte, a una 5.ª como mucho, en el
  siguiente ataque. Si hay dos destinos igual de cercanos, el caso se descarta.
- Las octavas de refuerzo no cuentan: la misma nota en la misma mano, o el piano doblando al solista.
- Lo que aparece en nuestras obras son errores reales del tipo que el crítico señalaba. Ejemplos:
  - el Largo, c. 2: 8.as La♭4/La♭2 → Sol4/Sol2, con la voz interior doblando el bajo;
  - «Primera luz», c. 62: 5.as Do♯5/Sol♯5 → Si4/Fa♯5 en la m.d.

Pruebas sembradas: `herramientas/pruebas/oficio-sembrado.ly` (tanda 1) y `oficio-sembrado-2.ly` (tanda 2).

## Avisos globales (14-12-2026)

`herramientas/analisis_global.py` añade tres avisos que miran la obra entera. Salen de la tabla
«Defectos que se repiten» de `docs/hoja-de-ruta-maestria.md`. Se calibran con:

```
python -m herramientas.calibrar_global [obras/<a>/<a>.ly ...] [--md tabla.md]
```

El comando mide las piezas de `repertorio/corpus.toml` y las obras dadas, y resume por carácter
(mediana, P90 y máximo). Para recalibrar cuando entren obras rápidas reales basta con añadirlas a
`corpus.toml` con `caracter = "rapido"` y `tempo_negra` y repetir el comando. Cada pieza del corpus
lleva ahora `caracter` y `tempo_negra`: las negras por minuto de una interpretación de referencia.
Sirven para pasar a minutos, porque casi ninguna fuente trae el tempo en el MIDI.

### Cómo se mide

- **Carácter.** Es *rápido* si el tempo medio pasa de ♩ = 100, en negras por minuto. Rondó: ♩ ≈ 127;
  Tarantela: ♩. = 138, es decir, ♩ ≈ 195. La Humoresque, a ♩ ≈ 69, es *lenta*.
- **Melodía.** La misma que en H5 y H9:
  - con plan, la voz superior del instrumento de `secciones[].melodia`;
  - en el corpus, la nota más aguda de los pentagramas `melodia`.
- **Cima reservada.**
  - Con plan: la cima es la nota más aguda de la melodía entre el compás anterior al clímax y tres
    compases después. Se cuentan los compases anteriores que tocan la cima o algo a ≤ 2 semitonos.
  - Solo cuentan los compases en que la melodía la lleva **el mismo instrumento** que en el
    clímax. Sin esto, «Primera luz» daba 14 compases: el canto del piano en Fa♯6 frente al
    violonchelo que culmina en Mi5.
  - No cuenta la **subida final**: los compases justo antes del clímax cuyas cimas no bajan hacia
    él, 4 como mucho.
  - Si la melodía toca en el clímax su nota más **grave** de la obra, y no la más aguda, el clímax es
    grave y la zona se mira por abajo. Es el caso de la Humoresque (Re2). El plan puede fijarlo
    con `[climax] registro = "grave"`.
  - En el corpus, que no tiene plan, el clímax es el compás donde suena por primera vez la nota más
    aguda.
- **Fórmulas.** Se cuentan en las notas y se unen a las del plan cuando están a ≤ 1 compás:
  - **Cad64.** Sobre el bajo b, la 4.ª y la 6.ª sin la 3.ª; después, sobre el mismo bajo o su 5.ª, la
    3.ª del V. El bajo tiene que resolver (a b+5, al I6 o a una rota) o callar. Una de las dos notas
    del 6/4 debe sonar en el pulso, para no contar una escala de paso. El bajo es el «del pedal» de H5,
    así que un bajo arpegiado no cambia de bajo en cada nota. Frente al plan de nuestras 9 obras,
    encuentra 42 de los 48 Cad64 anotados (88 %). Da 8 de más, que son 6/4 sin anotar o de pedal en
    las codas.
  - **Alberti.** En una parte de acompañamiento, cuatro notas sueltas iguales de ≤ ½ pulso,
    grave–aguda–media–aguda, al menos dos veces seguidas. Cuenta una fórmula por cada 4 compases
    seguidos.
  - **7.ª disminuida sobre un pedal.** Las 4 notas del acorde, atacadas al menos 3 veces en el pulso
    (trémolo o arpegio), sobre un bajo ajeno al acorde que ya sonaba antes y sigue después.
  - **6.ª aumentada → V o Cad64.** Sobre el bajo b, b+4 y b+10. El bajo baja medio tono a un acorde
    con su 3.ª mayor o a un 6/4. Cuentan también las del plan (`It6`, `Fr6`, `Al6`) seguidas de V o
    de Cad64.
  - **Secuencia.** El mismo compás de melodía transportado 3 o más veces seguidas, con
    `escaleras` de la tanda 2.
- **Línea larga.**
  - Las frases van de cadencia a cadencia del plan. En el corpus, son ventanas de 8 compases.
  - Una frase es «compás a compás» si no cambia de figura antes de la cadencia (el valor que
    predomina en cada compás es el mismo, sin una nota de 4 veces ese valor ni un silencio de un
    pulso) o si tiene una secuencia de 3 eslabones.
  - La culminante clara (la nota más aguda en un solo sitio) se informa en la tabla, pero no entra en
    el aviso: no separa nuestras obras del corpus. Faltan en el 0–75 % de las ventanas de las piezas
    reales, y en el 0–38 % de las frases de las nuestras.

### Resultados

| Pieza | car. | ♩ | min | cima antes | Cad64 | Alberti | dim7 | 6.ª aum. | sec. | total | /min | /100 ♩ | frases | c. a c. % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| arioso-bach | lento | 32 | 2,5 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0,4 | 1,2 | 3 | 0 |
| bach-air | lento | 36 | 2,1 | 3 | 0 | 0 | 1 | 0 | 0 | 1 | 0,5 | 1,3 | 2 | 0 |
| bach-brandenburgo1-adagio | lento | 30 | 3,9 | 0 | 3 | 0 | 4 | 1 | 0 | 8 | 2,1 | 6,8 | 5 | 0 |
| handel-cara-sposa | lento | 60 | 4,7 | 0 | 4 | 0 | 1 | 0 | 0 | 5 | 1,1 | 1,8 | 9 | 0 |
| vivaldi-rv356-largo | lento | 40 | 1,4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| vivaldi-rv356-nachez | lento | 42 | 1,3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| vivaldi-invierno-largo | lento | 40 | 1,8 | 0 | 2 | 1 | 0 | 0 | 0 | 3 | 1,7 | 4,2 | 2 | 0 |
| vivaldi-rv519-largo | lento | 40 | 1,2 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0,8 | 2,1 | 2 | 0 |
| vivaldi-rv549-largo | lento | 50 | 2,6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 20 |
| vivaldi-rv578-larghetto | lento | 60 | 2,4 | 0 | 5 | 0 | 0 | 0 | 0 | 5 | 2,1 | 3,5 | 6 | 0 |
| vivaldi-rv310-largo | lento | 50 | 1,9 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0,5 | 1,0 | 4 | 0 |
| vivaldi-primavera-largo | lento | 45 | 2,6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| vivaldi-verano-adagio | lento | 45 | 2,0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| dvorak-op75-1 | lento | 100 | 3,2 | 0 | 3 | 0 | 0 | 1 | 0 | 4 | 1,2 | 1,2 | 10 | 0 |
| dvorak-op75-2 | lento | 62 | 2,5 | 0 | 2 | 3 | 1 | 0 | 1 | 7 | 2,8 | 4,5 | 10 | 20 |
| dvorak-op75-3 | lento | 94 | 2,0 | 0 | 7 | 0 | 0 | 0 | 0 | 7 | 3,5 | 3,7 | 6 | 17 |
| dvorak-op75-4 | lento | 45 | 4,0 | 3 | 5 | 1 | 5 | 1 | 0 | 12 | 3,0 | 6,7 | 5 | 0 |
| dvorak-op96-lento | lento | 56 | 5,2 | 1 | 3 | 0 | 1 | 0 | 0 | 4 | 0,8 | 1,4 | 12 | 0 |
| dvorak-sinf9-largo | lento | 42 | 12,0 | 0 | 4 | 0 | 0 | 0 | 0 | 4 | 0,3 | 0,8 | 16 | 6 |
| **rondo-brillante** | rápido | 127 | 2,9 | 2 | 17 | 0 | 3 | 1 | 0 | 21 | **7,3** | 5,7 | 16 | 6 |
| **tarantela-en-mi** | rápido | 195 | 2,6 | **4** | 13 | 0 | 0 | 1 | 0 | 14 | 5,3 | 2,7 | 15 | 7 |
| humoresque-en-fa | lento | 69 | 2,6 | 0 (grave) | 7 | 0 | 0 | 1 | 0 | 8 | 3,1 | 4,5 | 11 | 9 |
| intermezzo-primera-luz | lento | 74 | 2,9 | 0 | 5 | 0 | 0 | 0 | 0 | 5 | 1,7 | 2,4 | 9 | 11 |
| romanza-en-sol | lento | 86 | 2,0 | 0 | 4 | 0 | 0 | 0 | 0 | 4 | 2,0 | 2,3 | 4 | 0 |
| lamento-camino-alto | lento | 66 | 2,2 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 1,4 | 2,1 | 6 | 0 |
| romanza-en-vela | lento | 70 | 2,1 | 0 | 3 | 0 | 0 | 1 | 0 | 4 | 1,9 | 2,6 | 7 | 0 |
| largo-en-do | lento | 39 | 1,7 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| arioso-en-re | lento | 29 | 2,9 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 1,0 | 3,6 | 2 | 0 |

Corpus (19 piezas, todas lentas):

| Medida | mediana | P90 | máx. | Umbral del aviso |
|---|---:|---:|---:|---|
| Compases antes del clímax en la zona de la cima | 0 | 2,2 | 3 | > 3 (los dos caracteres) |
| Fórmulas por minuto | 0,8 | 2,9 | 3,5 | lento > 3,5 (el rápido, en «Recalibración con obras rápidas») |
| Fórmulas por cada 100 negras | 1,3 | 5,0 | 6,8 | lento > 6,8, a la vez que el de minuto (desde la recalibración) |
| % de frases «compás a compás» | 0 | 17 | 20 | > 25 % (los dos caracteres) |

Ninguna obra del corpus da aviso. En nuestras obras saltan dos:
- **[cima reservada] en la Tarantela**: el violín toca La6, un tono por debajo de la cima Si6, en los
  c. 74, 76 (D2), 89 y 91 (D3), antes del clímax del c. 102. Es lo que señaló el crítico: «demasiado
  tiempo en Mi6–La6» (ronda 1) y «la cima sube poco: la 1.ª oleada […] una 8.ª abajo» (ronda 2). La
  respuesta bajó los c. 98–101, pero las oleadas de D2 y D3 siguen en La6.
- **[fórmulas] en el Rondó**: 21 en 2,9 min, es decir, 7,3 por minuto (umbral 7,0): 17 Cad64, 3
  7.as disminuidas sobre el pedal (c. 92, 96 y 114) y la 6.ª alemana del c. 157. Coincide con
  originalidad 3 y estilo 3, «superficie de catálogo», en las dos rondas.

En el Rondó, la cima Fa6 se roza en los c. 109–110 (Mi6). Es la subida por grados que pidió el
propio crítico en la ronda 2 («que la célula suba por grados en los c. 105–110»), así que queda
por debajo del umbral, con 2 compases. Lo que señalaron las rondas 1 y 2 (Mi6 dos veces en el
desarrollo y el Re♯6 del c. 45) ya está corregido en la versión actual. Git no guarda una versión
anterior: el `.ly` del Rondó solo tiene un commit, y `HEAD~6` es anterior a la obra. Tampoco la
`particella.ly` sirve: se rehízo con los cambios.

### Qué puede estar sesgado porque el corpus solo es lento

(Escrito antes de tener obras rápidas; lo resuelve la sección siguiente.)

- **Fórmulas por minuto.** Es la medida más sesgada. A ♩ = 130–200 caben 3–4 veces más pulsos por
  minuto que a ♩ = 45, así que, a igual escritura, una obra rápida da más fórmulas por minuto.
  Medidas por negra, nuestras obras rápidas (Rondó 5,7 y Tarantela 2,7 por cada 100 negras) quedan
  **dentro** del corpus lento, cuyo máximo es 6,8. El umbral rápido de 7/min es el doble del lento.
  Es una suposición intermedia entre dos extremos:
  - la misma densidad por minuto (3,5), que haría saltar casi toda obra rápida;
  - la misma densidad por negra, que a ♩ ≈ 130–195 permitiría 9–13 por minuto.

  Hay que rehacerla con obras rápidas reales.
- **Línea larga.** La figura rítmica de una tarantela o de un moto perpetuo es uniforme por
  carácter: un umbral de lento puede dar avisos de más en lo rápido. Hoy no salta en ninguna obra
  nuestra.
- **Cima reservada.** Se cuenta en compases y depende poco del tempo: el umbral vale para los dos
  caracteres. Lo que sí cambia es que las obras rápidas tienen más compases. Más compases antes del
  clímax dan más ocasiones de rozar la cima: 3 compases de 120 no pesan lo mismo que 3 de 20.
  Conviene revisarlo con el corpus rápido.

### Lo que el dato dice y lo que no

- **El número de fórmulas no separa nuestras obras del corpus**, si se mide igual, por negra o por
  compás. El Dvořák de la op. 75 n.º 3 tiene 7 Cad64 en 47 compases, uno por frase. Lo que el
  crítico llama «de catálogo» está más en *qué* fórmula se usa y en que sea la previsible que en su
  número. Por ejemplo, la misma cadencia VI–iv6–Cad64–V7–i cinco veces en la Tarantela, que ya
  corrigió la ronda 1. Para eso hay otro aviso pendiente en la hoja de ruta: «tipos de cadencia
  repetidos».
- **Línea larga.** Los tres rasgos medibles del encargo apenas separan:
  - el cambio de figura falta en el 0–20 % de las frases reales y en el 0–11 % de las nuestras;
  - la secuencia de 3 eslabones casi no aparece;
  - la culminante clara falta igual en las dos.

  Se probaron dos medidas más, sin éxito:
  - la repetición del ritmo de un compás al siguiente: en el 8 % de las ventanas del corpus,
    6 o más de cada 10 pares de compases seguidos tienen el mismo ritmo, y en las nuestras, en el 0–14 %;
  - el zigzag de las cimas de compás: 45 % de las ventanas del corpus frente al 43–64 % de las
    nuestras.

  El «avanza compás a compás» del crítico (Humoresque, ronda 2) no se reduce a estos rasgos. El
  aviso queda como red para el caso extremo (la prueba sembrada), no como detector de esa crítica.
- **Cima reservada.** Es la que mejor reproduce a la crítica, porque es una regla de composición
  explícita (`composicion-global.md`, §3) y se mide sin ambigüedad.

Prueba sembrada: `herramientas/pruebas/global-sembrado.ly` (plan `global-sembrado.toml`, 24
compases a ♩ = 60):
- la cima Do6 del c. 20 se gasta en los c. 2, 6, 13 y 14;
- 10 fórmulas en 1,6 min: 5 Cad64, Alberti en los c. 1–8, la dim7 en trémolo sobre el pedal de Do
  (c. 18), la alemana → V (c. 21) y la secuencia de los c. 9–11;
- 4 de 6 frases en corcheas hasta la cadencia.

Las frases de los c. 17–24 cambian de blancas a negras y no deben contar. La subida de los
c. 17–19 tampoco.

## Recalibración con obras rápidas y aviso de cadencias repetidas (14-12-2026)

El corpus tiene ahora 10 obras rápidas reales (`docs/investigacion/corpus-rapido.md`), con
`caracter` y `tipo` en `corpus.toml`:
- 9 con `caracter = "rapido"`: Kreutzer III, op. 30 n.º 2 IV, op. 69 Scherzo, Rieding op. 35 III,
  Alla turca, «Patética» III, op. 10 n.º 2 III, op. 79 III y Mendelssohn op. 16 n.º 2;
- la Ungarische Melodie, `caracter = "moderado"`.

Se recalibró con el mismo comando (`python -m herramientas.calibrar_global`).

### Lo que dan las obras rápidas

| Pieza | ♩ | min | cima antes | fórmulas | /min | /100 ♩ | frases | c. a c. % | cadencias (distintas) | misma fórmula % | misma armonía % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| beethoven-kreutzer-presto | 240 | 2,1 | 0 | 2 | 1,0 | 0,4 | 21 | 24 | 5 (4) | 25 | 25 |
| beethoven-op30-2-finale | 248 | 2,7 | 0 | 15 | 5,6 | 2,3 | 21 | 14 | 11 (10) | 20 | 20 |
| beethoven-op69-scherzo | 300 | 3,1 | 0 | 21 | 6,9 | 2,3 | 36 | 11 | 28 (14) | 14 | 21 |
| rieding-op35-allegro | 120 | 3,1 | 0 | 12 | 3,9 | 3,3 | 12 | 8 | 4 (3) | — | — |
| mozart-alla-turca | 126 | 3,4 | **12** | 11 | 3,2 | 2,6 | 27 | 41 | 19 (8) | 12 | 25 |
| beethoven-patetica-rondo | 216 | 3,9 | 1 | 24 | 6,2 | 2,9 | 26 | 4 | 11 (10) | 10 | 10 |
| beethoven-op10-2-presto | 148 | 4,1 | 0 | 29 | 7,2 | 4,8 | 38 | 29 | 0 | — | — |
| beethoven-op79-vivace | 138 | 1,9 | 2 | 7 | 3,6 | 2,6 | 17 | 6 | 7 (5) | 20 | 40 |
| mendelssohn-scherzo-op16-2 | 168 | 2,6 | 0 | 13 | 5,1 | 3,0 | 14 | 50 | 0 | — | — |
| schubert-ungarische (moderado) | 76 | 2,7 | 0 | 13 | 4,8 | 6,3 | 13 | 8 | 2 | — | — |

| Medida (9 rápidas) | mediana | P90 | máx. |
|---|---:|---:|---:|
| Compases antes del clímax en la zona de la cima | 0 | 4 | 12 |
| Fórmulas por minuto | 5,1 | 6,9 | 7,15 |
| Fórmulas por cada 100 negras | 2,6 | 3,6 | 4,8 |
| % de frases «compás a compás» | 14 | 43 | 50 |
| % de cadencias con la misma fórmula (sin las frases que vuelven) | 17 | 23 | 25 |
| % de cadencias con el mismo camino armónico | 23 | 33 | 40 |

### Umbrales: antes y después

| Aviso | Lento | Rápido antes (provisional) | Rápido ahora |
|---|---|---|---|
| `[cima reservada]` | > 3 compases | > 3 | > 3 (sin cambio) |
| `[fórmulas]` | > 3,5/min **y** > 6,8 por cada 100 negras (antes, solo > 3,5/min) | > 7,0/min | > 7,2/min **y** > 4,8 por cada 100 negras |
| `[línea larga]` | > 25 % | > 25 % | > 50 % |
| `[cadencias]` (nuevo) | misma fórmula > 50 %, o misma armonía > 50 % | — | misma fórmula > 30 %, o misma armonía > 40 % |

Juzgadas con estos umbrales, de las 29 obras del corpus solo da aviso una: la cima del Rondo
alla turca (ver abajo). Para esta comprobación cada obra se clasifica como lo haría el analizador,
por su tempo, y no por su `caracter`. Por eso el op. 75 n.º 1 de Dvořák, a ♩ = 100, cuenta como
rápido.

**Por qué las fórmulas se miden también por negra.** Por minuto, las rápidas reales van de 1,0
(Kreutzer, ♩ = 240) a 7,15 (op. 10 n.º 2, ♩ = 148): el minuto depende demasiado del tempo. La
medida por negra es más estable, y además separa mejor al Rondó:

| Medida | Rondó | Máximo del corpus rápido | Margen |
|---|---:|---:|---:|
| Por minuto | 7,3 | 7,15 | 2 % |
| Por cada 100 negras | 5,7 | 4,8 | 18 % |

Pedir las dos a la vez evita el falso aviso en una obra moderada (ver la Ungarische). El umbral
rápido que se había supuesto (7,0/min) era casi exacto.

**La Ungarische Melodie (moderada, ♩ = 76).** No entra en ninguno de los dos grupos: es una sola
obra y no hay con qué calibrar un tercer carácter. El analizador la clasificaría como **lenta**,
porque va por debajo de ♩ = 100. Con los umbrales de lento:
- no da ningún aviso;
- con el umbral antiguo, solo por minuto, sí habría saltado: 4,8/min frente a 3,5;
- por negra, 6,3, queda dentro del máximo lento de 6,8. Por eso el aviso pide las dos medidas.

Cuando haya más obras moderadas (csárdás, danzas, allegrettos) se puede abrir un tercer
carácter: basta con añadirlas con `caracter = "moderado"`, porque el resumen ya las agrupa.

**La cima del Rondo alla turca.** Da 12 compases, por encima del umbral. Mozart toca Re6 en los
episodios en La mayor (c. 64–110) y en el c. 188, y guarda el Mi6 para la coda (c. 191). Un
rondó real puede vivir a un tono de la cima. Se deja el umbral en > 3: la mediana rápida es 0 y es
la única obra de las 29 que avisa. El aviso es una alerta para revisar, no un error.

**Línea larga en lo rápido.** Lo que se sospechaba se confirma: las obras rápidas son uniformes
por carácter. Mendelssohn llega al 50 %, la Alla turca al 41 % y el moto perpetuo de Beethoven al
29 %. El umbral rápido sube a > 50 %, y nuestras obras (6–7 %) quedan muy lejos.

### El aviso de cadencias repetidas (`[cadencias]`)

**Cómo se detectan las cadencias.** Se buscan en las notas cadencias auténticas, con estas
condiciones:
- el bajo va de la 5.ª, con la sensible encima, a la fundamental en el 1.er tiempo de un compás;
- el acorde de llegada tiene su 3.ª;
- la melodía se para en ese compás: una nota de medio compás o más, o un silencio de un pulso.

Frente a las CAP y CAI anotadas en los planes de nuestras 9 obras, encuentra 25 de 36 (69 %), y
otras 18 que el plan no anota como CAP o CAI.

**La fórmula de cada cadencia** tiene seis rasgos:
- si lleva Cad64;
- si el V lleva 7.ª;
- el bajo del acorde que prepara, relativo a la llegada;
- el grado de llegada, respecto de la tónica de la obra;
- la voz superior: las 3 últimas notas, relativas a la llegada;
- el ritmo de la melodía en el compás anterior y la duración de la llegada.

**Las frases que vuelven enteras** cuentan una vez: son las que llegan tras los mismos 3 compases
de melodía, como el estribillo de un rondó o una repetición. Sin esto, la medida no sirve:

| Grupo | Cadencias con una fórmula repetida, contando todas |
|---|---|
| Rápidas reales | mediana 50 %, máximo 100 % (el Scherzo op. 69, con su da capo) |
| Nuestras obras | 0 % en todas |

Es forma, no fórmula.

**Medidas y umbrales:**
- el % de cadencias distintas con la fórmula más repetida;
- el % con el mismo camino armónico (los 4 primeros rasgos).

Se mira a partir de 4 cadencias distintas. Los umbrales están un poco por encima del máximo de
cada grupo:

| Grupo | Obras con ≥ 4 cadencias | Misma fórmula, máx. | Misma armonía, máx. | Umbral misma fórmula | Umbral misma armonía |
|---|---:|---:|---:|---:|---:|
| Lento | 6 | 50 % | 50 % | > 50 % | > 50 % |
| Rápido | 6 | 25 % | 40 % | > 30 % | > 40 % |

Las muestras son pequeñas: hay que recalibrar cuando crezca el corpus.

**Prueba sembrada:** `herramientas/pruebas/cadencias-sembradas.ly`, con su plan. Son cuatro frases
que empiezan distinto y cierran igual (IV → Cad64 → V7 → I, con Sol–Si → Do y el mismo ritmo), y
el aviso nombra los c. 4, 8, 12 y 16. Hay también un control: en `global-sembrado.ly`, la frase de
los c. 5–8 repite entera la de los c. 1–4; cuenta una vez y no da aviso.

### Qué cambia en nuestras obras

| Obra | Antes de recalibrar | Ahora |
|---|---|---|
| Rondó | `[fórmulas]` 7,3/min > 7,0 | `[fórmulas]` sigue: 7,3/min > 7,2 **y** 5,7/100 ♩ > 4,8. Es más denso que todas las rápidas reales, sobre todo por los 17 Cad64. Cadencias: 9 distintas, 11 % y 11 %: no salta |
| Tarantela | `[cima reservada]` (c. 74, 76, 89 y 91) | Igual. Fórmulas 5,3/min y 2,7/100 ♩: dentro del corpus. Cadencias: 8, 12 % y 25 %: no salta |
| Humoresque | nada | Nada: 3,1/min y 4,5/100 ♩, dentro del lento. Cadencias: 4, 25 % y 25 % |

**Ninguna obra nuestra repite cadencias auténticas.** Repetimos menos que los maestros, incluso
sin contar los estribillos. El defecto «la misma sorpresa repetida» de la Tarantela (crítica 1) era
otro: la cadencia rota a VI/♭VI cinco veces, con la fórmula VI–iv6/iiø65–Cad64–V7–i. El aviso solo
mira cadencias auténticas, así que no lo habría visto; detectar las rotas en las notas queda
pendiente. Además, la mejora 2 de esa crítica ya lo corrigió.

Lo que queda de «catálogo» en el Rondó es la densidad de Cad64: 17 en 183 compases. Las rápidas
reales tienen de 1 a 19 en 92–305 compases; solo la «Patética» (17 en 210) y el op. 10 n.º 2 (19
en 300) llegan a esa cifra, y en obras más largas.

## Piano socio (14-12-2026)

`herramientas/analisis_piano.py` añade el aviso `[piano socio]`. Sale del defecto que los tres
críticos a ciegas encontraron en nuestras tres obras (`docs/calibracion-obras-reales/resultados.md`):
el piano hace «oom-pah», dobla la melodía o tapa a la cuerda en su registro. Se calibra con el
mismo comando que los demás avisos globales (`python -m herramientas.calibrar_global`), que ahora
da también las columnas `oompah`, `socio`, `formula`, `doblaje` y `masc`. Solo cuentan las 10
obras de cuerda y piano del corpus; las de piano solo, las orquestales y las de cuarteto quedan fuera.

### Cómo se mide

Se mide sin plan, igual en el corpus y en nuestras obras. El pulso es el `pulso` del corpus o la
`unidad_tempo` del plan; un pulso de blanca o de compás entero se parte en negras.

- **Quién canta.** Canta la cuerda, salvo cuando acompaña. Acompaña en cuatro casos:
  - todo a contratiempo y corto (el «pah» de la Tarantela, c. 121–131);
  - dobles cuerdas repetidas;
  - como mucho 2 alturas en 3 compases mientras el piano canta con 4 o más;
  - una figuración en notas iguales frente a una línea del piano con ritmo propio, menos ataques y
    la mitad en el pulso. Es el caso de la Kreutzer en los c. 7–12, con el tema en la m.i., y en los
    c. 80–83.
- **Doblaje.** Es el % de pulsos con la cuerda sonando que caen en tramos de 2 compases o más. En
  esos tramos, la m.d. ataca en el mismo instante cada nota de la cuerda, al unísono, a la 8.ª o a
  la 15.ª. Una nota tenida en las dos partes continúa el tramo. A 3 octavas ya no es doblaje: la
  Humoresque daba c. 50–52 por el Re2 del violonchelo contra el Re5 del trémolo.
- **Enmascaramiento.** Es el % de pulsos en que el acompañamiento ataca en el registro de la melodía:
  - si canta la cuerda, cuenta el piano, con las dos manos: a ≤ 3 semitonos de ella o, con el
    violín, por encima;
  - si canta el piano, cuenta la cuerda: a ≤ 3 semitonos de la voz superior del piano o por encima.

  Cada pulso pesa 2^((acompañamiento − melodía) / 2), entre 0,5 y 2, en grados de dinámica
  (pp = 2 … ff = 7). La dinámica es la vigente de cada uno: la cuerda en su pentagrama; el piano en
  sus manos o en el contexto `Dynamics`.

  Amplía el `[registro relativo]` de `analisis_oficio`, que se queda como está: unísono, o la m.d.
  encima del violín, en las notas que suenan, sin la m.i. ni la dinámica. El nuevo añade la franja
  de ±3 semitonos, la m.i. (el Si♭1 ff contra el Re2 del violonchelo en la Humoresque, c. 52) y el
  caso inverso, cuando la cuerda tapa el canto del piano.
- **Socio frente a fórmula**, compás a compás, con la cuerda y el piano sonando:
  - **Socio.** Basta una de tres cosas:
    - una línea propia en la voz superior del piano (en 3 compases: ≥ 4 alturas, ≥ 40 % de grados
      conjuntos, como mucho la mitad de acordes, sin el ritmo de la cuerda y sin doblarla);
    - una imitación: una célula de la cuerda, con 3 intervalos y su ritmo, que el piano repite a
      entre 1 pulso y 4 compases, o al revés. No cuentan las escalas por grados en una dirección ni
      los arpegios en notas iguales;
    - el tema en el piano mientras la cuerda acompaña.
  - **Fórmula,** en la m.d.:
    - acordes a contratiempo con el bajo en el pulso: el **«oom-pah»**;
    - el mismo acorde repetido;
    - un trémolo;
    - un arpegio o un Alberti: ≥ 4 notas sueltas de ≤ 4 clases, casi sin grados conjuntos;
    - la misma figura que un compás vecino, sin línea. Cuenta como misma figura si coinciden ritmo,
      notas por ataque y contorno en el 75 % de los ataques.

### Lo que da el corpus

| Pieza | car. | comp. | «oom-pah» % | socio % | fórmula % | doblaje % | enmasc. % |
|---|---|---:|---:|---:|---:|---:|---:|
| arioso-bach (Franko) | lento | 20 | 20,0 | 0,0 | 30,0 | 0,0 | 74,0 |
| vivaldi-rv356-nachez | lento | 14 | 0,0 | 7,1 | 42,9 | 0,0 | 56,3 |
| dvorak-op75-1 | lento | 80 | 0,0 | 0,0 | 98,8 | 0,0 | 40,8 |
| dvorak-op75-2 | lento | 77 | 1,3 | 7,8 | 68,8 | 3,9 | 66,4 |
| dvorak-op75-3 | lento | 47 | 0,0 | 0,0 | 93,6 | 0,0 | 31,3 |
| dvorak-op75-4 | lento | 40 | 2,5 | 7,5 | 75,0 | 0,0 | 82,1 |
| beethoven-kreutzer-presto | rápido | 174 | 0,0 | 37,6 | 34,2 | 6,8 | 42,5 |
| beethoven-op30-2-finale | rápido | 165 | 0,0 | 40,8 | 22,4 | 8,3 | 42,2 |
| beethoven-op69-scherzo | rápido | 305 | 9,2 | 25,3 | 20,5 | 6,1 | 24,8 |
| rieding-op35-allegro | rápido | 92 | **23,3** | **7,0** | 51,2 | 3,8 | 45,0 |
| **humoresque-en-fa** | lento | 88 | **26,5** | 20,5 | 34,9 | 0,0 | 8,1 |
| **rondo-brillante** | rápido | 183 | **24,0** | **9,0** | 41,3 | 1,1 | 15,1 |
| **tarantela-en-mi** | rápido | 170 | **25,0** | **5,4** | 32,7 | 1,5 | 21,5 |
| intermezzo-primera-luz | lento | 70 | **24,6** | 1,5 | 27,7 | 3,3 | 12,7 |
| romanza-en-sol | lento | 44 | **33,3** | 26,2 | 38,1 | 0,0 | 22,2 |
| romanza-en-vela | lento | 50 | 14,6 | 6,2 | 70,8 | 0,0 | 33,0 |
| lamento-camino-alto | lento | 48 | **54,3** | 4,3 | 58,7 | 0,0 | 12,2 |
| largo-en-do | lento | 17 | 0,0 | 6,7 | 66,7 | 0,0 | 31,7 |
| arioso-en-re | lento | 21 | 4,8 | 4,8 | 19,0 | 0,0 | 25,7 |

«Oom-pah», socio y fórmula se dan en % de compases con la cuerda y el piano; doblaje y
enmascaramiento, en % de pulsos.

**Qué separa nuestras obras de las reales:**
1. **El «oom-pah».** Beethoven no lo usa en la Kreutzer ni en el op. 30 n.º 2 (0 %), y en el
   Scherzo del op. 69 solo en el trío y en algunas respuestas (9 %). Dvořák lo usa en un 0–2,5 %.
   Nosotros lo usamos en el 24–27 % de los compases en las tres obras rápidas y en tres de las seis
   lentas (25–54 %).

   Rieding, con un 23 %, se parece a nosotros. Es el mismo defecto que el crítico a ciegas le
   señaló a él. El Arioso arreglado por Franko llega al 20 %: es la figura de acompañamiento del
   arreglo, y es el máximo de lo lento.
2. **El piano socio, en lo rápido.** Beethoven tiene un 25–41 % de compases en que el piano imita,
   lleva un contracanto o el tema. Rieding tiene un 7 %, y el Rondó y la Tarantela, un 9 % y un 5 %.

   En lo lento no separa. Las lentas del corpus (Dvořák op. 75, el Arioso, Nachez) son cantos
   acompañados, con un 0–8 % de socio. La Humoresque, con un 20 %, está por encima de todas ellas.

**Qué no separa:**
1. **El doblaje.** Beethoven dobla más que nosotros: un 6–8 % de los pulsos, en los unísonos
   (Kreutzer, c. 56–62 y 126–131) y en los clímax. Nosotros, un 0–3 %. El defecto no es el
   porcentaje: es dónde se dobla.
2. **El enmascaramiento.** Beethoven escribe el piano en el registro del violín mucho más que
   nosotros: un 25–45 % de los pulsos, frente a un 8–22 %. Lo mismo hace Dvořák: un 31–82 %, con
   los arpegios de la m.d. en el registro del violín. Probé tres variantes, y ninguna separa:
   - con el piano en f o más;
   - con el piano más fuerte que la cuerda;
   - con dos ataques o más en la franja por pulso.

   La razón es que en el repertorio el piano en el registro de la cuerda casi siempre dialoga con
   ella. Lo que oyó el crítico son sitios concretos, como el Si♭1 ff en la Humoresque o los
   arpegios f por encima del violín en la Tarantela.
3. **La fórmula en general.** Dvořák acompaña con arpegios en el 69–99 % de los compases. Un
   arpegio de acompañamiento es idiomático; el «oom-pah» repetido no lo es.

**Hallazgo lateral.** El `[registro relativo]` de la tanda 1 decía «Dvořák 0 %». No es un dato
real. El Dvořák de Mutopia llama a los pentagramas del piano `up` y `down`, sin instrumento, y
`encima_del_solista` solo mira las partes con instrumento piano. `analisis_piano.roles` reconoce
esos nombres. Medido así, la m.d. de Dvořák va por encima del violín en el 2–27 % de los pulsos.

### Umbrales

| Medida | Lento | Rápido | Del corpus |
|---|---:|---:|---|
| «Oom-pah», % de compases | > 22 | > 15 | Lento: máximo 20 (Franko); Dvořák ≤ 2,5. Rápido: Beethoven ≤ 9,2; Rieding 23 |
| Socio, % de compases | sin mínimo | < 15 | Lento: 0–8. Rápido: Beethoven 25–41; Rieding 7 |
| Doblaje, % de pulsos | > 6 | > 10 | Máximo 3,9 en lento y 8,3 en rápido |
| Enmascaramiento, % de pulsos con dinámica | > 90 | > 55 | Máximo 82 en lento y 45 en rápido |

Hay tres avisos, y los tres llevan la etiqueta `[piano socio]`:
1. **«El piano acompaña con fórmula»** salta si el «oom-pah» pasa su umbral o, en lo rápido, si el
   socio queda por debajo del suyo. Nombra cuatro clases de tramos, que son los sitios donde mirar:
   - el «oom-pah», en tramos de 2 compases o más;
   - las otras fórmulas, en tramos de 4 o más;
   - el enmascaramiento, en tramos de 2 o más;
   - el doblaje.
2. **Doblaje.** Salta por encima del máximo del corpus.
3. **Enmascaramiento.** También salta por encima del máximo del corpus.

Los avisos 2 y 3 no saltan en ninguna obra nuestra, pero sus tramos están siempre en la tabla
«Piano socio» del informe.

Juzgadas con estos umbrales, solo **Rieding** da aviso de las 10 obras reales: oom-pah 23 % y
socio 7 %. Ni Beethoven ni Dvořák lo dan. Entre las nuestras, dan aviso:
- la Humoresque, el Rondó y la Tarantela;
- Primera luz, la Romanza en sol y el Lamento.

No lo dan En vela, el Largo en do ni el Arioso en re.

### Frente a lo que oyeron los críticos a ciegas

| Obra | Compases del crítico | Lo que dice el aviso |
|---|---|---|
| Humoresque | c. 51–53 | «tapa la melodía en c. 51–53» y trémolo en los c. 52–53 (el Si♭1 ff contra el Re2 del violonchelo, y el Fa5 de la m.d. a 3 semitonos del Re5 en el c. 51). El aviso salta por el «oom-pah»: 27 %, frente a un umbral de 22 % |
| Rondó | c. 69–72 | «oom-pah» en los c. 69–71: la m.d. en `[Sol♯4 Si4 Do♯5]` a contratiempo y el bajo en el pulso. El c. 72 es una blanca, sin fórmula. El plan dice que en A2 (c. 61–72) canta el piano, pero desde el c. 69 canta el violín |
| Rondó | c. 160–167 | «otras fórmulas en c. 160–168»: la célula en octavas de la m.d. repite la misma figura compás a compás. No tapa: va de Fa♯2 a Fa♯4, por debajo del violín |
| Tarantela | c. 98–101 | arpegio en los c. 98–101 y «tapa la melodía en c. 99–101»: la m.d., f, en Mi5–Mi6 por encima del violín |
| Tarantela | c. 121–127 | «tapa la melodía en c. 121–128»: es el caso inverso. Canta el piano (Sol♯4–Do♯5) y el violín, a contratiempo, pone sus acordes Si4–Mi5 justo encima |

El aviso salta en las tres obras y nombra los cinco sitios. También nombra otros muchos:
- en el Rondó, 9 tramos de «oom-pah»;
- en la Tarantela, 7 tramos de «oom-pah» y 8 de enmascaramiento.

El aviso marca dónde mirar; lo que se cambia lo decide el compositor.

**Límites:**
- Hay pocas obras: 6 lentas y 4 rápidas, y una sola de violonchelo rápido (op. 69).
- «Quién canta» es una heurística sin plan, y a veces falla:
  - en el Rondó, A2, acierta en que desde el c. 69 canta el violín (el plan dice piano), pero en los
    c. 61–68, con el violín en notas largas por encima del canto del piano, cree que canta el
    violín. La m.d. sale como socio en los c. 62, 64 y 68;
  - en la Humoresque marca como «la cuerda acompaña» 13 compases, frente a los 20 en que el plan da
    la melodía al piano.
- No hay mínimo de socio en lo lento, porque el corpus lento no lo tiene. Si entran lentas de
  diálogo, como el Andante del op. 69 o el Adagio de una sonata de Brahms, habrá que recalibrar.

**Prueba sembrada:** `herramientas/pruebas/piano-socio-sembrado.ly` (violín y piano, ♩ = 132). Tiene
cuatro tramos:
- c. 1–8: «oom-pah»;
- c. 9–12: doblaje a la 8.ª;
- c. 13–16: acordes f en el registro del violín p;
- c. 17–24: acordes tenidos.

El aviso de fórmula nombra los c. 1–16, el de doblaje los c. 9–12, y la tabla el enmascaramiento de
los c. 13–16. El control es `piano-socio-bueno.ly`: la m.d. imita la célula del violín un compás
después y luego lleva un contracanto. No da ningún aviso: socio 81 %. La prueba es
`probar_piano_socio` en `test_analizar.py`.

## Economía y repetición (14-12-2026)

Cuatro avisos nuevos de `references/obra-completa.md` (§2, §4 y §12.1), en
`herramientas/analisis_economia.py`, enganchados al final de `analisis_oficio.comprobar` con su
propio try/except. Salen de la anatomía del corpus (`anatomia-obras-redondas-corpus.md`, § 8): la
lógica de `anatomia-corpus/anatomia.py` está copiada en el módulo, sin depender de `docs/` ni de
`perfil_estilo.py`. Se recalibra con un solo comando:

```powershell
python -m herramientas.calibrar_economia --md docs/investigacion/calibracion-economia-tablas.md
```

Si el corpus ampliado está en otro fichero, se añade con `--corpus` (uno por fichero, también
`repertorio/corpus.toml`); los fragmentos que cortan la forma se apuntan en `CORTAN_LA_FORMA`.

Hoy se ha ejecutado con `--git 2026-12-14-csardas=e7684ac`, porque la carpeta de la Csárdás tenía
cambios a medias: esa opción mide la versión de git en una carpeta temporal, sin tocar `obras/` ni
`salida/`. Las tablas completas, pieza a pieza, están en `calibracion-economia-tablas.md`.

### Cómo se mide

- **Clase de cada compás de la melodía**, como en `anatomia.py`:
  - *literal*: las mismas alturas y el mismo ritmo que un compás anterior;
  - *variado*: transportado, el mismo ritmo y contorno, o las alturas parecidas en ≥ 75 %;
  - *nuevo*: lo demás, también el compás que solo repite el ritmo.
- **La melodía.** En el corpus (sin plan), la nota más aguda de los pentagramas de `melodia` de
  `corpus.toml`. En nuestras obras, con plan, la del instrumento que dice `secciones[].melodia`:
  cuando el piano canta el tema, se mide el piano. Por eso la Tarantela sale aquí con un 6 % de
  compases nuevos en el 60–80 %, y no con el 24 % de la anatomía: allí la reexposición, que canta el
  piano, se medía en el violín y contaba como nueva.
- **Regreso literal más largo**: la tirada más larga de compases iguales a otra anterior (alturas y
  ritmo, salvo la octava), **en el mismo instrumento** y sin solaparse con su original. Una tirada más
  larga que su distancia es una frase que se repite seguida, y cuenta la frase: un compás o una
  célula repetidos no son un regreso.
- **El tema**: los 8 primeros compases con melodía. Con plan, desde el primer bloque que vuelve; si
  ninguno vuelve, desde el primero que no es la introducción. Sus regresos son tiradas de ≥ 4
  compases parecidos (literales, transportados o variados en ≥ 60 %) en cualquier pentagrama. Se da
  qué parte de la obra ocupan el tema y sus regresos, y cuántos de esos regresos son literales.
- **Ideas nuevas por minuto.**
  - Con plan, las ideas son los bloques: las secciones seguidas de la misma letra se juntan, de modo
    que A1 + A2 = A y D1–D3 = D. Un bloque es regreso en tres casos:
    - lo declara una sección (`de`, o un `material` ya oído; son los campos del §4 del tratado);
    - lleva prima o «r» (A′1, T1r);
    - repite la letra de un bloque anterior no contiguo y la música lo confirma: ≥ 3 de sus 4
      primeros compases se parecen a los de ese bloque. Así T2 no pasa por regreso de T1.

    Reproduce los mapas formales de la anatomía: el Rondó, 2,8; la Tarantela, 3,4; la Humoresque, 2,3.
  - Sin plan, se cuentan las tiradas de ≥ 4 compases nuevos (un compás suelto no las corta). Es solo
    una aproximación: no es comparable con la cuenta del plan, y las cifras del corpus de la
    anatomía (1,2 de mediana) son de mapas hechos a mano.
- **Compases nuevos en el 60–80 %**: los compases con melodía entre el 60 y el 80 % de la obra, por
  número de compás.
- **Figura del piano**: cuántos compases dura de media el patrón de ataques del acompañamiento
  antes de cambiar. Es «c./cambio acomp.» de la anatomía.
- **Tempo**, con todos los cambios de los eventos, también los de `\tempoOculto`:
  - el **tempo base** es el tempo en que está escrita más música, con ±3 %;
  - la **zona base** es todo lo que suena a ±10 % de él. Fuera de ella, un cambio que dura menos de
    2 compases es agógica (un rit. de cadencia, un calderón, un paso de accel.) y no cuenta;
  - la **aceleración** es el tempo más rápido sobre el base;
  - los **pulsos por minuto** se cuentan con la `unidad_tempo` del plan o el `pulso` del corpus
    (♩ en 2/4; ♩. en 6/8). En el corpus, la escala la pone `tempo_negra`;
  - las **marcas de metrónomo** son las visibles del `.ly`: `\tempo … = N`, sin contar
    `\tempoOculto`. Si la partitura no usa `\tempoOculto`, se cuentan los cambios de los eventos.
- **Qué no avisa:**
  - Las obras barrocas (los grupos `barroco-cantabile` y `vivaldi-lento` del corpus, y `estilo =
    "barroco"` en el plan) y las de menos de 24 compases se miden, pero no avisan de la repetición:
    son de un solo tramo, sin regresos (Arioso, Air, los Largos de Vivaldi).
  - En la calibración tampoco cuentan los dos fragmentos que cortan la forma: la *Kreutzer* (solo la
    exposición) y el op. 30 n.º 2 (hasta la reexposición). Su 60–80 % no es el de la obra, y el tema
    no tiene dónde volver. Están en `CORTAN_LA_FORMA`, en `calibrar_economia.py`.

### Lo que dan el corpus y nuestras obras

Obras con regresos del corpus: 16 en total (8 lentas, 7 rápidas, la Ungarische moderada). Se
excluyen 13 barrocas o cortas y 2 fragmentos. Nuestras obras no barrocas son 8; la Csárdás va en
la versión e7684ac. En cada celda, la mediana y el rango.

| Medida | Corpus lento (8) | Corpus rápido (7) | Nuestras (8) | De ellas, las 4 de H9 |
|---|---|---|---|---|
| Compases literales / variados / nuevos | 35 / 30 / 30 % | 47 / 29 / 21 % | 15 / 52 / 37 % | 7–16 / 36–64 / 20–57 % |
| Regreso literal más largo (c.) | 6 (0–20) | 16 (0–117) | **0 (0–4)** | 0–4 |
| El tema y sus regresos (% de la obra) | 29 (9–48) | 21 (3–26) | **16 (9–52)** | 9–16 |
| Ideas nuevas por minuto | — (anatomía: 1,2) | — | 2,3 (1,7–3,4), con plan | 2,3–3,4 |
| Compases nuevos en el 60–80 % | 10 (0–68) | 11 (0–53) | 26 (6–47) | 6–47 |
| Figura del piano (c. por cambio) | 3,9 (1,4–40) | 2,0 (1,6–3,7) | 1,9 (1,4–4,8) | 1,4–1,9 |
| Tempo base (% del tiempo) | 100 | 100 | 90 (38–100) | 38–80 |
| Pulsos por minuto, máximo | — | 126 (100–168) | 82 (48–192) | 76–192 |
| Marcas de metrónomo | ≤ 1 | 1 | 2 (1–8) | 3–8 |

Lo que separa es lo que ya veía la anatomía. Nuestras obras no tienen ningún regreso literal de
8 compases en el mismo instrumento: el más largo es de 4. El tema ocupa menos. Y el tramo del 60–80 %
lleva más novedades.

**Las tres condiciones del `[regreso literal]`, por separado y juntas.** En las 16 obras del corpus
con regresos:

| Condición | Corpus que la falla | Nuestras que la fallan |
|---|---|---|
| Ningún regreso literal de ≥ 8 c. | 6 (op. 75 n.º 3 y 4, op. 96, Largo de la 9.ª, Mendelssohn, Ungarische) | 8 de 8 |
| El tema < 20 % | 4 (Largo de la 9.ª, op. 69, Patética, Ungarische) | 7 de 8 (no la Romanza en sol, 52 %) |
| Menos de la mitad de los regresos del tema, literales | 6 (op. 75 n.º 1, Largo de la 9.ª, op. 10 n.º 2, Mendelssohn, Ungarische, *Berceuse*) | 0 de 5 con regresos |
| **Las dos primeras a la vez** | **2** (Largo de la 9.ª, orquestal y de 12 min; Ungarische, moderada) | **7 de 8** |

Con la «o» del encargo, el aviso saltaría en 11 de las 16 obras reales. Por eso salta solo si fallan
**a la vez** la tirada y el tema: el tema vuelve como él mismo si hay un regreso literal largo **o**
si el tema llena la obra. Mendelssohn varía cada regreso (0 c. literales), pero el tema ocupa el 22 %.
El op. 69 expone el tema en el piano (3 % medido), pero tiene 94 compases literales.

La tercera condición, la parte literal de los regresos, **no separa**. Separa al revés:
- en el corpus, los regresos ornamentados se reconocen como regresos y cuentan como no literales
  (op. 75 n.º 1, 1 de 5);
- en nuestras obras, los regresos que se reconocen son casi literales (75–100 %), y los muy variados
  ni se reconocen.

Se da en la tabla del informe, pero no avisa.

### Umbrales (`analisis_economia.UMBRALES`)

| Aviso | Umbral | Corpus (16 con regresos) | Nuestras (8) |
|---|---|---|---|
| `[regreso literal]` | regreso literal más largo < 8 c. **y** tema < 20 % | 2 | 7: todas menos la Romanza en sol |
| `[ideas por minuto]` | > 2,0 por minuto, solo si falla el regreso literal | 0 | 5: En vela 2,3, Humoresque 2,3, Csárdás 2,7, Rondó 2,8 y Tarantela 3,4 |
| `[reexposición nueva]` | > 25 % de compases nuevos en el 60–80 % | 2 (Rieding 53 %; Largo de la 9.ª 68 %) | 4: Humoresque 29 %, En vela 30 %, Camino alto 40 %, Csárdás 47 % |
| `[tempo]`, marcas | > 6 visibles | 0 | Csárdás (8) |
| `[tempo]`, tempo base | < 75 % del tiempo | 0 (con regresos); entre las barrocas, Nachéz 72 % | Humoresque 72 %, Tarantela 67 %, Csárdás 38 % |
| `[tempo]`, aceleración | > 15 % sobre el base | 0 (con regresos); entre las barrocas, «Cara sposa» +33 % (su Allegro) | Tarantela +22 %, Csárdás +32 % |
| `[tempo]`, techo | > 144 pulsos por minuto | 3 prestos (ver abajo) | Tarantela (♩. 168), Csárdás (♩ 192) |

En las 4 obras de H9, el `[regreso literal]` y las `[ideas por minuto]` saltan en todas. La
`[reexposición nueva]` salta en la Humoresque y la Csárdás, que son las que la anatomía midió por
encima del 25 %. El `[tempo]` salta en tres. No salta en el Rondó: base 80 %, +9 % y ♩ 144 justo en el
techo, con 5 marcas. Es la que el usuario prefiere.

**El techo no sale del corpus, sino de la escucha** de la Csárdás: «una locura» a 160–192.
- Tres prestos reales lo pasan con su `tempo_negra`: la *Kreutzer* (♩. 160), el op. 10 n.º 2 (♩ 148)
  y Mendelssohn (♩ 168).
- Se deja así porque es gusto del usuario, no estilo. Si el usuario oye bien un presto a ♩ 160, se
  sube `techo_pulso`.
- El resto del `[tempo]` apenas se puede calibrar con el corpus: las fuentes de Mutopia casi no
  traen metrónomo (una marca o ninguna). Las cifras de zonas y escalones son las de los libros Suzuki
  ([Su] en el tratado).

**Medida de la repetición en el informe** (sin aviso): la tabla «Economía y repetición» da los
compases literales, variados y nuevos, el regreso más largo, el tema y sus regresos, la lista de
ideas y regresos según el plan, el 60–80 %, los compases por figura del piano y el tempo.

### Límites y lo que queda por decidir

- **Romanza «En vela»** (4,0 a ciegas, la mejor nota de las nuestras) da tres avisos: regreso,
  ideas y 60–80 %. O la escucha de aquella obra corta no pedía regresos, o la regla vale más para las
  obras largas. Es un solo caso, pero conviene mirarlo en la próxima escucha.
- **Contradicción con un aviso viejo.** El `[regreso]` de `analisis_oficio.py` (`UMBRAL_LITERAL`,
  25 %) avisa cuando la melodía y el bajo vuelven sin cambio y dice «que vuelva cambiada», justo lo
  contrario de este tratado.
  - Hoy no choca: el regreso que pide el tratado cambia una capa, a menudo el bajo.
  - Pero un regreso literal de melodía y bajo durante más del 25 % de la obra recibiría los dos
    mensajes. El tratado pide revisar ese texto.
- **El plan tiene que decir bien quién canta.** En la Romanza en sol, A2 dice `melodia = "violin"`,
  pero el tema lo lleva el tenor del piano. La tirada en el mismo instrumento no lo ve; el tema (52 %)
  sí, porque busca en todos los pentagramas.
- **Fragmentos y orquesta.** El Largo de la 9.ª (12 min y cinco instrumentos que se pasan la melodía)
  mide mal el tema. Cuando entren más obras completas de cuerda y piano, conviene recalibrar.
- **Los umbrales están en el filo en dos casos.** El op. 75 n.º 4 tiene el tema justo en el 20,0 %:
  8 compases de 40. Y el Rondó toca el techo con ♩ 144.

**Prueba sembrada:**
- `herramientas/pruebas/economia-sembrada.ly` (con su `.toml`): 48 compases sin ningún regreso, 6
  secciones distintas, el 60–80 % nuevo y 7 marcas visibles (más un `\tempoOculto` que no cuenta). El
  base es ♩ 120 (55 % del tiempo) y hay ♩ 160 en dos zonas. Da los cuatro avisos.
- El control, `economia-buena.ly`: el tema se repite literal con el piano en corcheas, vuelve tras el
  contraste y la coda repite su 2.ª frase. Un solo tempo. No da ninguno.
- La prueba es `probar_economia`, en `test_analizar.py`.
