# Notas · «Mar en calma», romanza para violín y piano (examen, lento-violin, m31b)

Mi♭ mayor, 4/4, ♩ = 66, 34 c. Forma a (1–8) · a′ (9–16) · b (17–24) · a″ (25–34).

**m31b es un experimento factorial** (`docs/investigacion/que-predice-g1.md` §7). m31 cambió dos cosas respecto a m29:
la melodía de a′ y a″ (cabeza literal y continuación recompuesta, con ecos) y el piano (la figura y el bajo de a,
sostenidos). m31b lleva **la melodía de m31 y el piano de m29**. Juzgada frente a m29, m30 y m31, separa las dos
mitades. a, b y la coda son iguales en las tres versiones. No hay rondas de G1 y no hay audio (`build.py --sin-audio`).

## De dónde viene cada capa

**Violín:** el de m31 en los 34 compases, nota por nota, con sus dinámicas.

**a (c. 1–8) y b (c. 17–24):** iguales en m29, m31 y m31b.

**a′ (c. 9–16).** El piano de m29: tresillos en la m.i. y contracanto de la m.d. en el registro de alto.

| c. | Armonía (la de m31) | m.d. | m.i. | Ajuste |
|---|---|---|---|---|
| 9 | I vi | = m29 c. 9 | = m29 c. 9, salvo el último tresillo | Sol3–Do3–Sol2 por Mi♭3–Do3–Sol2: las 5.as de pulso a pulso Sol4/Do2 → Si♭4/Mi♭3 con el violín. El analizador actual las avisa también en m29. Escribir el Do2 hasta la barra daba `[tocabilidad piano]` |
| 10 | IV ii6 | = m29 c. 10 | = m29 c. 10 | — |
| 11 | V7 | = m29 c. 11 | = m29 c. 11 | — (la 7.ª, La♭5, la pone el violín) |
| 12 | I vi | el contracanto de m29 c. 9: Si♭3 (negra con puntillo), Do4, Mi♭4 | = m29 c. 9 | m29 tenía aquí V65–I. La melodía de m31 pide I–vi, que es la armonía de m29 c. 9, y se toma ese piano. La m.d. cambia una nota: el Re4 del t. 3 chocaba en 9.ª menor con el Mi♭5 del violín, y pasa a ser Do4 ligado |
| 13 | IV ii6 | = m29 c. 10 | = m29 c. 10 | m29 tenía aquí vi–V. Es la armonía de m29 c. 10 y se toma su piano |
| 14 | V7/V | díadas Do4–Fa4 · Do4–Mi♭4, como las de m29 c. 13 (cuando el violín se mueve, la m.d. se queda en díadas) | los tresillos de m29 sobre Fa2 (Do3–Fa3–La3) | Armonía nueva de m31; la figura y el registro son de m29 |
| 15 | Cad64 V7 | Mi♭4 (negra con puntillo), Fa4, Re4: el ritmo del contracanto de m29 y el 4–3 del 6/4 | tresillos de m29 sobre Si♭1 (6/4, y V sin 7.ª) | Armonía nueva de m31. La m.i. no lleva el La♭: la 7.ª la canta el violín y no se dobla |
| 16 | I (CAI) | = m29 c. 16 | = m29 c. 16 | — |

**a″ (c. 25–34).** El piano de m29: el bajo nuevo de P5 en blancas con su 5.ª o 6.ª, el tenor en negras y el halo
de notas tenidas. Los c. 25–28 tienen la misma melodía en m29 y en m31, así que el piano de m29 encaja sin tocar nada.
En los c. 29–31, la melodía nueva cabe sobre la armonía de m29 con dos retoques.

| c. | Armonía | m.d. | m.i. | Ajuste |
|---|---|---|---|---|
| 25–28 | la de m29: I \| ii7 ii65 \| V7 \| V65 I | = m29 | = m29 | — |
| 29 | **I V65** (m29: vi6 V6) | = m29, sin el La♭3 del t. 4 (Si♭3 blanca) | = m29 (Mi♭3–Re3) | Con el Si♭5 del violín, el vi6 de m29 suena como I. El La♭3 de la m.d. era la 7.ª y subía a Do4 (aviso `[séptima]`). Ahora la 7.ª la canta solo el violín. La sensible duplicada (Re3 del bajo, Re5 del violín) tiene licencia, la misma que en m29 |
| 30 | IV6 I64 (la de m29) | = m29 | = m29 | — (m31 ponía aquí IV iv I6, sobre otro bajo) |
| 31 | **ii6 V7** (m29: ii65 ii°65 V V7) | = m29, sin el Do♭4 del tenor (Do4 blanca, Si♭3 blanca) | = m29 | El Do♭4 sonaba contra el Do5 tenido del violín, una 8.ª aumentada. Sin el Mi♭, el acorde es ii6 (aviso `[armonía]`) |
| 32 | I6 % % iv | = m29, sin el Do♭4 del halo en el t. 4 | = m29 | Es la corrección de m31: con el Do♭4 salía el aviso `[apoyatura]` contra el Si♭4 del violín. El Do♭ lo canta solo el violín |
| 33–34 | ii°65 V7 \| I | = m29 | = m29 | — |

