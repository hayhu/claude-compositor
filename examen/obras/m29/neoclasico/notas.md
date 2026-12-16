# Notas de m29 · neoclasico: «Campanas en la nieve» (gavota con musette, violín y piano)

Compuesta desde cero con la skill `compositor` (F0–F8, modo autónomo), método 2.4 (`version_metodo = 2`) con P1–P5
(`references/concepcion.md`). **F9 queda pendiente**: no se lanzó crítica alguna. Listo para ella: partitura en texto
(`salida/examen-m29-neoclasico/neoclasico.texto.md`), PNG y PDF (`build.py --png --sin-audio`), `informe-analisis.md`
y `evaluador.txt` en la misma carpeta de `salida/`.

Artefactos: `encargo.md` (F0), `investigacion.md` (F1), `plan.toml` (F2–F4 y F6), `tematico.md` (F5–F6),
`candidatos/` (temas, generadores y registro), `ancla/`, `directa/`, `particellas-j2/` (experimentos, claves y
respuestas de J2), `particella-a-gavota.ly`, `particella-b-gavota.ly`, `particella.ly` (= a), `neoclasico.ly`,
`juicios.jsonl` (registro local de los 16 juicios). La obra se regenera con `python
examen/obras/m29/neoclasico/candidatos/gen_final.py` (una variable por sección e instrumento).

## Concepto

Imagen: «Campanas lejanas en la nieve»; recurso firma: el plagal iv–I prestado al final (semillas, 2.ª tirada).
- **La campana** es la célula de la gavota: dos negras repetidas en anacrusa y el salto de 8.ª a la blanca
  (la4 la4 | la5), que baja por grados.
- **La campana desafinada** es el único color cromático, el Si♭ (♭6̂), que es la promesa:
  - ♭VI con Fa♮ en el violín (c. 6 y 14);
  - nota equivocada que se corrige en la musette (Si♭–Si, c. 22);
  - campana grave que abre la retransición (c. 25);
  - iv de sol menor en el plagal final (c. 33–34), que la resuelve.

Forma (34 c. + anacrusa, ♩ = 104, ~1 min 20 s):
- **A, c. 0–16:** gavota a + a′. La repetición escrita cambia una cosa: la cadencia torcida ♭II7–I.
- **B1, c. 17–20:** musette en sol mayor sobre el bordón Sol–Re; canta el violín en corcheas ligadas.
- **B2, c. 21–24:** la musette en el piano. El violín hace la gaita en sus cuerdas al aire y responde subiendo a
  Mi6 (clímax textural, c. 23, f).
- **RT, c. 25–26:** campana de Si♭ y la célula liquidada en tres eslabones.
- **A′, c. 27–34:** gavota abreviada, con la melodía literal sobre un bajo que sube. Otra cadencia torcida y el
  plagal; rit. solo en los dos últimos compases.

## P1–P5 en un carácter no lento

- **P3 (el tema como oración): entró, adaptada.**
  - Presentación 2 + 2: la idea básica y su repetición un grado abajo.
  - Continuación que cambia de ritmo: la célula se parte a medio compás, se acelera a corcheas y se liquida
    hacia la semicadencia.
  - La «nota que cruza la barra» no se escribió con ligaduras: la gavota pide tiempos articulados. Esa función la
    hace la anacrusa de medio compás, porque cada miembro empieza en el compás anterior.
- **P5 (el regreso como dúo nuevo): entró entera.**
  - En A′, la melodía de a es literal en c. 27–31 sobre un bajo que sube Fa♯2–Sol2–La2–Si2–Do♯3–Re3–Fa♯3–Sol3,
    donde en A bajaba.
  - Cada nota estructural es consonante o es la 7.ª tenida y preparada (Sol5 sobre Do♯3, el rasgo de Bach).
  - La voz interior se rehízo; el analizador cuenta 5 de 6 compases rearmonizados.
  - J2 lo nombra como razón de su elección en los dos juicios de particellas.
