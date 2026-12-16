# Revisiones del propio autor: pares «primera versión / versión definitiva»

Investigación del 16-12-2026. Objetivo: tener **revisiones buenas con respuesta conocida**. Son piezas breves en las
que el propio compositor rehízo una versión anterior, y la definitiva es la que publicó o dio por buena. Sirven para
probar si un juez o evaluador prefiere la versión definitiva.

Requisitos del encargo: piezas de 12 a 80 compases, para teclado o para instrumento solista y teclado, barrocas,
clásicas o románticas, con **las dos versiones** en un formato simbólico legible por máquina y con licencia abierta.

## Resumen

- **19 pares legibles por máquina**, cada uno en su carpeta con los ficheros originales y un `fuente.md`:
  - **18 de J. S. Bach** (MusicXML y MIDI de Tobis Notenarchiv, licencia **CC BY-NC-SA 4.0**):
    - 10 de teclado manual: preludios y fugas de *El clave bien temperado* I y II, de sus versiones tempranas a las
      definitivas;
    - 8 de órgano: 2 corales del *Orgelbüchlein* y 6 corales de Leipzig (versión de Weimar → revisión de Leipzig).
  - **1 de Schubert** («Nähe des Geliebten», D 162): voz y piano, en LilyPond de Mutopia y en **dominio público**.
- **No hay ningún par romántico de piano solo ni de instrumento y piano en formato simbólico abierto.** Los casos
  románticos que se conocen (Schumann, Chopin, Liszt, Mendelssohn) y los clásicos (Mozart) solo existen en PDF o en
  facsímil: ver la lista del final.
- **Licencia:** todo lo de Bach es «no comercial». Vale para la investigación interna del proyecto, pero no es libre
  en sentido estricto. Solo el par de Schubert es de dominio público.

## Tabla de pares

Columnas:
- **Compases:** primera versión → definitiva.
- **Idénticos:** compases con las mismas notas en las mismas posiciones, tras alinear las dos versiones.
- **% conservado:** porcentaje de las notas de la primera versión que siguen en algún compás de la definitiva.
- **Tamaño del cambio:**
  - *grande*: la longitud cambia un 25 % o más, o se conserva menos del 80 % de las notas;
  - *medio*: menos de la mitad de los compases quedan idénticos;
  - *pequeño*: el resto.
- **Confianza:** seguridad de que la primera es anterior y de que la definitiva es la que el compositor dio por buena.

Todo lo medido sale de código propio que lee el MusicXML.

