# Cómo funciona

Diseño funcional y técnico del sistema, en una lectura. El diseño original y completo está en
[diseno-skillflow-compositor.md](diseno-skillflow-compositor.md); lo que se ha aprendido por el camino, en
[investigacion/vision-de-conjunto.md](investigacion/vision-de-conjunto.md).

## 1. La idea

Claude compone **escribiendo la partitura**, no generando audio. El modelo pone la creatividad; el *harness* (las
fases, las reglas, las herramientas, la memoria y los subagentes) pone el oficio y la verificación.

El problema central es que **Claude no oye**. Por eso cada paso se comprueba con herramientas y con jueces
independientes, y la vara de medir no es «¿suena bien?», sino «¿a qué distancia está de obras reales del mismo
carácter, juzgado a ciegas?».

```mermaid
flowchart LR
    E[Encargo] --> S["Skill «compositor»<br/>(orquestador F0–F11)"]
    S --> P["plan.toml<br/>(forma, bajo, armonía, textura)"]
    P --> V{validar_plan.py}
    V -->|0 errores| L["Partitura<br/>LilyPond (.ly)"]
    L --> B[build.py]
    B --> O["PDF · PNG · MIDI · MP3"]
    L --> A["analizar.py<br/>(armonía, voces, oficio, forma)"]
    A -->|errores| L
    L --> C["Subagente crítico<br/>(contexto limpio)"]
    L --> J["Jueces a ciegas<br/>frente a obras reales"]
    C --> L
    J --> X[("Registro de juicios<br/>y escala Bradley–Terry")]
    K[("Base de conocimiento<br/>reglas, lecturas, ADN")] --> S
    M[("Memoria<br/>gusto y errores")] --> S
```

## 2. Diseño funcional: las fases

La skill `compositor` ([.claude/skills/compositor/SKILL.md](../.claude/skills/compositor/SKILL.md)) es el
orquestador. Cada fase deja un **artefacto** escrito en `obras/<fecha>-<slug>/` y tiene una **compuerta** que hay que
pasar antes de seguir.

| Fase | Qué se decide | Artefacto | Compuerta |
|---|---|---|---|
| F0 Encargo | instrumentos, tonalidad, carácter (con semillas aleatorias si el usuario no lo fija) | `encargo.md` | todos los campos, con su origen |
| F1 Investigación | una obra real como andamio y los rasgos técnicos que se emulan | `investigacion.md` | rasgos concretos, con compás y técnica |
| F2 Concepto | idea germinal, «promesa», clímax y cómo se gana | `plan.toml` | idea probada por fecundidad |
| F3 Forma | secciones, mapa de repeticiones y qué capa cambia en cada regreso | `plan.toml` | `validar_plan.py --fase forma` |
| F4 Dúo | melodía y bajo juntos; la armonía se lee en el dúo | `plan.toml` | `validar_plan.py --fase armonia` |
| F5 Tema | 3–6 candidatos; se eligen frente a temas reales, a ciegas | `candidatos/`, `tematico.md` | el ancla: no se elige el que pierde con todos los reales |
| F6 Particella | 2–3 versiones de toda la obra con mapas distintos; se elige una | `particella.ly` | el panel de jueces |
| F7 Escritura | la partitura, sección a sección | `<slug>.ly` | `analizar.py` con 0 errores tras cada sección |
| F8 Verificación | cada aviso, corregido o anotado como licencia | `informe-analisis.md` | 0 errores |
| F9 Crítica | un crítico independiente, que no ve el razonamiento del compositor | `critica-N.md` | cada revisión, juzgada frente a la anterior |
| F10 Entrega | PDF, MP3 y ficha | `escucha.md`, `catalogo.md` | — |
| F11 Aprendizaje | lo que dice la escucha, a la memoria | `memoria/*.md` | una lección concreta por entrada |

Tres principios recorren las fases:

- **De arriba abajo**: idea → forma → dúo melodía-bajo → detalle. Nunca notas sin plan.
- **Elegir, no pulir**: se escriben varias versiones y se elige entre ellas con jueces; pulir una sola versión tiende a
  empobrecerla.
- **Identidad reconocible, capas que cambian debajo**: el tema vuelve reconocible, pero en cada regreso cambia algo
  por debajo (el bajo, la textura). Es la banda en la que están los maestros, entre el compositor menor (que lo
  repite todo igual) y el pastiche típico de un LLM (que lo varía todo).

## 3. Diseño técnico

### 3.1 Partitura y compilación

- **LilyPond 2.24** como formato de partitura: texto plano, versionable y legible por el modelo. Convenciones
  estrictas (`\fixed`, un compás por línea con `% c. N`, pentagramas con nombre canónico) para que las herramientas
  puedan leerla: [lilypond-convenciones.md](../.claude/skills/compositor/references/lilypond-convenciones.md).
- `build.py` → `herramientas/compilar.py`: compila a PDF, PNG y MIDI e inyecta un extractor de eventos
  (`herramientas/eventos.ly`, con `-dinclude-settings`) que vuelca cada nota con su altura, duración, voz y compás.
  Todo el análisis trabaja sobre esos eventos, no sobre el texto.

### 3.2 El plan

`plan.toml` describe la obra antes de escribirla: secciones, tonalidades, cadencias, el plan del bajo, el cifrado de
la armonía compás a compás (ASCII: `I`, `V7/IV`, `iv6`…), la textura y la dinámica. `validar_plan.py` lo comprueba por
fases, y `cifrados.py` interpreta el cifrado para que el analizador compare la partitura con lo planeado.

