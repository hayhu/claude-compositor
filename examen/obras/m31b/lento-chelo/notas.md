# Notas · Nocturno en re menor (examen, lento-chelo, m31b)

Re menor, 6/8, ♩. = 50, 44 c.

**m31b es un experimento factorial** (`docs/investigacion/que-predice-g1.md` §7). m31 cambió dos cosas respecto a m29:
- la melodía del consecuente y del regreso: cabeza literal, continuación recompuesta y ecos;
- el piano: la figura y el bajo de A, sostenidos.

m31b lleva **la melodía de m31 y el piano de m29**. Juzgada frente a m29, m30 y m31, separa las dos mitades.

Intro, A1 (salvo la melodía del c. 7), B, la retransición, el clímax (c. 36–40) y la coda son iguales en las tres
versiones. No hay rondas de G1 y no hay audio (`build.py --sin-audio`).

## De dónde viene cada capa

**Violonchelo:** el de m31 en los 44 compases. Difiere de m29 en cuatro sitios:
- el c. 7: el eco de puntillo;
- el c. 16: el eco de la cima;
- los c. 33–35: la cabeza en iv y el giro secuenciado.

**A2 (c. 11–18).** El piano de m29: un tenor sincopado de la m.i. que se mueve por grados sobre el bajo, y la m.d. que
pasa a voz interior. La cabeza (c. 11–14) es literal en m29 y en m31, así que el piano de m29 encaja sin cambiar
alturas.

| c. | m.d. | m.i. | Ajuste |
|---|---|---|---|
| 11–15 | = m29 | = m29 (tenor), con el bajo escrito como corchea que sostiene el pedal | En m29 el bajo era una blanca con puntillo bajo el tenor. Con las notas mantenidas, la abertura pasaba de la 9.ª: el aviso `[tocabilidad piano]` de m29 en los c. 11–15. Es una licencia que el analizador no admite. Con el pedal de cada compás, suena igual |
| 16 | = m29 (Sol5–La5–Sol5–Fa5 sobre Re5) | = m29 | Sin cambios. Con el eco nuevo del violonchelo (Sol–La–Si♭) no salta ninguna paralela |
| 17–18 | = m29 = m31 | = m29 = m31 | — |

**El regreso (c. 31–40).** El piano de m29 (P5): el tema entra sobre el pedal de dominante, el bajo sube por grados
y la m.d. va por encima del violonchelo, en dos voces. La armonía de m29 cabe bajo la melodía de m31 salvo en el
c. 33.

| c. | Armonía | m.d. | m.i. | Ajuste |
|---|---|---|---|---|
| 31–32 | i64 \| i64 V (m29) | = m29 | = m29 (La1 y la figura sobre el pedal) | Ninguno. La cabeza es literal en las tres versiones. m31 la había pasado a la tónica (el bajo y el piano de A), y eso pertenece al factor del piano |
| 33 | **iv64 sobre Re** (la de m31) | Sol5 \| Re5 sobre Si♭4 y silencio: las dos voces y el ritmo de m29 c. 33 | Re2–Sol2–Re3–Sol2–Re3–Sol2: la figura de m29 c. 33 (bajo, 4.ª y 8.ª alternadas), transportada | La melodía nueva (Re–Sol–Si♭, la cabeza en iv) no cabe sobre el V43 de m29 (Mi bajo y La–Do♯–Sol). Se queda la armonía de m31 con la figura y el registro de m29 |
| 34 | i6 (m29) | el ritmo de m29 (negra con puntillo y tres corcheas): Re5 \| Fa5–Mi5–Re5 sobre Fa4 | = m29 (Fa2 y la figura) | La melodía de m31 cabe: el Si♭4 ligado se hace retardo 4–3 sobre i6. Se cambian dos cosas. Abajo, Fa4 por La4: era el aviso `[apoyatura]`, porque el La4 de la m.d. sonaba con el Si♭4. Arriba, Fa–Mi–Re por Mi–Fa–Sol: eran 5.as con el violonchelo (Sol4/Re5 → La4/Mi5), y con Fa al final salían 8.as con el bajo hacia el c. 35 |
| 35 | iv V7/III (m29) | Sol5 tenido; abajo Re5 y silencio (m29: Si♭4–Re5 y Do5) | = m29 (Sol2 \| Do2 y la figura) | El violonchelo canta ahora Do5–Si♭4–La4–Si♭4. Por eso fuera el Si♭4 y el Do5 de la voz de abajo: eran unísono y 2.ª con el canto. Con Mi5, la sensible de III salía duplicada (aviso `[sensible]`) |
| 36–40 | = m29 = m31 | = m29 = m31 | = m29 = m31 | — |

**Pedal:** el de m29 en los c. 31–35. En el c. 31 lleva `\sustainOff\sustainOn`, como m31; m29 repetía el
`\sustainOn`. **Dinámicas:** son las mismas en las tres versiones.

## Plan

- **A2:** la función, la textura, lo que cambia y el dúo, con el piano de m29 y la melodía de m31.
- **Retransición:** la textura de m29 (el pedal de dominante sigue bajo el regreso hasta el c. 32).
- **A3:**
  - armonía: `i64 | i64 V | iv64 | i6 | iv V7/III | …` (la de m29 con el c. 33 de m31);
  - la textura, la sorpresa y lo que cambia;
  - el bajo de m29: `salida = la1`, `tipo = grados`, y el dúo.
