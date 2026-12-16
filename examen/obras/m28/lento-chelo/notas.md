# Notas: Romanza «El eco que responde distinto» (examen, lento-chelo, m28)

Violonchelo y piano, re menor, 6/8, ♩. = 50, 43 c. (~1′43″). Método 2.4 (`version_metodo = 2`), modo autónomo, F0–F10.

## Concepto y forma

- **Imagen:** una voz que insiste en voz baja y se levanta; el piano le contesta con un eco que nunca es igual
  (semilla de imagen 18; carácter 2, romanza; B en la relativa).
- **Forma:** intro 1 · A 16 (8 + 8, c. 2–17) · B 8 en Fa mayor (c. 18–25) · RT 3 sobre pedal de La (c. 26–28) ·
  A′ 10 (8 + 2, c. 29–38, clímax c. 35) · coda 5 sobre pedal de Re (c. 39–43).
- **Tema (candidato C):** La3 repetido (5̂) y un salto de 6.ª a contratiempo, a una corchea, que vuelve por grados. La
  nota del salto sube de frase en frase (Fa4, Sol4, La4). La cima Si♭4 lleva la apoyatura cromática Sol♯–La: es la
  promesa, que se cumple en el clímax.
- **B:** el piano canta la célula invertida en Fa mayor (La5 repetido que cae una 6.ª). El vc es el contracanto y el
  eco. La m.i. cambia de figura: pulso en lugar de arpegio (`forma.b-lento`).
- **A′ (regreso):** el primer miembro del tema, literal en el vc, con otra capa debajo. El bajo nuevo (re–sol–fa–mi–la:
  ii°6–i6–ii°7–V7) se eligió con J2 entre dos particellas, 2–0; la otra calcaba el bajo de A. La textura también cambia:
  bajo en 8.as y voz de tenor.
- **Clímax (c. 35):** la bordadura cromática Sol♯–La–Si♭ del tema sigue (Do–Do♯) hasta Re5, la cima nueva, sobre la
  6.ª aumentada (color firma, una sola vez). Llega desde iv6 por Sol → Sol♯ y sigue Cad64–V7–CAP.
- **Coda:** pedal de Re, i–iv6/4–V7/iv–iv6/4–i. El piano toma la cabeza con el salto a Fa♯5 (el eco que responde
  distinto) y el vc cierra con el descenso cromático Sol–Fa♯–Fa–Mi–Re.

## Decisiones (F5–F6)

- **Tema:** de tres candidatos, B se descartó por escalera (`mel.secuencia`). Entre A y C decidió el ancla J2 frente
  a Schubert D 774 y Bach BWV 1031/II. **C** ganó a Schubert 2–0 y perdió con Bach 0–2: 2 de 4 juicios válidos, no
  pierde con todos los reales. **A** perdió su único juicio válido; los otros tres se descartaron porque el juez
  nombró la obra. Detalle en `tematico.md` y en `juicios-locales.md`.
- **Particella:** la **a** (bajo nuevo bajo el regreso) gana a la **b** (bajo de A calcado) en los dos órdenes,
  confianza 3. Los dos jueces nombran lo mismo: «renueva la capa de abajo bajo la misma melodía» y el movimiento
  contrario hacia la cima.
- **Clímax:** no se hicieron 2–3 candidatos con J2. El dúo del clímax quedó fijado en la particella y la textura se
  decidió por regla (`clim.caracter`, la figura del carácter sigue).

## Analizador (F7–F8)

- **Estado final:** 0 errores y 0 avisos, con 2 licencias en `plan.toml`:
  - c. 27: pedal de La bajo el viio7/V. El analizador busca la fundamental en el bajo.
  - c. 32: V7 sin la sensible en el primer pulso. El Do♯ entra al resolver la apoyatura Fa–Mi, para no hacer la
    tríada aumentada que criticó G1.
- **Primera versión completa:** 44 avisos. Los que importaban:
  - 8.as y 5.as paralelas: el eco de la m.d. doblaba al vc, y el bajo hacía Si♭–La bajo Fa–Mi.
  - `[piano sin voz interior]`: 15 %.
  - `[bajo inquieto]`: el arpegio cambiaba de nota en cada pulso (92 %).
  - `[diatonismo plano]` (3,3), `[repetición rearmonizada]` y `[ritmo]`.
- **Correcciones:**
  - arpegio mecido, con el bajo en las dos negras con puntillo (repite el 50 %, en banda);
  - una m.d. con línea propia por grados;
  - en el consecuente, la m.d. a dos voces (`rep.inmediata`);
  - iv6 frigio en c. 8 y 16;
  - Re7/iv en la coda;
  - ritmos nuevos en los compases que no son tema;
  - la m.i. de B, sin aberturas imposibles (había 4 errores de tocabilidad de 10.ª).
- **Medidas finales:**
  - voz interior: 41 % (P10, 27 %; objetivo, 54 %);
  - sucesos cromáticos: 4,1 por cada 16 c. (banda ≥ 3,9);
  - correlación de tensión con el plan: 0,78;
  - compás más tenso: el c. 35, el del plan;
  - ningún compás anterior en la zona del clímax.
- **Evaluador de banda** (solo diagnóstico): z = −0,24, 4 tramos de maestro y 1 de menor (c. 1–16: motivo literal y
  pocos grados distintos). Familia del bajo: «hacia el menor».

## G1 (Gemini, a ciegas)

