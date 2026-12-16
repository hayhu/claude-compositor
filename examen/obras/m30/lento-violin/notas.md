# Notas · «Mar en calma», romanza para violín y piano (examen, lento-violin, m30)

m30 = m29 con **un solo cambio**: la melodía del violín en el regreso a″ (c. 25–34). a, a′, b, el bajo de P5 y la
armonía del plan se quedan como en m29. Sin rondas de G1, para que m30 − m29 mida solo el regreso. Sin audio
(`build.py --png --sin-audio`).

## Por qué

En las dos rondas de m29, G1 castigó «tres copias literales» de la melodía de a (c. 1–7, 9–15, 25–31) y no oyó el bajo
nuevo de P5 como cambio. m30 compone el regreso como los románticos en lo lento: se reconoce desde la primera nota (la
cabeza, literal y en la tónica) y se transforma en el sitio conocido (la nota larga adornada, la continuación que sube a
otra meta, la cadencia ampliada que ya había). «El mismo tema, más vivido».

## Qué cambió en a″, compás a compás (violín; c. 25–32 frente a c. 1–8)

| c. | m29 (= a) | m30 | |
|---|---|---|---|
| 25 | Sol4 tenido y subida La♭–Si♭–Do | igual | literal: la cabeza, en la tónica |
| 26 | Do–Si♭–La♭–Fa | igual | literal |
| 27 | La♭4 tenido 2½ tiempos, subida Si♭–Do–Re | La♭4 con un grupeto escrito (La♭–Si♭–La♭–Sol–La♭ en semicorcheas, t. 2) y la subida en su sitio; *espress.* | **adorno de la nota larga** |
| 28 | Re–Do–Si♭ (blanca) | igual | literal |
| 29 | Do–Si♭–Re–Fa (ligada) | igual | literal |
| 30 | Fa–Mi♭–Re–Mi♭–Sol–Fa (ligada); cima Sol5 | Fa–Mi♭–Fa–**Sol5–La♭5** (negras); *mf* | **sube a otra meta**: un grado más que la cima de a, en contrario con el bajo Do3–Si♭2 |
| 31 | Fa–Mi♭–Re–Do–Si♭–La♭ | **Si♭5–La♭5** (apoyatura 9–8 sobre el ii6/5) – Fa5 – Do5–Si♭4–La♭4 | **apoyatura y bajada**: la cima de a″ (Si♭5) es una apoyatura, por debajo del Do6 del clímax; la 7.ª La♭4 del V7 queda donde estaba y resuelve en Sol4 |
| 32–34 | (m29 ya era distinto de a) | igual que m29 | cadencia evitada y «one more time» con el Do♭5 de la promesa |

**Porcentaje cambiado:**
- cuerpo del regreso (c. 25–31): **3 de 7 compases, 43 %**;
- frente a c. 1–8 (c. 25–32): **4 de 8, 50 %**;
- a″ entero con la extensión (c. 25–34): **6 de 10, 60 %** (c. 32–34 ya eran distintos en m29).

Dentro de la banda pedida (30–60 %) y por debajo del 70 % de `rep.regreso-literal` que lo dejaría de hacer regreso.
El analizador cuenta ahora el regreso literal c. 25–29 (antes 25–31): tolera el grupeto del c. 27 como adorno.

Único cambio fuera de la melodía: en el c. 31 la m.d. pone la 7.ª del ii6/5 en el halo (Mi♭4, que resuelve en Re4 en el
V). En m29 la cantaba el violín (Mi♭5); la melodía nueva ya no la canta y el acorde del plan quedaba incompleto
(`[armonía]`). Con el Mi♭ en las dos voces salía `[duplicación]` de la 7.ª: por eso la bajada del violín en el c. 31
va Fa5–Do5 (Do5 = apoyatura sobre el V, como en a) y no por Mi♭5.

Descartado al escribir: la meta en Si♭5 sobre el 6/4 del c. 30 (Si♭5 sobre Si♭2 y luego La♭5 sobre La♭2 son 8.as
entre violín y bajo, aunque sea con retardo o anticipación de por medio); la bajada en semicorcheas del c. 31
(dejaba el ii6/5 sin 7.ª en el primer tiempo).

## Analizador y plan

- `analizar.py --plan`: **0 errores, 0 avisos**. Los avisos con licencia son los de m29 (sensible duplicada c. 4, 12,
  28, 29; armonía c. 9; apoyatura c. 32; `[plantilla de bajo]` c. 17–20, 29–32). Escritura (G1) sin cambios: todos los
  detectores en 0 salvo `[roce largo]` (32,4 %, sin umbral, los mismos compases que m29).
- Cambios medidos: melodía 38 % literal · 9 % variada · 53 % nueva (m29: 47 · 9 · 44); el tema ocupa el 59 % (m29: 65 %);
  apoyaturas y retardos en tiempo fuerte 6,7 % (m29: 2,3 %); compases nuevos entre el 60 y el 80 % de la obra, 57 %
  (umbral 61 %; m29: 43 %); correlación de tensión con el plan 0,89 (m29: 0,85).
- `validar_plan.py`: 0 errores, 1 aviso (el de m29: clímax al 62 %).
- Plan: `narrativa`, `linea_fondo`, y en a3 `funcion`, `textura` (la 7.ª en el halo del c. 31), `dinamica`, `cambia`
  y el `duo` del bajo. La armonía del plan no cambia (63 de 64 acordes coinciden, como en m29).

## Licencias y fricciones

- **Licencia nueva, c. 25: `rep.regreso-literal`.** El canon pide ≥ 1 regreso literal de ≥ 8 c. y ≥ 50 % de los
  regresos del tema literales. En m30 a″ deja de serlo a propósito. La cifra sigue cumplida por a′ (c. 9–16, literal de
  8 c.): 1 de 2 regresos literal, justo el 50 %. El analizador no da aviso.
- **Fricción con `rep.regreso-literal`.** La regla nace de que la melodía se reconozca; G1 lee la literalidad triple
  como falta de elaboración. Si m30 gana a m29, la cifra debería distinguir la repetición inmediata (a′, que puede ser
  literal) del regreso tras la B (que en lo lento romántico se transforma en el sitio conocido, ≤ 60 %).
- **Fricción con P5.** P5 dice «melodía literal, bajo nuevo»; m30 mantiene el bajo nuevo y además transforma la melodía:
  dos capas cambian a la vez, contra el lema «identidad reconocible, capas que cambian debajo». La cabeza literal (c.
  25–26) y la cadencia evitada guardan la identidad.
- **Riesgo de pastiche** (`rep.regreso`: nunca «por variar»). Los cambios van en sitios fijos con función: el adorno en
  la nota más larga del tema, la meta más alta en la continuación (donde a tiene su cima) y la apoyatura, que lleva la
  línea de fondo hacia el final. No se toca la cabeza, ni el ritmo de la célula, ni la armonía.
- Se mantienen las licencias y fricciones de m29 (`notas.md` de m29): `rep.inmediata` en a′, sensible duplicada,
  `[plantilla de bajo]` por P4 + P5, P2 frente a `mel.contracanto`, y el clímax al 62 %.

Salida: `salida/examen-m30-lento-violin/` (PDF, PNG, MIDI, eventos).
