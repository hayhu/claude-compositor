# Memorabilidad: ¿qué rasgos medibles separan un tema célebre de una frase olvidable?

Encargo (14-12-2026). El modelo de expectativa (`herramientas/expectativa.py`) no separa los 22 temas
célebres de las 24 frases de control de `repertorio/temas/temas.toml` (se excluyen las 2 piezas con
`en_corpus = true`): el IC medio da un AUC de 0,42 y ningún promedio sale del intervalo del azar,
de 0,33 a 0,66. La pregunta es si algún otro rasgo de la melodía las separa, con un protocolo que
no se engañe con 46 piezas.

## 1. Hipótesis preregistradas

Escritas **antes de calcular ningún rasgo** (solo se conocían los AUC de los promedios del modelo,
citados arriba). Cada una lleva su dirección esperada; «>» significa «más alto en las célebres».
Las fuentes están en `expectativa-melodica.md`, §4 y §5. Marcas: **[L]**, la dirección sale de la
literatura; **[P]**, es una propuesta nuestra, sin respaldo empírico directo.

**Familia principal: 12 rasgos.** Solo estos entran en la corrección de Holm.

| # | Rasgo | Cómo se mide | Dirección | Fuente |
|---|---|---|---|---|
| H1 | Repetición literal de motivos | fracción de las ventanas de 4 notas cuyo *m-type* exacto (3 intervalos en semitonos y 3 cocientes de IOI) aparece más de una vez en el tema | > | [L] Van Balen et al. 2015 (repetitividad, β = 0,12); Müllensiefen y Halpern 2014 (motivos repetidos → memoria explícita) |
| H2 | Repetición variada de motivos | fracción de las ventanas de 4 notas cuyo contorno y ritmo (signo de los intervalos y clase de IOI) se repiten con otros intervalos | > | [L] ídem; Huron 2006 (rasgos distintivos repetidos) |
| H3 | Ganancia del STM en la segunda mitad (F6) | media de IC LTM − IC LTM+STM en la segunda mitad de las notas | > | [L] Van Balen et al. 2015; F6 |
| H4 | Culminación única y tardía (F7) | 1 si la nota más aguda se ataca una sola vez (las repeticiones seguidas cuentan como una) y cae entre el 50 % y el 85 % de la duración; si no, 0 | > | [P] F7 |
| H5 | Contorno global típico (F7) | densidad de `step.cont.glob.dir` (64 puntos ponderados por duración, correlación con el tiempo) frente a fragmentos del corpus de la misma longitud media, con un núcleo gaussiano | > | [L] Jakubowski et al. 2017 (`dens.step.cont.glob.dir`) |
| H6 | Grados conjuntos | fracción de intervalos de 1 o 2 semitonos, sin contar los que cruzan un silencio de un pulso o más | > | [L] Müllensiefen y Halpern 2014 (intervalos pequeños, memoria implícita); Huron 2006 (proximidad). Ojo: Jakubowski et al. no replicaron los intervalos pequeños |
| H7 | Sorpresa positiva (F4) | fracción de picos (IC ≥ umbral del corpus, percentil 90) con entropía previa por debajo de la mediana del corpus y las 2 notas siguientes con IC por debajo de la mediana | > | [L] Gold et al. 2019, Cheung et al. 2019, Huron 2006 (valencia contrastiva) |
| H8 | Cierre previsible (F5) | IC medio de las 2 últimas notas de cada frase de 3 notas o más | < | [L] Sears et al. 2018 |
| H9 | Regresión tras el salto (F10) | tras un salto de 5 semitonos o más que deja la nota a 1 DE o más de la altura media, fracción de casos en que el intervalo siguiente vuelve hacia la media | > | [L] von Hippel y Huron 2000 |
| H10 | Entropía de intervalos | entropía de Shannon de la distribución de intervalos con signo, en bits | < | [L] Van Balen et al. 2015 (menos entropía, más repetitividad); FANTASTIC `i.entropy` |
| H11 | Distintividad local de los *m-types* | media de log(DF) de los *m-types* de 1 a 5 pares (clase de intervalo × clase de IOI), con DF = fracción de las piezas del corpus (`repertorio/corpus.toml` y las 2 de Fauré) que contienen cada uno | < (más raros) | [L] Müllensiefen y Halpern 2014 (motivos raros respecto al corpus → memoria explícita). Ojo: Van Balen et al. 2015 encontraron lo contrario, convencionalidad (β = 0,07) |
| H12 | Variedad de duraciones | entropía de Shannon de las duraciones, en pulsos | < | [L] Van Balen et al. 2015 (repetitividad); Pearce 2018 (la imprevisibilidad rítmica baja la valencia) |

**Exploratorios** (fuera de Holm: su dirección es débil y no se piden como prueba):
- E1, nPVI de los IOI: > [P], porque un ritmo con contraste (puntillos) se identifica mejor;
- E2, ámbito en semitonos: < [P], porque se canta mejor; depende de la longitud;
- E3, notas por pulso: < [P]; el piloto de notas más largas de Jakubowski et al. no se replicó;
- E4, pendiente media entre puntos de giro (`int.cont.grad.mean`): < [L], Jakubowski et al. 2017;
- E0, IC medio LTM+STM: reproduce el resultado negativo ya conocido y sirve de control de la
  tubería.

**Control de la longitud (preregistrado).** Cada rasgo se mide sobre el tema entero y sobre sus
primeras N = 32 notas; las piezas con menos de 32 notas entran enteras, y se dice cuántas son. Como
segunda comprobación, N = la longitud mínima común. Un rasgo cuyo AUC cambia mucho entre el tema
entero y N = 32 depende de la longitud. El contraste principal, el que entra en Holm, es el de
**N = 32**.

**Estadística (preregistrada).**
- AUC = P(rasgo de una célebre > rasgo de un control), con los empates a ½; intervalo al 95 % por
  *bootstrap* estratificado (2000 remuestreos); p bilateral por permutación de etiquetas (10 000).
- Holm sobre los 12 rasgos principales, α = 0,05. «Sobrevive» exige p de Holm < 0,05 **y** la
  dirección preregistrada.
