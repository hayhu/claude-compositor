# Crítica 2: Tarantela en mi menor (última ronda)

## Resumen de la crítica (critico-musical, ronda 2, desde cero)

Media **3,5**: cumple por lo justo. Corrección 4 · Forma 4 · Tema 3 · Clímax 4 · Sorpresa 3 ·
Idiomatismo 4 · Originalidad 3 · Estilo 3.

**Conservar**:
- el clímax: la alemana sobre el pedal de Do, la hemiolia en blancas, el Si6 y la bajada a la reexposición;
- el ♭VI del c. 49 y su eco en el c. 55;
- la secuencia de los c. 17–19;
- el canon de D1;
- T2r en pizz.;
- el Adagio y el silencio general del c. 151;
- el final.

**Errores objetivos**:
- 8.as en el c. 131 (6.as del violín contra la m.d.) y en los c. 134–135;
- sensible duplicada en el c. 110;
- La♮ de la bordadura contra el La♯ del viio7/V en los c. 11 y 115;
- Si4 sobre el iv6 del c. 138, una 9.ª sin preparar de 4,5 s;
- 3.ª disminuida Do→La♯ en el bajo de los c. 95–96;
- 3.as y 2.as cerradas en el grave de la m.i. en los c. 141–142;
- el tema de la m.d. se oye poco en los c. 109–116.

**Mejoras**:
1. balanceo de tarantela en el tema 1: largo–corto y saltos (c. 6, 8, 14, 16, 110, 112, 142 y 144);
2. perfil del tema 2 derivado de la cabeza del tema 1, consonante, con negra–corchea y en la cuerda Sol (c. 35–37, 42–44, 121–123 y 128–129);
3. la cima sube poco: la 1.ª oleada y los c. 98–101 una 8.ª abajo, para que el c. 102 entre con un salto.

Además, comprobar que el c. 152 no suena a cadencia rota.

## Respuesta, punto por punto

Antes de cambiar nada comprobé cada punto en `partitura_texto.py`.

### Errores objetivos

| Punto | ¿Real? | Qué hice |
|---|---|---|
| c. 131: 8.as Sol♯5→Si5 / Sol♯4→Si4 | Sí. | Apliqué primero las 10.as propuestas (Mi4→Sol♯4), pero hacían 8.as con la voz *superior* del violín (Mi6→Sol♯6); el analizador las marcó. La m.d. queda en Mi4 tenido (5.ª del Cad64): el canto pasa al violín, en 6.as. |
| c. 134–135: el violín a la 8.ª de la m.d. | Sí: Fa♯5/Fa♯4 → Mi5/Mi4. | m.d. [La4 Si4] → [Sol♯4 Si4], como propone. El La (7.ª del V43) baja a Sol♯. |
| c. 110: sensible duplicada | Sí: Re♯6 en el violín y Re♯ en el bajo. | La última nota del violín es Fa♯6. |
| c. 11 y c. 115: La♮ contra La♯ | Sí, es una falsa relación. | c. 11: el violín arpegia el viio7/V hacia abajo (Sol–Mi–Do♯) y ataca el La♯ al final, como bordadura del Si. c. 115: la m.d. (el tema) hace lo mismo y el violín va Mi6–Sol6–Mi6–Re♯6–Fa♯6–Si5, sin La. La primera versión del violín hacía tres 8.as con la m.d. y la cambié. |
| c. 138: 9.ª sin preparar | Sí: 4,5 s de Si sobre La–Do–Mi. | Violín Do5 ligado al c. 139 (9.ª del V, ya preparada), que resuelve en Si4 con el calderón (c. 140). La célula queda aumentada y liquidada (Do–Si). |
| c. 95–96: 3.ª disminuida en el bajo | Sí: Do→La♯. | c. 95: el bajo pasa por La en la segunda parte (iv6 → iv). Queda Do–La–La♯–Si. |
| c. 141–142: 3.as y 2.as cerradas en el grave | Sí: Sol2–Si2 y La2–Si2 en f. | Las abrí a 6.as: Si2–Sol3 y La2–Fa♯3. |
| c. 109–116: el tema se oye poco | Sí. | La m.d. dobla el tema a la 8.ª baja en todas sus notas, no solo en la primera de cada compás. El violín va en p hasta el c. 113 y en mf desde ahí; el piano sigue en f. |

