# Cómo evalúa el campo la música generada por IA (simbólica y audio), estado a diciembre de 2026

Notas de investigación (16-12-2026). Se buscaron unas 20 fuentes; casi todas son primarias (arXiv, actas, páginas de modelos). Algunos PDF se leyeron en local con `pymupdf` cuando el lector web no podía. Lo que no se pudo verificar va en «Lagunas», nunca como hecho.

## 1. Encuestas y consenso: métricas objetivas frente a pruebas de escucha

### Takeaway
Hay consenso entre las encuestas de 2020 a 2025: las métricas objetivas solo describen facetas sueltas y se correlacionan mal o de forma parcial con la percepción. La prueba de escucha sigue siendo la referencia, aunque es cara, poco reproducible y a menudo está mal diseñada. La encuesta más completa (Lerch et al. 2025) cita expresamente la ley de Goodhart para las métricas que se usan como objetivo de entrenamiento.

### Cited Findings
- **Xiong et al. (arXiv, 26-08-2023)**, «A Comprehensive Survey for Evaluation Methodologies of AI-Generated Music». Clasifica los métodos en subjetivos, objetivos y combinados. La prueba de escucha es el método subjetivo más común y tiene dos variantes: el test de Turing musical y los cuestionarios basados en teoría de la composición. Las métricas objetivas «a menudo carecen de interpretabilidad». Pide sistemas estandarizados, tender puentes entre lo subjetivo y lo objetivo y evaluar la creatividad — [arXiv 2308.13736](https://arxiv.org/abs/2308.13736v1)
- **Ji, Luo y Yang (2020)**, encuesta de generación musical profunda por niveles de representación, algoritmos y evaluación — [arXiv 2011.06801](https://arxiv.org/pdf/2011.06801). No se leyó su contenido; ver Lagunas.
- **Lerch, Arthur, Bryan-Kinns, Ford, Sun y Vinay**, «Survey on the Evaluation of Generative Models in Music» (arXiv 2506.05104 v4, 20-09-2025; plantilla de *Journal of the ACM*):
  - Cualquier conjunto de rasgos medidos es «solo un pequeño subconjunto» de las características musicales posibles.
  - Es especialmente problemático usar como evaluación una propiedad que se empleó como objetivo de entrenamiento o como pérdida, y cita la ley de Goodhart («cuando una medida se convierte en objetivo, deja de ser una buena medida»).
  - Los tests de Turing (humano frente a IA, elección binaria forzada) siguen siendo de las evaluaciones subjetivas más comunes. Se critican por tres motivos: suelen usar un subconjunto pequeño y quizá escogido de las salidas, se analizan con contrastes (t-test) cuya hipótesis deseada es la nula («no hay diferencia»), lo que sesga a favor del sistema, y se agravan con muestras pequeñas y varianza alta.
  - Advierte que la pericia musical cambia los juicios estéticos y que la preferencia suele medirse en una sola dimensión («cuánto gusta»). Recomienda definir operativamente cada rasgo, también ante los participantes.
  - Recomienda SPECS (Jordanous) para evaluar la creatividad del sistema.
  - Recoge la «evaluación por clasificador»: entrenar un modelo que distinga música humana de generada.
  - Trata el plagio y la memorización: los sistemas pueden memorizar y reproducir datos de entrenamiento, y en música los casos se identifican con más dificultad que en imagen o texto.
  - Fuente de todo lo anterior: [arXiv 2506.05104](https://arxiv.org/pdf/2506.05104v4)
- **Kader y Karmaker (UCF, arXiv, 24-08-2025)**, «A Survey on Evaluation Metrics for Music Generation» — [arXiv 2509.00051](https://arxiv.org/html/2509.00051v1)
  - No aporta coeficientes propios.
  - Recoge que CLAP-score, FAD y KLD «a menudo se alinean mal» con las preferencias humanas (Yuan et al. 2025), y que KAD y MAD se correlacionan mejor que FAD.
  - Recoge que los conjuntos de preferencias humanas a menudo no casan con predictores estéticos entrenados de forma independiente (Zhang et al. 2025).
  - Señala que, en los conjuntos revisados, solo el 5,7 % de la música es no occidental.
  - Recomienda un marco de tres partes (calidad y estructura, adherencia a la instrucción, similitud con referencias), descomponer la «calidad global» en dimensiones definidas que puntúen expertos y documentar el diseño de las escuchas.
- **Yang y Lerch (2020), métricas simbólicas**: *Overlapped Area* y KLD entre distribuciones intraconjunto e interconjunto de rasgos de altura y ritmo (herramienta MGEval). Variantes posteriores como *Macro Overlapped Area* añaden el orden temporal. Son comunes los rasgos de MusPy, music21 y jSymbolic: Qualified Note, Chord Tonal Distance y Pitch Class Histogram Entropy. Su advertencia: «puntuaciones altas en métricas de similitud no garantizan composiciones de calidad ni con sentido musical» — [Kader y Karmaker 2025](https://arxiv.org/html/2509.00051v1)
- **Herremans y Roy (arXiv 2511.15038, noviembre de 2025)**, «Aligning Generative Music AI with Human Preferences» — [arXiv 2511.15038](https://arxiv.org/html/2511.15038v1)
  - FAD, IS y la similitud CLAP «no capturan la naturaleza subjetiva» de la apreciación musical.
  - Habla de una «paradoja de la evaluación»: juzgar la alineación exige a su vez juicio humano.
  - La evaluación está sesgada hacia géneros occidentales (rock, pop, electrónica).

### Inferences
- Para el proyecto: ninguna encuesta respalda optimizar contra una única métrica automática. Todas proponen varias capas: métricas descriptivas, predictores aprendidos y escucha humana bien diseñada. Esto coincide con el diseño actual (analizador más el panel de jueces más la escala BT).
- La crítica de Lerch a los tests de Turing analizados con t-test («no rechazar la nula» leído como «indistinguible») toca directamente a nuestro objetivo de «a ciegas, indistinguible». Conviene informarlo con intervalos de equivalencia y no con un «no significativo».

### Gaps
- No pude leer el texto completo de Yang y Lerch 2020 (Neural Computing and Applications) ni de Ji, Luo y Yang 2020. No hay cifras suyas verificadas.
- Tampoco verifiqué el protocolo y las cifras de Agres et al. 2016 («Evaluation of musical creativity and musical metacreation systems», ACM CIE), ni las de «Chu et al.» sobre buenas prácticas. La encuesta de Lerch cita a Agres (clave `agres_evaluation_2016`), pero no extraje qué dice de él.

## 2. Pruebas de escucha y tests de Turing musicales: protocolos y buenas prácticas

### Takeaway
El protocolo dominante es la comparación A/B o la escala Likert, con oyentes de pericia mixta. El test de Turing es popular pero metodológicamente débil. Hay dos tendencias recientes: (a) evaluar por pares y agregar con Bradley–Terry (Music Arena) y (b) pedir a expertos dimensiones definidas (SongEval, GroovaScore, SongBench). En simbólico clásico, NotaGen (2025) es la referencia: A/B con 92 estudiantes de conservatorio, y la música humana gana a todos los modelos.

### Cited Findings
- **NotaGen (Wang et al., febrero-marzo de 2025)**, A/B con el mismo *prompt* — [arXiv 2502.18008](https://arxiv.org/html/2502.18008v4)
  - Las partituras se presentan renderizadas con Sibelius y el MIDI con MIDIVisualizer.
  - Participan 92 personas de conservatorios, con al menos 35 respuestas válidas por grupo.
  - Criterios: atractivo melódico, fluidez armónica, equilibrio orquestal, corrección del contrapunto, coherencia estructural y formato de notación; se permite «sin preferencia».
  - Resultado: «las composiciones humanas superaron sistemáticamente a todas las salidas de los modelos». NotaGen es el que más votos saca frente a la verdad de referencia. Los porcentajes solo aparecen en una figura.
- **Lerch et al. 2025** (detalle en la sección 1): el test de Turing es simple y, en teoría, insesgado, pero en la práctica suele usar subconjuntos escogidos, muestras pequeñas y una lógica estadística invertida — [arXiv 2506.05104](https://arxiv.org/pdf/2506.05104v4)
- **Music Arena** (CMU, LMArena, Sony AI y Georgia Tech; NeurIPS 2025) — [arXiv 2507.20900](https://arxiv.org/html/2507.20900v2)
  - El usuario escribe un *prompt*, oye dos sistemas a ciegas y vota.
  - El tablero se agrega con Bradley–Terry e intervalos de confianza del 95 %.
  - Entre el 28-07 y el 31-08-2025 recogió 1.420 batallas de 373 usuarios, que dieron 1.051 votos; 193 de los 373 votaron una sola vez.
  - Acepta 10 sistemas (6 abiertos y 4 por API).
  - Primer tablero (19-09-2025): en instrumental lidera riffusion-fuzz-1-1 con 1250,8 (+52,0/−45,5; 252 votos); en voz, riffusion-fuzz-1-0 con 1172,5 (+99,1/−62,7; 144 votos).
  - Los datos están en huggingface.co/music-arena, con publicación mensual; el artículo no indica licencia.
- **SongEval** (ASLP, mayo de 2025) — [arXiv 2505.10793](https://arxiv.org/html/2505.10793v1)
  - Expertos puntúan de 1 a 5 cinco dimensiones: coherencia, memorabilidad, naturalidad de la respiración y el fraseo vocal, claridad de la estructura y musicalidad.
  - El resumen habla de «16 anotadores profesionales» y la sección 3.2 dice 4 por canción; el artículo no lo concilia.
  - No informa del acuerdo entre anotadores.
- **Audiobox Aesthetics** — [arXiv 2502.05139](https://arxiv.org/html/2502.05139v1)
  - Para la anotación se cualifica a los evaluadores con un conjunto de oro de expertos y se exige Pearson > 0,7 en PQ y PC.
  - Se reclutan 158 evaluadores, que ponen 3 notas por muestra con la sonoridad normalizada.
  - Los conjuntos de prueba llevan 10 notas por muestra.

### Inferences
- El diseño de Music Arena (pares a ciegas, BT con IC 95 %) es el mismo que ya usa el proyecto con `escala_bt.py --estricto`; el campo converge ahí.
- Con 1.051 votos para 9 o 10 sistemas, los IC de Music Arena siguen siendo de ±50 a 100 puntos. Para separar sistemas cercanos hacen falta muchos juicios por par, algo a tener en cuenta en nuestros kits pequeños.
- NotaGen confirma que, en música clásica simbólica, ni el mejor sistema de 2025 iguala a lo humano ante oyentes formados. Es un listón realista para nuestro objetivo.

### Gaps
- No verifiqué las cifras de los tests de Turing de DeepBach (Hadjeres et al. 2017; se recuerda un test en línea con más de 1.000 participantes, sin comprobar) ni de las escuchas de Music Transformer (Huang et al. 2018, comparación por pares). Hay que citarlos desde su fuente antes de usar números.
- No encontré un estándar de tamaño de muestra para escuchas de música generada; Lerch solo critica las muestras pequeñas.

## 3. Métricas aprendidas sobre audio: FAD, CLAP, MusicEval, SongEval, Audiobox Aesthetics, predictores de MOS

### Takeaway
- FAD depende de la incrustación y de la referencia. Bien configurado puede correlacionar con la calidad, pero no es comparable entre artículos.
- La similitud CLAP mide adherencia al texto, no calidad.
- Los predictores de MOS entrenados con expertos alcanzan correlaciones altas *dentro de su dominio*: SongEval, r ≈ 0,91 y SRCC de sistema ≈ 0,95–0,97; GroovaScore, SRCC 0,62–0,77.
- Funcionan peor en música humana y en instrumental.
- En canciones, Audiobox Aesthetics se queda en r ≈ 0,6–0,66, y su eje PC es poco fiable en música.

### Cited Findings
- **FAD adaptado (Gui, Gamper, Braun y Emmanouilidou, Microsoft, ICASSP 2024)** — [arXiv 2311.01616](https://arxiv.org/abs/2311.01616v2); [fadtk](https://github.com/microsoft/fadtk)
  - Con las etiquetas de MusicCaps y una prueba de escucha identifican incrustaciones y conjuntos de referencia con los que FAD «se correlaciona bien» con la calidad acústica y musical.
  - Corrigen el sesgo por tamaño de muestra (FAD∞, a imagen de FID∞) y publican `fadtk`, que recomienda la referencia FMA-Pop para música generada.
  - Parten de que los trabajos previos ya mostraban que FAD no predice bien la calidad perceptiva.
  - Un tutorial de 2026 lo resume así: FAD «varía sustancialmente» con la incrustación y la referencia, así que no es comparable entre artículos — [arXiv 2610.38252](https://arxiv.org/pdf/2610.38252)
- **Alternativas a FAD**: KAD y MAD evitan la hipótesis gaussiana y se dice que se correlacionan mejor con la preferencia. Para el texto se proponen MuLan, MuQ-MuLan o CLaMP 3 en lugar de CLAP, que no es específico de música. El Inception Score engaña si hay sobreajuste — [Kader y Karmaker 2025](https://arxiv.org/html/2509.00051v1)
- **MusicEval y AudioMOS Challenge 2025, pista 1** — [MusicEval, arXiv 2501.10811](https://arxiv.org/html/2501.10811v2); [AudioMOS 2025, arXiv 2509.01336](https://arxiv.org/html/2509.01336v1)
  - MusicEval: 2.748 clips (16,62 h) de 31 modelos y 384 *prompts*, con 13.740 notas de 14 expertos (5 por clip, Likert de 1 a 5) en impresión musical global y alineación con el texto.
  - Particiones: 1.923 de entrenamiento, 412 de desarrollo y 413 de prueba.
  - El sistema de partida (CLAP con cabezas MLP) quedó el último.
  - Ganó T09: rasgos de MuQ para la música y de RoBERTa para el texto, con atención cruzada y un apilamiento de 9 modelos mediante regresión *ridge*. Mejoró al sistema de partida un 20,8 % en calidad y un 30,4 % en alineación.
  - La alineación con el texto se predice peor que la calidad. Todos los mejores usan conjuntos de modelos. Se presentaron 9 equipos.
  - WhisQ declara +7 % de SRCC en calidad y +14 % en alineación sobre el sistema de partida — [arXiv 2506.05899](https://arxiv.org/html/2506.05899v1)
  - DORA-MOS (ASTAR-NTU) declara el primer puesto con etiquetas suavizadas por un núcleo gaussiano — [arXiv 2507.09904](https://arxiv.org/html/2507.09904v1)
  - Nota de conflicto: el resumen del reto da a T09 como primero en 13 de 16 métricas, mientras que ASTAR-NTU se atribuye el primer puesto. Puede ser que T09 sea ASTAR-NTU; no está verificado.
- **Pista 2 de AudioMOS 2025 (ejes de Audiobox)** — [arXiv 2509.01336](https://arxiv.org/html/2509.01336v1)
  - Prueba con 3.060 muestras sintéticas: 36 sistemas de TTS, TTA y TTM, 85 muestras por sistema y 10 notas por muestra.
  - Ningún equipo fue el primero en los cuatro ejes, y escalar los datos de entrenamiento no ayudó claramente.
  - El sistema de partida, WavLM, quedó 9.º, 7.º, 9.º y 10.º en PQ, PC, CE y CU.
- **Meta Audiobox Aesthetics (Tjandra et al., febrero de 2025)** — [arXiv 2502.05139](https://arxiv.org/html/2502.05139v1); [Hugging Face](https://huggingface.co/facebook/audiobox-aesthetics)
  - Datos y modelo: unas 500 h (97.000 clips, a partes iguales entre voz, sonido y música). Encoder WavLM de 12 capas con suma ponderada de capas y cabezas MLP; trabaja a 16 kHz en ventanas de 10 s.
  - **Música natural (AES-Natural), Pearson por clip**: PQ 0,887; PC 0,905; CE 0,750; CU 0,835. Frente a PAM: 0,656, −0,244, 0,675 y 0,696.
  - **PAM-music (incluye música sintética)**: AES-CE da 0,661 en CE y AES-PQ 0,587 en PQ. Aquí **PAM gana** (CE 0,699), según los autores porque no se entrenó con sintético.
  - Correlación de cada eje con la calidad global (OVL) en PAM-music: PQ 0,778, CE 0,848 y CU 0,804.
  - El eje PC no cuadra en música: su correlación con CE en música natural es de 0,001.
  - Solo se probó PQ como filtro o como *prompt*, **no como recompensa**.
  - El artículo no da licencia. El proyecto ya lo usa (`medir_audiobox.py`).
- **SongEval como evaluador** — [arXiv 2505.10793](https://arxiv.org/html/2505.10793v1)
  - Modelos: MOSNet, LDNet, SSL con MuQ y UTMOS, entrenados con 2.199 canciones y evaluados con 200 más 50 canciones reales.
  - UTMOS en musicalidad: LCC 0,916 y SRCC 0,901 por clip; LCC 0,966 y SRCC 0,969 por sistema.
  - Pearson medio con lo humano: el suyo, 0,912; rango vocal, 0,702; Audiobox CU, 0,662; PQ, 0,630; CE, 0,614; PC, 0,408.
  - El conjunto de herramientas es de uso no comercial con atribución, según el README — [GitHub](https://raw.githubusercontent.com/ASLP-lab/SongEval/main/README.md)
- **GroovaScore (Ant Group, arXiv 2612.11348, diciembre de 2026)** — [arXiv 2612.11348](https://arxiv.org/pdf/2612.11348)
  - 10.532 pistas: 5.335 humanas y 5.197 de IA; 7.844 vocales y 2.688 instrumentales.
  - Seis dimensiones: letra, melodía, arreglo, canto, mezcla y global.
  - Dentro de la distribución, para la melodía vocal, el SRCC es de 0,705 en música de IA y de 0,627 en humana; en el arreglo, de 0,711 frente a 0,623. **El predictor rinde peor en música humana.**
  - En música de IA las dimensiones covarían más: la correlación melodía–mezcla es de 0,769 en instrumental de IA frente a 0,452 en instrumental humana.
  - Sostiene que Audiobox Aesthetics y similares «no capturan» las dimensiones estéticas de la música.
- **SongBench (Tencent, arXiv 2604.25937, abril de 2026)**: 11.717 muestras de modelos punteros anotadas por profesionales en siete dimensiones (voz, instrumento, melodía, estructura, arreglo, mezcla y musicalidad). Critica que las dimensiones de SongEval se solapan y que la coherencia y la naturalidad ya están saturadas en los generadores actuales. En una prueba fina, SongEval se acerca al azar (≈ 55 % en Suno) y SongBench supera el 60 % — [arXiv 2604.25937](https://arxiv.org/pdf/2604.25937); [GitHub](https://github.com/Tencent/SongBench)

### Inferences
- Para cuerda y piano clásicos, SongEval y SongBench no sirven tal cual: son canción con voz y de dominio pop o chino-inglés.
- GroovaScore tiene 2.688 pistas instrumentales y conjunto de música humana. Es el candidato más cercano entre los predictores de audio, aunque sigue sesgado hacia la producción y no hacia la composición.
- Audiobox Aesthetics funciona como alarma de producción, que es como ya lo usa el proyecto, y no como juez de composición. Los datos lo confirman: el eje PC es inestable en música y PAM lo supera en música sintética.
- Patrón general: los predictores aprendidos tienen correlación alta por sistema y moderada por pieza, y empeoran fuera de su dominio y en música humana. Ordenan bien sistemas muy distintos, pero no dos versiones cercanas de una misma obra, que es justo nuestro caso de uso.

### Gaps
- No obtuve los SRCC absolutos del ganador de AudioMOS 2025 en las dos pistas; solo aparecen en figuras.
- No conseguí las correlaciones concretas FAD–escucha del artículo de Gui et al. (tabla por incrustación).
- No verifiqué las licencias de los datos de MusicEval, de GroovaScore ni del modelo Audiobox. Recuerdo CC BY 4.0, que concuerda con la nota de CLAUDE.md, pero no lo confirmé en el artículo.

## 4. Preferencias: MusicRL, Music Arena y modelos de recompensa (también simbólicos)

### Takeaway
- MusicRL (Google, 2024) es la única recompensa a gran escala entrenada con preferencias reales de usuarios: 300.000 pares. Sus datos no son públicos.
- Su lección: la calidad de audio y la adherencia al texto explican **solo una parte** de lo que prefiere la gente.
- En simbólico, NotaGen usa CLaMP 2 como «juez» sin etiquetas humanas: la puntuación es la similitud con las obras reales del mismo *prompt*. Mejora en escucha, pero recompensa el parecido.

### Cited Findings
- **MusicRL (Cideron et al., Google DeepMind, ICML 2024)** — [arXiv 2402.04229](https://arxiv.org/abs/2402.04229); [página del proyecto](https://google-research.github.io/seanet/musiclm/rlhf); [PMLR](https://proceedings.mlr.press/v235/cideron24a.html)
  - Recoge 300.000 preferencias por pares de usuarios de MusicLM.
  - Variantes: MusicRL-R (recompensas de calidad y adherencia al texto), MusicRL-U (modelo de recompensa de usuarios) y MusicRL-RU (las dos en secuencia).
  - MusicRL-R gana a MusicLM el 83 % de las veces (gana/(gana+pierde)); el 65,0/22,1/12,9 de victorias, empates y derrotas viene de una copia de terceros en Scribd y conviene comprobarlo. MusicRL-RU es la preferida en conjunto.
  - Conclusión: la adherencia al texto y la calidad «explican solo una parte» de la preferencia, y los evaluadores contratados quizá no representan a los usuarios.
  - Los datos no son públicos — [Herremans y Roy 2025](https://arxiv.org/html/2511.15038v1)
- **Music Arena**: la recogida pública continua de preferencias por pares se publica mensualmente. El artículo deja como trabajo futuro el metaanálisis frente a FAD, CLAP o Audiobox — [arXiv 2507.20900](https://arxiv.org/html/2507.20900v2)
  - Otro «Music Arena», el de Artificial Analysis (v1.1), lo reconstruyeron con 1.000 *prompts* y 37.000 votos de un panel a ciegas, y dejaron de contar los votos públicos para el tablero. Fuente secundaria sin fecha verificada — [alphasignal](https://alphasignal.ai/news/artificial-analysis-music-arena-v1-1-crowns-suno-v6-across-1-000-harder-prompts)
- **NotaGen y CLaMP-DPO (2025)** — [arXiv 2502.18008](https://arxiv.org/html/2502.18008v4)
  - Datos: preentrenamiento con 1,6 M de partituras ABC y ajuste fino con 8.948 obras clásicas («periodo-compositor-instrumentación»).
  - Puntuación: la «CLaMP 2 Score» es el coseno entre la incrustación de la pieza y la media de las obras reales del mismo *prompt*.
  - Pares de preferencia: unas 100 piezas por *prompt*; el 10 % de arriba es «elegido» y el 10 % de abajo, «rechazado».
  - Entrenamiento: DPOP con β = 0,1 y λ = 10, 10.000 pasos y 3 iteraciones.
  - Resultados: la ACS sube de 0,570 a 0,730, y en la escucha todos los modelos reciben más votos tras optimizar.
  - **La perplejidad sube tras optimizar**: es un mal sustituto de la calidad.
  - Limitaciones: la puntuación CLaMP 2 puede fallar con partituras corruptas o con errores de sintaxis, y el excluir plagios es opcional.
  - No analizan la correlación entre la puntuación CLaMP y el juicio humano; se apoyan en Retkowski et al. 2024.
- **Otros**:
  - Text2midi-InferAlign: búsqueda en árbol con recompensa compuesta de consistencia texto–audio y armónica; +29,4 % de CLAP score.
  - DiffRhythm+ y JAM usan SongEval y Audiobox como recompensa o evaluación, con DPO.
  - DITTO y SMITIN guían en la inferencia.
  - La encuesta solo trata el *reward hacking* en términos genéricos de RLHF, no en música.
  - Fuente: [Herremans y Roy 2025](https://arxiv.org/html/2511.15038v1); JAM: [arXiv 2507.20880](https://arxiv.org/pdf/2507.20880)

### Inferences
- La CLaMP 2 Score de NotaGen es un **juez reutilizable** para nuestras obras (MIDI y ABC, sin etiquetas): mide cercanía a un conjunto de obras reales del mismo estilo. Como recompensa la semejanza, debe ir con un control de no copia, que el proyecto ya tiene en `no_copia.py`. Si se optimiza contra ella, empujará hacia el promedio del estilo.
- MusicRL sugiere que buena parte de la preferencia no está en las dimensiones «técnicas». Es coherente con nuestra experiencia: el evaluador de banda distingue al LLM, pero no al compositor menor frente al maestro.

### Gaps
- No encontré modelos de recompensa simbólicos **abiertos** entrenados con preferencias humanas reales para música clásica.
- No encontré estudios cuantitativos de *reward hacking* en música (por ejemplo, optimizar Audiobox y empeorar en escucha).

## 5. Jueces aprendidos para música simbólica

### Takeaway
- Lo más reutilizable hoy son las incrustaciones CLaMP 2 y CLaMP 3, ya sea como distancia de distribución (FMD) o como similitud a referencias (CLaMP 2 Score).
- No encontré clasificadores simbólicos de «calidad» validados contra juicio humano.
- Los clasificadores humano frente a máquina se usan, pero la encuesta de Lerch los trata como una estrategia más, sin validación sólida.

### Cited Findings
- **Fréchet Music Distance (Retkowski, Stępniak y Modrzejewski; diciembre de 2024, revisado en enero de 2025)** — [arXiv 2412.07948](https://arxiv.org/html/2412.07948v2); [PyPI](https://pypi.org/project/frechet-music-distance/)
  - Gaussianas sobre incrustaciones CLaMP o CLaMP 2 (M3 entrenado con 1,4 M de pares música–texto), con entrada MIDI y ABC.
  - Biblioteca `frechet-music-distance` 1.0.0 con la variante FMD-Inf.
- **Evaluación por clasificador** (humano frente a generado, o por estilo): reconocida como estrategia en la encuesta de Lerch et al. — [arXiv 2506.05104](https://arxiv.org/pdf/2506.05104v4)
- **Fugas y memorización en simbólico (Bai et al., arXiv 2611.28765, 2026)** — [arXiv 2611.28765](https://arxiv.org/pdf/2611.28765)
  - Si el entrenamiento contiene otra interpretación o arreglo de una obra del conjunto de prueba, la pérdida sobreestima la generalización. Sustituir el 3,29 % de las ventanas de entrenamiento por versiones de obras de prueba reduce la NLL media hasta un 30,16 %.
  - Sin corregir, la tasa de coincidencia de pasajes largos con la continuación real es del 21,90 al 23,89 %. Su método la baja al 2,46–4,06 %.
  - Usan FMD-CLaMP1 como diagnóstico.

### Inferences
- Para nuestro caso (cuerda y piano en LilyPond → MIDI), el juez simbólico externo más fácil de montar es CLaMP 2 o 3: FMD frente al corpus del mismo carácter, o la similitud por pieza al estilo de NotaGen. Ninguno está validado contra el juicio humano de calidad. Deberían pasar antes nuestro banco FLIP/STAY, igual que cualquier juez.
- El hallazgo de Bai et al. advierte que las métricas de verosimilitud y semejanza premian la copia cuando hay fugas. Es el mismo modo de fallo que el de la CLaMP 2 Score.

### Gaps
- No verifiqué artículos concretos de clasificadores basados en MusicBERT para calidad o para humano frente a IA, ni sus cifras ni sus fallos.
- No comprobé la fecha ni las cifras de CLaMP 3.
- No encontré ningún estudio que publique la correlación entre FMD y la escucha humana.

## 6. Escollos conocidos

### Takeaway
Hay cuatro fallos recurrentes: (1) las métricas de similitud y verosimilitud premian la copia y el promedio; (2) las métricas no ven la estructura larga, porque trabajan en ventanas de 10 s; (3) los oyentes difieren según su pericia y su cultura; (4) Goodhart: lo que se optimiza deja de medir.

### Cited Findings
- **Copia y promedio**:
  - «Puntuaciones altas en métricas de similitud no garantizan calidad» — [Kader y Karmaker 2025](https://arxiv.org/html/2509.00051v1)
  - Fugas entre versiones de la misma obra: −30,16 % de NLL y más del 20 % de pasajes largos copiados — [Bai et al. 2026](https://arxiv.org/pdf/2611.28765)
  - Memorización y plagio, más difíciles de detectar en música — [Lerch et al. 2025](https://arxiv.org/pdf/2506.05104v4)
- **Estructura larga**:
  - Audiobox puntúa en ventanas de 10 s promediadas — [arXiv 2502.05139](https://arxiv.org/html/2502.05139v1)
  - SongBench señala la «estructura coherente a largo plazo» como reto y separa la dimensión «Structure» — [arXiv 2604.25937](https://arxiv.org/pdf/2604.25937)
  - Herremans y Roy citan la composición larga y la estructura jerárquica como desafío abierto — [arXiv 2511.15038](https://arxiv.org/html/2511.15038v1)
- **Sesgos de los oyentes**:
  - La pericia cambia los juicios estéticos — [Lerch et al. 2025](https://arxiv.org/pdf/2506.05104v4)
  - Los evaluadores contratados no representan a los usuarios — [MusicRL](https://arxiv.org/abs/2402.04229)
  - Sesgo occidental, con un 5,7 % de música no occidental en los conjuntos revisados — [Kader y Karmaker 2025](https://arxiv.org/html/2509.00051v1)
  - Los predictores rinden peor en música humana que en música de IA — [GroovaScore](https://arxiv.org/pdf/2612.11348)
- **Goodhart**:
  - Citado explícitamente para las propiedades usadas como objetivo de entrenamiento — [Lerch et al. 2025](https://arxiv.org/pdf/2506.05104v4)
  - En NotaGen, optimizar CLaMP 2 sube la ACS, pero también la perplejidad, y las ganancias de ACS se agotan en las últimas iteraciones — [arXiv 2502.18008](https://arxiv.org/html/2502.18008v4)
- **Saturación de las dimensiones**: la coherencia y la naturalidad ya no discriminan entre generadores actuales; SongEval queda cerca del azar en comparaciones finas — [SongBench](https://arxiv.org/pdf/2604.25937)

### Inferences
- Los avisos y jueces del proyecto (oficio, banda y forma) deben seguir siendo diagnóstico y no objetivo; la literatura avala esa decisión ya tomada.
- Dos ideas que salen de esta revisión: medir siempre al juez **en música humana** del mismo carácter, porque es ahí donde fallan los predictores, y reservar parte del corpus para que ninguna regla se calibre con la obra con la que luego se evalúa, que es el principio del examen fijo.

### Gaps
- No encontré mediciones publicadas de cuánto empeora la escucha al optimizar en exceso un predictor estético de música.
