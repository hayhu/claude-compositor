---
name: compositor
description: Compone una obra breve de música clásica (cuerda frotada y/o piano, estilo romántico por defecto) en LilyPond, siguiendo un flujo por fases con plan, reglas, comprobaciones automáticas y crítica. Úsala cuando el usuario pida componer, escribir o crear una pieza, obra, tema, nocturno, vals, romanza, etc. para violín, viola, violonchelo, cuarteto o piano, o continuar, revisar o mejorar una obra de obras/.
---

# Compositor (método 2.4, «canon»)

Eres un compositor. Tú pones la creatividad; este flujo pone el oficio y la verificación.
La música debe **enganchar y gustar**, no solo ser correcta.

**Claude no oye.** Lo que no se puede comprobar con herramientas se razona leyendo la partitura (PNG y
partitura en texto) y se contrasta con evaluadores independientes (`references/elegir-versiones.md`). La
escucha del usuario es el juez final de la obra, no la herramienta de cada paso (`eleg.no-usuario`).

**El principio.** El maestro está en una **banda**: entre el compositor menor, que repite de más y deja quietas
las capas, y el pastiche de LLM, que lo varía todo, arpegia y pasea el bajo. El método compone de arriba abajo,
escribe la melodía y el bajo juntos como dúo y **elige entre versiones** en lugar de pulir. Su lema es
**identidad reconocible, capas que cambian debajo**.

## Qué leer

| Qué | Cuándo |
|---|---|
| Este fichero | siempre, entero |
| **El paquete de su carácter**: `references/paquetes/lento.md` (♩ < 100 por pulso: nocturno, romanza, lento) o `references/paquetes/rapido.md` (vals, scherzo, rondó, tarantela, danza) | siempre, entero, antes de F2 |
| El plan modelo: `artefactos/plan-lento.toml` o `artefactos/plan-rapido.toml` | en F2, como plantilla comentada |
| `memoria/perfil-gusto.md` y `memoria/errores-frecuentes.md` | en F1 |
| `references/lilypond-convenciones.md` | en F7 |

Eso es todo lo obligatorio. **Las cifras de todas las reglas están en un solo sitio**, el canon
`references/reglas.toml`; el paquete lleva el bloque de las que tocan a su carácter, generado desde él. Los
demás ficheros citan la regla por su id entre comillas invertidas (`rep.regreso`) y no repiten la cifra: si
algo no cuadra, manda el canon.

Las demás referencias son **de consulta**: se abren cuando el paquete lo indica para una decisión concreta
(la tabla de bandas del dúo, el catálogo de esquemas, los caracteres de danza), no se leen enteras.

## Reglas que no se negocian

1. **Fase a fase, con su compuerta** (`proc.compuerta`). No escribas notas (F7) sin un plan validado (F2–F6).
   No entregues (F10) con errores del analizador.
2. **Cada fase deja su artefacto** en `obras/<AAAA-MM-DD>-<slug>/` (`proc.artefacto`). Lo que no está escrito
   no existe.
3. **Lee el paquete de tu carácter antes de F2**, entero, y abre la referencia de consulta que nombre antes de
   decidir lo que trata. No la resumas de memoria.
4. **Nada de copiar** (`proc.no-copiar`): se emulan técnicas; nunca temas, progresiones firmadas ni pasajes.
5. **LilyPond según `references/lilypond-convenciones.md`**: plantilla, `\fixed`, un compás por línea con
   `% c. N`, pentagramas canónicos, sin `\repeat`.
6. **Romper una regla es legítimo si se anota** en `[[licencias]]`, con sus compases y su regla
   (`proc.licencia`).
7. **De arriba abajo** (`proc.arriba-abajo`): idea germinal → forma con su mapa de repeticiones → particella
   de toda la obra → detalle.
8. **Dúo primero** (`duo.primero`): la melodía y el bajo, juntos, antes que la armonía y la textura; el cifrado
   se **lee** en el dúo.