### Mejora 1, balanceo de tarantela: aplicada

- **c. 6 y 14**: La5 negra · Si5 corchea · La5 negra · Fa♯5 corchea.
- **c. 8**: Mi5 negra · Si4 corchea · Mi5 negra · Sol5 corchea.
- **c. 16**: Mi4 · Si4 · Mi5 · Sol5, con el mismo ritmo.
- **c. 110 y 112** (el tema en la m.d., en octavas): el mismo ritmo y los mismos saltos.
- **c. 142 y 144** (stretta): La4–Si4–La4–Fa♯4 y Mi5–Si4–Mi5–Sol5.
- La bordadura en corcheas sigue en los c. 9–11 y 17–19 como respuesta.

### Mejora 2, perfil del tema 2: aplicada

- **c. 35**: Si4 negra · Do5 corchea · Si4 negra · La4 corchea, «dolce, sul G».
- **c. 36**: Si4 negra con puntillo (9–8 sobre el V43) → La4.
- **c. 37**: Sol4 · Si4 · Re5 · Mi5, que anticipa el Mi5 del c. 38.
- **c. 42–44**: lo mismo una 8.ª arriba. La m.d. sigue contestando con su imitación (Re5 ligado → Do5, c. 43–45).
- **T2r**: el canto del piano sigue el mismo perfil, en mi mayor.
  - c. 121: Sol♯4–La4–Sol♯4–Fa♯4.
  - c. 122: Sol♯4 → Fa♯4.
  - c. 123: Mi4–Sol♯4–Si4–Do♯5.
  - c. 128: Mi5–Sol♯5–Si5–Do♯6.
- El antecedente (Sol4–Mi5) se puede tocar entero en la cuerda Sol, de la 1.ª a la 6.ª posición. El consecuente (c. 42–54) queda en las cuerdas La y Mi, porque llega a Mi6.

### Mejora 3, la cima: aplicada

- **c. 80–85**: la 1.ª oleada baja una 8.ª (Do5–Sol5) y va en p; la 2.ª (c. 86–91) queda donde estaba.
- **c. 98–101**: el violín baja una 8.ª:
  - c. 98: [Mi4 Do5] [Sol4 Mi5];
  - c. 99: Do5 Re5 Mi5 Sol5 Fa5 Mi5;
  - c. 100: [Do5 La5];
  - c. 101: La5 Mi5 Do5 Mi5 Fa5 Sol5.
- **La m.d. en los c. 98–101**: sube por encima del violín, en corcheas: c. 98 Mi6–Do6–Sol5, c. 100 Mi5–Do6–Mi6. En los c. 99 y 101 la dejé donde estaba (Mi5–Do6, La4–Do6), porque una 8.ª más la llevaba a Do7.
  - En el c. 101 cambié el final de la m.d. para evitar unas 5.as con el violín.
  - En el c. 98 cambié el orden de la m.d. para evitar unas 5.as con el bajo.
- **Resultado**: el c. 102 entra con el salto Sol5 → Mi6 y el compás más tenso medido sigue siendo el 104.

### El c. 152

- No es una cadencia rota: el V7 del c. 151 se corta tras la primera parte y, después del silencio general, entra la tónica (i6) en p.
- Lo que oye el oyente es una resolución aplazada, no un acorde que sustituye a la tónica.
- No hace falta cambiar nada más.

### Conservado

- No toqué el clímax de los c. 102–108. Por debajo de él solo cambié el registro de los c. 98–101, como pedía la mejora 3.
- Tampoco toqué el ♭VI (c. 49), el eco del c. 55, la secuencia de los c. 17–19, el canon de D1, el pizzicato de T2r, el silencio del c. 151 ni el final.

## Resultado

- `analizar.py --plan`: **0 errores y 0 avisos**. Hay 5 avisos cubiertos por licencias (c. 62–63, 102–104, 169–170).
- La armonía coincide con el plan en 183 de 184 acordes. La tensión se correlaciona 0,90 con el plan y el compás más tenso es el 104.
- `validar_plan.py`: 0 errores y 0 avisos. El plan está actualizado: tema 2, D3, T1r y Adagio.
- `build.py --png` y `partitura_texto.py`: hechos. Dura **2:37** (157–158 s en el MP3 interpretado) y el PDF tiene 8 páginas.
