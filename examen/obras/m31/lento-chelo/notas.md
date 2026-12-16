# Notas del compositor · Nocturno en re menor (m31, encargo lento-chelo)

m31 = m29 con un solo cambio de método: **la norma del maestro lento en la repetición**
(`docs/investigacion/repeticion-frente-a-maestros.md`). En lo lento cambiábamos la capa equivocada: repetíamos la
melodía literal y cambiábamos lo de debajo. Los maestros hacen lo contrario: dejan quietos el acompañamiento y la
célula rítmica y mueven la melodía. Aquí, en el 2.º compás de la 2.ª frase y en el regreso, la melodía cambia
(cabeza literal y continuación recompuesta), y la figura del piano y el bajo de A se quedan. Se añaden ecos de un
compás. B, el clímax (c. 36–39) y la coda no cambian. Sin rondas de G1: m31 − m29 mide solo esto. Partitura escrita a
mano sobre la copia de m29; `candidatos/componer.py` de m29 no se usó. 44 c., ♩. = 50.

## Cambios, compás a compás

| Compás | m29 | m31 | Por qué |
|---|---|---|---|
| 7 | Fa–Sol–La–Sol en corcheas | Fa (corchea con puntillo)–Sol (semicorchea)–La–Sol | **Eco:** el miembro de 1 c. de la continuación lleva ya la célula de puntillo y el c. 8 la secuencia un grado arriba. Además, B nace del ritmo de la continuación |
| 8 | (igual) Sol.–La–Si♭–La | igual | Es ahora la secuencia del c. 7 |
| 11–16, m.i. | tenor sincopado sobre bajos largos (`r8 f4 a8…`) | la figura abierta de A1 (bajo–5.ª–10.ª, corcheas), con el mismo bajo | El piano no cambia de figura bajo la cabeza literal; era el «colapso del acompañamiento» de G1 (crítica 2). Desaparece el aviso de tocabilidad de m29 |
| 12–13, m.d. | Fa5, Mi5–La5 · Mi5, Sol5–Fa5–Mi5 | los de A1 (c. 4–5) | El halo de A sin cambiar; desaparecen la 7.ª duplicada del c. 13 y el V65 sin 7.ª del c. 12 |
| 11 y 14, m.d. | la cabeza en eco (La4–Re5–Fa5) | igual | Contesta cuando el violonchelo se queda: es una voz, no un cambio de figura |
| 16 | Si♭4–La4–Sol4 (ligado al c. 17) | Sol4–La4–Si♭4 (ligado), y la m.d. Sol5–Fa5–Sol5–Fa5 | **Eco:** el c. 15 (La–Si♭–Do, la cima) se repite un grado más abajo, y la ola cae. La m.d. se rehace para no ir en 8.as con el violonchelo hacia el c. 17 |
| 31 | la cabeza sobre el 6/4 de la dominante (pedal de La, 8.as quebradas) | la cabeza **en la tónica**, sobre el bajo Re2, la figura y la m.d. del c. 3: los c. 31–32 son los c. 3–4 en todas las capas | Entra en la tónica, con cadencia V7–i (c. 30–31) |
| 32 | i64–V, otra m.d. | = c. 4 (i–V65, Do♯2, la m.d. La4–Re5 / Sol4–La4) | Cabeza literal sobre el acompañamiento de A |
| 33 | La3–Do♯4–Sol4 (la versión en dominante, literal) | **Re4–Sol4–Si♭4**: la cabeza en la subdominante (iv64 sobre el pedal de Re) | Continuación recompuesta: secuencia de la cabeza y otra meta (Si♭4 donde A llegaba a Sol4). La m.i. hace la figura de A sobre Re–Si♭–Sol y la m.d. tiene el ritmo del c. 5 (Re5 / Si♭4, Sol5–Fa5–Sol5) |
| 34 | Sol4–Fa4–Mi4–Fa4 (literal) | **Si♭4–La4–Sol4–La4** sobre i: el giro de la cabeza transportado, con el Si♭4 que cruza la barra como retardo 6–5 | El gesto de los c. 3–4 (nota que cruza la barra y gira) en otra altura. La m.d. hace Fa5 / Re5 y Mi5–Fa5–Sol5, con el ritmo del c. 6 |
| 35 | Fa4–Sol4–La4–Sol4 (literal del c. 7) sobre iv–V7/III | **Do5–Si♭4–La4–Si♭4** sobre V7/III (Do2): el giro del c. 34 secuenciado un grado arriba | **Eco** y salto de registro (Do5 en el 5.º compás del regreso, donde A tenía Fa4). El Si♭4 es la 7.ª, que baja a La4 en el c. 36. La m.d. hace Mi5–Sol5 tenidos (ritmo del c. 7). La m.i. hace Do2–Sol2–Do3–Sol3–Do3–Do2, sin el Sol2 que daba 8.as con la m.d. hacia el Fa |
| 36–44 | — | igual que m29 | El clímax (La–Si♭–Do, Mi♭5 sobre la napolitana), la hemiolia, la CAP y la coda |
| pedal | c. 31 sin quitar el anterior | cambia con la armonía (c. 31–35) | — |