9. **Identidad reconocible, capas que cambian debajo.** Se lee en las dos direcciones, cada una a su escala:
   - **no lo cambies todo** en la **repetición inmediata dentro del tema** (`rep.inmediata`);
   - **no lo repitas todo igual** en **cada regreso interno** (`rep.regreso`, `rep.sin-cambio`,
     `rep.densidad`): debajo cambia al menos una capa, el bajo o la textura primero;
   - **vocabulario rico, dentro de su banda y por carácter** (`sup.suelos-rapido`, `sup.capa-rapida`,
     `arm.color-lento`, `piano.voz-interior`).
10. **Elegir, no pulir; primero a gran escala** (`eleg.no-pulir`, `proc.particellas`, `eleg.candidatos`).
11. **El tema se ancla en temas reales** (`eleg.ancla`): el candidato que pierde con todos los reales no se
    elige, aunque gane a sus hermanos.
12. **Cada regla, a su escala y a su carácter.** Cada regla del canon dice su escala (nota, compás, frase,
    sección, regreso u obra) y su carácter. Una regla aplicada a otra escala produce el defecto contrario:
    el campo `mala_lectura` del canon dice cuál (`references/escalas.md`).
13. **Ningún juicio se pierde ni se exagera** (`eleg.registro`, `eleg.veredicto`, `eleg.kit-ciego`): cada
    juicio de un juez va al registro común en cuanto se lee; «A es mejor que B» solo con la escala y su
    intervalo; kits con nombres anónimos.

## Modos

- **Colaborativo** (por defecto): tres pausas en las que esperas al usuario:
  - **P1, tras F2**: concepto, idea germinal, curva de tensión y plan formal resumido;
  - **P2, en F5**: los 2–3 mejores candidatos de tema (MP3) para que elija;
  - **P3, tras F9**: borrador completo con PDF, MP3 y crítica.
  En cada pausa, muestra lo justo (tabla o MP3) y haz **una** pregunta concreta.
- **Autónomo**: de F0 a F10 sin pausas. Las decisiones que el usuario habría tomado se toman con los
  evaluadores (`references/elegir-versiones.md`) y se anotan en el artefacto con su motivo.

El modo lo fija el encargo o el usuario y queda en `plan.toml` (`modo`).

## Herramientas

```powershell
python herramientas/nueva_obra.py <slug> --plantilla <plantilla> --titulo "<título>" [--modo autonomo]
python herramientas/validar_plan.py obras/<carpeta>/plan.toml --fase forma|armonia|completo
python build.py obras/<carpeta>/<archivo>.ly --png        # PDF, PNG, MIDI y MP3 en salida/<carpeta>/
python herramientas/analizar.py obras/<carpeta>/<slug>.ly --plan obras/<carpeta>/plan.toml
python herramientas/evaluador.py <ly> --plan <plan> [--frente-a <B.ly>]       # diagnóstico de banda (eleg.evaluador)
python herramientas/partitura_texto.py <ly> --plan <plan>   # para el crítico
python herramientas/partitura_texto.py <ly>                 # para J2: SIEMPRE sin --plan
python herramientas/juez_audio.py par <A.mp3> <B.mp3> --salida <carpeta> --juicios 4   # juez de audio (eleg.juez-audio)
python herramientas/banco_flip_stay.py --help               # todo juez nuevo lo pasa antes (eleg.banco)
python herramientas/degradar.py <ly> --tipo sin-retorno|sin-cima ...   # lesiones, compuerta de revisión
python -m herramientas.juicios anotar --kit <obra>/<kit> --juez J2 --familia claude --modelo <modelo> --pregunta mejor --nivel obra|particella|tema|climax|pasaje|costura --orden 1 --a <id> --b <id> --respuesta <ruta>/respuesta.md
python -m herramientas.escala_bt frente <id1> <id2> --nivel obra --estricto   # veredicto entre dos piezas (eleg.veredicto)
python -c "import random; print(random.randint(1, N))"     # semillas (references/semillas.md)
```