| Carpeta | Pieza | Versiones | Formato | Licencia | Compases | Idénticos | % conservado | Tamaño del cambio | Confianza |
|---|---|---|---|---|---|---|---|---|---|
| `bach-bwv846a-846-preludio-do` | Bach, preludio en do M | BWV 846a (*Clavierbüchlein* W. F., 1720) → 846/1 (*Clave bien temperado I*, 1722) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 27 → 35 | 19 | 87 | grande (final alargado) | alta |
| `bach-bwv847a-847-preludio-dom` | Bach, preludio en do m | 847a (*Clavierbüchlein*) → 847/1 (CBT I) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 27 → 38 | 24 | 97 | grande (coda Presto–Adagio–Allegro añadida) | alta |
| `bach-bwv851a-851-preludio-rem` | Bach, preludio en re m | 851a (*Clavierbüchlein*) → 851/1 (CBT I) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 15 → 26 | 12 | 96 | grande (segunda mitad alargada) | alta |
| `bach-bwv855a-855-preludio-mim` | Bach, preludio en mi m | 855a (*Clavierbüchlein*) → 855/1 (CBT I) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 23 → 41 | 0 | 88 | grande (melodía nueva sobre el bajo y Presto añadido) | alta |
| `bach-bwv870a-870-preludio-do` | Bach, preludio en do M | 870a → (870b, copia de Londres) → 870/1 (CBT II) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 17 → 34 | 1 | 81 | grande (duplicado) | alta |
| `bach-bwv872a-872-preludio-dos` | Bach, preludio en do M → do♯ M | 872a/1 → 872/1 (CBT II) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 51 → 51 | 16 | 66 | grande, **en buena parte de notación** (arpegios abreviados en la temprana) | alta |
| `bach-bwv872a-872-fuga-dos` | Bach, fughetta en do M → fuga en do♯ M | 872a/2 → 872/2 (CBT II) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 19 → 35 | 2 | 63 | grande (ampliada) | alta |
| `bach-bwv875a-875-preludio-rem` | Bach, preludio en re m | 875a («Praeambulum») → 875/1 (CBT II) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 43 → 61 | 16 | 87 | grande (pasajes alargados) | media-alta |
| `bach-bwv902-884-fuga-sol` | Bach, fughetta → fuga en sol M | 902/2 → 884/2 (CBT II) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 60 → 72 | 12 | 72 | grande (desarrollo reescrito, final alargado) | alta |
| `bach-bwv901-886-fuga-lab` | Bach, fughetta en fa M → fuga en la♭ M | 901/2 → 886/2 (CBT II) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 24 → 50 | 16 | 98 | grande (continuada hasta duplicarla, a 4 voces) | alta |
| `bach-bwv620a-620-christus-der-uns-selig-macht` | Bach, «Christus, der uns selig macht» (órgano) | 620a → 620 (*Orgelbüchlein*) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 25 → 25 | 4 | 84 | medio (detalle en todas las voces) | media |
| `bach-bwv630a-630-heut-triumphieret` | Bach, «Heut' triumphieret Gottes Sohn» (órgano) | 630a → 630 (*Orgelbüchlein*) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 27 → 28 | 21 | 98 | pequeño (finales de verso) | media-baja |
| `bach-bwv658a-658-von-gott-will-ich-nicht-lassen` | Bach, «Von Gott will ich nicht lassen» (órgano) | 658a (Weimar) → 658 (Leipzig, P 271) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 29 → 30 | 6 | 94 | medio | alta |
| `bach-bwv659a-659-nun-komm-der-heiden-heiland` | Bach, «Nun komm, der Heiden Heiland» (órgano) | 659a (Weimar) → 659 (Leipzig) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 34 → 34 | 13 | 94 | medio (ornamentación) | alta |
| `bach-bwv660a-660-nun-komm-trio` | Bach, «Trio super: Nun komm…» (órgano) | 660a (lectura anterior) → 660 (Leipzig) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 42 → 42 | 30 | 97 | pequeño | alta |
| `bach-bwv665a-665-jesus-christus-unser-heiland` | Bach, «Jesus Christus, unser Heiland» (órgano) | 665a (Weimar) → 665 (Leipzig) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 52 → 52 | 23 | 98 | medio | alta |
| `bach-bwv666a-666-jesus-christus-alio-modo` | Bach, «Jesus Christus… alio modo» (manualiter) | 666a (Weimar) → 666 (Leipzig) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 38 → 38 | 20 | 96 | pequeño | alta |
| `bach-bwv667b-667-komm-gott-schoepfer` | Bach, «Komm, Gott Schöpfer» (órgano) | 667b (borrador de Weimar) → (667a, copia en limpio) → 667 (Leipzig) | MusicXML + MIDI | CC BY-NC-SA 4.0 | 27 → 27 | 7 | 95 | medio | alta |
| `schubert-d162-naehe-des-geliebten` | Schubert, «Nähe des Geliebten» (voz y piano) | 1.ª versión (1815, manuscrito) → 2.ª (op. 5 n.º 2, publicada en 1821) | LilyPond (las dos en un `.ly`) + MIDI + PDF | dominio público | ~10 por estrofa | — | — | pequeño (introducción, piano, dos notas de la voz) | alta |

Hay dos cadenas de tres estados (870a → 870b → 870 y 667b → 667a → 667): la versión intermedia va en la misma
carpeta y su papel se explica en su `fuente.md`.

## Cómo están los ficheros

- **Tobis:** cada `.zip` contiene un único `.xml` (MusicXML 2.0, `score-partwise`) y nada más; además hay un `.mid` por versión. No hay que
  ejecutar nada de lo descargado. Para leerlos, `python -I` desde fuera de la carpeta, pasando la ruta como argumento.
- **Varios ficheros traen preludio y fuga juntos** (846, 847, 851, 855, 870, 870a, 872, 872a, 875, 884, 886, 901 y
  902). Cada `fuente.md` dice qué compases del fichero forman la pieza del par. Las carpetas solo guardan los ficheros
  originales; si hace falta extraer el movimiento, hay que hacerlo fuera, en otra carpeta.
- **Transporte:** 872a está medio tono por debajo de 872, y 901 una tercera menor por debajo de 886.
- **Numeración:** en 659 y 660a, Tobis numera los compases a partir de 656/657. Hay que usar la posición, no el
  número.
- **872a/1:** los cc. 1–24 de la temprana están escritos como acordes con «arpeggio». En la definitiva la figuración
  está escrita entera: esa diferencia es de notación.
- **Cuidado con Tobis:** las páginas de los cuadernos (*Clavierbüchlein* de W. F., *Notenbücher* de Anna Magdalena de
  1722 y 1725) enlazan muchas veces el mismo fichero que la versión definitiva, **no la versión del cuaderno**.
  Comparadas nota a nota, las partitas 3 y 6 del cuaderno de 1725 y las suites francesas 2, 3 y 4 del de 1722 son
  idénticas a la definitiva; la suite 5 difiere en un compás. La suite 1 (BWV 812) difiere en 15 de 169 compases: Tobis
  no explica si es la lectura del cuaderno. Es una pista sin confirmar, no un par. Solo valen como versión temprana los
  ficheros con letra («846a», «855a», «667b»…).

