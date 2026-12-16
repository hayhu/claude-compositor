# Ruido de los jueces

Registro: 333 juicios (310 válidos). Intervalos al 95 % (Wilson). Generado por `python -m herramientas.ruido_jueces` --estricto.

## 1. Sesgo de posición (juicios «mejor»)

| Juez | Juicios | Gana la pieza A | γ (logits) | IC 95 % de γ |
|---|---:|---|---:|---|
| J2 | 150 | 78/150 = 52 % (44–60) | +0.07 | -0.32 a +0.45 |

## 2. Coherencia entre órdenes y repeticiones

| Juez | Pares repetidos | Unánimes | Partidos | Partidos «gana siempre A» |
|---|---:|---|---:|---:|
| J2 | 65 | 52/65 = 80 % (69–88) | 13 | 8 |

Pares partidos:

- J2 · `ancla/control` · orden 1: arioso@final:tema (conf. 4); orden 2: real:tema-vivaldi-rv519 (conf. 3)
- J2 · `ancla/control` · orden 1: real:tema-schumann-op68-26 (conf. 3); orden 2: real:tema-vivaldi-rv519 (conf. 3)
- J2 · `ancla/nocturno-t1` · orden 1: nocturno@v1:tema-a (conf. 3); orden 2: real:tema-siciliano (conf. 3)
- J2 · `ancla/vals-v3` · orden 1: vals@v3:tema-e (conf. 4); orden 2: real:tema-gondellied (conf. 3)
- J2 · `nocturno/v1/climax` · orden 1: nocturno@v1:climax-y (conf. 3); orden 2: nocturno@v1:climax-x (conf. 3); orden 3: nocturno@v1:climax-x (conf. 3)
- J2 · `nocturno/v1/particellas` · orden 1: nocturno@v1:particella-a (conf. 3); orden 2: nocturno@v1:particella-b (conf. 3); orden 3: nocturno@v1:particella-a (conf. 3)
- J2 · `scherzo/candidatos` · orden 1: scherzo@v1:climax-a (conf. 2); orden 2: scherzo@v1:climax-b (conf. 2)
- J2 · `scherzo/juicios` · orden 1: rondo@final (conf. 3); orden 2: scherzo@v1 (conf. 3)
- J2 · `scherzo/juicios` · orden 1: rondo@final (conf. 4); orden 2: rondo@final (conf. 4); orden 1: rondo@final (conf. 4); orden 2: scherzo@v3 (conf. 3)
- J2 · `vals/v1/tema-bc` · orden 1: vals@v1:tema-c (conf. 3); orden 2: vals@v1:tema-b (conf. 3)
- J2 · `vals/v3/climax-ronda1` · orden 1: vals@v3:climax-b (conf. 3); orden 2: vals@v3:climax-c (conf. 3)
- J2 · `vals/v3/climax-ronda1` · orden 1: vals@v3:climax-a (conf. 3); orden 2: vals@v3:climax-b (conf. 3)
- J2 · `vals/v3/climax-ronda1` · orden 1: vals@v3:climax-a (conf. 3); orden 2: vals@v3:climax-c (conf. 3)

## 3. Banco FLIP/STAY (respuesta conocida)

| Juez | F: gana el original | F: «iguales» | F: invierte | S: «iguales» | S: elige uno |
|---|---|---:|---:|---|---:|
| J2 | 39/40 = 98 % (87–100) | 0 | 1 | 12/12 = 100 % (76–100) | 0 |
| agy | 19/56 = 34 % (23–47) | 29 | 8 | 34/34 = 100 % (90–100) | 0 |

## 4. Calibración de la confianza

| Juez | Medida | Confianza alta (4–5) | Confianza baja (1–3) |
|---|---|---|---|
| J2 | coherente con su par | 41/46 = 89 % (77–95) | 63/88 = 72 % (61–80) |
| J2 | acierta en el banco | 33/33 = 100 % (90–100) | 18/19 = 95 % (75–99) |
| agy | acierta en el banco | 53/89 = 60 % (49–69) | 0/1 = 0 % (0–79) |
