# Crítica 1: Tarantela en mi menor

## Resumen de la crítica (critico-musical, ronda 1)

Media **3,4**, por debajo del umbral.

| Dimensión | Nota |
|---|---:|
| Corrección | 3 |
| Forma | 4 |
| Tema | 3 |
| Arco y clímax | 3 |
| Sorpresa | 3 |
| Idiomatismo | 4 |
| Originalidad | 3 |
| Estilo | 4 |

**Conservar**:
- el lema y el paso del piano solo (c. 1–4), y su regreso (c. 61–62);
- el canon con el bajo que camina (c. 63–71);
- el 5–♭6–5 transportado en D2 y el Fa que pasa a napolitana (c. 77–79);
- T2r con el piano cantando y el pizzicato en cuerdas al aire (c. 121–130), «el mejor momento»;
- el Adagio (c. 138–140);
- los acordes de la coda.

**Errores objetivos**:
- c. 7–8: 8.as externas;
- c. 20–21: Re♯ que baja por 2.ª aumentada;
- c. 81: 9.ª doblada;
- c. 98: unísonos de la m.d. con las dobles cuerdas;
- c. 109–116: el violín en f encima del canto del piano;
- c. 111: sensible en tres octavas;
- c. 131–137: el violín dobla en unísono el canto;
- c. 42–44: la m.d. no imita, aunque el plan lo dice;
- c. 102–105: el clímax es un arpegio sin la célula.

**Las 3 mejoras**:
1. Clímax, c. 92–105:
   - c. 92 en i6 y mf;
   - hemiolia grande en blancas;
   - Si6 ligado dos compases con la cabeza en la m.d.;
   - cotas de tensión por debajo del clímax después de él.
2. La misma sorpresa cinco veces (CR a VI/♭VI y la fórmula VI–iv6/iiø65–Cad64–V7–i):
   - V7→I directa en el c. 132;
   - silencio general antes del c. 152;
   - N6 → viio7/V → Cad64 en los c. 162–163.
3. La cabeza Si5–Do6–Si5, saturada y siempre a la misma altura:
   - pasarla a la m.d. en los c. 25–28;
   - Re6–Mi♭6–Re6 en el c. 55;
   - stretta que empieza en la cuerda Sol y sube.

**Menores**:
- poca cuerda Sol y demasiado tiempo en Mi6–La6;
- el tema 2, rítmicamente plano;
- escaleras de secuencias que suben por grados.

## Respuesta, punto por punto

Antes de tocar nada comprobé cada punto en la partitura en texto (`partitura_texto.py`).

### Errores objetivos

| Punto | ¿Real? | Qué hice |
|---|---|---|
| c. 7–8: 8.as Fa♯5→Mi5 / Fa♯2→Mi2 | **Sí.** Violín Fa♯5 (3.ª negra) → Mi5; m.i. Fa♯2 (negra, luego silencio de corchea) → Mi2. **El analizador no las detectó**: no compara una nota con la siguiente cuando entre ellas hay un silencio. Es un hueco de la herramienta, que no he tocado. | m.i. del c. 7: Si1 y Si2 (`b,,4 r8 b,4 r8`). El bajo va Si→Mi y el violín Fa♯→Mi. |
| c. 20–21: Re♯5 → Do5 (2.ª aum.) | Sí. Es una voz interior de la m.d. (Fa♯5 era la superior), pero el salto existe. | c. 20 `<a dis'>` y c. 21 `<g c' e'>`: el Re♯ sube a Mi y el La baja a Sol. |
| c. 81: 9.ª doblada | Sí: Do5 en la m.d. y Do6 en el violín. También en el c. 89 (Do5/Do6 y La4/La6). | m.d. sin el Do en el c. 81 (`<fis a>`) y en el c. 89 (`<fis b>`). |
| c. 98: unísonos con las dobles cuerdas | Sí: el arpegio Mi5–Do5–Sol5 coincide con Mi5 y Sol5 del violín. | El arpegio de la m.d. baja una 8.ª (Mi4–Do4–Sol4). |
| c. 109–116: violín f encima del canto | Sí: el piano canta f en Si3–Re5 y el violín iba en f. | Violín en **mf** desde el c. 109, también en el spiccato del c. 113; el piano sigue en f. |
| c. 111: sensible en tres octavas | Sí: Re♯6 en el violín y Re♯2–Re♯3 en el bajo. | m.i. Si1–Si2 y Si1; la sensible queda solo en el violín. |
| c. 131–137: unísono con el canto | Sí: la voz grave de las 6.as coincidía nota a nota con la m.d. | El canto del piano baja una 8.ª desde el c. 131 (Sol♯4–Si4…). El violín queda una 8.ª y una 6.ª por encima, como pedía el plan. |
| c. 42–44: la m.d. no imita | Sí: el plan lo decía y no estaba escrito. | La m.d. imita el gesto de la cabeza (nota larga ligada y bajada por grado) medio compás después: Re5 ligado (c. 43–44) → Do5 (c. 44–45). La imitación literal (Si–La) daba un retardo cuya resolución ya sonaba en el violín; el analizador lo marcó y la descarté. |
| c. 102–105: el clímax es arpegio y no tiene la célula | Sí. | Rehecho según la mejora 1 (abajo). |

### Mejora 1, el clímax: aplicada

