# Temático — Gavota neoclásica (examen m24, `neoclasico`)

## Línea de fondo y miembros (F5.1)
Tema elegido (A): arpegio con salto (Re5–La4–Fa♯5–Re5) y la blanca Sol5 que respira en el 3.er tiempo; la nota
«equivocada» Si♭4 sobre ♭VI (c. 3, el color que se corrige en el Si5 del c. 6); semicadencia limpia en Mi5 (c. 4);
el consecuente repite el c. 1 y gana la cima Si5 (c. 6) y baja por grados Sol–Mi–Do♯–Mi a la CAP (c. 8).
Línea de fondo: Fa♯5 (3̂) – Mi5 (2̂, c. 4) – Si5 (cima, c. 6) – Re5 (1̂, c. 8). Miembros: 2 + 2 | 2 + 2.

## Candidatos (F5.2) y potencial (F5.4; `candidatos/neo-potencial-*.ly`)
| Cand. | Enfoque | Potencial |
|---|---|---|
| A | arpegio con salto, ♭VI de color (Si♭), cadencia limpia | la cabeza se fragmenta y secuencia por grados; en re menor conserva el perfil |
| B | por grados, mixolidio (Do♮, ♭VII) | secuencia escolar; en menor se aplana |
| C | saltos amplios y bordadura cromática (Sol♯–La), giro dórico | secuencia clara; la bordadura se gasta |

## El ancla (F5.5)
Reales: Bach, Partita BWV 1006, Gavotte en rondeau (c. 1–8) y Bach, BWV 816, Bourrée (c. 1–8): danzas binarias de
corte en mayor, compás de cuatro negras, fuera de las referencias del examen y de la gavota retirada de BWV 816.
Kit: `ancla/t1/` (clave en `clave.json`). Registro `examen-m24/neoclasico/ancla-t1/*`, nivel `tema`.

| Par | o1 | o2 | Resultado |
|---|---|---|---|
| A – Bourrée | A (3) | Bourrée (3) | empate (½) |
| A – Rondeau | Rondeau (4) — **descartado**: reconoce BWV 1006 | A (3) | A gana el único válido |
| B – Bourrée | Bourrée (3) | B (3) | empate |
| B – Rondeau | B (3) | Rondeau (3) | empate |
| C – Bourrée | Bourrée (3) | Bourrée (3) | **C pierde** |
| C – Rondeau | C (3) | C (2: «no sabe») | C gana el válido |

Puntuación (juicios ganados entre válidos con confianza ≥ 3): A 2/3, B 2/4, C 1/3 (pierde con la Bourrée).
**Elegido: A** (no pierde con ningún real y es el de más puntuación). Ninguno se tomó por una obra concreta (un juez
creyó ver en A «quizá BWV 1068»: queda como atribución errónea, sin efecto).
Lo que nombran a favor de A: período con metas (SC en c. 4, CAP en c. 8), bajo que es línea (Re–Fa♯–Sol–La–Si♭), la
cima Si5 reservada para el c. 6 donde se desvía la repetición; en contra: el canto arpegiado y cuadrado, el bajo que
dobla el canto a la 8.ª en los tiempos fuertes, el Si♭ «color sin consecuencias».

## Desarrollo (F5.6): tres técnicas y dónde
1. **Canon a un tiempo** (Reger): la m.d. imita la cabeza un tiempo después y una 8.ª abajo en el regreso (c. 27–32).
2. **Cambio de modo** de la cabeza: en la musette, la célula de la anacrusa (La–Re) abre el canto en re menor dórico.
3. **La nota equivocada que vuelve**: el Si♭ del c. 3 vuelve como el Mi♭ de ♭II7 en las cadencias torcidas (c. 15, 33).

## F6: particellas y clímax (panel J2)
- **Particellas** (`candidatos/kit-particellas/`, registro `examen-m24/neoclasico/particellas/p01`): A = musette con el
  piano primero y la vuelta con la m.d. en canon a un tiempo; B = musette con el violín primero y la vuelta seca con un
  bajo nuevo que baja por grados. **B gana 2–0** (conf. 3 y 3): «en la vuelta, B mueve el bajo (estructura) y A solo
  añade relleno (superficie)». Con B se pierde la técnica 1 (el canon): queda la vuelta con bajo nuevo.
- **Clímax** (`candidatos/kit-climax/`, registro `examen-m24/neoclasico/climax/p01`): X = la cima Re6 por un solo
  cambio en el c. 32; Y = la cabeza una 8.ª arriba en ff (terraza) hasta Sol6. **X gana 2–0** (conf. 4 y 3): «la cima de
  X se gana cambiando una nota del tema; la de Y es una transposición de octava que se corta en el mismo compás».
