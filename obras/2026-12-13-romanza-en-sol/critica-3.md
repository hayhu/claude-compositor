# Crítica 3: Romanza en sol (v7)

_Agente `critico-musical`, ronda 3 (H8, paso 6), sin catálogo ni críticas anteriores._

## Puntuación (1–5)

| Dimensión | Nota | Comentario breve |
|---|---|---|
| Corrección | 3 | Sigue la armonía del plan (70 de 73 acordes). Pero en c. 4 el acompañamiento pasa por encima del tema, en c. 8–9 lo dobla al unísono, en c. 15 la 7.ª va doblada y el 6/4 de c. 10 no tiene su 4.ª |
| Coherencia formal | 3 | A–A'–B–A''–coda, proporcionada. El tema vuelve tres veces sobre el mismo bajo y la misma armonía |
| Memorabilidad del tema | 4 | Tema pentatónico cantable, frase de 4 + 5 que respira, el fa natural de c. 9 como color propio |
| Arco y clímax | 3 | Una sola cima clara (Fa6 *ff*, c. 26), pero preparada en solo dos compases. A2 se queda en *mp* |
| Sorpresa | 3 | El hilo del fa natural y la ♭9 de c. 19. Falta la sorpresa que declara el plan |
| Idiomatismo | 3 | El violín, bien. El piano es mecánico: las mismas corcheas en A1 y B, octavas de Si♭0/Do1 |
| Originalidad | 3 | Recursos del estilo bien elegidos. El gesto «la misma melodía, otra armonía» no está en las notas |
| Adecuación al estilo | 3 | El color dvořákiano está, pero de libro. Las tres A son casi diatónicas |
| **Media** | **3,1** | No llega al umbral |

**Qué conservar:**
- El tema pentatónico y su frase de 4 + 5.
- El hilo del fa natural, que va de c. 9 a la cima en Fa mayor y al ♭VII de la coda.
- B sale del tema, sin material de más.
- La transición de c. 19 y la retransición de c. 28–29.
- El *sul G* y el cierre plagal.

## Las 3 mejoras y los errores objetivos (resumen)

1. **Reharmonizar el regreso (A3) sin tocar la melodía:**
   - iiø7 en c. 33;
   - V42/IV y IV6 en c. 34–35 (bajo sol–fa–mi);
   - V65/V con el bajo do–do♯–re en c. 36 y en c. 18;
   - iv en c. 43.
2. **El piano bajo el violín en A1** (acordes a contratiempo por debajo de la nota del violín). En B, otra figura y el bajo una octava más arriba.
3. **La curva:**
   - *cresc.* en A2;
   - B en *p* súbito, con una primera ola y después *cresc.*;
   - arpegios en c. 24–25, antes de la cima;
   - apoyatura en la cima (Sol6–Fa6).

**Errores objetivos:**
- El cruce y los unísonos con el violín en c. 3, 4, 8 y 9.
- El 6/4 sin 4.ª en c. 10.
- La 7.ª doblada en c. 15.
- La sensible triplicada en c. 28.
- Los saltos de 7.ª mayor en c. 37→38 y c. 42→43.
- Sin dinámicas en c. 12–19.
- El plan describe cosas que no están en las notas.

## Respuesta del compositor (v8)

**Errores objetivos: comprobados y corregidos todos.**
- A1: acordes a contratiempo por debajo del violín, sin cruces ni unísonos. El 6/4 lleva su 4.ª (Sol3 → Fa♯3).
- c. 15: la 7.ª ya no va doblada; la m.i. toca Re–Fa♯.
- c. 28: la m.i. deja de tocar el fa♯.
- c. 37: el violín sube a La4 para resolver por grado en el Si4 de c. 38.
- c. 42: el violín va una octava más arriba (La5–Sol5–Fa5 → Mi5).
- Dinámicas de A2: *cresc.* en c. 16 y *mf* en c. 19.
- El plan reescrito (narrativa, funciones, texturas, dinámicas): ahora dice lo que suena.

**Mejora 1: aceptada en parte.**
- Se aceptan:
  - el bajo cromático do–do♯–re (V65/V) en c. 18 y en c. 36;
  - el V42/IV con el bajo sol–fa–mi y el IV6 en c. 34–35.
- Las dos son inversiones y bajo funcional: es lo que los jueces del falsificador echaban de menos («bajo en blancas de raíz») y lo que mide `huella.py` (21 % de acordes invertidos frente a ~43 % en Dvořák).
- **Se rechazan el iiø7 de c. 33 y el iv de c. 43.** Serían el tercer y el cuarto color en 8 compases, y el catálogo es lo que más delata (`autenticidad.md`, rondas 4 y 6).

**Mejora 2: aceptada.**
- A1, con acordes a contratiempo.
- B, con la m.d. en síncopa y el bajo una octava más arriba (fuera el Si♭0, que el transporte del falsificador bajaba por debajo del La0).

**Mejora 3: aceptada salvo la apoyatura de la cima.**
- *cresc.* en A2; *p* súbito, *mp* y *cresc.* en B; arpegios de la m.i. desde c. 24.
- **Sin apoyatura Sol6–Fa6**: la apoyatura en la cima es una receta que los jueces ya señalaron (v4, «♭9 de clímax»). La cima modal sin sensible se queda como está.

**Medidas de la v8:**
- analizador: 0 errores y 0 avisos; correlación de la curva 0,98;
- distancia de estilo: 0,04;
- no-copia: limpio frente a los 6 Dvořák del corpus.

**Lo que sigue abierto (huella del método).** Las tres imitaciones comparten tres desviaciones frente a su propio estilo:
- demasiadas terceras en la melodía;
- poca recurrencia de células de 4 notas (Romanza 12 %, Dvořák 55 %);
- pocos acordes invertidos.

Para corregirlas hay que reescribir las melodías, no retocar. Queda para la próxima obra, con la regla «línea primero» y la comprobación de `huella.py` en la skill.

Copia de la v7: `romanza-en-sol-v7.ly`, `plan-v7.toml`.