- Réplica: dos mitades con todos los temas de cada compositor en la misma mitad, fijadas de
  antemano (compositores en orden alfabético, alternando). Se descubre en una mitad (p < 0,05) y se
  confirma en la otra (misma dirección y p unilateral < 0,05), en los dos sentidos. Además, la tasa
  de réplica en 500 particiones aleatorias por compositor.
- Modelo combinado preregistrado: regresión logística con H1 + H5 + H11 (la síntesis de §4 de
  `expectativa-melodica.md`: típico en lo global, distintivo en lo local y repetido), evaluada
  dejando una pieza fuera. Como contraste, un modelo con los 3 mejores rasgos elegidos **dentro de
  cada pliegue**, para que la selección no se cuele en la evaluación.

## 2. Método

- **Datos.** Las 46 melodías salen de `expectativa.melodia_de_pieza`: un pentagrama monofónico, con
  las ligaduras unidas y sin adornos. Los rasgos de IC usan el modelo guardado
  (`repertorio/perfiles/expectativa-modelo.json`, orden 4 y sesgos 0,5 / 0,5), que no ha visto
  ningún tema; por eso se excluyen las 2 piezas que también están en el corpus (`dvorak-largo-9` y
  `bach-air`, las dos célebres). El umbral de IC alto es el del modelo, 5,34 bits (percentil 90). Las
  medianas de IC y de entropía del corpus se calculan con su validación cruzada, dejando fuera cada
  pieza y su familia.
- **m-types.** Son una aproximación a los de FANTASTIC (Müllensiefen 2009). Cada par de notas da
  una clase de intervalo con signo (0; 1–2; 3–4; 5; 6; 7; 8–9; 10–11; 12 o más: 17 clases) y una
  clase de cociente de IOI: más corta (< 0,8), igual o más larga (> 1,25). H1 usa los intervalos y
  cocientes exactos. H11 usa las clases, de 1 a 5 pares, con DF suavizado: (piezas que lo contienen
  + ½) / (piezas + 1). La media se pondera por las apariciones en el tema.
- **Contorno típico (H5).** La referencia son los fragmentos consecutivos del corpus **con el
  mismo número de notas que la melodía medida**. Es una precisión respecto a lo preregistrado, que
  hablaba de «la misma longitud media»: así, en el contraste de N = 32, todos los temas se comparan
  con fragmentos de 32 notas.
- **Corrección hecha durante el análisis.** En el contraste de N = 32, el recorte suele caer en
  mitad de una frase. La primera versión del código contaba esas 2 últimas notas como un cierre
  (H8). Se corrigió para que no cuenten, que es lo que dice la definición preregistrada: «cada
  frase», es decir, frases que cierran. El AUC de H8 con el error era de 0,36; el bueno está en la
  tabla. No se cambió nada más tras ver datos.
- **Réplica.** Los estratos unen a los compositores de cada pareja célebre–control del manifiesto:
  la célebre i va con el control i, así que Brahms va con Ries, Gounod con Saint-Saëns y Strauss
  con Verdi. Así ningún compositor queda en las dos mitades.
- **Modelo combinado.** Regresión logística con penalización L2 (λ = 1), con los rasgos
  estandarizados y los huecos imputados con la mediana, todo ello dentro de cada pliegue. La p sale
  de permutar las etiquetas y repetir el procedimiento entero, selección incluida.
- **Reproducir.** `python -m herramientas.memorabilidad validar --salida <fichero.md>`, con la
  semilla fija 20261214. Tarda unos minutos. `python -m herramientas.memorabilidad rasgos <obra.ly>`
  mide una obra frente a los dos grupos.

## 3. Resultados (generado por `python -m herramientas.memorabilidad validar`)

- 46 temas: 22 célebres y 24 controles. Longitud: célebres 46,5 notas de media, controles 35,3; mínimo común 10.
- N = 32: 15 temas tienen menos notas y entran enteros (5 célebres, 10 controles).
- AUC = P(célebre > control). IC al 95 % por *bootstrap* estratificado (2000); p bilateral por permutación (10000); Holm sobre los 12 principales. Dirección: la preregistrada («>» = más alto en las célebres, «<» = más bajo).

### Contraste principal: primeras 32 notas

| Rasgo | Dir. | AUC | IC 95 % | p | p Holm | mediana célebres | mediana controles | n | AUC tema entero | AUC N = 10 |
|---|:-:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| H1 repetición literal (m-types de 4 notas) | > | 0,47 | 0,31–0,63 | 0,747 | 1,000 | 0,194 | 0,203 | 46 | 0,57 | 0,55 |
| H2 repetición variada (contorno y ritmo) | > | 0,57 | 0,40–0,73 | 0,417 | 1,000 | 0,333 | 0,310 | 46 | 0,62 | 0,59 |
| H3 ganancia del STM, 2.ª mitad (F6) | > | 0,42 | 0,25–0,59 | 0,366 | 1,000 | 0,263 | 0,488 | 46 | 0,57 | 0,44 |
| H4 culminación única y en 50–85 % (F7) | > | 0,49 | 0,36–0,62 | 1,000 | 1,000 | 0,000 | 0,000 | 46 | 0,47 | 0,53 |
| H5 contorno global típico (F7) | > | 0,58 | 0,42–0,75 | 0,376 | 1,000 | 0,686 | 0,616 | 46 | 0,58 | 0,57 |
| H6 grados conjuntos | > | 0,45 | 0,27–0,62 | 0,542 | 1,000 | 0,569 | 0,628 | 46 | 0,46 | 0,43 |
| H7 sorpresa positiva (F4) | > | 0,57 | 0,50–0,64 | 0,225 | 1,000 | 0,000 | 0,000 | 43 | 0,59 | 0,50 |
| H8 IC del cierre de frase (F5) | < | 0,51 | 0,30–0,70 | 0,960 | 1,000 | 3,059 | 3,238 | 34 | 0,50 | 0,41 |
| H9 regresión tras el salto (F10) | > | 0,48 | 0,33–0,64 | 0,856 | 1,000 | 1,000 | 1,000 | 41 | 0,56 | 0,36 |
| H10 entropía de intervalos | < | 0,49 | 0,32–0,66 | 0,938 | 1,000 | 2,865 | 2,874 | 46 | 0,53 | 0,45 |
| H11 log DF de los m-types (distintividad) | < | 0,47 | 0,30–0,64 | 0,708 | 1,000 | -2,295 | -2,231 | 46 | 0,45 | 0,42 |
| H12 entropía de duraciones | < | 0,51 | 0,34–0,67 | 0,917 | 1,000 | 1,340 | 1,321 | 46 | 0,53 | 0,47 |
| E1 nPVI de los IOI | > | 0,46 | 0,29–0,64 | 0,614 | (expl.) | 34,693 | 43,048 | 46 | 0,45 | 0,51 |
| E2 ámbito (semitonos) | < | 0,37 | 0,22–0,54 | 0,137 | (expl.) | 14,000 | 16,500 | 46 | 0,41 | 0,49 |
| E3 notas por pulso | < | 0,52 | 0,35–0,69 | 0,844 | (expl.) | 1,333 | 1,243 | 46 | 0,53 | 0,45 |
| E4 pendiente entre puntos de giro | < | 0,59 | 0,41–0,76 | 0,323 | (expl.) | 5,376 | 4,519 | 46 | 0,62 | 0,52 |
| E0 IC medio (control de la tubería) | > | 0,50 | 0,33–0,68 | 1,000 | (expl.) | 3,027 | 3,071 | 46 | 0,42 | 0,42 |

