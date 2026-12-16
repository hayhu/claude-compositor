# Material temático: Tarantela en mi menor

> F5. Motivo, candidatos de tema, evaluación y elección (melodia-y-motivo.md §8).
> Los candidatos están escritos y compilados en `bocetos.ly` (12, generados con un script;
> rangos en `candidatos.toml`), sobre la armonía del antecedente del tema 1 (plan, c. 5–12:
> `i | V65 | V7 | i | V65/iv | iv | viio7/V V | SC:V`) y un paso de tarantela provisional en el
> piano. Medidos con `python -m herramientas.cuaderno elegir … --candidatos candidatos.toml`
> (informe: `cuaderno/cuaderno.md`) y `python -m herramientas.expectativa notas`.

## Motivo

- **Ritmo**: tres negras acentuadas que cruzan el 6/8 (un compás de 3/4 dentro del 6/8: hemiolia),
  respondidas por la misma figura en disminución, en corcheas (corchea–corchea–corchea).
- **Intervalos**: bordadura superior de semitono, 5–♭6–5 (Si–Do–Si en mi menor). La respuesta en
  corcheas repite la bordadura (x, x+1, x) y salta.
- **Carácter (una frase)**: un pinchazo que contradice el compás, y la carrera que lo sigue.

## Candidatos

Puntuación de 1 a 5 (`melodia-y-motivo.md` §8). En «Filtros», lo que dijo el cuaderno: «copia»
es su filtro de células de 6 notas con los mismos intervalos y ritmo que un modelo (aquí siempre
escalas de grado conjunto en corcheas, nada reconocible, pero es un filtro duro); «STM» es el IC a
corto plazo frente al corpus (z > +1: la melodía no se reaprovecha); «abierta», cadencia cuya nota
de llegada sorprende demasiado.

| # | Enfoque | Identidad rítmica | Perfil y culminante | Cantabilidad | Coherencia armónica | Desarrollo | Originalidad | Total | Filtros |
|---|---|---|---|---|---|---|---|---|---|
| c01 | salto de 4.ª y notas repetidas | 3 | 3 | 4 | 4 | 3 | 3 | 20 | no: STM +1,03; SC abierta (Si5, 7,7 bits) |
| c02 | síncopa | 4 | 3 | 4 | 3 | 3 | 3 | 20 | no: «copia» (escalas) |
| c03 | hemiolia en la cabeza (5–♭6–5) | 5 | 3 | 3 | 4 | 5 | 4 | 24 | no: «copia» (escalas en c. 2, 4, 6) |
| c04 | golpeteo de notas repetidas | 3 | 3 | 3 | 3 | 3 | 2 | 17 | sí (finalista) |
| c05 | negra-corchea con salto de 6.ª | 4 | 4 | 3 | 3 | 3 | 3 | 20 | sí |
| c06 | entrada a contratiempo | 4 | 2 | 3 | 3 | 3 | 3 | 18 | sí (finalista) |
| c07 | cuerda Sol, grave | 2 | 3 | 4 | 3 | 2 | 2 | 16 | no: «copia» (escalas) |
| c08 | llamada: notas repetidas y caída de 6.ª | 3 | 2 | 3 | 3 | 2 | 3 | 16 | no: STM +1,29 |
| c09 | suspiro (apoyatura en parte fuerte) | 2 | 3 | 4 | 3 | 2 | 2 | 16 | no: STM +1,17 |
| c10 | bordadura de semitono y caída de 5.ª | 3 | 3 | 3 | 4 | 3 | 2 | 18 | no: «copia»; SC abierta |
| **c11** | **hemiolia y bordadura en disminución** (c03 rehecho: las escalas cambiadas por la bordadura en corcheas) | 5 | 4 | 3 | 4 | 5 | 4 | **25** | **sí (finalista)** |
| c12 | hemiolia que se comprime a negra-corchea | 4 | 3 | 3 | 3 | 4 | 3 | 20 | no: STM +1,04 |

