# Notas · Nocturno en re menor (m32b, encargo lento-chelo)

**m32b = m32 con la disminución aligerada.** El oyente, de m32: le gusta, pero tiene demasiados adornos («no son trinos
pero parecidos»); «si se controlan quedará muy bien». m32b conserva la idea (una capa de disminución sobre m29, técnica de
`docs/investigacion/disminucion-y-economia.md` §2.7) y cambia solo la cantidad y el tipo de los grupos.

- **Igual que m29:** el piano, el bajo, la armonía, la forma, las dinámicas y **las 78 notas del pulso** del violonchelo.
  Fuera del violonchelo, el `.ly` es el de m29 línea por línea.
- 44 c., 6/8, ♩. = 50, 1:49. Sin crítica ni jueces.

## Criterios

1. **Densidad.** Unos 2 grupos cada 8 c. en A1, 3 en A2 y 4 en A3 (con la fioritura), frente a los 2, 5 y 11 de m32.
   Ninguno en el 1.er pulso de A3. Los grupos que no llevaban a una nota importante (la cima, la cadencia o la cabeza del
   tema) se quitaron primero.
2. **Nada que gire.** Se quitaron las figuras que vuelven a su nota (el grupeto con Re♯, la bordadura doble con la 3.ª,
   Fa–Sol–Fa–Re–Fa…), que eran las que sonaban a trino. Cada grupo es de **dos semicorcheas en una dirección**, de la nota
   larga a la siguiente. Hay cuatro figuras:
   - **la caída corta de 3.ª:** dos notas de paso que bajan desde arriba a la nota siguiente (La–Sol → Fa; Si♭–La → Sol;
     Do–Si♭ → La);
   - **la bajada a la cabeza:** Mi–Re–Si → La;
   - **la subida cromática a la cima:** Fa–Sol–Sol♯ → La, un portamento escrito;
   - **las notas de paso al retardo:** Sol–Fa–Mi → Re.
   Las completan los **puntillos de siciliana** en el 1.er pulso (corchea con puntillo y semicorchea de paso).
3. **Velocidad.** Las semicorcheas van a 0,2 s, **5 notas por segundo**. Lo único más rápido es la fioritura del clímax, a
   10 por segundo.
4. **Cada vuelta, un poco más.**
   - A1: 2 grupos y puntillos.
   - A2: los puntillos cambian de sitio y hay 3 grupos, que llevan a la cabeza, a la cima y a la hemiolia.
   - A3: 4 grupos, la fioritura entre ellos.
5. **Pocos ritmos.** Los grupos repiten dos ritmos de compás: «8 8 8 | 4 16 16» y «4 8 | 4 16 16». Los puntillos reutilizan
   el «8. 16 8 | 4.» que m29 ya tenía en los c. 8, 23 y 24. Con esto, los ritmos distintos por 8 c. bajan del P85 de m32 al
   P67.

## Compás a compás (m32 → m32b)

