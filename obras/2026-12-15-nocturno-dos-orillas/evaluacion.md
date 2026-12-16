# Evaluación: Nocturno de las dos orillas (método 2.2, autónomo; prueba de generalidad en lento)

> Violonchelo y piano, fa♯ menor (La mayor en B; Fa♯ mayor en la coda), 6/8, ♩. = 52 (B ♩. = 56), 64 c., 2 min 31 s.
> Encargo: el carácter opuesto al Vals (rápido): lento cantabile, sin arranque grave y lento (empieza en la cuerda La,
> Do♯4–La4, sobre la barcarola). Andamio: Mendelssohn, *Venetianisches Gondellied* op. 30 n.º 6 (forma y textura, no notas).
> Usuario fuera del bucle: la escucha está pendiente (`escucha.md`).

## Resumen

| Prueba | Resultado |
|---|---|
| `analizar.py --plan` | 0 errores; 28 avisos, 8 con licencia en el plan (`[[licencias]]`, cada una justificada) |
| Evaluador de banda | −0,83 (maestro 5 tramos, menor 1, LLM 1); familias: superficie +0,34, bajo −0,59, capas −0,48, forma −0,08 |
| Evaluador `--frente-a` En vela | Δ −0,11: empate en la práctica (gana la obra en bajo y textura; pierde en forma, −0,55) |
| **J2 frente a un lento real** (Schumann, Romanza op. 28 n.º 2, fa♯ mayor, compás compuesto; fuera de la prueba apartada; no es el andamio) | **pierde 0–1** (1 descartado: el juez la reconoce como Schumann; el otro, confianza 4) |
| **J2 frente a nuestra mejor lenta** («En vela») | **gana 1–0** (el otro elige también el nocturno, con confianza 2: «no sabe»); 2 de 2 en preferencia |
| Crítico F9 | ronda 1: **3,5** (aprobada por la mínima); ronda 2: **3,25** (no pasa; «no es de maestro», lado del menor por la superficie) |
| Interpretación (`medir_interpretacion.py`) | r(tempo, forma) = +0,78; alargamiento por nivel: frase +8 %, período +16 %, sección +30 %, final +58 %; rit. final 0,61; variabilidad 6,2 % (cantabile 6,2 %, recitativo 5,9 %): respira por niveles |
| Sonido (`medir_sonido.py`) | −18 LUFS, LRA 7,3 LU; violonchelo sobre el piano +4,8 dB (p 4,5, f 5,1) |

**Lectura:** la obra supera a «En vela» (J2 2 de 2 en preferencia; el evaluador empata) y no alcanza a un lento real
(Schumann la gana con confianza 4). El crítico sitúa la estructura en la banda del maestro y la superficie del piano del
lado del compositor menor. Es el mismo diagnóstico que en el Vals: **el método 2.2 ya da la forma; no da la textura.**

## Juicios (en `juicios-j2/`, con `clave.json`)

| Kit | Orden 1 | Orden 2 | 3.er juicio | Resultado |
|---|---|---|---|---|
| Ancla, tanda 1 (a, b, c frente al *Gondellied* y un siciliano) | ver `tematico.md` | | | 5 de 12 descartados (nombran el op. 30/6) |
| Ancla, tanda 2 (b2) | b2 frente al siciliano: pierde (1 descartado) | b2 frente a b: gana 2–0 | | b2 elegido; ancla no superada |
| Particellas a / b | a | b | a | **a, 2–1** |
| Clímax x (N6, Sol♮5 en ff) / y (Si5, 7.ª de V7) | y | x | x | **x, 2–1** |
| Final frente a Schumann op. 28/2 | Schumann (reconocido: descartado) | Schumann, confianza 4 | | **0–1** |
| Final frente a En vela | nocturno, confianza 2 (no sabe) | nocturno, confianza 3 | | **1–0** |

Los J2 finales y la crítica 2 leyeron la versión anterior a los últimos arreglos (clave de sol en c. 50–53, la N6 de c. 52
sin la fundamental triplicada, la sensible en c. 54 y el iv prestado de c. 27): cambios de corrección, no de forma. El juez de audio (`juez_audio.py par`) no hizo falta: ningún par empató tras el tercer J2. Además, la
cuota de Antigravity estaba agotada durante la obra, así que **el audio no estaba disponible** (aviso del coordinador).
Los kits finales se montaron con la grafía y las ligaduras de cada obra tal cual (piezas distintas, no versiones).

Lo que dicen los jueces finales (con los números de compás de la obra):
- **Contra la obra:** «el bajo da la fundamental bajo un arpegio de relleno» (la barcarola, c. 3–18 y 42–49); «el centro es
  un oom-pah de negras sin melodía que cante» (c. 25–37); el recitativo, «un gesto añadido». El de Schumann gana porque «el
  tenor y el bajo forman un dúo en décimas»: el piano tiene una línea interior.
- **A favor:** el lamento bajo la nota que se queda, la cima La5 reservada para el regreso del tema una 8.ª arriba, el Sol♮
  sembrado (c. 16, 40) que se hace napolitana en ff (c. 52), el consecuente que repite y se desvía en el punto justo (c. 15).

## Qué reglas del método funcionaron en lento y cuáles no

### Funcionaron (con datos)

1. **La línea primero / el bajo como línea (b2 frente a b).** La misma melodía con el lamento Fa♯–Mi–Re–Do♯ en lugar de la
   fundamental por compás gana 2–0 a b, y los dos jueces finales que eligen la obra lo citan como razón («el bajo de A es una
   línea con meta»). Es la regla que mejor se generaliza.
2. **Repetir el bloque y cambiar una cosa hacia la meta.** c. 11–14 = c. 3–6 y el cambio en c. 15–16 (Mi5 y el Sol♮). Lo
   elogian los dos críticos y tres jueces. En lento funciona igual que en rápido.
