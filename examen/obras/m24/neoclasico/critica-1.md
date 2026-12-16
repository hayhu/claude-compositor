# Crítica 1 — Gavota (examen m24, `neoclasico`), agente `critico-musical`, ronda 1

Material: `neoclasico.ly` (V1, guardada en `candidatos/neo-v1.ly`), `plan.toml` (`candidatos/plan-v1.toml`), partitura en
texto, informe del analizador y evaluador. (El crítico leyó un `informe-analisis.md` que una compilación concurrente
había dejado en «Compila: NO»; se repitió: 0 errores, 5 avisos globales.)

## Resumen de la crítica
- ¿Maestro?: no (confianza 4), lado del compositor menor: superficie sin nada más corto que la negra; la gavota es un
  período que suena 3 veces y todo está en Re; el bajo de la primera exposición dobla el esqueleto del tema a 2 8.as.
- Notas: corrección 3, coherencia 3, memorabilidad 3, arco y clímax 3, sorpresa 3, idiomatismo 3, originalidad 3,
  estilo 3. **Media 3,0** (umbral 3,5: no pasa).
- Mejoras: (1) c. 9–16, hacer de la repetición escrita la segunda parte de la gavota, hacia la dominante; (2) una célula
  de corcheas antes de las cadencias (c. 7, 15, 33) y la cima del c. 32 ganada por grados y sostenida, con el bajo en
  negras; (3) c. 21–24, el bordón en una sola capa y una segunda línea que se mueva.
- Conservar: la cadencia torcida del c. 15; la vuelta con bajo nuevo y el iv7 bajo el Si♭ (c. 29); el bajo en negras y
  el tenor de c. 9–14; la musette c. 17–20; las terrazas y la cima guardada.
- Errores objetivos: 8.as Re/Fa♯/Sol entre las voces extremas (c. 1–2, 5–6); salto de 7.ª La3→Si♭2 (c. 2→3); La4 en 4.ª
  sobre Mi (c. 3 y 11, t. 3); 7.ª de V/V duplicada (c. 11); tenor Si4→Fa4 (c. 10→11); Mi♭7 sin Si♭ y el mf que el plan
  pedía (c. 15); doble bordón (c. 21–24).

## Respuesta del compositor
- **Errores objetivos: corregidos todos** antes de la revisión (son errores, no gusto; versión `candidatos/neo-v1c.ly`):
  bajo Re tenido y Si–La–Si♭ por grados (c. 1–3, 5–6: sin 8.as con el canto y sin el salto de 7.ª); La7/Mi en el t. 3 del
  c. 3 (m.d. Do♯–Sol) y Do♯ en el tenor del c. 11; la 7.ª de V/V solo en el violín (tenor Fa–Re–Do♯–Si); tenor Si–Do♯–
  Re–Sol (c. 10); Mi♭7 completo (m.d. Sol–Si♭, c. 15); el plan dice p en la cadencia torcida (era una errata del plan).
  El doble bordón lo ataca la mejora 3.
- **Mejora 1: rechazada.** El encargo fija la forma: «Gavota (16, repetición escrita con un cambio)». Llevar c. 9–16 a
  la dominante cambia la forma del encargo, que el examen no deja tocar. Lo que sí se aprovecha está ya: el cambio
  colocado de la repetición está en las capas y en la cadencia.
- **Mejora 2: aceptada** (c. 7, 15, 31–33): la célula Fa♯–Mi en corcheas en las tres cadencias; c. 32 sube por grados
  Sol5–La5–Si5–Do♯6 a Re6 en blanca, f; c. 31–32, el bajo en negras (Re–Do♯–Si–Fa♯ | Mi–La–Si: la cima cae en el vi).
- **Mejora 3: aceptada** (c. 21–24): el bordón queda solo en el violín (blancas portato, cuerdas al aire) y la m.i. hace
  una línea por grados (Re–Do–Si–La | Sol–La–Si–Do♯ | Re).

## Compuerta de revisión R1 (elegir-versiones.md §5)
Diff: 9 de 34 compases (c. 7, 15, 21–24, 31–33), dos defectos con nombre (la superficie y la cima; el doble bordón).
Kit `candidatos/kit-compuerta-r1/` (clave en `clave.json`), obras enteras en texto, registro
`examen-m24/neoclasico/compuerta-r1/*`, nivel `pasaje`, ids `examen-neoclasico@m24v1c` / `@m24r1`.

| Juicio | Orden | Gana | Conf. | Qué la decide |
|---|---|---|---|---|
| p01/o1 | V/N | **N** | 4 | la cima del c. 32 ganada por grados; el bajo de la musette repetida es línea |
| p01/o2 | N/V | **N** | 4 | la cima por grados; el bajo con meta bajo el bordón del violín |
| p01b (jueces nuevos) | N/V | **N** | 4 | el clímax ganado y sostenido; la musette con bajo-línea |

**N gana 3 de 3**, y los rasgos que deciden nombran los defectos atacados: **se acepta R1**.
Control de lesiones (toca la cima): N frente a N sin la cima (`degradar.py --tipo sin-cima`): el juez prefiere N
(conf. 3; «el violín se mantiene como la voz de arriba y gana una cima nueva por grados»). La revisión hace lo que decía.
Analizador: de 4 avisos a 2 (desaparecen [línea larga] y [piano socio]; [ritmo] baja del 59 % al 38 %); 0 errores.
Evaluador: −2,19 → −2,48 (dentro de la banda, P10 −2,9; empate en la práctica).
