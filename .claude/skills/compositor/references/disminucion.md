# Disminución: cómo se adorna un esqueleto

La disminución (*diminutio*, *passaggi*, *Manieren*) es el arte de llenar el tiempo entre dos notas
estructurales con notas más breves. En el Barroco no es decoración añadida: **es** la melodía. Un
compositor (y un intérprete) pensaba primero el contrapunto a dos voces —esqueleto y bajo— y
después lo «disminuía». Fuentes del oficio: Ganassi (1535), Diruta, Ortiz (*Trattado de glosas*,
1553), Bernhard (*Tractatus*, c. 1660: las figuras), Quantz (*Versuch*, 1752, cap. XIII: las
variaciones sobre intervalos simples), C. Ph. E. Bach (*Versuch*, 1753). Herramientas: el
esqueleto se comprueba con `herramientas/esqueleto.py comprobar`, y la fidelidad de la
disminución con `esqueleto.py fidelidad`.

## 1. Principios

1. **La nota estructural cae en su sitio** (tiempo fuerte o mitad de compás) y suele ser la más
   larga del grupo. La disminución **lleva** a la siguiente nota estructural: se mira hacia
   delante, no hacia atrás.
2. **Por grados, sobre todo.** En el corpus barroco cantable (`repertorio/perfiles/barroco-cantabile.md`)
   el 65 % de los intervalos son grados conjuntos y solo el 12 % terceras. Un relleno en arpegios
   suena a estudio, no a canto. El arpegio se reserva: para el bajo implícito, para una cadencia
   enfática o para el acorde disminuido del clímax.
3. **Las disonancias de la disminución son de paso o de bordadura**: caen en parte débil (en la
   2.ª o 4.ª semicorchea) y se mueven por grado. En parte fuerte solo hay disonancias preparadas
   (retardo) o apoyaturas que resuelven bajando.
4. **La 7.ª del acorde y la sensible se resuelven dentro de la disminución** aunque no estén en el
   esqueleto: si la figura toca la 7.ª, que la siguiente nota del adorno baje por grado
   (`analizar.py` lo comprueba).
5. **Respira.** Una frase cantable dura 4–8 pulsos (en el corpus, 21 de media, con silencios de
   corchea o más). La respiración va donde la puntuación del texto escondido: tras la cadencia,
   con un silencio de corchea o negra, y un comienzo en anacrusa.
6. **Variedad sin perder la célula.** Una célula rítmica puede gobernar la pieza (el *Arioso*: nota
   larga ligada + tres semicorcheas), pero no más del ~35 % de los compases con el mismo ritmo
   exacto. Varíala en las llegadas de frase, en la cadencia y en el regreso, que se ornamenta más
   que la primera vez.

## 2. Catálogo de figuras (entre dos notas estructurales X → Y)

Notación: grados de la escala relativos a X; `|` separa la nota estructural de su relleno.

| Figura | Patrón | Cuándo | Ojo |
|---|---|---|---|
| Nota de paso (*transitus*) | X \| X−1 X−2 → Y=X−3 | X e Y a distancia de 3.ª o 4.ª | La más neutra |
| Bordadura inferior (*circulo mezzo*) | X \| X−1 X → … | Animar una nota tenida | Con semitono inferior cromático: más tensa (♯4̂ → 5̂) |
| Bordadura superior | X \| X+1 X → … | Igual; más «suspiro» | |
| Grupeto (*circolo*) | X \| X+1 X X−1 X | Antes de cadencia, en notas largas | Es el adorno barroco por excelencia |
| Bordadura y caída | X \| X+1 X X−2 → Y=X−1 | Línea descendente por grados (la figura de «Arioso en re») | Disminución propia: el salto de 3.ª va hacia la llegada |
| Escala que sube y cae | X \| X+1 X+2 X+3 → Y=X−1 | La «sierra» de Bach | Firma del *Arioso*: no imitarla en serie |
| Salto y descenso | X \| X+5 X+4 X+3 → Y | Dar impulso; en una cadena de 7.as | El salto en parte débil, el descenso por grados |
| Anticipación (*anticipatio*) | X \| … Y → Y | Antes de la nota final de cadencia | Típica de la cadencia francesa |
| Escape (*échappée*) | X \| X+1 → Y=X−1 | Final de figura | |
| Puntillo «lombardo» o normal | X8. Y16 | Cadencias, impulso | El puntillo sobre la sensible (7̂8. 1̂16) es una firma cadencial barroca |
| Arpegio del acorde | X \| 3.ª 5.ª 8.ª | Bajo implícito; clímax; acorde de 7.ª disminuida | Con moderación (§1.2) |
| *Tirata* | escala rápida de fusas hacia Y | Llegada al clímax o a una nota larga | Una vez por pieza |
| *Messa di voce* | nota tenida, cresc.–dim. | La nota larga del clímax | En el MIDI: regulador `\< \>` |

## 3. La cadencia

- **Perfecta, barroca:** 3̂ (o 4̂–3̂) sobre I6/4 o ii6, 2̂ con trino sobre V, 1̂. Con puntillo sobre
  el penúltimo grado: `cis8.( d16)`.
- **Semicadencia frigia o 6–5:** en la voz superior, 6̂–5̂ sobre V; en la voz media, 4–3.
- **Cadencia final:** se ensancha. El tempo de los dos últimos pulsos baja al ~86 % y el calderón
  al ~65 %. Son datos medidos en una grabación real del *Arioso*
  (`docs/h8/arioso-tempo-real.md`) y se escriben con `\tempoOculto`.

## 4. El regreso se adorna más

En el *da capo* y en la reexposición barroca, el intérprete adornaba la repetición. Al escribir
el regreso, conserva el esqueleto y cambia la disminución en uno o dos lugares: una tirata de
fusas, un grupeto escrito o un puntillo donde antes había semicorcheas iguales.

## 5. Lista de comprobación

- [ ] `esqueleto.py fidelidad`: melodía ≥ 90 % y bajo ≥ 90 %.
- [ ] `perfil_estilo.py comparar`: % de grados conjuntos y de terceras dentro del margen del corpus.
- [ ] Longitud media de frase dentro del margen (respiraciones).
- [ ] `analizar.py`: sin 7.as ni sensibles sin resolver en la disminución (salvo licencia).
- [ ] La célula rítmica principal en ≤ 35 % de los compases.
- [ ] El regreso no es una copia literal: un adorno nuevo al menos.