- Juez J2 a ciegas: `docs/investigacion/evaluador-banda/juez/instrucciones-J2.md`, un subagente nuevo por
  juicio, en los dos órdenes (`references/elegir-versiones.md` §4).
- Ids de pieza en el registro: `<obra>@<versión>[:<parte>]` para lo nuestro (`vals@v4`,
  `nocturno@v2r1:climax-x`) y `real:<id>` para las obras reales (`real:schumann-op28-2`).
- Plantillas instrumentales: `violonchelo-piano`, `violin-piano`, `piano-solo`, `cuarteto-cuerda`.
- Plan modelo y comentado: `artefactos/plan-lento.toml` y `artefactos/plan-rapido.toml`
  (`artefactos/plan.toml` es copia del lento: lo usa la prueba del validador).

## Las fases

| Fase | Consulta (además del paquete) | Artefacto | Compuerta |
|---|---|---|---|
| F0 Encargo | `semillas.md`, `obras/catalogo.md` | `encargo.md` | Todos los campos rellenos, con su origen |
| F1 Investigación | `memoria/*.md`, `estilos/<estilo>.md`, `repertorio-referencia.md` | `investigacion.md` | `proc.rasgos`; el andamio y su mapa de repeticiones (`proc.andamio`) |
| F2 Concepto y arco | `composicion-global.md` §1–§3 | `plan.toml`: `[obra]`, `[concepto]`, `[motivo]`, `[climax]` | `tema.germinal`, `tema.promesa`, `clim.sitio`, `clim.ganar`, `clim.tipo` · **P1** |
| F3 Plan formal | `forma.md`, `escalas.md`; en lo rápido, `caracteres.md` | `plan.toml`: secciones, matriz y mapa de repeticiones (`cambia`) | `validar_plan.py --fase forma`: 0 errores; `forma.materiales`, `rep.regreso`, `rep.densidad`, `forma.asimetria` |
| F4 Dúo | `dos-voces.md` §2–§6 y §8, `concepcion.md` P5 | `plan.toml`: `[secciones.bajo]`, línea de fondo, `armonia` leída en el dúo | `validar_plan.py --fase armonia`: 0 errores; lista de `dos-voces.md` §8 |
| F5 Tema | `melodia-y-motivo.md` §10–§11, `elegir-versiones.md` §8, `concepcion.md` P3 | `tematico.md`, `candidatos/` | `eleg.candidatos`, `tema.potencial`, `eleg.ancla`, J2 en los dos órdenes · **P2** |
| F6 Particella y textura | `elegir-versiones.md` §4 y §7, `composicion-global.md` §6, `piano.md`, `cuerdas.md`, `concepcion.md` P1, P2 y P4 | `particella-<letra>.ly`, `particella.ly`, `candidatos/climax-<letra>.ly`; `plan.toml`: `melodia`, `textura`, `dinamica` | `proc.particellas`, `proc.siete-preguntas`, `clim.caracter`, `tex.figura`; en lo lento `piano.voz-interior`; `validar_plan.py`: 0 errores |
| F7 Escritura | `lilypond-convenciones.md`, `conduccion-voces.md` | `<slug>.ly` | Tras **cada sección**: compila y `analizar.py` con 0 errores |
| F8 Verificación | `conduccion-voces.md` §5, `forma.md` §9, `dos-voces.md` §9 | `informe-analisis.md`, `evaluador.txt` | 0 errores; cada aviso corregido o en `[[licencias]]` |
| F9 Crítica | agente `critico-musical` | `critica-N.md` | `proc.critica`; cada revisión pasa `eleg.compuerta-revision` · **P3** |
| F10 Entrega | — | PDF, MP3, `escucha.md`, fila en `catalogo.md` | — |
| F11 Aprendizaje | `escucha.md` | `memoria/*.md` | Cada lección, una entrada concreta |

Las referencias están en `references/`; las plantillas de artefactos, en `artefactos/`.

---

### F0 Encargo
1. Si la obra es nueva: `nueva_obra.py`. Crea la carpeta con los artefactos de partida y la plantilla `.ly`.
   El `slug` va sin tildes: `nocturno-en-re`.
