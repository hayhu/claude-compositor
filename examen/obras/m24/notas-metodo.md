# Línea base m24: fricciones del método que señalaron los compositores

Recogidas de los informes de los compositores (15-12-2026). Se arreglan **después** de juzgar la línea base: arreglarlas
antes cambiaría el método que se está midiendo.

## Danza compuesta y neoclásico

- **Anacrusa:** el analizador la cuenta como parte del c. 1; `lilypond-convenciones.md` la llama c. 0.
- **Licencias de un solo compás:** solo funciona `compas = N`, aunque la skill habla de licencias «con sus compases».
  Un aviso que abarca c. 2→3 necesita las dos entradas.
- **Avisos globales sin licencia:** [ritmo], [línea larga], [reexposición nueva] y [forma de catálogo] no se pueden
  suprimir; solo justificar.
- **Clímax en lo rápido:** el validador pide el 55–80 %; en una danza la cima cae en la coda (93 % en la tarantela).
- **Forma fija frente a los avisos de forma:** la forma del encargo choca con `forma.vuelve`, [reexposición nueva] y
  las cadencias perfectas de secciones seguidas. El crítico tampoco ve que la forma la fija el encargo.
- **El neoclásico frente al analizador:** las 7.as sin resolver y los desvíos por semitono del estilo salen como fallos
  de sensible o de séptima, y hacen falta muchas licencias. Hacen falta umbrales o exenciones por estilo
  (`estilo = "neoclasico"`).
- **`degradar.py --tipo sin-cima`:** guarda la partitura en texto con extensión `.ly` y cambia «piano» por «Piano»;
  hay que normalizarla antes de montar un kit a ciegas.
- **Pocas anclas reales en 6/8, menor y rápido:** el ancla de la tarantela necesitó dos tandas.
- **El control de lesiones (§5.4) se saltó en la danza:** hay que hacerlo obligatorio en la compuerta R1.

## Independencia del examen

- El README del examen nombraba las referencias (§3, tabla de estado) y un compositor lo leyó. Declaró no haberlas
  usado. Se movió a `examen/claves/referencias-estado.md`, y `examen.py independencia` revisa ahora el README y
  `encargos.toml`. Al juzgar, hay que vigilar la danza y el neoclásico: si alguno se parece a una de sus referencias,
  se anota.

## Los dos lentos

- **El registro de juicios filtra las referencias.** Un grep amplio de `evaluacion/juicios.jsonl` le enseñó al
  compositor los ids de las referencias del anclaje de lento-chelo. Declaró no haberlas usado ni abierto. Arreglo:
  el compositor consulta sus juicios con `juicios` filtrando por su kit, nunca con grep del registro; y
  `examen.py independencia` debería avisar si el registro es legible desde la carpeta del compositor (o separar los
  juicios del examen en su propio fichero).
- **El crítico pide formas que el encargo no admite** (alargar la B con 40 c. fijos), igual que en la danza.
- **Choque regla–panel:** cambiar la textura en la repetición inmediata (lento de violín, a′) lo marca
  `[repetición rearmonizada]`, y el crítico y J2 lo prefieren. La regla `rep.inmediata` debe distinguir rearmonizar el
  canto (mal) de variar el acompañamiento con el canto igual (bien, Schubert).
- **La franja «tapa» del violín** deja la m.d. del piano en el grave y el piano suena a coral.
- **El tema-fórmula de escala** (lento de violín): el crítico lo señala en las dos rondas, la skill manda volver a F5,
  y el método no deja tiempo. El ancla (2 de 3) no lo detectó: el ancla debe comparar con temas reales del mismo compás
  y modo (faltaba un tercer lento real en 4/4 mayor).
- **Cima mal localizada:** el analizador toma el si♭5 y la cima es el re♭6 (por comprobar).
- **El registro no invalida reconocimientos dudosos** («quizá op. 32 n.º 1»).
- **`degradar.py`:** en 6/8 escribe mal los silencios y no lleva la cabecera de `partitura_texto`.
- **Sonido:** el MP3 crudo del lento de violín sonó con sfizz sin aviso (el interpretado, con SWAM). Al recompilar, los dos suenan con SWAM: no se reproduce. Lo más probable es que ese crudo viniera de una compilación intermedia con `--sin-swam`. Si vuelve a pasar, `compilar.py` debería decir siempre el motor de cada pista en la última línea.

## Vals y rápido brillante

- **Dos rondas de crítica que se contradicen** (vals, B): la ronda 1 pide insistir en la célula con la m.d. quieta;
  la ronda 2, una segunda línea que venga de A. El canon no dice qué hacer; decidió J2 (3–0 a la primera).
- **El analizador lee el portador de la melodía del campo `melodia` del plan.** Con A2 en el piano, no detecta el
  regreso literal.
- **Los arreglos del crítico chocan con los avisos** de duplicación (7.ª, sensible), `[registro relativo]` y
  enmascaramiento: el crítico no conoce las reglas del analizador.
- **La compuerta (`elegir-versiones.md` §5) no dice en qué orden va el tercer juicio.**
- **El evaluador empeora con textura real** (vals: de −1,53 a −2,37) mientras J2 prefiere cada paso: confirma que
  es solo diagnóstico.
- **Clímax en lo rápido, otra vez:** 94 % en el rápido; `clim.sitio` lo pone en la coda y el validador avisa.
- **`degradar.py` trata el 2/4 como 4/4.** En 48 c. no cabe una coda con stretta.
- **El fork no podía lanzar subagentes** (el método los pide para el panel) y escribió el `.ly` de una vez.
- **El registro de juicios, otra vez:** un `tail` del registro mostró los ids de las referencias del rápido.
  Separar el registro del examen es urgente.