### Tema entero (sin control de la longitud)

| Rasgo | AUC | IC 95 % | p | p Holm | mediana célebres | mediana controles |
|---|---:|---|---:|---:|---:|---:|
| H1 repetición literal (m-types de 4 notas) | 0,57 | 0,40–0,74 | 0,434 | 1,000 | 0,228 | 0,167 |
| H2 repetición variada (contorno y ritmo) | 0,62 | 0,45–0,78 | 0,153 | 1,000 | 0,427 | 0,357 |
| H3 ganancia del STM, 2.ª mitad (F6) | 0,57 | 0,40–0,74 | 0,445 | 1,000 | 0,701 | 0,381 |
| H4 culminación única y en 50–85 % (F7) | 0,47 | 0,34–0,60 | 0,736 | 1,000 | 0,000 | 0,000 |
| H5 contorno global típico (F7) | 0,58 | 0,41–0,74 | 0,377 | 1,000 | 0,664 | 0,603 |
| H6 grados conjuntos | 0,46 | 0,30–0,63 | 0,638 | 1,000 | 0,586 | 0,567 |
| H7 sorpresa positiva (F4) | 0,59 | 0,50–0,70 | 0,073 | 0,882 | 0,000 | 0,000 |
| H8 IC del cierre de frase (F5) | 0,50 | 0,33–0,66 | 1,000 | 1,000 | 3,290 | 2,836 |
| H9 regresión tras el salto (F10) | 0,56 | 0,40–0,73 | 0,429 | 1,000 | 1,000 | 0,750 |
| H10 entropía de intervalos | 0,53 | 0,35–0,70 | 0,769 | 1,000 | 2,894 | 2,965 |
| H11 log DF de los m-types (distintividad) | 0,45 | 0,28–0,63 | 0,592 | 1,000 | -2,325 | -2,283 |
| H12 entropía de duraciones | 0,53 | 0,36–0,70 | 0,728 | 1,000 | 1,406 | 1,345 |
| E1 nPVI de los IOI | 0,45 | 0,27–0,62 | 0,583 | (expl.) | 34,935 | 42,880 |
| E2 ámbito (semitonos) | 0,41 | 0,25–0,58 | 0,323 | (expl.) | 14,000 | 17,000 |
| E3 notas por pulso | 0,53 | 0,37–0,71 | 0,733 | (expl.) | 1,417 | 1,248 |
| E4 pendiente entre puntos de giro | 0,62 | 0,45–0,79 | 0,164 | (expl.) | 5,775 | 4,740 |
| E0 IC medio (control de la tubería) | 0,42 | 0,26–0,61 | 0,376 | (expl.) | 2,981 | 3,094 |

**Dependencia de la longitud** (|AUC entero − AUC N = 32| ≥ 0,08): H1 repetición literal (m-types de 4 notas) (0,57 → 0,47), H3 ganancia del STM, 2.ª mitad (F6) (0,57 → 0,42)

**Sobreviven a Holm en N = 32, en la dirección preregistrada:** **ninguno**

**Con el tema entero:** ninguno

### Réplica en dos mitades por compositor (N = 32)

- Mitad A (9 célebres, 11 controles): A. Dvořák; Anónimo (atrib. J. S. Bach) + C. Petzold (atrib. tradicional a J. S. Bach); E. Grieg; F. Chopin; F. Ries + J. Brahms; G. Bizet; G. Verdi + J. Strauss (hijo); J. S. Bach; R. Schumann.
- Mitad B (13 célebres, 13 controles): A. Vivaldi; C. Saint-Saëns + Ch. Gounod; E. Satie; F. J. Haydn; F. Schubert; G. F. Händel; J. Pachelbel; L. van Beethoven; W. A. Mozart.
- Descubrir: p < 0,05 por permutación (5000) en una mitad; confirmar: misma dirección y p unilateral < 0,05 (Mann-Whitney, aproximación normal) en la otra.