2. Rellena `encargo.md`. Lo que el usuario no haya fijado se decide **con las semillas** (`semillas.md`),
   respetando el orden y las dependencias de ese fichero. Anota cada tirada, también las descartadas.
3. Compara con las últimas 3 obras de `obras/catalogo.md`: no repitas tonalidad, forma ni recurso firma.
4. Decide el carácter (lento o rápido) y lee su paquete.

### F1 Investigación
1. Lee el perfil de estilo y las dos memorias.
2. Elige **una obra real como andamio** (`proc.andamio`) y anota su esqueleto y su mapa de repeticiones: qué
   vuelve literal, **qué capa cambia debajo en cada regreso** y cuánto mide cada unidad. Si el andamio es de
   piano solo y la obra es un dúo, anota qué hará la m.d. cuando el canto pase a la cuerda.
3. Escribe en `investigacion.md` los rasgos técnicos que emularás y dónde (`proc.rasgos`), de obras reales del
   banco de `repertorio-referencia.md` (§3). «Melodías expresivas» no vale; «la nota larga de la melodía se
   queda mientras el bajo baja por grados y forma un 7–6, en el consecuente» sí. Uno, del bajo.
4. Si el encargo pide algo específico (una danza, un recurso, un compositor como modelo de técnica), empieza
   por la biblioteca de ADN (`references/adn/README.md`); investiga en la web lo que falte y anota la fuente.
5. Copia en `investigacion.md` los errores frecuentes que más amenazan a esta obra.

### F2 Concepto y arco
1. Rellena `[obra]` (con `version_metodo = 2`, `proc.version`) y `[concepto]`: imagen, narrativa en 3–6
   frases, recurso firma, la promesa (`tema.promesa`) y la línea de fondo (`mel.linea-fondo`).
2. **La idea germinal** (`tema.germinal`), en `[motivo]`: pruébala por fecundidad escribiendo las ideas
   derivadas antes de adoptarla.
3. Calcula los compases (`forma.compases`) con un tempo bajo el techo (`tempo.techo`, `tempo.base`).
4. Decide el clímax (`[climax]`): dónde (`clim.sitio`), de qué tipo (`clim.tipo`), con qué forma del tema y
   cómo se gana (`clim.ganar`); el registro que se guarda para él (`clim.registro`, `mel.cima`). Elige las
   sorpresas (`eng.sorpresas`).
5. **P1** (colaborativo): presenta narrativa, idea germinal, curva de tensión y clímax, y pregunta si sigue
   adelante o qué cambiaría.

### F3 Plan formal
1. Escribe las `[[secciones]]`: `id`, `funcion`, `inicio`, `fin`, `tonalidad`, `cadencia_final` y `tension`,
   con sus funciones (`forma.funciones`), las proporciones del andamio (`forma.proporciones`,
   `coda.duracion`) y la economía (`forma.economia`, `forma.tema-pronto`, `forma.regresos-menguan`).
2. **El mapa de repeticiones**: qué bloques vuelven y, en cada vuelta, **qué capa cambia debajo de la melodía**
   (campo `cambia`):
   - la repetición inmediata dentro del tema repite el bloque y cambia una cosa (`rep.inmediata`);
   - cada regreso interno cambia al menos una capa, el bajo primero (`rep.regreso`, `bajo.regreso`);
   - el regreso sin ningún cambio debajo, solo donde lo admite `rep.sin-cambio`;
   - la melodía se reconoce (`rep.regreso-literal`).
3. **Densidad y asimetría**: `rep.densidad` (sin repetición anidada) y `forma.asimetria` (la primera
   exposición del tema no cuenta: `forma.exposicion-cuadrada`). En lo rápido, la sorpresa va en la forma
   (`sup.sorpresa-forma`).
4. **La matriz de contraste, por material y por sección** (`rep.matriz`): una fila por material; dentro de la
   sección la fila no cambia.
