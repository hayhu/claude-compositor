# Validación de H5: comprobaciones musicales

Criterio del hito: **los informes coinciden con un análisis manual en 2 piezas.**

Análisis manual de referencia:
- **Elegía (línea base lb01)**: la crítica de calibración de H4 (`docs/calibracion-h4/critica-lb01.md`),
  con dos errores comprobados a mano. Como la pieza no tiene plan, su armonía se dedujo de
  las notas en `herramientas/pruebas/lb01-plan.toml`.
- **«Primera luz» (obra 1)**: las dos críticas de F9 y la de calibración de H4.

## Elegía (lb01)

| Error del análisis manual | H5 |
|---|---|
| Unísonos y 8.as vc–bajo: c. 4→5, 9→10, 16→17, 30→31 | ✓ los cuatro |
| Sensible duplicada: c. 6 y c. 27 | ✓ los dos |
| La sensible Do♯5 baja a La4 (c. 6→7) | ✓ |
| Apoyaturas del vc contra su resolución: c. 11, tiempos 1 y 3 | ✓ las dos |
| La 7.ª del bajo sube: c. 29→30 (Sol2→La2) | ✓ |
| Monotonía rítmica: el mismo molde en casi toda la obra | ✓ (3 ritmos cubren el 66 %) |
| Falsas relaciones (c. 3, 19) | ✗ no se comprueba |
| 5.ª directa entre los extremos del piano (c. 10→11) | ✗ no se comprueba |
| *pp* sobre notas ligadas (c. 32) | ✗ no se comprueba |

Además, H5 encuentra:
- **Octavas:** violonchelo y voz superior del piano (c. 2→3, 13→14, 21, 28→29) y entre los extremos del piano (c. 16→17, 29→30).
- **Acordes sin 3.ª:** V7 en c. 15 y iv7 en c. 21.
- **Sensible:** baja en el retroceso V→iv (c. 20→21).
- **Correlación de la tensión:** 0,99, con el compás más tenso medido en el c. 18 (clímax c. 17).

## «Primera luz» (obra 1)

| Error del análisis manual | H5 |
|---|---|
| La sensible La♯5 baja a Sol5 (c. 30→31) | ✓ |
| La 7.ª Mi5 sube a Fa♯5 (c. 63→64) | ✓ |
| Sensible duplicada (c. 42 y c. 54) | ✓ las dos |
| La sensible del vc baja (c. 42→43) y Si♭ de la 7.ª disminuida que sube | ✓ las dos |
| La sensible del vc va a un silencio (c. 54→55) | ✓ |
| Apoyatura Si4 del vc con su resolución La2 en la m.i. (c. 15) | ✓ |
| Ritmo blanca + negra repetido (~25–34 compases) | ✓ (29 compases, el 41 %) |
| c. 44: CAP:I sin la 5.ª | ✗ a propósito: la 5.ª se puede omitir |
| c. 20 y 48: 7.ª del V65 y su nota de resolución a la vez | ✗ no se comprueba (solo apoyaturas) |
| c. 62→63: la 4.ª del Cad64 sube | ✗ el Cad64 no se comprueba |

Además, H5 encuentra errores reales que no vio ningún crítico:
- **8.as** entre los extremos del piano, Sol–Fa♯–Sol (c. 31–33).
- **5.as violonchelo–bajo** en la secuencia (c. 36→37 y 38→39).
- **La sensible La♯5 no sube** en el c. 10→11. La introdujo la corrección de la ronda 2 de F9.
- **Más sensibles duplicadas:** c. 14, 32 y 48.

**Curva de tensión.** La correlación con el plan es 0,83. El compás más tenso medido es el
c. 40, a 4 compases del clímax planificado (c. 44), dentro de la tolerancia. Coincide con el
crítico, que señaló que el piano se adelgaza en la cima.

**El plan se ajustó, no la música.** En las dos hemiolias (c. 17 y c. 63) el plan decía `V7`
para todo el compás. Ahora dice `% V7 %` (Cad64 en el 1.er tiempo y V7 en el 2.º y el 3.º),
que es lo que está escrito. Ver `armonia.md` §8.

## Conclusión

- **Coincidencia.** H5 detecta todos los errores de conducción y de armonía del análisis
  manual que entran en lo que comprueba: 10 de 10 en lb01 y 9 de 9 en «Primera luz». Los que
  no detecta son de tipos que todavía no mide, y quedan para la lectura en F8.
- **Errores nuevos.** Añade varios errores reales que los críticos pasaron por alto.
- **Falsos positivos.** Los encontrados en el desarrollo se corrigieron:
  - la sensible que cambia de octava;
  - el bajo de lamento que desciende por grado (V6–IV6);
  - la 7.ª preparada desde el acorde anterior;
  - el reparto de acordes en las hemiolias;
  - el bajo sin piano.
- **Plantillas.** Todas pasan sin avisos. La de cuarteto tenía 5.as paralelas reales en su
  música de ejemplo y se ha corregido.

## Errores sembrados

`herramientas/pruebas/armonia-sembrada.ly`, con su plan `armonia-sembrada.toml`, siembra un
error de cada tipo. `test_analizar` comprueba que se detectan todos y que no aparece ningún
otro aviso de esas comprobaciones.

## Límites conocidos

- **El bajo** se modela «con pedal»: la nota más grave de cada compás o acorde del plan.
  Un bajo que camina por grados dentro de un mismo acorde no se ve como movimiento.
- **La armonía se compara en el primer tiempo de cada acorde planificado.** Una apoyatura
  (una nota ajena) en el tiempo fuerte es normal; dos o más ya son aviso.
- **La tensión** se mide con dinámica, densidad y registro, no con la disonancia.
- **No se comprueban todavía:**
  - las 5.as y 8.as directas;
  - las falsas relaciones;
  - las voces interiores;
  - la nota de resolución de las 7.as;
  - la matriz de autosimilitud (gancho, material de A en ≥ 50 %).