La melodía de A′ (c. 31–38) es: cabeza literal (2 c.), su secuencia en iv (2 c.), el giro secuenciado (1 c.), la
subida (1 c.), el clímax y la hemiolia (2 c.). Sigue siendo la promesa y la imagen de m29: el tema vuelve, pero las
sombras toman otro camino. El canto sube un peldaño antes (Si♭4 en el c. 33) y llega a la llamarada.

## Porcentajes (medidos con `repeticion.py` del estudio; `scratchpad/m31med.py`, `m31pat.py`)

**Regreso del tema: 8 c. desde la cabeza (c. 31–38 frente a c. 3–10).**

| Medida | Maestros lentos P10 · P50 · P90 | m29 | m31 |
|---|---|---:|---:|
| Melodía literal en 8 c. | 25 · 56 · 100 | 62 % | **25 %** |
| Literal en los c. 1–4 | 30 · 75 · 100 | 100 % | **50 %** (c. 31–32; los c. 33–34 son «variados», reconocibles) |
| Literal en los c. 5–8 (la continuación) | 0 · 38 · 100 | 25 % | **0 %** |
| Distancia del compás que cambia | 0,19 · 0,62 · 0,92 | 0,76 | 0,74 |
| Patrón del acompañamiento igual | 1 · 69 · 100 | 38 % | **75 %** |
| Bajo estructural igual | — | 38 % | 38 % (c. 31–32 y 38; desde el c. 33 lo pide la melodía nueva) |

Clase de cada compás de A′ frente a A: c. 31 y 32 literales; c. 33 y 34 «variados» (la cabeza y el giro en iv,
distancia 0,67 y 0,75); c. 35–38 nuevos (0,75 · 0,50 · 0,78 · 1,0).

**Acompañamiento en A′ (c. 31–40 frente a c. 3–12):** el patrón de ataques (las dos manos) es igual en **6 de 10
compases (60 %)**, c. 31–36. La figura de la m.i. sola, en 8 de 10. Los otros cuatro son el clímax y la cadencia
(c. 37–40), que se quedan como en m29 (P4). En m29: 3 de 10 y 6 de 10.

**2.ª frase de A (c. 11–18 frente a c. 3–10):** la melodía es literal en un 50 %. La cabeza son los 4 c. literales y la
continuación es nueva, como en m29. La figura de la m.i. es igual en **8 de 8** compases (m29: 2 de 8). El patrón de
las dos manos, en 2 de 8 (m29: 0): la m.d. contesta con la cabeza en los c. 11 y 14, y la continuación tiene otra
armonía.

**Ecos de 1 compás** (compases que repiten o varían el anterior): **11 %** (m29: 5 %; maestros 11–13 %).
- c. 7 → 8: la célula de puntillo un grado arriba;
- c. 15 → 16: la cima un grado más abajo;
- c. 29 → 30: la cabeza en la retransición (ya estaba);
- c. 34 → 35: el giro un grado arriba.

**Toda la obra** (medida del estudio):
- compases literales: 23 % (m29: 30 %; maestros lentos P25 16 %, P50 37 %);
- tirada literal más larga: 4 c. (m29: 5 c.);
- patrones del acompañamiento por cada 8 c.: 5,8 (m29: 6,2);
- la figura del piano dura de media 11,0 c. antes de cambiar (analizador; m29: 4,4).

## Analizador y validador

- `analizar.py --plan`: **0 errores, 0 avisos**. En m29 quedaba 1 aviso (`[tocabilidad piano]`, c. 11–15): ya no
  aparece, porque vuelve la figura abierta. Hay 5 avisos cubiertos por licencias con nombre:
  - `[armonía]` c. 6, 7, 14 y 34;
  - `[séptima]` c. 32–33.
  Ninguna licencia silencia un compás entero.
- Lo nuevo del analizador:
  - **paralelas de pulso a pulso:** salieron tres, por los cambios: 8.as Si♭–Sol entre el violonchelo y la m.d.
    (c. 16→17), 5.as La/Mi → Do/Sol (c. 34→35) y 8.as Sol/Sol → Fa/Fa entre la m.d. y el bajo (c. 35→36). Las tres
    se corrigieron en la partitura;
  - **`[ritmo]`:** salió al hacer de corcheas el c. 8 (los tres ritmos más frecuentes, en el 66 %; umbral 65 %). Se
    resolvió con el eco de puntillo de los c. 7–8.