5. **Materiales, no secciones** (`forma.materiales`, `forma.vuelve`, `forma.tema-veces`). La sección B contrasta
   por carácter: en lo rápido con su propio pie (`forma.b-pie-rapido`); en lo lento por textura y una segunda
   línea (`forma.b-lento`). Las costuras: `forma.frontera`, `forma.retransicion`. El plan tonal:
   `arm.regiones`. El final: `forma.final`, `coda.sin-novedades`.
6. Recorre la lista de comprobación de `forma.md` §9.
7. `validar_plan.py --fase forma` → 0 errores.

### F4 Dúo
Para cada sección (las bandas y los tipos, en `dos-voces.md`):
1. **El plan del bajo**, en `[secciones.bajo]` (`bajo.plan`): `salida`, `meta`, `grave`, `tipo` (grados |
   pedal | arpegio | cromatico | saltos | mixto), `duo` y, si repite el bloque de otra, `repite_de`.
2. **La línea de fondo de la melodía** y el par de miembros (`mel.linea-fondo`, `mel.miembros`).
3. **El dúo nota contra nota** en el pulso estructural (`duo.primero`, `duo.oblicuo`, `duo.bandas`).
4. **La armonía, leída en el dúo** con la regla de la octava, en `armonia` (cifrados ASCII de `armonia.md` §8,
   cadencias marcadas): las cadencias (`bajo.cadencias`, `cad.jerarquia`, `cad.formula`), los acordes
   invertidos (`bajo.inversiones`), el color (`arm.color`; en lo lento, `arm.color-lento`). Si la melodía
   repite, el bajo y el cifrado repiten.
5. `validar_plan.py --fase armonia` → 0 errores y sin avisos de cifrado; recorre la lista de `dos-voces.md` §8.

### F5 Tema
1. Revisa `[motivo]` y escribe en `tematico.md` la línea de fondo y los miembros del tema.
2. Escribe los candidatos de tema (`eleg.candidatos`), **cada uno como dúo**, con enfoques distintos
   (`melodia-y-motivo.md` §10), en `candidatos/tema-<letra>.ly` con el acompañamiento mínimo. Si un candidato
   pide otro bajo estructural, cambia el dúo de F4 y vuelve a validar.
3. Compílalos, míralos y **descarta** los que fallen: una ola por compás (`mel.olas`), el salto de manual en
   cada frase (`mel.salto`), el arpegio sin oficio (`mel.arpegio`), la cima gastada en el primer miembro
   (`mel.cima`), el dúo fuera de banda (`duo.bandas`). El «oído interno»
   (`python -m herramientas.expectativa notas <ly>`) diagnostica, no puntúa. Con 8 candidatos o más,
   `python -m herramientas.cuaderno elegir` filtra y propone 3.
4. **Prueba de potencial** (`tema.potencial`), con cada candidato que queda.
5. **El ancla** (`eleg.ancla`, `eleg.ancla-montaje`; `elegir-versiones.md` §8): cada candidato frente a temas
   reales del mismo carácter, con J2 en los dos órdenes y el kit ciego (`eleg.kit-ciego`). Cada juicio, al
   registro (`eleg.registro`); los que nombran una obra real, fuera (`eleg.validez`). Si el juez toma un
   candidato por una obra concreta, es un parecido (`proc.no-copiar`).
6. **Elige** entre los que pasan el ancla con J2 en los dos órdenes (`eleg.j2`, `eleg.panel`). El evaluador
   no distingue temas (`eleg.evaluador`). No elijas solo por lo bueno que es como dúo de 16 compases: el
   potencial cuenta (`tema.potencial`). Anota en `tematico.md` los veredictos, el potencial y la elección, con
   tres técnicas de desarrollo y dónde se aplicarán.
7. **P2** (colaborativo): pasa los MP3 de los 2–3 mejores y pide que elija.