| Rasgo | A: AUC (p) | B: AUC | ¿se replica A→B? | B: AUC (p) | A: AUC | ¿se replica B→A? | 500 particiones al azar: descubierto / confirmado |
|---|---:|---:|:-:|---:|---:|:-:|---:|
| H1 repetición literal (m-types de 4 notas) | 0,41 (0,528) | 0,52 | no | 0,52 (0,868) | 0,41 | no | 0 % / 0 % |
| H2 repetición variada (contorno y ritmo) | 0,66 (0,267) | 0,51 | no | 0,51 (0,974) | 0,66 | no | 5 % / 0 % |
| H3 ganancia del STM, 2,ª mitad (F6) | 0,48 (0,941) | 0,38 | no | 0,38 (0,322) | 0,48 | no | 0 % / 0 % |
| H4 culminación única y en 50–85 % (F7) | 0,53 (1,000) | 0,46 | no | 0,46 (1,000) | 0,53 | no | 1 % / 0 % |
| H5 contorno global típico (F7) | 0,56 (0,712) | 0,60 | no | 0,60 (0,378) | 0,56 | no | 6 % / 0 % |
| H6 grados conjuntos | 0,34 (0,244) | 0,54 | no | 0,54 (0,779) | 0,34 | no | 0 % / 0 % |
| H7 sorpresa positiva (F4) | 0,56 (0,480) | 0,58 | no | 0,58 (0,470) | 0,56 | no | 11 % / 0 % |
| H8 IC del cierre de frase (F5) | 0,70 (0,286) | 0,38 | no | 0,38 (0,371) | 0,70 | no | 0 % / 0 % |
| H9 regresión tras el salto (F10) | 0,33 (0,183) | 0,60 | no | 0,60 (0,401) | 0,33 | no | 2 % / 0 % |
| H10 entropía de intervalos | 0,66 (0,265) | 0,40 | no | 0,40 (0,424) | 0,66 | no | 0 % / 0 % |
| H11 log DF de los m-types (distintividad) | 0,37 (0,368) | 0,53 | no | 0,53 (0,802) | 0,37 | no | 1 % / 0 % |
| H12 entropía de duraciones | 0,43 (0,645) | 0,57 | no | 0,57 (0,573) | 0,43 | no | 0 % / 0 % |

La última columna cuenta las dos direcciones de cada partición (descubrir en una mitad, confirmar en la otra), siempre en la dirección preregistrada: qué fracción de mitades «descubre» el rasgo con p unilateral < 0,05 y, de esas, cuántas veces lo confirma la otra mitad.

### Modelo combinado (regresión logística, L2 = 1, dejando una pieza fuera; N = 32)

| Modelo | AUC (LOO) | IC 95 % | p (permutación del procedimiento entero, 200) |
|---|---:|---|---:|
| Preregistrado: H1 repetición literal (m-types de 4 notas) + H5 contorno global típico (F7) + H11 log DF de los m-types (distintividad) | 0,23 | 0,11–0,39 | 0,856 |
| Los 3 mejores de los 12, elegidos dentro de cada pliegue | 0,08 | 0,02–0,17 | 0,970 |

Rasgos elegidos en los pliegues (veces de 46): H3 ganancia del STM, 2.ª mitad (F6) (37), H5 contorno global típico (F7) (37), H7 sorpresa positiva (F4) (29), H2 repetición variada (contorno y ritmo) (27), H6 grados conjuntos (8)

Coeficientes del modelo preregistrado con los 46 temas (rasgos estandarizados): H1 repetición literal (m-types de 4 notas) -0,02, H5 contorno global típico (F7) 0,22, H11 log DF de los m-types (distintividad) 0,02

### Nuestras obras y el corpus (primeras 32 notas del tema)

Ningún rasgo sobrevive; se muestran, **solo como descripción**, los 4 de mayor |AUC − ½|: H3 ganancia del STM, 2.ª mitad (F6) (AUC 0,42), H5 contorno global típico (F7) (AUC 0,58), H2 repetición variada (contorno y ritmo) (AUC 0,57), H7 sorpresa positiva (F4) (AUC 0,57).

Cada celda: valor (percentil entre las célebres / entre los controles). Última columna: probabilidad de «célebre» del modelo preregistrado entrenado con los 46 temas.

| Melodía | H3 | H5 | H2 | H7 | P(célebre) |
|---|---:|---:|---:|---:|---:|
| romanza-en-sol | 0,217 (36 / 33) | 0,838 (95 / 88) | 0,138 (16 / 19) | 0,000 (43 / 50) | 0,54 |
| largo-en-do | -0,001 (27 / 25) | 0,803 (82 / 88) | 0,207 (25 / 40) | 0,000 (43 / 50) | 0,54 |
| arioso-en-re | -0,039 (27 / 21) | 0,702 (59 / 67) | 0,345 (50 / 58) | 0,000 (43 / 50) | 0,51 |
| romanza-en-vela | 1,071 (77 / 75) | 0,766 (77 / 79) | 0,423 (59 / 67) | 0,000 (43 / 50) | 0,52 |
| lamento-camino-alto | 0,343 (55 / 33) | 0,366 (18 / 21) | 0,517 (68 / 75) | 0,000 (43 / 50) | 0,42 |
| intermezzo-primera-luz | 0,549 (68 / 58) | 0,698 (55 / 67) | 0,586 (73 / 79) | 0,333 (91 / 100) | 0,51 |
| *corpus (LOO)* | | | | | |
| arioso-bach | 0,215 (36 / 33) | 0,659 (36 / 62) | 0,552 (70 / 79) | 0,000 (43 / 50) | 0,51 |
| bach-air | 0,488 (68 / 50) | 0,785 (82 / 83) | 0,448 (61 / 67) | 0,000 (43 / 50) | 0,54 |
| bach-brandenburgo1-adagio | -0,061 (23 / 21) | 0,878 (100 / 96) | 0,448 (61 / 67) | 0,000 (43 / 50) | 0,56 |
| handel-cara-sposa | 0,517 (68 / 50) | 0,758 (77 / 79) | 0,241 (27 / 42) | 0,000 (43 / 50) | 0,53 |
| vivaldi-rv356-largo | 0,189 (36 / 33) | 0,429 (27 / 29) | 0,586 (73 / 79) | 0,333 (91 / 100) | 0,45 |
| vivaldi-invierno-largo | 0,095 (27 / 33) | 0,673 (45 / 62) | 0,345 (50 / 58) | 0,000 (43 / 50) | 0,51 |
| vivaldi-rv519-largo | 0,181 (36 / 33) | 0,574 (27 / 46) | 0,655 (77 / 88) | 0,000 (43 / 50) | 0,49 |
| vivaldi-rv549-largo | 0,570 (68 / 62) | 0,648 (32 / 62) | 0,586 (73 / 79) | 0,000 (43 / 50) | 0,50 |
| vivaldi-rv578-larghetto | 0,652 (68 / 62) | 0,871 (100 / 92) | 0,379 (55 / 58) | 0,000 (43 / 50) | 0,56 |
| vivaldi-rv310-largo | 0,965 (73 / 75) | 0,888 (100 / 96) | 0,724 (80 / 100) | 0,250 (89 / 100) | 0,57 |
| vivaldi-primavera-largo | 0,795 (68 / 75) | 0,887 (100 / 96) | 0,345 (50 / 58) | 0,000 (43 / 50) | 0,56 |
| vivaldi-verano-adagio | 0,244 (41 / 33) | 0,799 (82 / 88) | 0,517 (68 / 75) | 0,000 (43 / 50) | 0,54 |
| dvorak-op75-1 | 0,356 (59 / 33) | 0,888 (100 / 96) | 0,414 (59 / 62) | 0,000 (43 / 50) | 0,56 |
| dvorak-op75-2 | 1,322 (82 / 79) | 0,823 (91 / 88) | 0,172 (18 / 33) | 0,000 (43 / 50) | 0,54 |
| dvorak-op75-3 | 0,206 (36 / 33) | 0,880 (100 / 96) | 0,310 (50 / 48) | 0,000 (43 / 50) | 0,56 |
| dvorak-op75-4 | 0,469 (68 / 50) | 0,846 (100 / 92) | 0,621 (75 / 83) | 0,000 (43 / 50) | 0,56 |
| dvorak-op96-lento | 0,409 (64 / 42) | 0,795 (82 / 83) | 0,310 (50 / 48) | 0,000 (43 / 50) | 0,54 |
| dvorak-sinf9-largo | 0,414 (64 / 42) | 0,551 (27 / 46) | 0,345 (50 / 58) | 0,000 (43 / 50) | 0,48 |
| berceuse-faure | 2,609 (95 / 100) | 0,887 (100 / 96) | 0,414 (59 / 62) | 0,000 (43 / 50) | 0,55 |
| sicilienne-faure | 0,877 (68 / 75) | 0,856 (100 / 92) | 0,828 (89 / 100) | 0,000 (43 / 50) | 0,55 |

