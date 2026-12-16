# Crítica 1 (F9, ronda 1): Lento cantabile en re menor

Agente `critico-musical`, independiente. Ha leído la partitura en texto con el plan, los PNG, el
`informe-analisis.md`, el `evaluador.txt` y el `plan.toml`. Lo que sigue es el resumen fiel de su
informe; las mejoras y los errores van completos.

## Veredicto

- **¿Es de un maestro?** No (confianza 3). Tira hacia la máquina en lo que más se oye:
  - la cima coronada (c. 23–25): escalera, salto de 5.ª y Re5 ff tenido;
  - el canto de B salta a la nota larga y la rellena bajando;
  - hay un recurso de manual por sección.
  Hacia el menor tira el ritmo único de la melodía. A favor: el bajo es una línea, y el regreso cambia
  el bajo de verdad.
- **Notas:**

  | Corrección | Coherencia formal | Tema | Arco y clímax | Sorpresa | Idiomatismo | Originalidad | Estilo | **Media** |
  |---|---|---|---|---|---|---|---|---|
  | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | **3,0** (no pasa) |

## Las 3 mejoras de más impacto

1. **B, c. 19–24: es corta, el canto suena a pastiche y el vc no tiene segunda línea.** B dura 6 compases
   frente a los 16 de A. Propone:
   - alargar B a 8–9 compases, quitando tiempo a la intro y a la RT;
   - que el canto del piano salga de la célula en mayor;
   - que el vc lleve una línea por grados que no doble el bajo;
   - enlazar en el c. 18.
2. **Clímax, c. 23–26: la cima, coronada y breve.** Propone:
   - c. 24: La4–Si♭4–Do5, la célula del tema que sube;
   - c. 25: Re5–Do5–Re5, la bordadura en la cima;
   - c. 26: bajar por grados hasta el Sol♯4, sin el tritono;
   - el ff, solo en el piano.
3. **El tema, c. 3–10 (y c. 11–16 y 31–36), no tiene disonancia expresiva:** 0 % de apoyaturas o retardos.
   Propone ligar la nota de la bordadura sobre la barra, en un retardo por frase:
   - 7–6 en el c. 4;
   - 4–3 en el c. 8;
   - 9–8 en el c. 36, con el bajo nuevo del regreso;
   - el piano, sin la nota de la resolución.

## Qué conservar

- El bajo cromático de A2 (c. 31–36).
- Un tipo de bajo distinto en cada sección.
- La promesa del Fa♯ (c. 1, 21, 39 y 42).
- La RT (c. 27–30).
- La cadencia rota como bisagra (c. 24–25).
- El período 8 + 8.

## Parecidos

Ninguna cita. Hay aire de familia con el siciliano o la barcarola en menor (Fauré, Mendelssohn) y con el
*topos* del lamento.

## Errores objetivos (y su comprobación en las notas)

| Compás | Error señalado | Comprobación |
|---|---|---|
| c. 8–9 | 5.as vc–bajo (La4/Re2 → Fa4/Si♭2 → Mi4/La2) | Ciertas en el pulso de corchea. Con el retardo de r1, el c. 8 cambia: Si♭4 sobre Fa2 |
| c. 9 | 8.as bajo–m.d. Si♭2/Si♭3 → La2/La3 | Ciertas, por anticipación de corchea. Leves; se quedan |
| c. 6–7, 14–15 | 8.as bajo–voz inferior de la m.d. | Ciertas (Sol3 anticipado). Leves; se quedan |
| c. 18, 38 | m.d. en unísono con el Re3 de la m.i.; tres líneas adicionales | Ciertas. Es grafía: se queda |
| c. 24→25 | 8.ª directa entre las voces externas | Cierta; la toca la mejora 2, que se rechazó |
| c. 26 | tritono Re5→Sol♯4 en el vc | Cierto. Un juez lo defendió como gesto de la 6.ª aumentada |
| c. 28–29 | la 7.ª Sol4 del vc se corta sin resolver | Cierta: el piano la resuelve una 8.ª abajo (c. 31) |
| c. 4–5 | V7 → iio6, retrogresión | Está en el plan y ya está en licencia; se queda |
| toda la obra | 0 retardos en la melodía | Cierto; lo ataca la mejora 3 |

## Respuesta del compositor

- **Mejora 3 (retardos): aceptada.** Versión `r1`: los c. 3→4, 7→8, 11→12, 15→16, 31→32 y 35→36, ligados
  (6 compases de 42). Pasó la compuerta (`eleg.compuerta-revision`) con 3 de 3, confianza 3 en los tres
  juicios y en los dos órdenes; kit `rev-r1/`. Los tres jueces nombran el defecto atacado («los retardos
  ligados frente al movimiento en bloque»). El aviso `[ritmo]` desaparece, y el analizador queda en
  0 errores y 0 avisos (las tres licencias nuevas son los retardos: c. 8, 16 y 36).
- **Mejora 2 (clímax): probada y rechazada.** Versión `r2`: c. 24–26 como propuso el crítico. J2 la
  prefirió en o1 (3). La vieja ganó en o2 y o3 (confianza 3, en órdenes distintos): «la cima de A se sostiene
  sobre una armonía que se mueve»; «B gasta la célula antes del retorno de la RT». Vuelve la v1
  (kit `rev-r2/`). No hizo falta el control de lesiones, porque la revisión no entró.
- **Mejora 1 (B más larga): no se intenta.**
  - El encargo fija 40 compases (36–44) y la B «~12». La B, con su clímax y la RT, ya mide 12 (c. 19–30).
  - Alargarla cambia la forma entera: más de un tercio del diff, así que sería obra nueva (§5.1).
  - El canto de B y el contracanto del vc vienen del candidato elegido por el panel.
  - Lo que señala queda anotado como límite de esta versión.