- **Clímax:** la descripción, con el bajo de m31b.
- **Narrativa, cabecera y matriz de contraste**, actualizadas.
- **Licencias quitadas** (ya no aplican):
  - c. 32–33 (`séptima`, del V65 → iv64 de m31);
  - c. 34 (`armonía`, el Si♭4 sobre i);
  - c. 31 (`regreso`: «bajo la cabeza vuelven el bajo y la figura de A»).
- **Licencias que siguen:** c. 6, 7 y 14 (`armonía`, heredadas) y c. 31 (`regreso literal`, por la melodía de m31).

## Analizador y validador

- `analizar.py --plan`: **0 errores y 0 avisos**. m29 da hoy 1 aviso (`[tocabilidad piano]`, c. 11–15) y m31, 0.
- La armonía coincide con el plan en 71 de 71 acordes. La correlación con la curva de tensión es 0,76 (m29: 0,78;
  m31: 0,74).
- Voz interior del piano: 45 %, igual en las tres versiones.
- Figura del piano: cambia, de media, cada 4,4 c., como en m29 (m31: 11,0).
- `validar_plan.py`: 0 errores. Queda 1 aviso orientativo heredado: el clímax está al 84 %.
- Compilado con `build.py --png --sin-audio`. He revisado los tres PNG.

## Repetición frente a los maestros (informe del analizador)

| Medida | m29 | m31 | **m31b** | Maestros lentos P50 |
|---|---:|---:|---:|---:|
| Eco corto | 5 % | 11 % | **11 %** | 11 % |
| Ritmos distintos por 8 c. | 5,00 | 5,00 | **5,00** | 5,05 |
| 2.ª frase (c. 11–18): melodía literal | 50 % | 50 % | **50 %** | 0 % |
| … literal en sus c. 1–4 · c. 5–8 | 100 · 0 % | 100 · 0 % | **100 · 0 %** | 0 · 0 % |
| … patrón del acompañamiento igual | 0 % | 25 % | **0 %** | 38 % |
| Regreso (8 c.): melodía literal | 31 % | 12 % | **12 %** | 56 % |
| … literal en los c. 1–4 · c. 5–8 | 50 · 12 % | 25 · 0 % | **25 · 0 %** | 75 · 38 % |
| … patrón del acompañamiento igual | 19 % | 38 % | **19 %** | 69 % |
| Tramos que vuelven: melodía literal | 80 % | 29 % | **29 %** | 59 % |
| … bajo igual · patrón igual | 60 · 0 % | 43 · 29 % | **29 · 0 %** | 65 · 81 % |
| … capas que cambian (de 5) | 1,00 | 4,00 | **3,00** | 1,50 |
| Repetición inmediata: melodía literal · patrón igual | 67 · 0 % | 67 · 25 % | **67 · 0 %** | 47 · 63 % |
| Melodía: literal · variada · nueva | 25 · 39 · 36 % | 18 · 45 · 36 % | **18 · 45 · 36 %** | — |

**El diseño factorial queda limpio:**
- Todas las medidas de la melodía son las de m31.
- El patrón del acompañamiento es el de m29 en la 2.ª frase, en el regreso y en la repetición inmediata.
- Lo que no coincide con ninguna de las dos es lo que mezcla las capas en un mismo tramo:
  - «bajo igual» de los tramos que vuelven: 29 %, frente al 60 % de m29 y el 43 % de m31;
  - «capas que cambian»: 3,00, frente a 1,00 y 4,00.
- Las dos salen del c. 33: la armonía de m31 sobre el piano de m29.

**Las «2 vueltas del tema» del analizador.** El analizador cuenta dos regresos:
- la cabeza del consecuente (c. 11);
- el regreso (c. 31).

**En el violonchelo, m31 movía menos el piano que en el violín.**
- **En la 2.ª frase:** el patrón igual era del 25 % en m31, frente al 100 % del violín.
- **En el regreso:** era del 38 %, frente al 88 %.
- **La diferencia m31b − m31 es más pequeña aquí.** El factor del acompañamiento pesa menos en este encargo.

## Fricciones

1. **Qué cuenta como «piano» en los c. 31–32.**
   - La melodía es la misma en las tres versiones.
   - m31 cambió el bajo (de la dominante a la tónica) para volver al acompañamiento de A.
   - En m31b esos compases son m29 nota por nota. El regreso vuelve a entrar sobre el 6/4 de la dominante, el que
     G1 leyó en m29 como «reexposición fallida».
   - Es el factor del piano, no el de la melodía. Si G1 vuelve a castigarlo, el castigo cae del lado del piano.
2. **El c. 33 mezcla las dos mitades.**
   - La melodía nueva no cabe sobre el V43 de m29, así que va la armonía de m31 (iv64 sobre Re) con la figura de m29.
   - El bajo del regreso queda La–La–Re–Fa–Sol–Do–Fa. No es la subida Mi–Fa–Sol de m29 ni el pedal de Re de m31.
3. **El bajo de A2 en corcheas.** Es la única diferencia de notación con m29 en los c. 11–15 y no cambia el sonido,
   porque el pedal lo sostiene. Sin ella, el aviso de tocabilidad no tiene licencia posible.
