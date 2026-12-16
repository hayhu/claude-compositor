# H8 · Componer desde modelos reales

> Reto del usuario (13-12-2026): construir un sistema capaz de componer obras **nuevas** que se acerquen
> a modelos reales — el *Arioso* de Bach, los movimientos lentos de Vivaldi, Dvořák y otros — «pensando
> como un compositor, no como un modelo de lenguaje».

## 1. Qué cuenta como conseguido

Para cada modelo (Bach-*Arioso*, Vivaldi-*Largo*, Dvořák):

1. **Prueba del falsificador.** Varios críticos independientes reciben dos fragmentos a ciegas (el
   auténtico y el nuestro, en orden aleatorio) y deben decir cuál es el del maestro y por qué. El
   reto se cumple cuando no aciertan mejor que el azar (≤ 60 % en ≥ 5 pruebas) y sus razones ya no
   señalan defectos concretos de la nuestra.
2. **Rúbrica.** El crítico de F9, puntuando a ciegas ambas, deja una diferencia ≤ 0,5 y la nuestra ≥ 3,5.
3. **Perfil de estilo.** `perfil_estilo.py comparar` frente al grupo del corpus: distancia ≤ 0,15 y
   ninguna medida clave (ritmo armónico, bajo, figuras, disonancias) fuera del margen.
4. **Sin copia.** Ninguna célula de 6 notas (intervalos y ritmo) coincide con el modelo; ni el bajo
   ni el esqueleto melódico reproducen más de 2 compases seguidos del modelo.
5. **El juez final es el usuario**, en una escucha a ciegas que mezcle modelos y obras nuevas.

## 2. Cómo trabaja un compositor (y por qué el método anterior no basta)

El método H1–H6 escribe la música de fuera adentro: un plan de secciones y tensiones, y la melodía
nota a nota encima. Los compositores barrocos y románticos trabajaban de dentro afuera:

- **Un idioma de fórmulas compartidas.** El barroco y el galante se aprendían con *partimenti* y
  esquemas (Romanesca, Prinner, Fonte, Monte, Quiescenza…: Gjerdingen, *Music in the Galant Style*).
  Un esquema es un par bajo-melodía que todos usaban: emplearlo no es copiar a nadie, es hablar el
  idioma. Una obra es una cadena de esquemas con una dirección.
- **Bajo primero.** La armonía nace del bajo (bajo continuo, regla de la octava, secuencias por
  quintas), no de una lista de cifrados.
- **Esqueleto y disminución.** La melodía es un esqueleto sencillo (una nota estructural por pulso o
  por medio compás, en contrapunto correcto con el bajo) adornado después con figuras: notas de paso,
  bordaduras, arpegios, apoyaturas, retardos.
- **Texto escondido.** Las melodías que cantan nacen de palabras (el *Arioso* viene de una cantata;
  Dvořák compuso canciones). Escribir un pequeño poema y poner la melodía sobre él da respiraciones,
  acentos y frases que hablan.
- **Bocetos y elección.** Varias versiones de cada frase; se elige con criterio, no la primera.
- **Interpretación.** Una obra se oye a través de un intérprete: respira, frena en las cadencias.
  Las grabaciones reales enseñan cuánto.

## 3. Piezas del sistema

| Pieza | Para qué | Estado |
|---|---|---|
| `herramientas/perfil_estilo.py` | Medir ~55 rasgos de estilo y comparar con un corpus | hecho |
| `repertorio/corpus.toml` + `repertorio/corpus/` | Corpus medido: 19 piezas en barroco-cantabile (8), vivaldi-lento (9), dvorak-lirico (6) | hecho |
| `herramientas/alinear_audio.py` | Alinear una grabación real con la partitura (croma + ataques, DTW) → tempo y rubato reales | hecho (validado con el *Arioso*: `docs/h8/arioso-tempo-real.md`) |
| `references/modelos/<modelo>.md` | Análisis de compositor de cada modelo | *Arioso* y *Largo* RV 356 hechos |
| `references/esquemas.md` | Esquemas barrocos y galantes, regla de la octava, recursos «nacionales» románticos | hecho |
| `references/disminucion.md` | Catálogo de figuras de adorno sobre un esqueleto, por estilo | hecho |
| `herramientas/esqueleto.py` | Contrapunto del esqueleto con el bajo (`comprobar`) y que la disminución lo respete (`fidelidad`) | hecho |
| `herramientas/no_copia.py` | Coincidencias de células (6 notas en la melodía, 8 en el bajo) con el modelo; excluye escalas, arpegios y progresiones por quintas | hecho |
| `herramientas/falsificador.py` | Pares a ciegas (solo melodía y bajo, sin indicaciones) para jueces expertos; `revelar` calcula el acierto | hecho |
| `references/adn/` | Biblioteca de «ADN» de compositores: 67 fichas (16 barroco y clasicismo, 27 romanticismo y s. XX, 24 cine) y un índice | hecho |
| `references/autenticidad.md` | Lo que delata un pastiche, ronda a ronda del falsificador, y cómo evitarlo | hecho (4 rondas) |
| Modo «modelo» en la skill | Sección «Modo modelo» de `SKILL.md`: ADN + modelo + autenticidad; bajo primero; un procedimiento central; perfil y no-copia; falsificador antes de F9 | hecho |

