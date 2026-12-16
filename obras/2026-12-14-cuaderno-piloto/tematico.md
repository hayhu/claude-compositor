# Material temático: Cuaderno piloto: tema en mi bemol

> F5 con el cuaderno de bocetos. Los 12 candidatos están en `bocetos.ly` (uno por marca de ensayo,
> todos sobre la armonía de la sección «Tema» del plan); su medición, en `cuaderno/cuaderno.md`.

## Candidatos

| # | Compases | Enfoque |
|---|---|---|
| c01 | 1–8 | salto de 6.ª ascendente y suspiro (negra, blanca, negra) |
| c02 | 9–16 | suspiros: apoyaturas en el pulso que caen por grado, por parejas ligadas |
| c03 | 17–24 | puntillo tras silencio (corchea con puntillo y semicorchea hacia una blanca) |
| c04 | 25–32 | arpegio del acorde que se rompe en grados |
| c05 | 33–40 | giro: bordaduras superior e inferior en corcheas |
| c06 | 41–48 | cuerda Sol: grave, por grados, notas largas |
| c07 | 49–56 | síncopas: silencio de corchea y negra con puntillo a caballo del pulso |
| c08 | 57–64 | tresillos de corchea como notas de paso |
| c09 | 65–72 | descenso desde lo alto: cada compás baja por grados |
| c10 | 73–80 | notas repetidas (negra, dos corcheas) y un salto |
| c11 | 81–88 | ondas de corcheas en secuencia, rota en el 4.º compás |
| c12 | 89–96 | notas largas (blanca con puntillo y redonda) |

## Medición y elección

```
python -m herramientas.cuaderno elegir obras/2026-12-14-cuaderno-piloto/bocetos.ly --plan obras/2026-12-14-cuaderno-piloto/plan.toml
```

- Filtros duros: pasan 11 de 12. El c04 es melodía de arpegio (44 % de 3.as; el umbral de un tema
  de 27 notas es 36 %).
- Finalistas, los 3 más distintos entre los que pasan: **c03, c07 y c09**.
- Kit a ciegas «¿se te queda?»: `salida/evaluacion-cuaderno-piloto/` y
  `docs/evaluacion-cuaderno-piloto/cuestionario.md`. **No se ha enviado al usuario.**

## Elección

- Pendiente de la escucha del usuario (`python -m herramientas.cuaderno revelar cuaderno-piloto`).