Medianas de referencia: H3 célebres 0,263, controles 0,488; H5 célebres 0,686, controles 0,616; H2 célebres 0,333, controles 0,310; H7 célebres 0,000, controles 0,000

### Datos por tema (N = 32)

| Tema | Grupo | Notas | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 | H9 | H10 | H11 | H12 | E1 | E2 | E3 | E4 | E0 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| beethoven-para-elisa | celebre | 35 | 0,759 | 0,759 | 2,784 | 0,000 | 0,845 | 0,419 | 0,000 | 2,534 | 1,000 | 3,563 | -2,471 | 0,625 | 30,000 | 16,000 | 1,524 | 6,791 | 2,862 |
| beethoven-oda-alegria | celebre | 62 | 0,759 | 0,276 | 1,411 | 0,000 | 0,781 | 0,677 | 1,000 | — | — | 2,059 | -2,046 | 0,993 | 21,778 | 7,000 | 0,941 | 0,062 | 2,036 |
| mozart-pequena-serenata-i | celebre | 57 | 0,000 | 0,276 | 0,096 | 0,000 | 0,837 | 0,138 | 0,000 | 4,671 | 1,000 | 3,070 | -2,535 | 1,115 | 42,508 | 12,000 | 1,208 | 6,052 | 3,508 |
| mozart-alla-turca | celebre | 38 | 0,207 | 0,862 | -0,048 | 0,000 | 0,151 | 0,806 | 0,000 | 3,113 | 1,000 | 2,634 | -1,803 | 1,110 | 22,222 | 16,000 | 2,560 | 2,666 | 2,845 |
| mozart-k545-i | celebre | 117 | 0,207 | 0,379 | -0,305 | 1,000 | 0,756 | 0,828 | 0,000 | 3,006 | 1,000 | 2,884 | -1,819 | 1,653 | 33,799 | 17,000 | 1,542 | 3,042 | 2,861 |
| brahms-cancion-de-cuna | celebre | 51 | 0,000 | 0,276 | 0,249 | 0,000 | 0,696 | 0,357 | 0,000 | 2,793 | 0,800 | 3,471 | -2,559 | 1,403 | 55,333 | 12,000 | 1,143 | 3,987 | 3,452 |
| brahms-vals-15 | celebre | 33 | 0,207 | 0,724 | 0,889 | 1,000 | 0,610 | 0,387 | 0,000 | — | 0,000 | 3,239 | -2,520 | 1,502 | 41,111 | 12,000 | 1,362 | 3,296 | 3,297 |
| schubert-ave-maria | celebre | 69 | 0,000 | 0,000 | 0,363 | 1,000 | 0,751 | 0,700 | 0,000 | 2,835 | 0,000 | 2,950 | -2,252 | 2,488 | 58,868 | 9,000 | 1,829 | 6,422 | 3,423 |
| schubert-marcha-militar-1 | celebre | 59 | 0,000 | 0,379 | -0,166 | 0,000 | 0,675 | 0,839 | 0,000 | 3,598 | 1,000 | 2,597 | -2,079 | 1,631 | 33,111 | 17,000 | 2,000 | 5,970 | 2,895 |
| petzold-minueto-sol | celebre | 32 | 0,000 | 0,552 | -0,158 | 0,000 | 0,812 | 0,710 | 0,667 | 3,401 | 0,500 | 2,864 | -2,037 | 1,110 | 20,000 | 13,000 | 1,333 | 5,390 | 3,061 |
| schumann-traumerei | celebre | 41 | 0,207 | 0,621 | 0,972 | 0,000 | 0,666 | 0,452 | 0,000 | — | 0,500 | 3,502 | -2,426 | 1,184 | 35,492 | 21,000 | 1,280 | 6,788 | 3,667 |
| chopin-nocturno-9-2 | celebre | 29 | 0,000 | 0,192 | 0,269 | 1,000 | 0,699 | 0,607 | 0,000 | 3,448 | 1,000 | 3,136 | -2,495 | 2,076 | 51,605 | 16,000 | 1,891 | 16,240 | 3,510 |
| vivaldi-primavera-i | celebre | 98 | 0,586 | 0,069 | 0,351 | 0,000 | 0,811 | 0,484 | 0,000 | — | 0,333 | 2,737 | -2,337 | 1,336 | 34,603 | 12,000 | 2,000 | 12,204 | 2,535 |
| grieg-rey-montana | celebre | 52 | 0,517 | 0,448 | 1,093 | 0,000 | 0,172 | 0,516 | 0,000 | — | 1,000 | 2,790 | -2,178 | 0,645 | 21,333 | 19,000 | 1,684 | 6,062 | 2,672 |
| bizet-toreador | celebre | 18 | 0,000 | 0,133 | 0,237 | 0,000 | 0,372 | 0,412 | 0,000 | 4,067 | 1,000 | 3,029 | -2,513 | 1,971 | 79,921 | 14,000 | 1,161 | 7,943 | 3,524 |
| strauss-danubio-azul | celebre | 36 | 0,586 | 0,897 | 2,323 | 1,000 | 0,738 | 0,032 | 0,000 | — | 0,000 | 2,630 | -2,641 | 0,896 | 40,000 | 22,000 | 0,762 | 3,357 | 2,318 |
| verdi-brindisi | celebre | 25 | 0,182 | 0,273 | 0,258 | 0,000 | 0,656 | 0,583 | 0,000 | 2,173 | 1,000 | 2,872 | -2,238 | 1,472 | 34,783 | 12,000 | 2,679 | 15,000 | 2,888 |
| pachelbel-canon | celebre | 48 | 0,207 | 0,828 | 0,437 | 0,000 | 0,237 | 0,710 | 0,250 | — | — | 2,565 | -1,632 | 1,000 | 2,222 | 19,000 | 1,333 | 5,362 | 3,013 |
| haydn-himno-emperador | celebre | 52 | 0,828 | 0,138 | 1,573 | 0,000 | 0,724 | 0,710 | 0,000 | — | 1,000 | 2,866 | -2,107 | 1,345 | 27,175 | 10,000 | 1,085 | 4,074 | 2,185 |
| gounod-ave-maria | celebre | 19 | 0,000 | 0,500 | 0,157 | 1,000 | 0,669 | 0,812 | 0,000 | 2,422 | 1,000 | 2,239 | -2,423 | 2,655 | 74,200 | 14,000 | 0,613 | 2,300 | 3,041 |
| satie-gimnopedia-1 | celebre | 10 | 0,000 | 0,286 | -0,287 | 0,000 | 0,374 | 0,556 | 0,000 | 4,082 | 0,000 | 2,725 | -2,114 | 0,922 | 12,500 | 15,000 | 0,435 | 2,056 | 4,055 |
| handel-aleluya | celebre | 42 | 0,069 | 0,207 | -0,165 | 0,000 | 0,321 | 0,393 | 0,000 | 2,147 | 1,000 | 2,823 | -2,592 | 1,502 | 56,952 | 9,000 | 1,306 | 4,873 | 3,102 |
| beethoven-op10-2-ii | control | 20 | 0,000 | 0,588 | -0,295 | 1,000 | 0,120 | 0,526 | 0,000 | 1,984 | 1,000 | 3,321 | -2,265 | 0,610 | 22,222 | 25,000 | 0,870 | 3,211 | 3,621 |
| beethoven-op90-ii | control | 49 | 0,621 | 0,000 | 1,269 | 1,000 | 0,382 | 0,645 | 0,000 | 4,553 | 1,000 | 3,126 | -2,198 | 1,383 | 29,429 | 24,000 | 1,600 | 4,267 | 2,796 |
| mozart-k183-ii | control | 23 | 0,200 | 0,700 | 0,782 | 1,000 | 0,724 | 0,545 | 0,000 | 2,578 | 0,600 | 2,623 | -2,485 | 0,258 | 44,444 | 13,000 | 1,484 | 4,694 | 3,249 |
| mozart-k545-iii | control | 41 | 0,000 | 0,655 | -0,018 | 0,000 | 0,729 | 0,548 | 0,000 | 3,399 | 0,333 | 3,124 | -2,132 | 0,954 | 23,556 | 14,000 | 2,462 | 9,033 | 3,411 |
| mozart-k545-ii | control | 46 | 0,069 | 0,414 | 0,555 | 0,000 | 0,643 | 0,643 | 0,000 | 3,926 | 0,000 | 3,069 | -2,138 | 1,829 | 58,226 | 15,000 | 1,662 | 3,555 | 3,265 |
| dvorak-sinf9-scherzo | control | 27 | 0,000 | 0,458 | -0,155 | 1,000 | 0,627 | 0,538 | 0,000 | 3,458 | 0,500 | 2,781 | -2,171 | 1,857 | 50,706 | 12,000 | 1,125 | 3,107 | 3,100 |
| ries-cancion-de-cuna | control | 44 | 0,414 | 0,138 | 1,707 | 0,000 | 0,771 | 0,267 | 0,000 | 1,919 | 1,000 | 3,100 | -2,582 | 1,833 | 47,651 | 17,000 | 1,000 | 5,540 | 3,024 |
| brahms-vals-10 | control | 42 | 0,345 | 0,690 | 0,518 | 1,000 | 0,236 | 0,677 | 0,000 | — | — | 2,805 | -1,969 | 0,696 | 8,889 | 17,000 | 1,684 | 4,542 | 3,042 |
| schubert-im-fruhling | control | 49 | 0,241 | 0,414 | 0,457 | 0,000 | 0,839 | 0,516 | 0,000 | 3,491 | — | 2,735 | -1,945 | 1,561 | 41,651 | 12,000 | 2,286 | 3,550 | 2,958 |
| schubert-marcha-militar-2 | control | 58 | 0,207 | 0,138 | 0,388 | 0,000 | 0,498 | 0,645 | 0,000 | 4,762 | 1,000 | 2,829 | -2,395 | 1,806 | 34,667 | 16,000 | 2,133 | 4,163 | 3,183 |
| bach-loure-bwv1006 | control | 29 | 0,000 | 0,154 | 0,043 | 0,000 | 0,213 | 0,536 | 0,000 | 2,752 | 1,000 | 3,119 | -2,426 | 1,786 | 49,700 | 19,000 | 1,184 | 4,503 | 2,996 |
| bach-minueto-anh118 | control | 28 | 0,080 | 0,160 | -0,143 | 1,000 | 0,463 | 0,667 | 0,000 | 2,490 | 1,000 | 3,302 | -2,301 | 2,283 | 41,380 | 19,000 | 1,167 | 6,078 | 3,236 |
| schumann-gluckes-genug | control | 31 | 0,250 | 0,321 | 0,777 | 0,000 | 0,876 | 0,500 | 0,000 | 3,564 | 0,750 | 2,919 | -2,191 | 0,754 | 16,092 | 17,000 | 1,938 | 5,474 | 3,377 |
| chopin-nocturno-9-3 | control | 43 | 0,000 | 0,310 | 0,040 | 0,000 | 0,889 | 0,871 | 0,000 | — | 1,000 | 2,545 | -2,100 | 2,156 | 68,788 | 12,000 | 2,341 | 3,961 | 3,254 |
| vivaldi-verano-i | control | 37 | 0,000 | 0,655 | 0,546 | 1,000 | 0,796 | 0,720 | 0,000 | 3,751 | 1,000 | 3,299 | -2,600 | 1,350 | 57,079 | 20,000 | 0,696 | 5,037 | 3,673 |
| grieg-troldtog | control | 40 | 0,759 | 0,310 | 2,022 | 0,000 | 0,184 | 0,613 | 0,000 | — | 1,000 | 2,987 | -2,378 | 1,291 | 52,000 | 20,000 | 1,255 | 6,479 | 2,315 |
| bizet-entreacto-ii | control | 24 | 0,000 | 0,190 | 1,704 | 0,000 | 0,643 | 0,261 | 0,000 | 2,524 | 1,000 | 2,616 | -2,748 | 1,916 | 50,996 | 8,000 | 1,548 | 6,849 | 2,670 |
| verdi-traviata-valzer | control | 42 | 0,414 | 0,207 | 0,727 | 0,000 | 0,604 | 0,696 | 0,000 | 1,947 | 0,667 | 2,466 | -2,320 | 0,974 | 33,651 | 14,000 | 0,790 | 1,678 | 2,571 |
| verdi-traviata-stretta | control | 38 | 0,690 | 0,310 | 1,977 | 0,000 | 0,681 | 0,500 | — | 2,780 | 1,000 | 3,152 | -2,461 | 1,014 | 45,968 | 17,000 | 1,185 | 4,535 | 2,602 |
| pachelbel-giga | control | 25 | 0,364 | 0,545 | -0,088 | 0,000 | 0,246 | 0,708 | — | 4,103 | 0,000 | 2,672 | -1,776 | 0,916 | 16,232 | 22,000 | 2,273 | 5,119 | 2,723 |
| haydn-op76-3-minueto | control | 36 | 0,069 | 0,483 | 0,395 | 0,000 | 0,383 | 0,452 | 0,000 | — | 0,750 | 3,671 | -2,472 | 1,258 | 22,444 | 29,000 | 1,032 | 5,157 | 3,945 |
| saint-saens-romance-op36 | control | 21 | 0,000 | 0,000 | -0,141 | 0,000 | 0,533 | 0,750 | — | 2,401 | 1,000 | 2,395 | -2,151 | 2,331 | 56,558 | 12,000 | 0,913 | 3,687 | 3,104 |
| satie-gimnopedia-2 | control | 17 | 0,571 | 0,000 | 1,715 | 0,000 | 0,503 | 0,812 | 0,000 | 4,045 | 0,500 | 2,399 | -1,904 | 0,978 | 20,000 | 9,000 | 0,708 | 2,239 | 2,799 |
| handel-gavota-aylesford | control | 38 | 0,586 | 0,138 | 0,456 | 0,000 | 0,706 | 0,774 | 0,000 | 3,078 | — | 2,305 | -2,035 | 1,050 | 46,349 | 14,000 | 1,231 | 0,564 | 2,535 |