## 4. Diario

- 13-12: corpus descargado (Mutopia: Bach *Air*, *Brandenburgués* 1, Händel *Cara sposa*, Vivaldi
  op. 3 y *Estaciones*, Dvořák op. 75, op. 96, 9.ª; Grieg). Grabaciones reales de los libros Suzuki
  del usuario (solo para medir; no se copian al repositorio). Primer análisis del *Arioso*:
  `references/modelos/arioso-bach.md`.
- 13-12: tempo real del *Arioso* (grabación Suzuki, alineada con `alinear_audio.py`): ♩ ≈ 29 de media
  (la partitura dice ♪ = 63); los 2 últimos pulsos de cada frase, al 86 %; el calderón final, al 65 %;
  el pasaje hacia el *f* acelera al 114 %. La grabación repite la 1.ª parte y no la 2.ª
  (`repertorio/arioso-bach-franko-rep1.ly`).
- 13-12: «Arioso en re» (`obras/2026-12-13-arioso-en-re/`), primera obra del modo modelo, a mano:
  plan por esquemas (apertura 5̂-4̂-3̂, cadena de 7.as por quintas, Monte cromático hasta vi, Fonte,
  semicadencia 6/4–5/3, vuelta con cadencia rota y IV con 7.ª rebajada); esqueleto de 44 notas
  comprobado; texto escondido de 10 octosílabos; disminución propia (nota larga + bordadura, caída
  y subida, en lugar de la subida y caída de Bach).
  Lo que enseñaron las medidas: la primera disminución, en arpegios, daba 43 % de terceras
  (corpus: 12 %) y frases de 88 pulsos sin respirar (corpus: 21); el analizador marcaba poca
  variedad rítmica, que el *Arioso* de Bach no tiene. Reescrita por grados, con respiraciones y
  7 compases de ritmo variado: distancia de estilo 0,06 → **0,00**, fidelidad al esqueleto 100 %,
  sin copia frente a 8 piezas barrocas, 0 errores.

- 13-12: **resultados del falsificador** (jueces nuevos en cada par, solo con los ficheros A/B, nombres neutros):

  | Obra | Versión | Pares válidos | Acierto del juez | Criterio (≤ 60 %) |
  |---|---|---:|---:|---|
  | Arioso en re | v1 | 6 | 100 % | no |
  | Arioso en re | v2 | 7 | 71 % | no |
  | Arioso en re | v3 | 6 | **50 %** | **sí** |
  | Largo en do | v1 | 6 | **50 %** | **sí** |
  | Romanza en sol (Dvořák) | v1 | 5 | 80 % | no |
  | Romanza en sol (Dvořák) | v2 | 5 | **60 %** | **sí, en el límite** |
  | Largo en do | v3 (tras 2 críticas) | 5 | **60 %** | **sí, en el límite** |

  Lo que delata cada vez está en `references/autenticidad.md`. Las dos lecciones mayores:
  - el esqueleto de **una** obra se lee como cliché frente al resto del compositor: hay que imitar el idioma (ADN), no el armazón (Romanza v1);
  - al corregir lo plano se cae en el **catálogo**: un color central, no un recurso por compás (Romanza v2).
- 13-12: **críticas F9.** Las notas (arioso 3,25; Largo 2,9) caen sobre todo por la realización del piano:
  - unísonos con el solista;
  - 7.as y sensibles duplicadas;
  - octavas con voces interiores, que el analizador no mira.

  Corregidas en el arioso v3.2 y el Largo v2.
- 13-12: investigación guardada en `docs/investigacion/`:
  - si nos sirve la biblioteca de ADN;
  - qué haría falta para que las melodías enganchen.

### Escucha a ciegas (14-12-2026)

Kit `h8` montado con las tres imitaciones y sus tres modelos, piezas completas: `docs/evaluacion-h8.md`.
Escuchado: el usuario acierta 3 de 5 (60 %). **El Arioso en re pasa por auténtico**; la Romanza
y el Largo en do son detectados (nota 3); el Vivaldi auténtico pasa por imitación (nota 4).
Ver `docs/evaluacion-h8/resultados.md`.