| Sección | c. | m32 | m32b | Por qué |
|---|---|---|---|---|
| A1 | 4 | grupeto Mi–Fa–Mi–Re♯–Mi (firma) | puntillo Fa.–Mi–Re; el Mi4, entero | Es el grupeto con Re♯, el más «trino» y el que más se repetía. El Mi del V6/5 queda limpio |
| | 6 | Fa → La–Sol–Fa–Mi → Fa | Fa → **La–Sol** → Fa | La caída se acorta a dos notas de paso. Lleva a la continuación |
| | 7 | corcheas | **puntillo** Fa.–Sol–La | Con el del c. 8 forma la secuencia de la continuación (1 + 1). El grupo del c. 6 no añade un ritmo nuevo |
| | 9 | corcheas Sol–Fa–Re | Sol–**Fa–Mi** → Re (2.º pulso) | Notas de paso que rellenan la 3.ª hacia el retardo 4–3 de la semicadencia |
| A2 | 11 | bordadura doble Fa–Sol–Fa–Re–Fa | limpio (m29) | Fa → Fa: no lleva a nada, solo gira |
| | 12 | Mi–Sol–Mi–Re–Mi | Mi → **Re–Si** → La | La bajada a la cabeza en dominante (c. 13). Sin Do♯, para no doblar la sensible del bajo |
| | 13 | Sol–Si♭–Sol–Mi–Sol | limpio (m29) | Sol → Sol: la cola vuelve a su nota, gira. Un primer borrador con La–Si♭ → Sol se quitó: no prepara nada y añadía un ritmo (ver Fricciones) |
| | 14 | Fa–Sol–Fa–Re–Fa | Fa → **Sol–Sol♯** → La | La subida a la cima guardada Do5 (c. 15): el grupo que más prepara de A2 |
| | 15 | corcheas | **puntillo** La.–Si♭–Do | El impulso hacia la cima. No es un grupo |
| | 16 | Sol–Fa–Sol–La–Sol, ligado | Sol → **Si♭–La** → Sol | La caída corta hacia la hemiolia y la CAP. La llegada (c. 17–18) queda limpia |
| B | 22 | Do–Re–Do–Si–Do | **puntillo** Fa.–Mi–Re; el Do4, entero | Giro fuera. El puntillo es el del tema de B (c. 23–24) |
| | 25 | bordadura Re–Do–Mi | limpio (m29) | El contracanto ya se mueve en corcheas |
| RT | 29 | Mi–Do♯–Mi–Sol–Mi | limpio (m29) | Arpegio que giraba. La cabeza que se rehace se oye mejor sin él |
| A3 | 31 | La–Si–Do♯ en el 1.er pulso; Fa–Sol–Fa–Re–Fa | limpio (m29) | 1.er pulso fuera. El regreso entra como el tema |
| | 32 | Fa–Sol–Fa–Mi–Re en el 1.er pulso; Mi–Sol–Mi–Re–Mi | Mi → **Re–Si** → La | Igual que el c. 12. El 1.er pulso, limpio |
| | 33 | puntillo La.–Si–Do♯; Sol–Si♭–Sol–Mi–Sol | limpio (m29) | 1.er pulso y giro fuera |
| | 34 | Sol–Fa–Mi–Re–Mi en el 1.er pulso; Fa → La–Sol–Fa–Mi | Fa → **La–Sol** → Fa | El c. 6 vuelve. El 1.er pulso, limpio |
| | 35 | Fa–Re–Sol–Si♭–La en el 1.er pulso; Sol–La–Sol–Fa–Sol | Sol → **Do–Si♭** → La | La 7.ª del V7/III que resuelve en el La del c. 36. Empieza la subida al clímax |
| | 36 | fioritura de 8 fusas | **la misma** | El único grupo largo y rápido de la obra, en la subida a la cima Mi♭5 (c. 37), que sigue limpia |
| | 37–40 | limpio | limpio | La cima, la hemiolia y la CAP |
| Coda | 41–44 | limpio | limpio | — |

## Cifras de las tres versiones

Cálculo:
- `<scratchpad>\m32lentos\medir_m32b.py`: usa `medir_m32.py` y los scripts
  del estudio (`disminucion/`: `medir_d.py`, `figuras.py`, `regreso.py`, `esqueleto_d.py`);
- los ritmos por 8 c., de `analizar.py`.

Los percentiles son frente a los 60 maestros lentos; entre paréntesis, frente a los 29 de cuerda y piano.

| Medida | m29 | m32 | **m32b** | Maestros lentos P10 · P25 · P50 · P75 · P90 |
|---|---:|---:|---:|---|
| Notas de la melodía | 118 | 194 | **142** | — |
| Notas de ≤ ¼ de pulso | 2,5 % (P13 · P3) | 40,7 % (P52 · P31) | **21,8 % (P40 · P17)** | 0 · 10 · 35 · 66 · 79 (c+p: 10 · 57 · 83) |
| Tiempo que ocupan | 0,6 % (P13) | 16,1 % (P53) | **5,8 % (P35)** | 0 · 2 · 14 · 31 · 50 |
| Notas por pulso | 1,33 (P35) | 2,19 (P62) | **1,60 (P43)** | 0,8 · 1,2 · 1,8 · 2,4 · 3,4 |
| Intervalos por grado | 63 % (P67) | 62 % (P67) | **65 % (P80)** | 39 · 46 · 54 · 64 · 71 |
| Racha en una dirección | 1,85 (P48) | 2,02 (P73) | **2,03 (P75)** | 1,5 · 1,7 · 1,8 · 2,0 · 2,1 |
| Saltos de ≥ 7.ª | 0 | 1 | **1** (la 8.ª de la fioritura) | unos 7 por obra lenta |
| Esqueleto en el pulso: grados · racha | P53 · P28 | P53 · P23 | **P53 · P23** | — |
| Velocidad máxima | 5 n/s | 10 n/s (5 sin la fioritura) | **10 n/s (5 sin la fioritura)** | — |
| Notas en 1 s, máximo | 3 | 9 | **9** (solo en la fioritura) | — |
| Ritmos distintos por 8 c. (75 lentos) | 5,00 (P49) | 6,39 (P85) | **5,60 (P67)** | 3,26 · — · 5,05 · 5,77 · 6,61 |