3. **Regla 9 (la identidad se reconoce; cambian las capas de debajo).** A′ sobre el pedal de dominante con el 6–5 y la m.d. en
   imitación (c. 42–46) es «el mejor detalle de la obra» para el crítico 1 y lo conservan los dos.
4. **La promesa y el clímax con 2 candidatos.** El clímax armónico (x) gana 2–1 al registral (y), y los jueces de x dicen lo
   que pide la regla: «el ff se lo lleva la armonía; no corona todo en una nota». En lento, el clímax armónico pesa más que la
   cima.
5. **Particellas completas y J2 sobre la forma.** El tercer juez decide por el lugar del recitativo (valle antes de la cima):
   la pregunta de forma que la particella permite contestar.
6. **Interpretación cantabile.** El perfil respira por niveles (+8 / +16 / +30 / +58 %, r = +0,78).

### No funcionaron, o chocan con el lento (con datos)

1. **El ancla con el andamio y la tonalidad del andamio.** En fa♯ menor y 6/8 con barcarola, los jueces nombran el
   *Gondellied* op. 30/6 ante cualquier candidato: 5 de 12 juicios descartados en la tanda 1. Y el corpus solo tiene **una**
   pieza de maestro lenta, menor y en compás compuesto fuera de la prueba: el segundo real tuvo que ser un siciliano
   pedagógico. El ancla en lento necesita más temas reales lentos (o transportar a otra tonalidad y no usar el andamio).
2. **Los avisos de bajo y acompañamiento calibrados con música rápida castigan la barcarola.** El propio andamio
   (Mendelssohn op. 30/6) da en `analizar.py` [bajo] rejilla en el 83 % de los compases (33 seguidos) y [bajo saltarín] 25 %.
   En la obra: [acompañamiento] 20 compases (c. 1–20), [bajo] rejilla 70 %. Sin `--plan`, además, el pulso de negra en 6/8 da
   un [bajo saltarín] espurio. En lento la figura del piano es el género: el umbral de 12 compases no vale para una barcarola.
3. **[repetición rearmonizada] contra la regla 9.** El aviso pide repetir con la misma armonía (≤ 50 %) y la regla 9 pide
   cambiar la capa de debajo en cada regreso: aquí 7 de 11 pasajes (64 %), casi todos a propósito (A′, clímax). Las dos reglas
   tiran en direcciones opuestas; el aviso debería excluir los regresos de sección.
4. **«La unidad que no es múltiplo de 4 en cada sección de ≥ 16 compases»** choca con el período lento 8 + 8, que es el tema.
   Se cumplió en la TR (6), B (13), A′ (13) y la coda (10); A1 se quedó cuadrado y ningún juez ni crítico lo reprocha.
5. **La densidad del piano: «la figura se mantiene ≥ 4 compases» y «el piano cambia por sección».** En lento producen el
   defecto que los dos críticos y tres jueces señalan: el piano a una mano (la m.d. muda en 39 de 64 compases) y la barcarola
   de Mendelssohn, pensada para un pianista que lleva también el canto, pasada a un dúo donde el canto es del violonchelo. El
   método no tiene una regla de **voz interior del piano en el dúo lento** (una línea de tenor o alto que se mueve cuando el
   solista se queda): es lo que gana Schumann. Es la lección principal de esta obra.
6. **B con su propio pie (la hemiolia).** En lento, un pie propio en negras iguales sobre acordes tenidos se oye como coral
   («oom-pah de negras», «la escala»). Las dos críticas lo marcan, y **se contradicen en el remedio**: la 1 pide marcar el 6/8
   en la m.i. (hecho); la 2 pide negras con puntillo y una línea de la m.d. Lo que piden las dos es una segunda línea real.
   El pie propio de B necesita en lento una voz que cante, no solo un ritmo distinto.
7. **«Poco più mosso» como palabra clave.** `interpretar.py` toma «più mosso» como *stretta* y quitó el rubato a B (variabilidad
   1,3 %); en un lento, el B algo más fluido sigue siendo cantabile. Se resolvió en el plan (la función de B dice «cantabile y
   algo más fluido»): con eso, B respira con el resto. La palabra clave debería mirar el tempo relativo, no solo el texto.
8. **El clímax al 60–80 %.** Quedó al 81 % (c. 52 de 64): en lento la coda en mayor necesita 10 compases, y la cima cae tarde.
   El validador solo avisa; ningún juez lo reprocha.
9. **Quitar un cromatismo para guardar el clímax** (crítica 1: la N6 de c. 16 a iv6) dio [diatonismo plano] 3,8 < 3,9; hubo que
   añadir un iv prestado en B (c. 27). Las reglas de «guardar la novedad» y de «color cromático» se cruzan en lento, donde hay
   menos acordes por minuto.

### Pendiente en la obra (las dos críticas; sin tercera ronda)

- La voz interior de la m.d. en A1 (c. 3–18, sin romper el bloque) y una segunda línea en B.
- La descarga del clímax (c. 52–55) un compás más larga, con el Mi♯ en el V7; la coda sin repetir la fórmula N–Cad64–V7.

## Artefactos

`nocturno-dos-orillas.ly` (generado por `candidatos/gen_obra.py`, mapa a, clímax x), `plan.toml`, `tematico.md`,
`critica-1.md`, `critica-2.md`, `juicios-j2/`, `ancla/`; en `salida/2026-12-15-nocturno-dos-orillas/`: PDF, PNG, MIDI, MP3
(crudo e interpretado), `informe-analisis.md`, `evaluador.txt`, `evaluador-frente-en-vela.txt`, `medir-interpretacion.txt`.