## 4. Qué sobrevive

**Nada.** Ninguno de los 12 rasgos preregistrados separa las célebres de los controles:
- en el contraste principal, de N = 32, ninguna p sin corregir baja de 0,05 (la menor es 0,22, la
  de H7) y todas las p de Holm valen 1,000;
- con el tema entero, la menor p sin corregir es 0,073 (H7, sorpresa positiva, AUC 0,59) y su p de
  Holm, 0,88;
- con N = 10 notas, tampoco sale nada;
- entre los exploratorios, el más alejado del azar es el ámbito (E2): AUC 0,37 (las célebres
  tienen menos ámbito, 14 frente a 16,5 semitonos), con IC 0,22–0,54 y p = 0,14. Es exploratorio y
  no llega.

Todos los AUC caen entre 0,37 y 0,62, dentro del intervalo del azar (0,33–0,66). El control de la
tubería (E0, IC medio) reproduce el resultado negativo ya conocido: AUC 0,42 con el tema entero.

**Longitud.** Dos rasgos dependen de ella:
- la repetición literal (H1) pasa de 0,57 con el tema entero a 0,47 con N = 32;
- la ganancia del STM (H3), de 0,57 a 0,42.

Lo poco que «sacan» las célebres con el tema entero es que son más largas: hay más ocasiones de
repetirse y el STM tiene más que aprender. A igual longitud, desaparece.