**Los grupos** (maestros lentos con ≥ 20 % de notas cortas: P25 · P50 · P75):

| | m29 | m32 | **m32b** | Maestros |
|---|---:|---:|---:|---|
| Grupos sin puntillo (obra) | 0 | 20 | **11** | — |
| Grupos por 8 c. (sin puntillo) | 0 | 3,6 | **2,0** | 2,4 · 4,8 · 6,7 |
| Compases con algún grupo | 7 % | 43 % | **36 %** | 41 · 62 · 74 |
| Notas por grupo | 1,0 | 3,3 | **1,9** | 2,4 · 3,9 · 7,1 |
| Grupos que empiezan en el pulso | 0 % | 0 % | **0 %** | 4 · 10 · 20 |
| Grupos en el 1.er pulso del compás | 0 | 5 | **2**: la semicorchea del puntillo de los c. 4 y 22 (ver abajo) | — |
| Grupos «en giro» (vuelven a su nota o giran ≥ 2 veces) | 0 | 17 | **1**: la fioritura | — |
| Compases con grupo en la zona del clímax (c. 35–37) | — | 67 % | **67 %** | 33 · 67 · 100 |
| … en los compases de cadencia | — | 0 % | **0 %** | 7 · 33 · 50 |
| … fuera de las cadencias | — | 46 % | **31 %** | 28 · 51 · 70 |

**Figuras, según `figuras.py`:**
- **m32:** grupeto o bordadura doble 16, puntillo 4, línea adornada 3 y fioritura 1.
- **m32b:** puntillo 5, línea adornada 4, «grupeto/bordadura» 4, paso 2 y fioritura 1.
  - Los 4 «grupeto/bordadura» de m32b son las caídas y la subida de dos notas (c. 9, 14, 16 y 35). El script las cuenta así
    porque todas sus notas caen a ≤ 3 semitonos de la nota de salida o de llegada, pero ninguna vuelve a su nota.
  - Los 2 «paso» son la semicorchea de los puntillos de los c. 4 y 22. El script no los ve como puntillo porque la nota con
    puntillo viene ligada del compás anterior.

**Por vuelta** (grupos sin puntillo + puntillos; % de notas cortas en la vuelta):

| Vuelta | c. | m29 | m32 | **m32b** |
|---|---|---|---|---|
| a (A1) | 3–10 | 0 + 1 · 3,7 % | 2 + 1 · 25,7 % | **2 + 3 · 23,3 %** |
| a′ (A2) | 11–18 | 0 + 0 · 0 % | 5 + 0 · 41,5 % | **3 + 1 · 25,0 %** |
| a″ (A3) | 31–40 | 0 + 0 · 0 % | 10 + 1 · 63,1 % | **4 + 0 · 33,3 %**, ninguno en el 1.er pulso |
| B, RT y coda | 19–30, 41–44 | puntillos de m29 | 3 grupos | **ninguno** (un puntillo más en el c. 22) |

- Con los segmentos de `regreso.py` (a″ = c. 31–38), las notas cortas son 23,3 → 25,0 → 35,0 % (m32: 25,7 → 41,5 → 65,1 %).
- Las notas por pulso son 1,88 → 1,75 → 2,50.
- El esqueleto de cada vuelta es igual al del tema como en m29: a′, 60 % (tiempo fuerte 62 %); a″, 75 % (88 %).

**Repetición frente a los maestros** (tabla del analizador; P frente a 75 maestros lentos):

