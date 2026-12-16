# Notas (F0–F8) · «Vals del mirador», vals para violín y piano (examen, `vals`, m29)

La menor, 3/4, ♩ = 144 (*Tempo di valse*), 48 c. (≈ 1:00). Forma: A (1–16: antecedente 1–8 con SC, consecuente 9–16
con CAI) · B en do mayor (17–26: el piano canta 17–22, el violín 23–26 sobre un bajo cromático que baja) · subida y
retransición (27–32: clímax en el c. 29, pedal de Mi) · A′ (33–43: el consecuente sobre un bajo nuevo, cadencia rota
en el c. 40 y hemiolia hasta la CAP del c. 43) · coda (44–48, pedal de La, armónicos del violín).
Método 2.4 (`version_metodo = 2`), modo autónomo, desde cero; F9 pendiente (sin crítico). Sin audio.

Artefactos: `encargo.md` (semillas: imagen 20, recurso 6), `investigacion.md` (andamio: Chopin op. 69/2),
`tematico.md` (candidatos y ancla), `plan.toml`, `particella.ly` (= particella A), `candidatos/` (temas, particellas,
clímax), `ancla/`, `particellas/`, `climax/` (kits anónimos, clave, respuestas y `juicios.md`: registro local de J2;
nada en `evaluacion/`), `generar.py` (ensambla `vals.ly` desde la partitura escrita compás a compás; `todo` regenera
los candidatos de F6 con los datos actuales, no como se juzgaron), `vals.ly`.

## Concepto

«Un camino que sube hasta una cima y se abre al paisaje» (semilla 20). La célula del tema pisa dos veces una nota y
salta a su 8.ª, como quien mira arriba antes de subir; su segundo miembro la responde sobre la sensible con la 7.ª
disminuida. En la continuación asoma un Fa♯ (♯6̂, dentro del vii°7/V): la promesa. B, en do mayor, es el paisaje:
el piano canta notas largas que cruzan la barra y el violín le contesta con la célula en mayor; luego el violín toma
el tema de B mientras el bajo baja por semitonos (cuña) hasta la cima Mi6 sobre la sexta alemana y el 6/4 (c. 29).
Desde la cima, la línea baja por grados a la pedal de Mi y la célula sobre el Fa♯ abre la puerta del regreso. A′
canta la melodía de siempre sobre otro bajo; la cadencia se evita y llega en hemiolia. En la coda el piano canta la
célula con el Fa♯ (Fa♯5–Re5 donde el tema tenía Mi5–Re5) y el violín toca armónicos naturales (Re6 sobre el IV, La5
sobre el i): el recurso firma (semilla 6).

## Cómo entraron P1–P5 (y qué no encajó)

- **P1 (piano en tres planos): adaptado.** En el vals, el plano del centro no puede ser la m.d. en acordes a
  contratiempo (es el «oom-pah» que el analizador castiga). Se repartió así: la m.i. hace el vals entero (bajo en el
  1 y la díada en el 2–3, o tenida en el 2); la m.d. lleva una voz de contralto que se mueve por grados cuando el
  violín se queda (A1, A′) o contesta la célula (A2: La3 La3 La4 | Mi4, Re4 Re4 Re5 | Si4, imitación real que el
  analizador cuenta como socio); en la subida al clímax, corcheas ligadas por el acorde (la capa rápida). Voz interior
  19 % (P10 de los maestros rápidos: 16 %); piano socio ≥ 15 %; oom-pah 0 %.
- **P2 (la cuerda canta en B): sí, como diálogo.** El piano canta el tema de B (c. 17–22) y el violín contesta por
  miembros con la célula en mayor; después el violín toma el tema de B (c. 23–26) y el piano le contesta.
- **P3 (el tema como oración): sí.** Presentación 2 + 2 (la célula sobre i y sobre la sensible) y continuación que
  sube en corcheas a La5 y cae en semicadencia; el consecuente repite la presentación y desvía la continuación hacia
  la cima Do6 (c. 13) y la CAI.
- **P4 (el clímax en la textura): sí.** Cuña registral (el violín sube La5–Do6–Re♯6–Mi6 mientras el bajo baja
  Do3–Si2–Si♭2–La2–Fa2–Mi2), corcheas en la m.d. desde el c. 27, el vals de la m.i. sigue en la cima (clim.caracter).
- **P5 (el regreso como dúo nuevo): sí, y J2 lo confirmó.** A′ canta la melodía del consecuente literal sobre un bajo
  en lamento que vuelve a subir (La2–Sol2–Fa2–Mi2 | Do2–Re2–Mi2–Fa2) hasta la cadencia rota; con el bajo cambian la
  armonía (i–v6/5–vii°4/2–i6/4–i6–iv) y la m.d. (contralto nuevo).

## Selección con J2 (registro local)

- **Tema (ancla):** tema B 4/4 frente a Pejačević y Petzold, en los dos órdenes; C 3/4; A 1/2 válidos, y un juez lo
  toma por el vals de Griboyédov (parecido). `ancla/juicios.md`, `tematico.md`.
- **Particellas:** la A (regreso con bajo nuevo, P5) gana 2–0 a la B (regreso literal del bloque): «el bajo del
  regreso es una línea con meta». `particellas/juicios.md`.