- **c. 92**: el plan pasa de i a **i6**. El bajo es Sol–Sol♯–La–Do–La♯–Si (de cromático pasa a casi cromático), el compás entra **mf subito** y el violín empieza en Si5 (`b' c'' b' g' a' b'`). El c. 93 también sube una 8.ª (Re6–Mi6–Re6…).
- **c. 102–103**: hemiolia grande, tres blancas a través de dos compases: Mi6–Sol6–La♯6 en el violín. La m.d. la dobla en octavas (Mi4/Mi5–Sol–La♯) y el trémolo medido sigue en la m.i.
- **c. 104–105**: Si6 ligado los dos compases, única aparición en la obra. En el c. 105 la m.d. canta la cabeza en octavas, Si4/Si5–Do5/Do6–Si4/Si5 en negras: la célula suena en la cima.
- **Cotas de tensión**: el f desde el c. 106 ya estaba. Además:
  - la stretta acaba en f y no en ff;
  - la coda va en f y solo las cadencias de martillo (c. 166–170) llegan a ff;
  - el plan baja la tensión de la stretta y de la coda de 8 a 7.

  El compás más tenso medido es el **104**. Ningún compás posterior lo supera. Las medias por sección quedan así: D3 6,2; stretta 6,0; coda 6,2. Esta última es una media sin picos, porque la tensión de la coda está repartida en 14 compases.
- Las licencias de los c. 102–104 (8.as violín–m.d.) se mantienen: la duplicación en octavas es justo lo que pide la mejora.

### Mejora 2, la misma sorpresa: aplicada en los tres sitios

- **c. 132→133**: V7 → I directa. Desaparece la CR a ♭VI y el iv6 del c. 130 pasa a ii6 (el canto lleva Do♯ en vez de Do). Tras la CAP, el violín ya con arco canta la cabeza del tema 2 (c. 133–137) sobre I–V43–I6–**V7/IV–IV**. La línea interior Re–Do♯ baja a Do en el iv6 del Adagio, que es ahora el único oscurecimiento. T2r termina sin cadencia (`cadencia_final = "-"`) y enlaza con el Adagio.
- **c. 151–152**: el V7 se corta en la primera parte (violín, m.d. y m.i.) y queda medio compás de silencio general. La cabeza entra **p subito sobre i6** (bajo Sol), en el registro grave (Si4–Do5–Si4), y crece por los c. 153–156.
- **c. 162–163**: **N6** (Fa con La en el bajo) → **viio7/V** (La♯ en el bajo) → Cad64, en lugar de VI–iiø65. El violín toca Fa6–Do6–La5… y Sol6–Fa♯6–Mi6–Do♯6. La 7.ª (Sol) baja por grado y la sensible (La♯) va solo en el bajo.

### Mejora 3, la cabeza saturada: aplicada

- **c. 25–28**: la cabeza Si–Do–Si pasa a la m.d. (Si3/Si4–Do5–Si3/Si4, en negras) y el violín se queda con las corcheas, que van ahora por encima: Mi6–Sol6–Mi6… y Sol6–Mi6–Si5…
  - El Do va sin octava: en octavas sumaba dos notas ajenas en la parte fuerte.
- **c. 55**: en sol mayor, el 5–♭6–5 del nuevo tono, Re6–Mi♭6–Re6. La m.d. lo imita (Re5–Mi♭5).
  - Para que el I tenga 3.ª, el compás empieza con `<g b>` en la m.d.
- **c. 141–144**: la stretta empieza en la cuerda Sol (Si3–Do4–Si3) y sube una 8.ª cada dos compases: Fa♯5 en el c. 143, Re6 en el c. 145.
  - En los c. 141–142 la m.d. calla y la m.i. lleva el paso de tarantela con la 3.ª, para no tapar al violín en el grave.

### Menores

- **Registro grave**: aplicado en la stretta (c. 141–142, cuerda Sol), en la vuelta p del c. 152 (Si4) y en el eco del tema 2 (c. 133–137, Sol♯5–Do♯6).
- **Ritmo del tema 2**: aplicado.
  - Síncopas (negra + corchea ligada) en los c. 37, 44 y 50 del violín y en los c. 123 y 128 del canto del piano.
  - Grupetos de corcheas en el c. 40 (Re–Mi–Re–Si) y en el c. 125 del piano.
- **Escaleras**: rota la del c. 19. La tercera repetición de la secuencia (c. 17–19) se ensancha a dos negras con puntillo (Mi6 → Re♯6, la 7.ª del V65/V que baja). La frase ya no sube por grados tres veces.
  - No toco la de D2 (c. 72–77), que el crítico pide conservar.
  - En los c. 92–97 el bajo ya no es la misma progresión (empieza en el i6).
  - La de los c. 145–148 queda.

### Descartado

- Nada de fondo. Lo único distinto de lo propuesto es la imitación de los c. 42–45: el gesto se imita una 3.ª más arriba (Re5) y no con las notas de la cabeza, porque la cabeza literal producía un retardo con su resolución en el violín.

## Resultado

- `analizar.py --plan`: **0 errores y 0 avisos**. Hay 5 avisos cubiertos por licencias anotadas (c. 62–63, 102–104, 169–170).
- La armonía coincide con el plan en 183 de 184 acordes. La curva de tensión se correlaciona 0,92 con el plan y el compás más tenso es el 104.
- `validar_plan.py`: 0 errores y 0 avisos.
- `build.py --png`: hecho. Dura 2:37 y el PDF tiene 8 páginas.