| Medida | m29 | m32 | **m32b** | Maestros P10 · P50 · P90 |
|---|---|---|---|---|
| Ritmos distintos por 8 c. | 5,00 (P49) | 6,39 (P85) | **5,60 (P67)** | 3,26 · 5,05 · 6,61 |
| 2.ª frase: melodía literal | 50 % (P76) | 0 % (P28) | **25 % (P66)** | 0 · 0 · 88 |
| … en sus c. 1–4 | 100 % (P94) | 0 % (P32) | **50 % (P73)** | 0 · 0 · 100 |
| Regreso del tema (c. 31–38): literal · en sus c. 1–4 | 62 % · 100 % | 0 % · 0 % | **38 % · 75 %** | — |
| Compases de la melodía literales (economía) | 25 % | 2 % | **16 %** | objetivo 25–50 % |

## Analizador y validador

- **`analizar.py --plan`: 0 errores y 1 aviso.** El aviso es el `[tocabilidad piano]` de los c. 11–15, que viene de m29: lo
  da la m.i. del piano, que no se ha tocado.
  - La licencia del c. 32 cubre un `[armonía]`: el Fa4 de la cabeza, ligado sobre el V, como en m29.
  - Escritura (G1): todo a 0; `[roce largo]` 0 %.
  - Correlación de tensión: 0,79 (m29 0,78; m32 0,81).
  - Apoyaturas y retardos: 8,3 % de las notas del tiempo fuerte (m29 8,6 %; m32 2,9 %).
  - Sucesos cromáticos por 16 c.: 5,1 (m29 4,7; m32 5,5).
- **`validar_plan.py`: 0 errores y 1 aviso**, el de m29: el clímax al 84 %, con una coda del 9 %, orientativo.
- **`build.py --png --sin-audio`:** compila. Los PNG (`salida/examen-m32b-lento-chelo/`) se leen bien: los grupos van
  barrados con su corchea, la fioritura en fusas y la clave de tenor como en m29.

## Cambios en `plan.toml`

- Cabecera y `[obra]`: `nota_metodo = "m32b"`.
- `[motivo].disminucion`, reescrito: las cuatro figuras, cuántos grupos hay en cada vuelta, los puntillos, la fioritura y
  las llegadas limpias.
- Lo demás, como en m32 (y m29).

## Fricciones

- **Ritmos distintos por 8 c.: cada grupo nuevo cuesta.** m29 hace las tres vueltas con solo tres ritmos de compás, y
  cada adorno con su propio ritmo suma uno nuevo en cuatro ventanas de 8 c.
  - Con los 11 grupos que se pensaron primero (uno por compás «que lo pedía»), la obra subía a 6,58 (P89), más que m32.
  - Para bajar a 5,60 (P67) hubo que elegir los compases según el ritmo:
    - las colas de 2 semicorcheas, siempre en el mismo sitio (4.ª–6.ª corchea);
    - los puntillos, en compases que ya tenían ese ritmo cerca (c. 7, 15 y 22).
  - Por eso A2 adorna los c. 12, 14 y 16, y no el c. 13.
  - Las simulaciones de la ventana dan lo mismo que el analizador. Están en `scratchpad\m32lentos\simular.py` y
    `buscar.py`.
- **Los grados (P80) y la racha (P75) suben un poco frente a m29:** las figuras nuevas son notas de paso en una dirección.
  - La subida del c. 14 (Fa–Sol–Sol♯–La–Si♭–Do, hasta la cima) es la tirada más larga.
  - Es el precio de quitar los giros: el estudio pedía girar en torno a la nota, y es justo lo que el oyente oye como
    trino.
  - Se queda en el P75 de la racha y bajo el P90 (71 %) de los grados.
- **La economía literal baja al 16 %** (m29 25 %; m32 2 %; objetivo 25–50 %). Pasa lo mismo que en m32, aunque menos: el
  analizador lee la superficie, y los compases con cola o puntillo ya no son «literales». El esqueleto es el de m29 en el
  100 % de los pulsos.
- **Las notas cortas en el tiempo (5,8 %, P35) quedan bajas** para un nocturno «a la italiana» (P50 14 %): la
  disminución de m32b es ligera a propósito. Las notas cortas (21,8 %) están dentro del 20–30 % pedido.
- **A1 y A2 casi no se distinguen en notas cortas** (23 y 25 %). A2 tiene un grupo más, pero un puntillo menos. El salto
  está en A3 (33 %, con la fioritura).