- **Clímax:** 1–1, partido por el orden. Los dos jueces nombran el mismo suelo de A (la cima de una negra y la caída
  en arpegio) y el mismo techo de B (la cima tenida un compás); queda un híbrido (la subida de A, la cima tenida y la
  salida por grados). `climax/juicios.md`.
- Ningún juicio válido reconoce una obra; dos se descartaron por nombrar una (regla del §8).

## Analizador

`analizar.py … --plan …`: **0 errores, 0 avisos**, con 19 licencias por compás, todas con `aviso = [...]`:
- `[séptima]` (c. 2–3, 10–11, 34–35): la 7.ª del V6/5 es la nota de la célula que cae a la blanca y el segundo
  miembro salta a la 7.ª disminuida; c. 7–8: Re5 de paso que sube a la nota de la semicadencia;
- `[salto de manual]` (c. 2, 10, 17, 20, 23, 34): el salto de 4.ª a la blanca es la segunda mitad de la célula y de su
  derivado en B (es el motivo);
- `[disonancia suelta]` (c. 2, 3, 11, 30, 31): la 7.ª y el tritono dentro de la célula; la anticipación del La5 y el
  Fa♯5 de la secundaria sobre la pedal;
- `[repetición rearmonizada]` (c. 10–13, 20, 23–25, 28, 37): secuencias (el consecuente sobre el VI, el tema de B un
  grado arriba, la cuña por terceras) y regresos (regla 9);
- `[armonía]` (c. 31): vii°7/V sobre la pedal de Mi.

Lo que se corrigió en F8 en vez de licenciarse: 8.as y 5.as paralelas (c. 13–17, 29–32, 35–40), 7.as y sensibles
duplicadas (14 casos: la díada de la m.i. dejaba de llevar la 7.ª o la sensible que ya tenía el violín), la
resolución de la sensible y la 7.ª en la cadencia final (c. 42–43), el acorde incompleto del c. 41 (ii°6), la
variedad rítmica (c. 7, 14, 38, 46), el piano socio (imitaciones de la célula en c. 12–15) y el culminante: en la
primera versión, los armónicos de la coda (Fa♯6) quedaban por encima de la cima Mi6; ahora son Re6 y La5.
`validar_plan.py`: 0 errores, 0 avisos. Evaluador de banda (diagnóstico): «maestro» en los 6 tramos; el bajo, del
lado del menor (z −1,7: pocas notas por compás, como pide el vals) y las capas, hacia el LLM (z −1,0).

Listo para F9: `salida/examen-m29-vals/vals.texto.md` (partitura en texto con el plan), `vals-page1.png`,
`vals-page2.png`, `informe-analisis.md`, `evaluador.txt`.

## Fricciones del método en este carácter

1. **P1 en un vals.** «Tres planos con el centro lleno» choca con la textura del género: el centro del vals es la
   díada del 2–3 en la m.i. Hubo que trasladar el plano propio a la m.d. (contralto o respuestas) y vigilar que la
   díada de la m.i. no doble la 7.ª o la sensible del violín, que es la fuente de casi todos los avisos de duplicación.
2. **El piano socio mide la voz superior de todo el piano.** Una voz de la m.d. tenida (blancas con puntillo, o
   notas ligadas sobre la barra) no cuenta como línea, porque la díada de la m.i. que ataca en el 2–3 o el bajo del 1
   pasan a ser «la voz superior» en esos ataques. El tema de B en el piano (notas largas que cruzan la barra) no cuenta
   como socio aunque es el tema. Para pasar el mínimo hizo falta imitación literal de la célula (3 intervalos con su
   ritmo).
3. **El salto de la célula es «de manual».** La segunda mitad del motivo (8.ª arriba al tercer tiempo y 4.ª abajo a
   la blanca) cae en `[salto de manual]` cada vez que vuelve; y la 7.ª del V6/5 que salta a la 7.ª disminuida, en
   `[séptima]` y `[disonancia suelta]`. Son licencias del motivo, no errores: el ancla eligió este tema 4/4.
4. **El empate del clímax.** J2 se partió por el orden; la regla (techos y suelos, la más sencilla) no dice qué hacer
   cuando los dos jueces señalan el techo de una y el suelo de la otra. Se compuso un híbrido sin volver a juzgarlo.
5. **Montaje del ancla.** `montar_ancla2.py` rechaza los reales con anacrusa fundida en el c. 1 (Mozart K. 421/III), y
   su salida en `salida/_ancla-tema/<nombre>` choca con candidatos de otras obras que se llamen igual (`tema-b.ly`
   leyó otra obra en 2/4): hubo que poner prefijo a los nombres.
6. **Melodía del plan frente a la del analizador.** En B1 (`melodia = "piano"`) y en la coda, el analizador sigue
   midiendo la melodía en el violín (respuestas y armónicos); no dio aviso, pero las medidas de ritmo y saltos de esos
   compases mezclan los dos papeles.
7. **Generar con Python.** Escribir la partitura como tabla de compases (violín, m.d., m.i., bajo de la particella)
   permitió montar las particellas y los clímax con el mismo material y corregir F8 en lote, pero los escapes de
   LilyPond dentro de cadenas de Python costaron varios intentos.