- **P4 (el clímax en la textura): entró.**
  - La cuña: el bajo rompe el bordón y baja Do2–Re2–Sol1 en 8.as mientras el violín sube a Mi6.
  - Tres voces abiertas en la m.d. bajo el violín.
  - La figura de corcheas sigue en la cima.
  - El predominante alargado es un ii6/5 de dos tiempos.
  - Adaptación: sin 6.ª aumentada, que el estilo prohíbe en el clímax (`neoclasico.md` §2: «eso es el
    romántico»). La llegada es V9, el color cifrado.
- **P2 (la cuerda canta en B): entró como diálogo por miembros.**
  - El piano canta la musette (c. 21–22).
  - El violín no hace notas largas: hace la gaita en negras de doble cuerda, con Sol–Mi bajo el IV6/4, y responde
    con el miembro siguiente, la subida al clímax (c. 22–23).
  - En B1 canta el violín.
- **P1 (el piano en tres planos, centro lleno): entró a medias. Es la que menos encaja.**
  - Lo que se queda: el piano neoclásico es seco, con dos voces reales más el violín (`neoclasico.md` §5), y una
    voz interior propia en el registro medio (Si3–Fa♯4) que se mueve cuando el violín tiene la blanca.
    - Socio: 26 % (contracanto e imitación).
    - Voz interior: 19 %, sobre un P10 del 16 %.
    - Oom-pah: 0 %.
  - Lo que no: el «centro lleno» con relleno armónico de voces reales en cada pulso contradice la sequedad del
    estilo. Se llenó el centro solo en los puntos de forma:
    - las 3.as cromáticas de la cadencia torcida;
    - la gaita del violín en la musette;
    - los acordes abiertos del clímax.

## Selección con J2

Registro local en `juicios.jsonl`: 16 juicios, ninguno descartado. Cada juez fue un agente nuevo, con
`instrucciones-J2.md`, el kit ciego en `salida/k7q2` o `salida/k7q3` y la clave fuera de su carpeta.
- **Ancla del tema** frente a Bach, BWV 1006, Gavota, y Dvořák, op. 75 n.º 1, en los dos órdenes:
  - A gana 4 de 4, con confianza 4;
  - C gana 4 de 4, con confianza 3–4;
  - B gana 3 de 4: pierde con Bach en un orden.
- **Tema, A frente a C en directo:** A, 2–0.
- **Particellas, a frente a b:** a, 2–0, con confianza 3 y 4. La comparación de particellas hizo también de elección
  del clímax: las dos difieren justo en cómo se densifica la musette. No se montó un par aparte de clímax.

## Analizador

`analizar.py --plan`: **0 errores, 0 avisos**. `validar_plan.py`: 0 errores, 0 avisos. Por el camino se corrigieron
unos 50 avisos:
- paralelas;
- sensible y 7.ª duplicadas;
- acordes incompletos;
- la apoyatura que sonaba con su resolución;
- la misma cadencia V7–I en c. 4 y 12;
- [sin apoyaturas], resuelto con la apoyatura 6–5 de la semicadencia y la 4–3 de la llegada de la musette.

Evaluador de banda: z = +0,24, «maestro» en los 3 tramos. El bajo cae «hacia el menor» en notas por pulso y
repetición, por el bordón y las blancas de la gavota.

**Licencias** (`[[licencias]]`, una por compás, con su `aviso`), 5 avisos cubiertos:
- `[sensible]` c. 6–7 y 14–15: V–ii6 dentro de la frase. El Do♯5 del tema baja por grado hacia la semicadencia; no
  es una sensible que resuelva.
- `[séptima]` c. 15–16 y 32–33: la 7.ª Re♭ del ♭II7 sube a la tónica. Es la cadencia torcida del estilo
  (`cad.neo-torcida`, 2 de 6 cadencias).