- Medidas que cambian: el tema ocupa el 27 % (mínimo 20 %); el regreso literal más largo es de 4 c. (c. 11–14; mínimo
  8; es informativo); compases nuevos entre el 60 y el 80 %: 11 % (umbral 61 %); cadencias auténticas, 8, con la llegada
  del regreso (c. 31); la correlación de tensión con el plan, 0,74; voz interior, 45 %; armonía frente al plan, 66 de
  70.
- `validar_plan.py`: 0 errores y 1 aviso orientativo (el clímax está al 84 %, con una coda del 9 %), heredado de m29.
- Compilado con `build.py --png --sin-audio`. He revisado los tres PNG: los c. 31–35 muestran la figura de A en la m.i.
  y la m.d. con el ritmo de los c. 3–7.

## Licencias

Las del plan (`[[licencias]]`, con el campo `aviso`):

| Compás | Aviso | Por qué |
|---|---|---|
| 6, 14 | armonía | El retardo del Sol4 que cruza la barra (el diseño del tema; el c. 14 es la cabeza literal del consecuente) |
| 7 | armonía | La continuación sube por grados (Fa de paso, La de paso; la meta, Sol, es del acorde) |
| 34 | armonía | El Si♭4 ligado desde el iv64 es un retardo 6–5 sobre el pedal de Re, con Sol de paso: el gesto del Fa4 de los c. 3–4 |
| 32–33 | séptima | Los c. 31–32 son el piano de A. Del V65 se va al iv64 sobre el pedal (vecino plagal); el Sol se queda como nota del iv64 (Sol3 en la m.i.) y baja a Fa3 en el c. 34 |
| 31 | regreso literal | **A propósito (m31):** contradice `rep.regreso-literal` (≥ 1 regreso literal de ≥ 8 c.). Hoy no salta: el aviso solo sale si además el tema ocupa < 20 % |
| 31 | regreso | **A propósito (m31):** contradice `bajo.regreso`, P5 («melodía literal, bajo nuevo») y la última frase de `rep.inmediata` («si todo repite, cambia la textura»). Bajo la cabeza literal vuelven el bajo, la armonía y la figura de A. El bajo nuevo queda donde la melodía nueva lo pide (Do–Fa–Re–Sol, c. 35–37). No salta |

Se quitaron tres licencias de m29 que ya no hacen falta: c. 32 (el Fa4 sobre el V del 6/4), c. 35 (la continuación
literal) y c. 11 (la tocabilidad del tenor).

## Fricciones

- **Contra el canon, a propósito:**
  - `rep.regreso-literal`: no hay ningún regreso literal de 8 c.; el más largo es la cabeza del consecuente, de 4 c.
  - `bajo.regreso` y P5: bajo la cabeza vuelve el bajo de A, no uno nuevo.
  - `rep.inmediata` («si todo repite, cambia la textura»): en los c. 11–14, la melodía, el bajo, la armonía y la
    figura de la m.i. se repiten, y solo contesta la m.d.
  Es lo que m31 pone a prueba. Ninguna de estas licencias pasa al canon sin el examen.
- **Riesgo en los c. 11–14:** G1 ya llamó a esta repetición «repetición mecánica» (crítica 2), cuando lo que cambiaba
  era el piano. Ahora tampoco cambia el piano: la cabeza del consecuente suena casi igual que la del antecedente. La
  norma del maestro lo admite (es el período paralelo: cabeza literal y continuación nueva). Si el examen lo castiga,
  hay que acortar esa cabeza a 2 c., no volver a cambiar la textura.
- **`rep.proporciones`:** la melodía literal baja al 18 %, según el analizador (objetivo del canon, 25–50 %), y al 23 %
  según la medida del estudio, que está en la banda del maestro (P25 16 %, P50 37 %). Al mover la melodía del regreso,
  lo literal se ha ido de las frases enteras y no ha vuelto al eco corto: los ecos que he escrito son secuencias, no
  repeticiones literales. No salta ningún aviso.
- **Bajo por pulso:** cambia de clase en el 86 % de los pulsos, por encima de la banda del maestro (26–82 %), sin aviso.
  En m29 era el 77 %. La causa es la figura abierta, que ahora vuelve en A2 y en A′: su nota más grave en el 2.º pulso
  es la 5.ª (Re2 | La2). Es un efecto de la medida sobre una figura arpegiada; el bajo estructural es el de A.
- **Pedal de Re en la cabeza del regreso:** son 4 c. (c. 31–34), uno más largo que en A (allí, c. 3–4), con un solo
  Do♯. Es el precio de llevar la cabeza a iv sobre el pedal y no a la dominante. Hace de rellano antes de que el bajo se
  mueva (Do–Fa–Re–Sol) hacia el clímax.
- **G1 en m29:** leía el regreso sobre el 6/4 como «reexposición fallida» (dos rondas). En m31 entra en la tónica con un
  V7–i. Queda sin probar con G1, a propósito.
- **Sin medir con jueces:** como pide el encargo, no hay rondas de G1 ni de J2, ni se pasó el evaluador de banda.