**Un aviso sobre el método.** La versión del código con el error de H8, el que contaba como cierre
el recorte a 32 notas, daba un AUC de 0,36 en la dirección preregistrada, el valor más cercano a
la significación de todo el estudio. Era un artefacto: los temas célebres, más largos, se recortan
más a menudo en mitad de una frase. Corregido, da 0,51. Es justo el tipo de falso hallazgo que el
protocolo debía cazar.

## 5. Réplica

- En la partición fijada, ningún rasgo pasa siquiera el primer filtro: ninguna mitad da p < 0,05.
  Los AUC cambian de lado de una mitad a otra:
  - H8, de 0,70 a 0,38;
  - H10, de 0,66 a 0,40;
  - H9, de 0,33 a 0,60.
  Es la firma del ruido.
- En las 500 particiones aleatorias por compositor, los rasgos «se descubren» en una mitad entre el
  0 % y el 11 % de las veces. Con el azar puro se espera en torno al 5 %. **La otra mitad no
  confirma ninguno ni una sola vez** (0 %).

## 6. Modelo combinado

- **El preregistrado** (H1 + H5 + H11: «típico en lo global, distintivo en lo local y repetido»)
  da un AUC dejando una pieza fuera de 0,23, con IC 0,11–0,39 y p = 0,86 por permutación del
  procedimiento.