Notas por candidato (qué funciona y qué no):
1. c01: la célula más «de tarantela», pero el salto al Si5 de la SC no cierra (la cadencia más
   sorprendente de todas) y el STM dice que la melodía apenas se reaprovecha.
2. c02: la síncopa da impulso; la continuación son escalas que bajan, sin perfil.
3. c03: la mejor idea del cuaderno (la hemiolia y la bordadura de semitono), con el STM más bajo
   (−0,08). Cae solo por los fragmentos de escala de los compases 2, 4 y 6.
4. c04: notas repetidas, fácil de recordar, pero es la más «de organillo»: el ritmo no cambia.
5. c05: buen arco (Mi5 → Fa♯6); la negra-corchea es la firma genérica de cualquier tarantela.
6. c06: original (silencio en la parte fuerte), pero no tiene culminante claro y el tema suena
   cojo sin el bajo.
7. c07: oscuro y cantable; en *Presto* la cuerda Sol pesa, y el piano no tiene dónde ir.
8. c08: la llamada es eficaz una vez; tres compases iguales seguidos suenan a ejercicio.
9. c09: es un tema lento con corcheas: no es una tarantela.
10. c10: la bordadura de semitono en corcheas funciona (pasó a c11); la caída de 5.ª la rompe.
11. **c11**: la hemiolia de c03 con la bordadura en disminución en lugar de las escalas:
    - el **91 % de sus células de 4 notas vuelven** (el máximo del cuaderno; 41 % exactas) y el
      STM queda en +0,29: la célula se reaprovecha;
    - la SC cierra (Si5, 0,7 bits);
    - la sorpresa (`expectativa notas`) cae donde debe: en la caída del c. 2 (Fa♯5, 5,4 bits), al
      empezar la continuación (c. 5, el La♭/Sol♯ y el salto a Re6) y en el La♯5 que lleva a la
      cadencia (c. 7). La cabeza misma es previsible: es la que se tiene que quedar.
12. c12: comprimir la hemiolia a negra-corchea es buena idea para la *stretta*; como tema, la
    melodía no vuelve sobre sí misma (STM +1,04).

## Elección

- **Tema elegido: c11** (modo autónomo: no hay P2; la decisión es del compositor).
- **Por qué**:
  - es el único que tiene a la vez identidad rítmica (se reconoce palmeado: tres golpes contra el
    compás) e interválica (el semitono Si–Do, el ♭6 del mi menor);
  - es el que más hace volver su célula, que es lo que la escucha del cuaderno piloto premió (el
    tema que más se le quedó al usuario fue el que más se repetía);
  - la hemiolia de la cabeza es la semilla del **clímax rítmico** del plan (c. 102): la obra entera
    sale de su primer compás.
- **Retoques al pasar a la obra** (F7):
  - c. 8: Mi Fa♯ Mi Si **Mi Sol** (en lugar de Si Sol Si), para que el Sol5 suba por semitono al
    compás siguiente y no haya un salto de 9.ª;
  - c. 9: la continuación empieza con la cabeza en corcheas a la misma altura (**Si–Do–Si**, no
    Sol♯–La–Sol♯), para no doblar la sensible del V65/iv, que está en el bajo;
  - c. 11: Sol La Sol **Fa♯** Sol La♯: la 7.ª del viio7/V (Sol) baja a Fa♯.
- **Técnicas de desarrollo y dónde** (`melodia-y-motivo.md` §6):
  1. **Disminución** (ya dentro del tema): la cabeza en corcheas abre la continuación (c. 9) y
     es el motor de la *stretta* (c. 141–150).
  2. **Secuencia**: tres eslabones de la bordadura sobre las dominantes secundarias que suben
     (c. 17–19, con la 7.ª de cada V65/x que baja a la 3.ª del acorde siguiente) y en el
     desarrollo (D2, c. 72–77, sobre el bajo cromático).
  3. **Imitación (canon a un compás)** entre el violín y la m.d. del piano: D1 (c. 63–71).
  4. **Reharmonización**: las mismas alturas Si–Do–Si abren el tema 2 en sol mayor, donde Si es la
     3.ª del acorde y no la 5.ª (c. 35), y otra vez en mi mayor (c. 121, ya como Sol♯–La–Sol♯).
  5. **Aumentación**: la cabeza en blancas con puntillo en la parada *Adagio* (c. 138–140).
  6. **Liquidación**: la bordadura reducida a dos notas (Si–Do) en la coda, en diálogo
     violín–piano (c. 157–161).
  7. **La hemiolia como forma**: la cabeza en negras se hace estructura en el clímax (c. 102–105),
     donde los dos instrumentos la tocan en octavas.
