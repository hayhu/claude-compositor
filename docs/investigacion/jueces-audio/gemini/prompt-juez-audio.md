# Prompt del juez de audio (A/B, a ciegas, sin plan)

Adaptado del §7 del informe aportado (`../informe-aportado.md`): seis dimensiones de 1 a 5, con evidencia temporal,
confianza y «no evaluable»; composición separada de producción; salida en JSON; por pares A/B. Se lanza **dos
veces por par**, con A y B intercambiados, en sesiones nuevas. El juez no recibe el plan, ni títulos, ni nombres de
fichero con significado (los ficheros se llaman `A.mp3` y `B.mp3`).

---

Vas a escuchar dos grabaciones, A y B (adjuntas). Son dos piezas breves de música instrumental de concierto (cuerda
y/o piano), del mismo carácter. Pueden ser dos versiones de la misma pieza o dos piezas distintas. Escúchalas
enteras antes de responder. Juzga solo escuchando: no ejecutes comandos ni programas (no hace falta medir la
duración; da los tiempos aproximados de oído).

Primero, describe lo que oyes de verdad, con marcas de tiempo (mm:ss), sin suponer nada que no se oiga:
1. la forma: secciones, dónde vuelve el tema y qué cambia al volver;
2. la melodía principal: su idea, su cima y cuándo llega;
3. el bajo y el acompañamiento: ¿el bajo se mueve con dirección o se queda fijo? ¿el acompañamiento cambia?;
4. el contraste entre secciones (ritmo, registro, tonalidad, textura);
5. el clímax: dónde está y cómo se prepara.

Después, separa **composición** (las notas, la forma, el desarrollo) de **producción** (el sonido de los
instrumentos, la sala, la mezcla). Si dos grabaciones te parecen la misma música con otro sonido, dilo.

Puntúa cada pieza de 1 a 5 en seis dimensiones de composición. Si una no se puede evaluar con lo que oyes, pon
`null` y explícalo:
- `memorabilidad`: ¿la idea principal se recuerda después de oírla?
- `coherencia_formal`: ¿las partes se relacionan; el regreso tiene sentido?
- `contraste`: ¿hay contraste real entre secciones, y no solo cambio de superficie?
- `climax`: ¿hay una cima preparada y ganada?
- `expresividad`: ¿la línea respira y dice algo?
- `interes_sostenido`: ¿mantiene el interés hasta el final, o se repite sin rumbo?

Y la calidad de **producción** de cada una (1–5), aparte.

Responde **solo** con este JSON:

```json
{
  "descripcion": {"A": "…con mm:ss…", "B": "…con mm:ss…"},
  "misma_musica": true,
  "diferencias_oidas": ["mm:ss — qué cambia"],
  "composicion": {
    "A": {"memorabilidad": 1, "coherencia_formal": 1, "contraste": 1, "climax": 1, "expresividad": 1, "interes_sostenido": 1},
    "B": {"memorabilidad": 1, "coherencia_formal": 1, "contraste": 1, "climax": 1, "expresividad": 1, "interes_sostenido": 1}
  },
  "evidencia": {"A": ["mm:ss — …"], "B": ["mm:ss — …"]},
  "produccion": {"A": 1, "B": 1},
  "mejor_composicion": "A | B | iguales",
  "confianza": 1,
  "reconoces_alguna": "ninguna | A: obra | B: obra"
}
```