- **El de los 3 mejores elegidos dentro de cada pliegue** da 0,08, con p = 0,97.

Un AUC muy por debajo de ½ al dejar una pieza fuera **no es una señal invertida**. Es el sesgo
conocido de esa validación cuando no hay señal: al quitar una pieza de un grupo, la media del
entrenamiento se desplaza hacia el otro grupo y el modelo puntúa la pieza al revés. La permutación
lo confirma, porque los modelos con etiquetas al azar dan AUC igual de bajos (p = 0,86 y 0,97).
Los coeficientes con los 46 temas son casi nulos (−0,02, 0,22 y 0,02) y la probabilidad de
«célebre» de cualquier melodía queda entre 0,42 y 0,57.

## 7. Nuestras obras

Como nada sobrevive, no hay criterio validado para decir a qué grupo se parecen nuestros temas. La
descripción, con las primeras 32 notas de cada tema, es esta:
- **Las 6 obras caen dentro de las dos distribuciones**, igual que las 21 piezas del corpus. Su
  probabilidad de «célebre» va de 0,42 a 0,54, la misma que la de Bach, Vivaldi y Dvořák (de 0,45
  a 0,57). Ningún rasgo pone nuestras obras fuera del intervalo de los temas de autor, ni por
  arriba ni por abajo.
- **Frente a la escucha del usuario,** que valoró el tema de «En vela» con un 4 y los de «Primera
  luz» y «El camino alto» con un 2:
  - «En vela» es la de más ganancia del STM de las seis (1,07 bits: percentil 77 entre las
    célebres) y la de más repetición literal (0,385: percentil 73);
  - «El camino alto» tiene el contorno menos típico (H5, percentil 18) y la probabilidad más baja
    (0,42);
  - «Primera luz» queda en medio en todo.

  Encaja con la idea de que «se queda lo que se repite», pero son 3 puntos y los dos rasgos no
  separan los 46 temas. **No es evidencia**: es una pista para el kit de escucha.

## 8. Limitaciones

- **Potencia.** Con 22 frente a 24 piezas, simulando desplazamientos normales:
  - un AUC verdadero de 0,66 se detecta con p < 0,05 solo el 49 % de las veces, y con la
    corrección de Holm, el 15 %;
  - hace falta un AUC de 0,76 para el 90 % sin corrección, o de 0,80 para el 80 % con Holm.

  Los efectos de la literatura son de ese tamaño pequeño: Jakubowski et al. aciertan el 62,5 % y
  Müllensiefen y Halpern llegan a un R² de 0,09–0,25 con validación cruzada. El estudio solo podía
  ver efectos grandes, y **descarta los grandes**: en los 12 rasgos principales, el IC al 95 % no
  llega a 0,75. No descarta efectos del tamaño de la literatura.
- **«Célebre» no es «memorable».** La fama depende de la armonía, la orquestación, el texto, la
  exposición y la historia, que una melodía suelta no ve. Los controles también son de grandes
  compositores, así que el contraste es «tema de autor famoso frente a tema de autor menos
  famoso», no «bueno frente a malo».
- **Sesgos del conjunto.**
  - Las célebres son más largas (46,5 frente a 35,3 notas). N = 32 lo controla, pero 15 temas (5
    célebres y 10 controles) tienen menos notas y entran enteros.
  - Los controles incluyen fragmentos con silencios (H8 solo se puede medir en 34 temas, porque
    en el resto no cierra ninguna frase dentro de las 32 notas).
  - El 4/4 pesa más entre las célebres.
- **Recortar cambia algunos rasgos.** H4 y H5 son globales: en 32 notas, la culminación y el
  contorno son los del recorte, no los del tema. Con el tema entero, tampoco separan (0,47 y 0,58).
- **Referencia estrecha.** El corpus es de movimientos lentos de Bach, Vivaldi, Dvořák y Fauré.
  Las densidades (H5) y las frecuencias de documento (H11) se miden frente a ese estilo, no frente
  a la enculturación de un oyente general.
- **Aproximaciones.** Los *m-types* y la pendiente entre giros aproximan FANTASTIC, no son su
  código.

## 9. Recomendación para la fase F5 de la skill

1. **No usar ningún rasgo de este estudio como filtro ni como puntuación de memorabilidad.** Esto
   incluye las bandas F3, F4, F6, F7 y F8 de `expectativa-melodica.md` §5, en cuanto «predicen que
   el tema se recuerda». Esa afirmación no se sostiene en 46 temas de nuestro repertorio. Si la
   función de puntuación se implementa, sus pesos no pueden justificarse por la memorabilidad.
2. **Usar las medidas solo como detector de anomalías.** Los 46 temas de autor marcan el rango
   normal de cada rasgo. Un candidato por debajo del percentil 5 o por encima del 95 de ese rango
   (con `memorabilidad.py rasgos <obra.ly>`) merece una segunda mirada: por ejemplo, ninguna
   repetición, un contorno muy raro o un ámbito desmesurado. Que esté dentro no dice nada a su
   favor.
3. **La memorabilidad la decide el oyente.** En F5, conviene escribir de 3 a 5 temas candidatos que
   difieran a propósito en lo que sí parece haber funcionado con él, que es la repetición de la
   célula (como «En vela»), y menos en lo demás. Después, un kit a ciegas de temas sueltos
   (`evaluacion_ciegas.py`) con la pregunta «¿se te queda?». Cada valoración se guarda.
4. **Rehacer este estudio con el oyente como variable.** Con 30–40 temas valorados por él, es la
   única pregunta que importa: no si un rasgo distingue la fama, sino si predice **su** recuerdo.
   Las hipótesis H1–H12 y el código ya están listos; solo cambia la etiqueta.