- `[reexposición nueva]` c. 21–27: en una danza con trío, el 60–80 % es la segunda frase de la musette con el clímax
  y la retransición. Además, el analizador lee como melodía la gaita del violín mientras la musette suena en el
  piano.

## Fricciones del método en este carácter

1. **La anacrusa rompe la lectura de compases del analizador.**
   - Con `\partial 2`, LilyPond da `measurePosition` negativa al c. 0. `analisis_musical.py` toma como inicio del
     compás `t − pos` y deja el c. 0 y el c. 1 en el mismo sitio, así que todo el cifrado del plan sale corrido un
     compás.
   - Además, el `\tempo` inicial cae en el c. 1 si el número de compás se fija después.
   - Arreglo (sin tocar `herramientas/`):
     - el c. 0 es un compás de 2/4 que se imprime como 4/4 (y el 4/4 del c. 1 no se imprime);
     - el número de compás se fija antes del `\tempo`.
   - Arreglo propuesto para la herramienta: `inicio = t − (long + pos)` cuando `pos < 0`. Afecta a toda obra con
     anacrusa: gavota, bourrée, muchas marchas y canciones.
2. **El estilo choca con avisos de armonía clásica.**
   - [séptima] salta siempre en la cadencia torcida, y [armonía] («falta la 3.ª o la sensible») en la textura de
     tres voces.
   - Para lo segundo se cambiaron cifrados (V en lugar de V7 donde la 7.ª no suena) y voces.
   - Lo primero solo se puede licenciar: el analizador no conoce `cad.neo-torcida`.
3. **Quién lleva la melodía.**
   - El analizador mide la cuerda como melodía aunque el plan diga `melodia = "piano"`.
   - Con P2 (el violín acompaña con la gaita) eso da [reexposición nueva] y una «cima del clímax» en Mi4.
   - P2 y el analizador no se entienden cuando la cuerda acompaña con notas repetidas.
4. **El ancla sin el estilo.**
   - El encargo del ancla describía «gavota» sin «neoclásica», y dos jueces leyeron el ♭II7 como «6.ª aumentada fuera
     de estilo» (contra el candidato, aun así ganador).
   - En el kit de particellas se dijo el estilo, y nadie lo objetó.
   - Lección: el encargo del kit debe nombrar el estilo cuando el estilo cambia lo que es correcto.
5. **Pocos reales para el ancla de una gavota.**
   - La única gavota segura fuera del examen es la de Bach, que es de violín solo y se reduce a dos líneas.
   - El otro real es un moderato de Dvořák. El ancla compara con «danza o canción moderada», no con gavotas.
6. **P3 y la danza.**
   - La regla «una nota que cruza la barra cada dos compases» no cabe en una gavota articulada.
   - Su función la cumple la anacrusa. En las danzas con anacrusa, P3 debería aceptarla como equivalente.
7. **P1 y la sequedad**: ver arriba. En lo neoclásico, P1 debería leerse como «una voz interior propia», no como
   «centro lleno».
8. **El coste del panel.**
   - 16 juicios de J2 para una pieza de 34 compases: 12 del ancla, 2 directos y 2 de particellas.
   - El clímax se decidió con el par de particellas para no gastar otro par.
9. **Herramientas que escriben fuera.**
   - `herramientas.juicios anotar` escribe en `evaluacion/`, que este examen prohíbe: los juicios se anotaron a mano
     en un `juicios.jsonl` local, con el mismo esquema.
   - Por error se leyó un `informe-analisis.md` antiguo de otra obra del examen (`salida/particella-a/`, un vals de
     m24), que comparte nombre de fichero. No se usó; desde entonces las particellas se llaman
     `particella-*-gavota.ly`.
   - El nombre `particella-a` de cada obra choca en `salida/` si la carpeta de la obra no entra en el nombre.
10. **Variables de LilyPond sin cifras.** Los ids del plan (B1, B2, A2) no valen como sufijo de variable
    (`violinB1` no compila): se usan Gavota, Musette, Dialogo, Retrans y Regreso.