### 3.3 El canon de reglas

Las reglas de oficio están **una sola vez**, en
[reglas.toml](../.claude/skills/compositor/references/reglas.toml): 128 reglas con su id, su escala (nota, compás,
frase, sección, regreso, obra), su carácter (lento, rápido) y, en las medibles, su umbral calibrado con el corpus.
Cada regla lleva también su «mala lectura»: qué defecto produce si se aplica a la escala equivocada. Los demás
documentos citan la regla por su id. Una prueba (`test_canon`) comprueba que el canon y las herramientas coinciden.

### 3.4 El analizador

`analizar.py` reúne varias capas de comprobaciones, cada una calibrada con obras reales (percentiles P10–P90 de los
maestros del mismo carácter):

| Capa | Módulo | Ejemplos |
|---|---|---|
| Duras (errores) | `analizar.py` | compases que no cuadran, registros imposibles, partes desalineadas |
| Armonía y voces | `analisis_musical.py` | quintas y octavas paralelas, armonía frente al plan, sensible, 7.ª, apoyaturas |
| Oficio | `analisis_oficio.py` | bajo en rejilla, calco, duplicaciones, piano que tapa, melodía de arpegio |
| Global | `analisis_global.py`, `analisis_piano.py` | cima reservada, fórmulas de catálogo, cadencias repetidas, «oom-pah» |
| Bajo | `analisis_bajo.py` | bajo inquieto, clavado, saltarín o de plantilla |
| Forma | `analisis_forma.py` | forma de catálogo, un solo ritmo, segmentación por novedad de material |
| Repetición | `analisis_repeticion.py` | tabla informativa frente a los maestros (sin avisos) |

Una licencia anotada en el plan (`[[licencias]]`) permite romper una regla a propósito, con su compás y su motivo.

### 3.5 Interpretación y sonido

- `interpretar.py` da forma al MIDI: agógica por niveles de frontera (frase, sección), perfiles de dinámica por
  sección, rubato de vals, techo de la stretta.
- La cadena de sonido (`soundfonts.py`, `sfz.py`, `cuerda_swam.py`, `mezcla.py`): piano Salamander, cuerda con sfizz
  y Sonatina en SFZ (o SWAM, opcional y de pago), una pista por instrumento, sala real por convolución (respuesta al
  impulso del Jack Lyons Concert Hall, OpenAIR), −18 LUFS y limitador. Créditos en
  [creditos-sonido.md](creditos-sonido.md).

## 4. Los agentes

| Papel | Qué es | Qué ve |
|---|---|---|
| Compositor | la sesión principal, con la skill | todo: plan, reglas, memoria |
| Crítico | subagente `critico-musical` | solo la partitura y la rúbrica; nunca el razonamiento ni críticas anteriores |
| Jueces a ciegas | subagentes nuevos por juicio (J2) o modelos de otra familia (Gemini) | dos partituras en texto, anónimas, en los dos órdenes |
| Investigadores | subagentes en paralelo | una pregunta concreta y las rutas que leer; devuelven un informe que se guarda en `docs/investigacion/` |

## 5. La evaluación

Es la parte que más ha cambiado el proyecto. Capas, de la más barata a la más cara:

1. **Analizador**: lo medible; 0 errores para entregar.
2. **Evaluador de banda** (`evaluador.py`): sitúa la obra entre el pastiche de LLM y el compositor menor. Separa al
   maestro del LLM en 20 de 20 pares, pero frente al compositor menor se invierte: sirve de diagnóstico, no de nota.
3. **Crítico** (F9): encuentra defectos con compás y nota. No sirve para medir.
4. **Jueces a ciegas** frente a obras reales: cada juicio, en los dos órdenes, al registro común
   (`evaluacion/juicios.jsonl`). La escala Bradley–Terry (`escala_bt.py`) da la posición de cada obra con su intervalo
   de confianza; «A es mejor que B» solo si el intervalo del 95 % excluye el empate.
5. **Banco FLIP/STAY** (`banco_flip_stay.py`): cambios con respuesta conocida que todo juez debe detectar antes de
   usarse.
6. **Examen fijo** ([examen/README.md](../examen/README.md)): 6 encargos y obras reales que el compositor no estudia.
   Es la prueba de regresión del método: una regla nueva solo entra si el examen no empeora.
7. **Escucha humana**: el veredicto final de gusto, fuera del bucle de cada paso.

### Lo que se aprendió de los jueces

- **Un juez de la misma familia se da la razón.** Los jueces Claude lanzados desde el proyecto ponían nuestras obras a
  la altura de los maestros; un juez Gemini, por debajo de los menores (correlación −0,94 entre los dos). Desde
  entonces, el juez que cuenta es de otra familia, y los de Claude solo encuentran defectos.
- **Pasar la prueba fácil no basta.** Un modelo distinguía bien maestro y menor (31 de 32), pero entre dos versiones
  parecidas elegía la primera opción en 24 de 25 pares. Hay que medir la coherencia en los pares cercanos y en los
  dos órdenes ([juez-gemini/g2-g3-validacion.md](investigacion/juez-gemini/g2-g3-validacion.md)).
- **Escribir para el analizador empobrece**: quitar avisos quitando material dejó una versión peor que la anterior.

## 6. Dónde está cada cosa

Ver la tabla «Estructura» del [README](../README.md) y, con más detalle, [CLAUDE.md](../CLAUDE.md), que es el contexto
que lee Claude al empezar cada sesión.