- Elección del usuario (modo colaborativo): no aplica (modo autónomo).

## Decisiones de F7–F8 (modo autónomo)

- c. 11: la cola queda Fa♯–Si–La♯ (no Fa♯–Sol–La♯): sobre el V, el Sol y el La♯ eran dos notas
  ajenas en la parte fuerte; el La♯ queda como bordadura inferior del Si del c. 12.
- Lema (c. 1–2 y 61–62): violín solo sobre acordes secos del piano, en f. El unísono en octavas
  daba 8.as paralelas y la sensible cuadruplicada, y el ff se reserva para el clímax (c. 102).
- D1: el canon es tonal y suelto (la m.d. contesta a distancia de compás y luego de medio compás,
  la stretta del canon); un canon estricto chocaba con el bajo (Si contra Do en el i6).
- D2: el violín ya no toca la sensible de cada V65 (la lleva el bajo, nota sola); la 7.ª de cada
  dominante secundaria la lleva el violín y baja por grado al acorde siguiente.
- Ritmo de la melodía: diez compases de seis corcheas pasan a negra con puntillo + 3 corcheas
  (o al revés) para que el ritmo más frecuente no pase del 35 % (en el primer borrador era el 37 %).
- T1r: el tema del piano baja una 8.ª (Si3/Si4) para que el violín, en bariolaje con el Mi al
  aire, quede por encima.
- Stretta en f (no ff): en ff el punto más tenso medido caía en el c. 145; ahora cae en el c. 104,
  junto al clímax del plan (c. 102).
- Hemiolia del clímax (c. 102–103): Mi6–Sol6–La♯6 y La♯6 en blanca; el Si6 llega solo una vez
  (c. 104, Cad64), como nota más aguda de la obra.
- Expectativa (`expectativa medir`): IC medio 2,93 bits (z +0,78 frente al corpus), IC a corto
  plazo 2,98 (corpus 2,75): la célula se reaprovecha casi como en el corpus.

## Decisiones de las críticas 1 y 2

- La cabeza Si–Do–Si, que estaba saturada y siempre a la misma altura, cambia de registro y de instrumento:
  - m.d. en los c. 25 y 27;
  - Re–Mi♭–Re en el c. 55;
  - cuerda Sol al empezar la stretta (c. 141);
  - Si4 tras el silencio general (c. 152);
  - la m.d. en octavas en la cima (c. 105).
- Balanceo de tarantela en el tema 1 (c. 6, 8, 14, 16 y sus regresos): negra–corchea con saltos, alternando con la bordadura en corcheas (c. 9–11 y 17–19).
- El tema 2 nace ahora de la cabeza del tema 1 hecha consonante: Si–Do–Si–La en negra–corchea, el retardo 9–8 sobre el V43 y la subida Sol–Si–Re–Mi hasta el Mi5 (c. 35–38). El antecedente va en la cuerda Sol. Así los dos temas comparten la célula y el contraste lo dan el modo, el ritmo y el registro.
- En el Adagio la célula queda aumentada y liquidada a dos notas: Do5 ligado y luego Si4 (c. 138–140).
- Las sorpresas ya no se repiten:
  - una sola CR a ♭VI (c. 49);
  - CR a VI en los c. 21 y 98;
  - en T2r, cadencia directa y eco del tema 2 (c. 133–137);
  - en la stretta, silencio general y vuelta p sobre i6 (c. 151–152);
  - en la coda, N6 → viio7/V (c. 162–163).
