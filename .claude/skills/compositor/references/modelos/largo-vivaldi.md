# Modelo: Vivaldi, *Largo* del Concierto RV 356 (op. 3 n.º 6), arr. Nachéz — violín y piano

> Análisis de compositor para H8. Partitura: `repertorio/largo-vivaldi-nachez.ly` (14 compases,
> re menor, 4/4, Largo, ♩ ≈ 40). El piano de Nachéz realiza el continuo (acordes tenidos) y añade
> respuestas en las cadencias. Técnica para emular; no se reutilizan las notas (§8).

## 1. Forma: tres períodos que acaban en la misma fórmula

| Tramo | Compases | Armonía | Qué pasa | Cierre |
|---|---|---|---|---|
| 1 | 1–6 | i → i | Apertura con **célula de bordadura** (re-mi-fa-mi re-fa-mi-re) dos veces sobre i y V; luego **secuencia descendente** de una célula de 4 notas sobre el **bajo de lamento cromático** (re–do♯–do–si–si♭–la) | Fórmula de cadencia (§4) en i |
| 2 | 7–12 | vii°7/V → V → **Monte** (iv, V, VI…) → i | *misterioso*: **oscilación con puntillo** (mi-fa repetido) sobre un 7.º disminuido; después **secuencia ascendente** de 4 peldaños (nota larga + silencio + anacrusa + oscilación en fusas), *poco animando*, cima en el c. 11 (*f*) | La misma fórmula en i, precedida de un **arpegio en tresillo** que baja |
| Coda | 13–14 | **♭II (napolitana) → i** | Oscilación con puntillo sobre mi♭ (color napolitano), *f* súbito; *rit. molto* | La misma fórmula, con calderón |

14 compases, 1:30. Cada período dura lo que su idea necesita: no hay simetría de 4 + 4.

## 2. El motor: células pequeñas, repetidas y transportadas

- **Semicorcheas continuas** (y fusas al animar). No hay notas largas en la línea salvo las de
  llegada (cadencia) y los apoyos de la secuencia ascendente.
- **Célula = 4 notas** (bordadura re-mi-fa-mi; tetracordo descendente si♭-la-sol-fa). Fórmula de
  compás: **célula + misma célula + continuación** que conecta con el compás siguiente, que repite
  todo **un grado más abajo** (c. 3 → 4 → 5). Es la *Fortspinnung* de Vivaldi.
- **Secuencia ascendente** (c. 8–11): cada compás, nota larga (negra) · silencio · anacrusa de 3
  semicorcheas · oscilación en fusas alrededor de la nota siguiente; cada compás sube un grado y la
  energía crece (*poco animando*, *cresc.*).
- **Oscilación con puntillo** (corchea con puntillo + semicorchea repetidas sobre dos notas a
  distancia de 2.ª menor): el gesto «misterioso», sobre armonías disonantes (°7, napolitana).

## 3. Bajo y armonía

- Bajo **muy lento**: blancas (2 por compás), por grados, a menudo **cromático descendente**
  (lamento) o ascendente en la secuencia (sol–sol♯–la–si♭).
- **Un acorde por medio compás**; la cadencia, cuatro.
- Color: 7.º disminuido sobre la sensible del V (c. 7), **napolitana** antes de la cadencia final
  (c. 13), 6.ª menor (si♭) en la secuencia.
- El piano sostiene acordes (como un órgano o la cuerda del ripieno): **casi no tiene ritmo propio**;
  da el pulso armónico y deja todo el movimiento al violín.

## 4. La fórmula de cadencia (estribillo)

`4̂ (corchea) · 3̂ · 2̂ (semicorcheas) | 7̂ (corchea con puntillo) · 1̂ (semicorchea) | 1̂ larga`
— sobre ii°6 (o iv6) → V → i. Aparece en los c. 6, 12 y 14: la repetición de la misma fórmula **es**
el sello del movimiento.

## 5. Dinámica y agógica

- *pp* al empezar; **dinámica en eco dentro del compás** (crescendo en la 1.ª mitad, *p* en la 2.ª)
  durante la secuencia descendente.
- *poco animando* en la secuencia ascendente (♩ 40 → 44) hasta la cima *f*; *pp* súbito tras la cadencia.
- *rit. molto* final (♩ 34 → 20) con calderón.

## 6. Medidas (perfil_estilo) — rellenar con el corpus `vivaldi-lento`

Ver `repertorio/perfiles/vivaldi-lento.md` cuando el corpus esté medido.

## 7. Receta para un «nuevo largo» a lo Vivaldi

1. **12–16 compases** en 4/4 Largo, tonalidad menor, ♩ ≈ 40.
2. **Período 1**: célula de apertura (bordadura o tetracordo) dos veces; secuencia descendente por
   grados sobre bajo de lamento (cromático o diatónico) de 3 compases; fórmula de cadencia.
3. **Período 2**: gesto contrastante sobre una disonancia (°7 o 6.ª aumentada), después **Monte**
   (secuencia ascendente de 3–4 peldaños con *animando*), cima *f*, fórmula de cadencia.
4. **Coda**: color napolitano o modal, *rit. molto*, la fórmula por tercera vez, calderón.
5. **Acompañamiento**: acordes tenidos (blancas/negras) en registro medio, bajo en blancas; sin
   figuración propia salvo en las cadencias.
6. **Ornamentos**: trinos en las notas largas de la secuencia (`\trill`), oscilaciones en fusas.

## 8. Qué no copiar

- No re menor; no abrir con re-mi-fa-mi; no repetir la secuencia si♭-la-sol-fa / la-sol-fa-mi.
- La fórmula de cadencia y el bajo de lamento **son patrimonio común**: se usan con otras notas.
