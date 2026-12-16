# Semillas de variedad

Cuándo leerlo: F0 (encargo), para elegir lo que el usuario no haya fijado, y F2, para elegir
el recurso firma.

**Por qué:** un modelo de lenguaje tiende a lo más probable (Do mayor, 4/4, *Andante*, forma
ABA, siempre lo mismo). Para evitarlo, **elige al azar con Python, no «mentalmente»**, y
consulta antes `obras/catalogo.md` para no repetir lo de las últimas 3 obras.

```powershell
python -c "import random; print(random.randint(1, N))"   # N = número de filas de la tabla
```

**Orden y dependencias**: tira primero el carácter (§1). Si el carácter implica compás, modo
o forma, fíjalos y tira solo lo que quede libre:
- vals y mazurca → 3/4; barcarola y siciliana → 6/8 o 12/8;
- elegía, marcha fúnebre y *lamento* → tonalidad menor;
- tema y variaciones solo con caracteres que lo admitan (romanza, danza, serenata).

Si la tirada choca con el encargo o con el catálogo, vuelve a tirar. El azar propone y el
compositor decide: se puede descartar una semilla con una razón, anotada en `encargo.md`.

## 1. Carácter / tipo de pieza

| # | Tipo | Tempo orientativo | Notas |
|---|---|---|---|
| 1 | Nocturno | *Lento – Andante* (♩ 50–72) | Melodía lírica sobre arpegios; B más agitada |
| 2 | Elegía | *Adagio – Lento* (♩ 46–60) | Menor, dolor contenido, clímax apasionado |
| 3 | Romanza | *Andante* (♩ 66–80) | Canto amplio, ternura |
| 4 | Canción sin palabras | *Andante con moto* (♩ 72–92) | Melodía «cantada» y acompañamiento fluido |
| 5 | Vals lento / melancólico | *Tempo di valse* (♩ 96–132) | 3/4, bajo y acorde, rubato |
| 6 | Barcarola | *Allegretto* (♩. 48–60) | 6/8 o 12/8, balanceo |
| 7 | Scherzo / capricho | *Allegro – Vivace* (3/4 a un pulso: blanca con puntillo = 60–100) | Ligero, juguetón, sorpresas rítmicas |
| 8 | Fantasía | Variable | Secciones contrastantes, aire improvisado |
| 9 | Serenata | *Allegretto* (♩ 80–100) | Pizz. en la cuerda o en el piano «guitarra» |
| 10 | Intermezzo | *Andante – Allegretto* | Íntimo, armonía rica, forma ABA breve |
| 11 | Danza (mazurca, siciliana, minueto…) | Según la danza | Ritmo característico de la danza |
| 12 | Marcha fúnebre / *lamento* | *Grave – Lento* | Bajo de lamento, ritmo con puntillo |

## 2. Tonalidad

| # | Tonalidad | Asociación tradicional (orientativa) | Cuerda |
|---|---|---|---|
| 1 | Re menor | Seria, solemne | Excelente |
| 2 | Sol menor | Melancólica, inquieta | Excelente |
| 3 | La menor | Sencilla, triste | Excelente |
| 4 | Mi menor | Nostálgica, íntima | Excelente |
| 5 | Do menor | Dramática, patética | Buena (violonchelo muy bien) |
| 6 | Si menor | Oscura, introspectiva | Excelente |
| 7 | Re mayor | Luminosa, brillante | Excelente |
| 8 | Sol mayor | Pastoral, serena | Excelente |
| 9 | La mayor | Cálida, alegre | Excelente |
| 10 | Mi♭ mayor | Noble, cálida, heroica | Velada |
| 11 | Fa mayor | Pastoral, apacible | Buena |
| 12 | Fa♯ menor, o La♭ / Re♭ mayor | Colores remotos, íntimos | Fa♯ menor: buena · La♭/Re♭: velada |

## 3. Compás

| # | Compás | Uso |
|---|---|---|
| 1–4 | 4/4 | Por defecto en piezas líricas |
| 5–7 | 3/4 | Valses, mazurcas, lirismo fluido |
| 8–9 | 6/8 | Barcarola, siciliana, pastoral |
| 10 | 2/4 | Danza, marcha, scherzo rápido |
| 11 | 12/8 | Nocturno amplio, balanceo lento |
| 12 | 9/8 o 5/4 | Rareza intencionada (solo si el carácter lo pide) |

## 4. Forma

Detalles en `forma.md` §3.

| # | Forma |
|---|---|
| 1–5 | Ternaria A B A' + coda |
| 6 | Ternaria pequeña a a' b a'' |
| 7 | Arco A B C B' A' |
| 8 | Rondó A B A C A |
| 9 | Tema y variaciones (3–5) |
| 10 | Binaria redondeada |
| 11 | Dos temas contrastantes (sonatina breve) |
| 12 | Libre / fantasía (secciones encadenadas) |

## 5. Imagen poética (punto de partida para el concepto de F2)

1. Una carta que no se llegó a enviar.
2. Niebla que se levanta sobre un río al amanecer.
3. El último baile en un salón que van a cerrar.
4. Una tormenta que se aleja.
5. Volver a la casa de la infancia.
6. Una vela que resiste al viento.
7. Dos voces que se buscan y no se encuentran.
8. Campanas lejanas en la nieve.
9. Un recuerdo feliz visto desde la tristeza.
10. Insomnio: pensamientos que giran.
11. Un jardín abandonado que florece.
12. Despedida en un andén.
13. El mar en calma tras un naufragio.
14. Una oración sin palabras.
15. Un reloj que se detiene.
16. Danza de sombras a la luz de una hoguera.
17. La primera luz después de una enfermedad.
18. Un eco que responde distinto.
19. Una canción de cuna para alguien que ya no está.
20. Un camino que sube hasta una cima y se abre al paisaje.

## 6. Recurso firma (1 por obra, que la haga reconocible)

1. Motivo de dos notas («suspiro») que reaparece en todas las secciones.
2. Pedal de dominante muy prolongado antes del regreso del tema.
3. Mediante cromática sorprendente en la entrada de B.
4. Canon entre la cuerda y el piano en el regreso del tema.
5. El tema vuelve en el registro grave (el violonchelo en la cuerda Do, el piano en octavas graves).
6. Final con armónicos en la cuerda.
7. Hemiolia en todas las cadencias principales.
8. Apoyatura cromática recurrente en el culminante de cada frase.
9. Silencio general (calderón) antes del clímax.
10. Sección en pizzicato con el piano llevando el canto.
11. Final picardo (pieza en menor que termina en mayor) preparado desde B.
12. Ostinato rítmico del piano que se transforma en cada sección.
13. Contracanto que en la coda se revela como el tema invertido.
14. Cambio de compás en B (por ejemplo, de 4/4 a 3/4) con el mismo motivo.
15. Recitativo libre del instrumento de cuerda (*senza misura*, solo) como puente.
16. Cadencia rota que lleva al clímax.
17. Doble pedal (tónica y dominante) bajo armonías cambiantes en la coda.
18. Melodía que termina siempre en una nota «abierta» (la 3.ª o la 5.ª), hasta la última vez.
19. iv–I plagal prestado en el final (en tonalidad mayor).
20. El tema de B y el de A se superponen en la coda.