| Ronda | Contra | Veredicto | Puntos principales sobre la obra |
|---|---|---|---|
| 1 | Mendelssohn op. 19 n.º 6 | gana la real, confianza 5 (la reconoce) | (1) choques en el 2.º pulso: las bordaduras de la m.d. contra el Si♭4 del vc (c. 7, 15; 10, 12, 14); (2) falsa relación Fa♯/Fa en c. 41–42, el Do♯6 de c. 23 y Fa–Mi–Re sin resolver en c. 22; (3) sensible y 7.as sin resolver (c. 8–10, c. 13), la 6.ª aumentada del clímax delgada y la 2.ª aumentada Do♯–Si♭ (c. 36), 8.as en c. 37–38; (4) el piano agudo de B y la m.i. en bloques huecos; (5) la RT corta, los roces del tenor en A′ y el ritmo rígido (la célula, 12 veces). Conservar: la célula, el plan ternario y la sintaxis del clímax y de la coda plagal |
| 2 | Beethoven op. 79/II | gana la real, confianza 5 (la reconoce) | (1) c. 8–10: el salto de la m.i., la sensible duplicada y sin resolver; (2) B: choque de 2.as entre el vc y la m.i. (c. 18), el piano demasiado agudo, el mismo ritmo; (3) la tríada aumentada La–Do♯–Fa en las dominantes (c. 5, 13, 32) y el bajo que sube una 7.ª (c. 32); (4) los arpegios turbios de c. 30 y la falta de una subdominante clara antes del clímax (c. 34); (5) la monotonía rítmica, la m.d. que compite, la CAI de c. 17 y la 7.ª duplicada en c. 41. Conservar: el clímax con la 6.ª aumentada y su resolución, la coda plagal con el descenso cromático, la cadencia de B y la RT sobre pedal |

Las dos respuestas, punto a punto, están debajo de cada crítica (`critica-g1-1.md`, `critica-g1-2.md`). Se corrigió
la mayoría con cambios locales. Lo que no se cambió:
- el registro del canto de B en el piano: es el contraste de portador; una 8.ª más abajo choca con el contracanto;
- la CAI en 3̂ del c. 17 (pivote a Fa mayor);
- la célula de nota repetida, que es el tema;
- la línea propia de la m.d. en A, que pide `piano.voz-interior`. Para no chocar en el tiempo, se redujo del 68 % al 41 %.

Lo que queda, en la lectura del compositor: la melodía de A sigue hecha de bloques de un compás, y G1 lo nombra en las
dos rondas. El tema elegido por el ancla tiene esa limitación de origen: los jueces del ancla ya decían «el bloque de
4 c. suena 4 veces sin crecer». La forma (regreso con otro bajo, clímax ganado, coda) es lo que G1 conserva.

## Fricciones del método

1. **Registro de juicios prohibido.** `eleg.registro` pide `herramientas.juicios anotar` en
   `evaluacion/juicios.jsonl`, pero el examen prohíbe tocar `evaluacion/`. Los juicios se anotaron a mano en
   `juicios-locales.md`. El examen podría dar un registro propio (por ejemplo, `--registro` en la carpeta de la obra).
2. **Kits del ancla fuera del repositorio.** `montar_ancla2.py` y los kits J2 de las particellas se montaron en la
   carpeta temporal de la sesión, para no escribir fuera de `examen/obras/m28/`. Las claves (`ancla-clave.json` y la
   tabla de `juicios-locales.md`) sí quedan en la obra, pero las respuestas completas de los jueces no.
3. **Los reales del ancla se reconocen.** En 3 de 8 juicios del ancla, J2 nombró o atribuyó la obra real (BWV 1031,
   la *Sicilienne* de Fauré, un Gondellied de Mendelssohn), y el juicio no es válido. El grupo lento, 6/8, menor tiene
   solo dos reales (D 774 y BWV 1031), y el Bach es muy conocido. Hacen falta más anclas de 6/8 menor y menos célebres.
4. **G1 reconoce los dos reales de F9** (Mendelssohn op. 19/6 y Beethoven op. 79/II). El veredicto queda contaminado
   por el reconocimiento, aunque las críticas de la pieza propia sean útiles.
5. **El analizador y G1 tiran en sentidos opuestos en dos sitios.**
   - La voz interior: `piano.voz-interior` pide pasos por grado en la m.d. contra la melodía, y G1 los oye como
     choques en el tiempo y como «m.d. que compite». La salida fue mover las bordaduras al 2.º pulso solo con notas
     del acorde.
   - La sensible en la dominante con apoyatura: `[armonía]` pide el Do♯ en el primer pulso, y G1 critica la tríada
     aumentada que forma con la apoyatura Fa.
   Habría que mirar las dos reglas.
6. **Cifrados.** `Ger+6` no lo reconoce el validador; hay que escribir `Al6`. `viio7/V` sobre una pedal se lee como
   error de bajo, porque falta una forma de declarar «sobre pedal» en la armonía.
7. **Licencias de dos compases.** Un aviso entre dos compases (c. 9→10) solo se silencia con una licencia en cada
   compás.
8. **Prohibiciones del examen.** No se usó `nueva_obra.py`, ni se tocaron `obras/catalogo.md` ni la escucha. La
   comprobación contra el catálogo (F0) se hizo leyendo y sin anotar la obra en él.
9. **Coste.** 10 subagentes J2 para el tema y las particellas, más dos rondas de G1 de 4–5 min cada una. No se hizo el
   paso de candidatos de clímax con J2 (F6, v3).

## Ficheros

- `encargo.md`, `investigacion.md`, `plan.toml`, `tematico.md`, `juicios-locales.md`, `ancla-experimento.toml`,
  `ancla-clave.json`.
- `candidatos/` (temas A, B, C y potencial), `particella-a.ly`, `particella-b.ly`, `bocetos.ly` (la particella elegida).
- `lento-chelo.ly` (la obra), `critica-g1-1.md`, `critica-g1-2.md` (con las respuestas) y estas notas.
- Salidas en `salida/examen-m28-lento-chelo/`: PDF, PNG, MIDI, informe del analizador, evaluador y partitura en texto.