## Descartados o dudosos (hay fichero simbólico, pero no entran)

| Caso | Motivo |
|---|---|
| BWV 850a → 850/1 (preludio en re M) | La copia del *Clavierbüchlein* está incompleta: el final del fichero de Tobis lo completó un editor, Hermann Keller. |
| BWV 772 / 772a (Invención 1 con tresillos) | 772a es una variante que Bach añadió después en el autógrafo de 1723. Las ediciones toman 772 como texto principal y no está claro cuál «dio por buena». |
| BWV 924 / 924a (preludio en do M) | 924a puede ser de W. F. Bach (IMSLP: «possibly by W. F. Bach»). |
| BWV 902a | Es la versión temprana del preludio de 902 (no del de 884) y es casi otra pieza (otro compás). |
| BWV 870a/2 → 870/2 (fuga en do M) | La definitiva tiene 83 compases (pasa de 80). |
| BWV 653b, 653a → 653 («An Wasserflüssen Babylon») | La definitiva tiene 83 compases. Por lo demás es un buen par de Weimar a Leipzig; 653b está a cinco voces con doble pedal. |
| BWV 631a → 631 y 638a → 638 (*Orgelbüchlein*) | 9 y 12 compases (con anacrusa): demasiado cortos. |
| BWV 655a, 655b, 655c → 655 | No he podido aclarar la relación: 29 frente a 73 compases. |
| BWV 615a → 615 | Compás distinto (3/4 frente a 3/2) y poco material común; relación sin aclarar. |
| BWV 622a | Fragmento. |
| BWV 668a → 668 | La «definitiva» (*Vor deinen Thron*) está incompleta. |
| BWV 683a / 683 | La dirección de la revisión no está clara (683a es más larga). |
| BWV 813a, 815a, 815v, 818a, 819a | Movimientos añadidos o variantes de las suites: no son pares limpios de un mismo movimiento. 818 → 818a (suite en la m con preludio añadido) podría estudiarse movimiento a movimiento. |
| BWV 923a / 923 | Relación sin aclarar (la menor frente a si menor). |
| Corales de Arnstadt con «a» (722a, 729a, 732a, 738a…) y preludios y fugas de órgano con «a» (532a, 533a, 535a, 543a, 545a…) | Ninguno está revisado. Los corales enfrentan una versión sencilla a otra ornamentada, sin dirección clara; los preludios y fugas pasan de 80 compases. |

## Otras fuentes simbólicas revisadas sin pares útiles

- **OpenScore Lieder** (CC0, MusicXML; github.com/OpenScore/Lieder): una sola versión por canción. En *Winterreise* está
  la versión posterior de «Rast» y «Der Leiermann» y la original de «Einsamkeit», pero nunca las dos.
- **Mutopia** (LilyPond): fuera de Bach, solo D 162. Las letras «a» y «b» de las carpetas de *El clave bien temperado*
  son preludio y fuga, no versiones.
- **Mozart, sonatas en Humdrum** (Craig Sapp, desde la Alte Mozart-Ausgabe, CC BY-NC-SA): el Adagio de la K. 332
  mezcla en una sola línea pasajes «según el autógrafo» y «según las primeras ediciones», así que no da las dos
  versiones por separado.
- **Chopin, Humdrum del NIFC** (github.com/craigsapp/chopin-humdrum-nifc): codifica las primeras ediciones francesa,
  alemana e inglesa de cada obra. Sus diferencias son de pruebas y de editor, no de primera versión frente a
  definitiva. No hay autógrafos tempranos.
- **madrisan/open-scores** (LilyPond, CC BY-NC-SA): trae 772a, 901, 924a y 886, los mismos casos de Tobis.
- **Corelli op. 5 en MuseData:** licencia restringida y sin los adornos de la edición de Roger (1710).
- **Beethovens Werkstatt** (MEI, AGPL): codifica variantes genéticas dentro de manuscritos (tachaduras, estados de
  escritura), no versiones completas de piezas breves.
- **Bach Digital:** no ofrece música codificada (y su buscador tiene una barrera contra robots).
- **musescore.com:** hay transcripciones de 846a y otras, pero exige cuenta para descargar; no se ha usado.

## Candidatos solo en PDF o facsímil (de segunda)