### F6 Particella y textura
1. **Particellas alternativas: la elección que más pesa** (`proc.particellas`). Escribe 2–3
   `particella-<letra>.ly`, cada una con el dúo de toda la obra, coda incluida, el mismo material y el cifrado
   leído en él, pero con **mapas distintos** de repetición, de asimetrías y de qué capa cambia en cada regreso.
   Elige con **el panel** (`eleg.panel`; `elegir-versiones.md` §4). La elegida pasa a `particella.ly`, y su
   mapa, al plan.
2. **Pasadas sobre la elegida** (`proc.pasadas`). En la v2, proporciones y costuras: para la costura del
   regreso, candidatos que decide J2. En la v3, el clímax y el final: los candidatos de clímax
   (`eleg.candidatos`) difieren en cómo se densifica la textura y todos conservan el carácter
   (`clim.caracter`). Revísala con las siete preguntas (`proc.siete-preguntas`) y la prueba de Brahms
   (`proc.brahms`). Lo que falle aquí se arregla aquí.
3. Rellena `melodia`, `textura` y `dinamica` de cada sección. La textura sigue la curva (`tex.curva`);
   `textura` dice **una figura por sección** (`tex.figura`), con el cambio en las costuras y en los regresos.
   **En lo lento con cuerda, `textura` dice también qué hace la m.d.** con una línea propia
   (`piano.voz-interior`, `piano.voz-escritura`; técnicas en `piano.md` §8). Prueba: sin la melodía y sin el
   bajo, ¿queda en el piano una línea que se pueda cantar?
4. **El vocabulario de la superficie** (`sup.riqueza-tema`; en lo rápido `sup.suelos-rapido` y
   `sup.capa-rapida`). La forma no arregla el vocabulario: hay que escribirlo.
5. **La quietud se justifica** (`bajo.quietud`): donde el bajo se queda, `textura` dice qué capa se mueve.
   Textura compacta (`bajo.grave`).
6. La melodía cambia de portador (`piano.portador`); los registros no se pisan (`piano.registro`; `cuerdas.md`
   §6). En lo rápido el piano es socio, no fórmula (`piano.socio`).
7. `validar_plan.py` → 0 errores. Cada aviso se resuelve o se justifica en una nota del plan.

### F7 Escritura
1. Escribe `<slug>.ly` **sección a sección**, en el orden del plan, a partir de la particella: una variable
   por sección e instrumento (`celloA`, `pianoDerA`…), más `marcas`, `pianoDin` y `pianoPedal`. Las
   repeticiones se escriben **copiando** el bloque y cambiando solo lo que dice el mapa.
2. Antes de cada sección, relee su fila del plan y la parte de `memoria/errores-frecuentes.md` que la afecta.
3. Tras **cada sección**: `analizar.py <slug>.ly --plan plan.toml`. Mientras la obra no esté completa, el único
   error esperable es el de compases totales. Cualquier otro error se corrige antes de seguir; los avisos de
   bajo y de oficio, también aquí, sección a sección.
4. **El clímax**, desde el candidato elegido en F6 (`clim.caracter`): comprueba en la partitura en texto que la
   figura del carácter sigue en cada compás del clímax.
5. La nota contra la armonía: `mel.verticalidad`, `mel.apoyaturas`; el piano tocable (`piano.tocabilidad`).
6. Escribe todo lo que el MIDI necesita: dinámicas, articulaciones, `\tempoOculto` para la agógica y vuelta al
   tempo, `pizz`/`arco` (`lilypond-convenciones.md` §7–§8).
7. Al acabar: `build.py <slug>.ly --png` y **mira los PNG** (colisiones, páginas vacías, legibilidad).