**Pedal y dinámicas.** El pedal sigue la armonía de m31b, como en m29: se cambia cada blanca, o cada redonda donde el
acorde dura el compás. Las dinámicas son las de m31, porque acompañan la línea del violín.

## Plan

- **a′:** la armonía es la de m31. Se reescriben la textura y lo que cambia: el bajo de a con la textura de a′ de
  m29.
- **a″:** la armonía es la de m29, con el c. 29 (I V65) y el c. 31 (ii6 V7). La textura y el bajo son los de m29 (P5,
  `grave = mib2`, `tipo = grados`).
- **Licencias quitadas:** c. 9 (`repetición rearmonizada`) y c. 25 (`regreso`). Eran las de «el piano no cambia», que
  m31b ya no hace.
- **Licencias que siguen:** c. 25 (`regreso literal`, por la melodía de m31), c. 4 y 28 (`sensible duplicada`) y
  c. 17–32 (`plantilla de bajo`).
- **Licencias nuevas:**
  - c. 29, `duplicación sensible`: la misma que tenía m29;
  - c. 21, `clímax`: heredado de b sin cambios, y el analizador actual lo da también en m31. Toma por cima el Mi♭5 de
    la m.d. en corcheas; la cima real es el Do6 del violín.

## Analizador y validador

- `analizar.py --plan`: **0 errores y 0 avisos**. 5 avisos quedan cubiertos por licencias, cada una con su `aviso`.
- La armonía coincide con el plan en 59 de 59 acordes. La correlación con la curva de tensión es 0,79 (m29: 0,85;
  m31: 0,91).
- Voz interior del piano: 42 %, como en m29 (m31: 38 %).
- Figura del piano: cambia, de media, cada 1,6 c. (m29: 1,7; m31: 6,8).
- `validar_plan.py`: 0 errores. Queda 1 aviso orientativo heredado: el clímax está al 62 %.
- Compilado con `build.py --png --sin-audio`. He revisado los dos PNG.
- Con el analizador actual, m29 da 4 avisos, que no tenía cuando se escribió. m31 da 1, el `[clímax]` del c. 21.

## Repetición frente a los maestros (informe del analizador)

| Medida | m29 | m31 | **m31b** | Maestros lentos P50 |
|---|---:|---:|---:|---:|
| Eco corto | 3 % | 16 % | **16 %** | 11 % |
| Ritmos distintos por 8 c. | 6,28 | 5,53 | **5,53** | 5,05 |
| 2.ª frase: melodía literal | 100 % | 38 % | **38 %** | 0 % |
| … literal en sus c. 1–4 · c. 5–8 | 100 · 100 % | 50 · 25 % | **50 · 25 %** | 0 · 0 % |
| … patrón del acompañamiento igual | 0 % | 100 % | **0 %** | 38 % |
| Regreso (8 c.): melodía literal | 88 % | 50 % | **50 %** | 56 % |
| … literal en los c. 1–4 · c. 5–8 | 100 · 75 % | 100 · 0 % | **100 · 0 %** | 75 · 38 % |
| … patrón del acompañamiento igual | 0 % | 88 % | **0 %** | 69 % |
| Tramos que vuelven: bajo igual · patrón igual | 0 · 0 % | 100 · 100 % | **0 · 0 %** | 65 · 81 % |
| … capas que cambian (de 5) | 3,00 | 0,00 | **3,00** | 1,50 |
| Repetición inmediata: melodía literal · patrón igual | 100 · 0 % | 38 · 100 % | **38 · 0 %** | 47 · 63 % |
| Melodía: literal · variada · nueva | 47 · 9 · 44 % | 21 · 24 · 56 % | **21 · 24 · 56 %** | — |

El diseño factorial queda limpio:
- todas las medidas de la melodía son las de m31;
- todas las del acompañamiento, el bajo y las capas son las de m29.

## Fricciones

1. **El piano de m29 en a″ no es solo textura: es otro bajo y otra armonía (P5).**
   - Poner el piano de m29 trae también el bajo nuevo que sube y baja por grados.
   - La melodía de m31 cabe encima (c. 29–31) con dos retoques.
   - El bajo de m29 baja Mi♭3–Re3–Do3–Si♭2–La♭2 mientras la melodía nueva también baja. Van en paralelo, 10.as y
     6.as; en m29 iban en contrario.
2. **a′ queda «melodía variada y algo nuevo debajo».** Es la configuración más frecuente en los maestros: el 57 % de
   sus repeticiones inmediatas. Pero el patrón del acompañamiento, igual en el 0 % de los compases, está en el P3.
3. **Los c. 12–13 de m31b son el piano de m29 c. 9–10.** Dentro de a′ se repite, por tanto, la pareja de compases
   del piano. Es lo que pide «la armonía de m31 con la figuración de m29»: m29 ya tenía escrita esa armonía con esa
   figura.