| Caso | Qué cambia | Dónde | Nota |
|---|---|---|---|
| Schumann, *Davidsbündlertänze* op. 6 (1837 → 1850) | Indicaciones, repeticiones, firmas «F.» y «E.», algunos compases; piezas de 20 a 80 cc. | IMSLP: primera edición (Friese, 1837) y segunda (Schuberth, 1850/51) | El caso romántico más claro: la segunda edición es la revisión del autor. |
| Schumann, Impromptus op. 5 (1833 → 1850), *Kreisleriana* op. 16 (1838 → 1850), Estudios sinfónicos op. 13 (1837 → 1852) | Revisiones de la segunda edición | IMSLP | Movimientos más largos; hay que elegir los que entren en 80 cc. |
| Mozart, Sonata K. 332, Adagio | Reexposición muy ornamentada en la primera edición (Artaria, 1784) frente al autógrafo | IMSLP (autógrafo y Artaria); NMA en la Digital Mozart Edition | 40 cc. Es una revisión del autor para imprenta; definitiva = primera edición. |
| Mozart, Sonata K. 330, Andante cantabile | La primera edición añade una coda de cuatro compases | ídem | Cambio pequeño y localizado. |
| Mozart, Sonata K. 457, Adagio | Más adornos en la primera edición que en el autógrafo | ídem | Por comprobar. |
| Chopin, Mazurca op. 7 n.º 4 | Versión temprana (c. 1824) frente a la publicada (1832–33) | Chopin Online Variorum Edition (chopinonline.ac.uk), IMSLP | Por comprobar que la temprana está en facsímil. |
| Chopin, Nocturno op. 9 n.º 2 | Variantes que Chopin añadió después en ejemplares de alumnos | Variorum; ediciones críticas | No es primera frente a definitiva, sino definitiva frente a ornamentación posterior. |
| Liszt, *Consolations* (S. 171a, 1844–49 → S. 172, 1850) | Revisión y reordenación para la edición | IMSLP | Por comprobar qué piezas de S. 171a son versiones de las de S. 172. |
| Mendelssohn, *Lieder ohne Worte* | Autógrafos de álbum anteriores a la edición | IMSLP y bibliotecas | Sin casos concretos comprobados. |
| Bach, Invenciones y sinfonías | Versiones del *Clavierbüchlein* («Praeambulum», «Fantasia») frente al autógrafo de 1723 | IMSLP (NBA V/5, ed. Plath, escaneada) | Tobis no las tiene como versiones aparte. |
| Bach, Suites francesas | *Notenbuch* de Anna Magdalena de 1722 (incompletas) frente a copias posteriores | NBA V/8 | Definitiva sin autógrafo en limpio. |
| Bach, Partitas 3 y 6 | *Notenbuch* de 1725 frente a la *Clavier-Übung I* (1731), publicada por Bach | facsímil del *Notenbuch*; NBA | Buen caso de definitiva publicada; movimientos de 20 a 120 cc. |
| Bach, BWV 846a | (ya está en simbólico) | IMSLP: edición tipográfica de Pierre Gouin, CC BY-SA 4.0 (PDF) | Alternativa libre en PDF a la versión de Tobis. |
| Beethoven, *Para Elisa* WoO 59 | Revisión de 1822 reconstruida por Barry Cooper | edición moderna con derechos | No sirve: no es abierta y Beethoven no la publicó. La versión de 1810 está en Mutopia. |
| Schubert, lieder con varias versiones (p. ej., «Die Forelle» D 550) | Versiones sucesivas | Alte Gesamtausgabe (dominio público, IMSLP) | Voz y piano. |

## Uso previsto y límites

- Son pares para ver si un juez **prefiere la versión revisada**. Casi todos son barrocos y de Bach: miden si el juez
  reconoce las mejoras de un maestro, no el gusto romántico del proyecto.
- Varios cambios son sobre todo **de longitud** (846, 847, 851, 870, 872/2, 875, 886): un juez que premie la extensión
  acertaría sin entender nada. Los pares de longitud igual (620, 659, 660, 665, 666, 667, 872/1) son la prueba más limpia.
- 855 es un caso especial: la definitiva añade una melodía a un esqueleto armónico.

## Código

`codigo/`: los scripts con los que se midieron los pares (lectura del MusicXML, alineación de compases, notas conservadas) y `pairs.json`, la lista de pares. `medir.py` mide la prueba 17 (idiolecto y eventos para el AMT).

## Fuentes de Tobis Notenarchiv (no versionadas)

Los MusicXML (`BWV_*.zip`) y sus `BWV_*.mid` de Tobis Notenarchiv tienen licencia CC BY-NC-SA 4.0, que no es
libre: no se versionan (`.gitignore`), igual que `amt/eventos-autor.json`, que se extrae de ellos. Para repetir la
prueba, se descargan en local en cada carpeta `bach-*/` desde el enlace de su `fuente.md`
(«Quelle: www.tobis-notenarchiv.de»). Los resultados y las medidas que hay aquí son propios.