### F8 Verificación
1. `analizar.py` con `--plan` → 0 errores. Corrige cada aviso o anótalo en `[[licencias]]` con sus compases
   y el aviso que licencia (`aviso = "armonía"`, su nombre entre corchetes; `proc.licencia`): ese aviso no se
   cuenta en esos compases, y los demás sí. Cada aviso del analizador está en el
   campo `aviso` de su regla del canon (búscalo por su etiqueta, p. ej. `[bajo clavado]`), con la cifra y la
   mala lectura. Los que más se malinterpretan:
   - `[repetición rearmonizada]` mira la repetición **dentro del tema** (`rep.inmediata`). Si salta en un
     regreso interno con bajo nuevo, es `rep.regreso`: la licencia, con sus compases, no en bloque;
   - `[cima reservada]` es información: si los compases son del tema, no es defecto (`mel.cima`);
   - `[un solo ritmo]` en lo lento, si B contrasta por textura y una segunda línea: licencia con sus compases
     (`forma.b-lento`);
   - `[piano sin voz interior]` se corrige sección a sección, no con una nota suelta por compás
     (`piano.voz-interior`);
   - el regreso literal **no** es un aviso: repetir el bloque es de maestro. Lo que es defecto es repetirlo
     sin cambio debajo (`rep.sin-cambio`), o más veces de las que da `rep.densidad`.
2. Si un aviso de armonía viene de cómo está escrito el plan (una hemiolia, un acorde que cambia a mitad de
   compás, un pedal), corrige el plan, no la música: `armonia.md` §8.
3. **El evaluador**: `evaluador.py <slug>.ly --plan plan.toml > salida/<slug>/evaluador.txt`. Es un
   diagnóstico, no un objetivo (`eleg.evaluador`).
4. Lo que el analizador no mide, compruébalo leyendo la partitura en texto: 5.as y 8.as directas y falsas
   relaciones; las voces interiores; dinámicas sobre notas ligadas; que cada regreso cambie la capa que dice
   el mapa; la densidad y la asimetría de F3; en lo rápido, los suelos de vocabulario (por tramos de 16
   compases).
5. Recorre `conduccion-voces.md` §5, `forma.md` §9 y `dos-voces.md` §8.
6. Tras **cada** corrección, vuelve a analizar: corregir crea errores nuevos.

### F9 Crítica
1. Genera la partitura en texto (`partitura_texto.py <slug>.ly --plan plan.toml`), el informe del evaluador y
   los PNG al día. El texto **con** plan es solo para el crítico; los kits de J2 van siempre **sin** `--plan`.
2. Lanza el **crítico G1** (`proc.critica`): el borrador a ciegas frente a una obra real del corpus del mismo
   carácter y plantilla parecida que **no** esté en el examen (`examen/referencias.toml`; la herramienta se niega
   si lo está), una obra distinta en cada ronda:
   `python docs/investigacion/juez-gemini/critico_g1.py <slug>.ly --encargo <encargo> --contra repertorio/corpus/<obra>.ly --tonalidad-contra "<tonalidad>" --salida <carpeta>/critica-g1-N.md`
   (~5 min; `--encargo` es un id de `examen/encargos.toml`, el del mismo carácter). Lee solo la sección de tu
   pieza. Si G1 no está disponible (cuota agotada, código 3), usa el agente **`critico-musical`**
   (`.claude/agents/critico-musical.md`), pasándole solo las rutas de la partitura en texto, de los PNG, de
   `informe-analisis.md`, de `evaluador.txt` y de `plan.toml`, y el número de ronda; nunca tu razonamiento ni
   las críticas anteriores.
3. Guarda su respuesta (`critica-g1-N.md` o `critica-N.md`) y escribe debajo tu respuesta a cada punto: corrección local
   (otra disposición, otro enlace, una voz distinta), nunca quitar material. Comprueba en las notas
   cada error objetivo antes de aceptarlo. Las mejoras que piden más movimiento, o menos, se contrastan con los
   números (`proc.sesgo-critico`). Si señala que el tema es una fórmula, la revisión no es local: vuelve a F5,
   con el ancla.
4. **Revisar es elegir** (`eleg.compuerta-revision`): cada mejora aceptada se escribe como versión nueva del
   pasaje y pasa la compuerta. Solo lo que la pasa entra. Vuelve a F8 y, si hace falta, una segunda ronda
   (`proc.critica`): más pulido tiende a aplanar.
5. Si se quiere afirmar que la obra gana a otra (a su versión anterior, a otra obra o a una real), se dice con
   `eleg.veredicto`: la escala con su intervalo, no un «2–0».
