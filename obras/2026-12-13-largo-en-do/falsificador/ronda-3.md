# Falsificador, ronda 3 (v4, escrita desde la línea) — w8k3 (c. 3–14), jueces expertos en el Barroco italiano

| Par | Pieza auténtica | Respuesta | Confianza | Acierto |
|---|---|---|---:|---|
| par-1 | vivaldi-rv519-largo | A | 80 | sí |
| par-2 | vivaldi-rv310-largo | B | 66 | sí |
| par-3 | vivaldi-rv578-larghetto | B | 65 | sí |
| par-4 | vivaldi-invierno-largo | A | 65 | sí |
| par-5 | vivaldi-rv549-largo | A | 70 | sí |
| par-6 | vivaldi-primavera-largo | A | 85 | reconocida (descartada) |

Pares válidos: 5. Acierto del crítico: **100 %** (éxito del falsificador si ≤ 60 % con ≥ 5 pares).

**Peor que la ronda 2 (60 %): los 5 jueces válidos aciertan.** El del par 6 reconoció *La primavera*.
El del par 3 avisó de una fuga: CLAUDE.md, que los subagentes cargan, nombra el «Largo en do», y el
extracto estaba en do menor. Desde esta ronda, `falsificador.py` transporta la obra propia a la
tonalidad de cada pieza auténtica.

Delatores en los que coinciden (los jueces no se conocen entre sí):
- **Catálogo de recursos.** En 12 compases salen tetracordo de lamento, progresión, 7.ª disminuida
  sobre mi, re♭ napolitano, bajo cromático y arpegio disminuido en picado, «cada cosa una vez»
  (4 de 5 jueces). «El Barroco italiano gasta estos recursos uno por cadencia.»
- **El chelo dobla el bajo a la octava** en las cuatro blancas del lamento (c. 3–4 de la obra), en
  lugar de hacerle retardos 7–6 (3 jueces).
- **Plantillas literales.** El grupeto repetido en cada grado del lamento, y la caída de octava
  sol4–sol3 del c. 8–9 (tamburo) repetida (4 jueces).
- **El final hundido.** La voz superior baja en arpegio hasta si2 con el bajo en silencio y cierra
  en el registro del bajo (c. 13–14), un ámbito de si2 a mi♭5 imposible para una sola voz (4 jueces).

Lo que les pareció auténtico en Vivaldi:
- la economía: un acorde durante muchos pulsos, «paciencia armónica»;
- el gesto raro o desproporcionado: 7 compases de unísono cromático, 4 sin bajo, bassetto;
- la figuración idiomática del violín (bariolage, pedal de cuerda al aire);
- la repetición literal como eco (forte/piano), que en Vivaldi no delata.