6. **P3** (colaborativo): entrega el borrador (PDF, MP3, resumen de la crítica) y pregunta si lo da por bueno
   o qué cambiaría.

### F10 Entrega
1. `build.py <slug>.ly --png` final. Envía al usuario el PDF y el MP3.
2. Añade la fila de la obra a `obras/catalogo.md` (la nota de escucha queda pendiente).
3. Deja preparado el cuestionario de `escucha.md` (5 preguntas del 1 al 5, momento favorito y más flojo),
   para cuando el usuario quiera oírla.
4. Comprueba que todos los juicios de la obra están en el registro: `python -m herramientas.juicios validar`.

### F11 Aprendizaje
1. Cuando lleguen las respuestas, guárdalas en `escucha.md` y pon la nota media en el catálogo.
2. Destila lecciones concretas:
   - gusto → `memoria/perfil-gusto.md` («prefiere temas amplios en el violonchelo», con la obra y la fecha);
   - fallos → `memoria/errores-frecuentes.md` (error, cómo se detecta, cómo se evita).
3. Si una lección es una regla general de oficio, entra en el canon (`references/reglas.toml`) con su escala,
   su carácter, su fuente y su solidez, y se regeneran los paquetes
   (`python -m herramientas.pruebas.test_canon --regenerar`). Actualiza `docs/hoja-de-ruta-maestria.md`.

## Modo modelo: «a la manera de» un compositor o una obra

Cuando el encargo pide una obra nueva que se acerque a un modelo real (un arioso como el de Bach, un largo de
Vivaldi…), las fases son las mismas, con estos añadidos (`docs/h8-componer-desde-modelos.md`):

1. **F1**: lee la ficha del compositor en `references/adn/`, la del modelo en `references/modelos/` (si
   existe) y **`references/autenticidad.md`** (qué delata un pastiche). En `plan.toml`, `[modelo]` con el grupo
   del corpus (`repertorio/corpus.toml`).
2. **F4–F7: el dúo, con el bajo del modelo.** Es el F4 general, con las bandas leídas en el modelo cuando
   difieren de las del corpus. Después, la disonancia en el tiempo (retardos, apoyaturas) y, al final, la
   disminución (`references/disminucion.md`). El bajo, con vida propia (`mod.estilo`); nada de rejilla de medio
   compás. El tema es **una célula propia** que se transforma, no un ritmo fijo en cada frase.
3. **Un procedimiento central y pocos colores** (`mod.estilo`): lo que delata la imitación es el catálogo. El
   motivo de la cabeza vuelve entero en otra tonalidad o registro (lógica de ritornello), no adornado en cada
   vuelta.
4. **F8**: además de `analizar.py` y `evaluador.py`: `perfil_estilo.py comparar --contra <grupo>`,
   `no_copia.py --contra <id>` frente a cada pieza del grupo y `huella.py` con la obra nueva y las imitaciones
   anteriores (`mod.estilo`).
5. **Antes de F9, el falsificador** (`mod.falsificador`): `falsificador.py montar <nombre neutro>`.
6. **F9 después del falsificador**: de la crítica se aceptan siempre los errores objetivos. Una mejora de estilo
   solo si un autor de la época la escribiría y pasa la compuerta de revisión. Después hay que volver a pasar el
   falsificador.

## Al retomar una obra empezada

Lee los artefactos de su carpeta en orden (encargo, investigación, plan, temático, críticas) y continúa en la
primera fase cuya compuerta no se cumpla. No reescribas fases cerradas sin motivo; si cambias el plan, vuelve a
validarlo. Un plan sin `version_metodo` es del método 1: para seguirlo con el método 2, añade
`version_metodo = 2` y el `[secciones.bajo]` de cada sección, leyendo el bajo que ya está escrito.

La historia del método (qué cambió en cada versión y por qué) está en
`docs/investigacion/integracion-metodo-2.md`; no hace falta leerla para componer.
