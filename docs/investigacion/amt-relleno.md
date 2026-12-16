# Relleno de piano con el Anticipatory Music Transformer, sin entrenar

Estudio del 16-12-2026, rama `h9`. Es una línea de investigación paralela al compositor: no se han tocado `obras/`,
`herramientas/`, las reglas ni los juicios, y no se ha lanzado ningún juez. Código en
[amt-relleno/](amt-relleno/); lo generado, en `salida/amt-relleno/` (fuera de git).

## Pregunta

¿Vale la pena un modelo musical especializado como **escritor de la textura del piano**? El reparto sería este:
- Claude escribe la forma y el dúo melodía–bajo (método 2);
- el modelo rellena el piano;
- los evaluadores eligen entre varias versiones.

La pregunta de fondo era si merecía la pena reentrenar un modelo en la GPU de este equipo (GTX 1060, 6 GB). Antes se
prueba lo barato: el AMT que ya estaba instalado para la prueba 20, sin entrenar.

## Respuesta corta

- **No.** El AMT tal cual no mejora el piano del Nocturno de las dos orillas v2 (el control). En el mejor caso lo
  iguala:
  - El control queda fuera de P10–P90 en 28 de 195 medidas, frente a los 60 maestros lentos.
  - Las 9 texturas sin restricciones quedan fuera en 28–41.
  - Con dos restricciones en el muestreo (Br), en 25–37. La mejor, 25, es la mejor de 4 semillas.
  - Los propios maestros quedan fuera en una mediana del 15–20 % de las medidas, unas 29–39 de 195 (estudio de
    perfil). Una diferencia de 3 medidas está dentro del ruido.
- **Lo único que arregla de verdad** es la racha de compases con la misma figura en el piano (`car.figura_racha`,
  P91 en el control). Para eso basta una regla.
- **Lo que estropea sin restricciones:**
  - el piano por encima del violonchelo o doblándolo (`oficio.encima`, `global.doblaje`);
  - paralelas en las voces interiores;
  - aberturas imposibles para una mano;
  - pocos cambios de acorde por compás.

  El piano de Lakh MIDI es pop y no está escrito para dos manos.
- **Lo que ninguna restricción arregla es la memoria corta.** El modelo ve unos 340 eventos, unos 25 s. Cuando vuelve el
  tema, escribe otro acompañamiento (`rep.tema_patron` en P6 en 7 de 13 texturas). Los maestros mantienen el patrón
  en el regreso. Es la dimensión A del [perfil fuera de banda](perfil-fuera-de-banda.md), la que más nos separa, y el
  AMT la empeora.
- **Reentrenar no compensa.** Afinar el AMT con repertorio clásico podría arreglar el estilo y la escritura a dos manos,
  pero no la ventana. En la 1060 solo cabe LoRA, en fp32 (Pascal no acelera fp16), y no hay un corpus grande de cuerda y
  piano alineado. Como mucho, se llegaría a lo que Claude ya escribe con las reglas. **Se cierra esta línea.**

## 1. Método

**Modelo.** stanford-crfm/music-medium-800k: 360 M de parámetros, entrenado con Lakh MIDI, Apache 2.0. Corre en
`tools/amt/venv`, en CPU (el torch del venv es de CPU).

**Generación** (`generar.py`). Es el muestreo de `anticipation.sample.generate`, reimplementado sin instalar el paquete:
- los controles entran en la secuencia 5 s antes de sonar;
- el tiempo se relativiza a la ventana;
- núcleo top-p = 0,95;
- se añade una caché de claves y valores: sin ella, en CPU, cada token costaría segundos.

El tercer token solo puede ser piano, en fa1–do7, o un silencio. Cada Nocturno completo (150 s) tarda 2–17 min en el
i5-8400, según cuántas notas escriba el modelo.

**Variantes.** Los controles son lo que el modelo recibe y no puede cambiar.

| Variante | Controles | Notas |
|---|---|---|
| A | la melodía | el modelo pone todo el piano, bajo incluido |
| B | la melodía y el bajo del dúo | el bajo es la nota más grave de la m. i. en cada pulso; vuelve a la m. i. en la partitura |
| Bp | como B | con la introducción original (c. 1–2) como comienzo dado |
| Br | como B | el piano no sube a la altura de la melodía que suena (ni de la que viene o acaba de sonar, a ≤ 1 s), y pone como mucho 4 notas por ataque |

**Hallazgo técnico.** Si el bajo se da como piano, el modelo toma el piano por el instrumento «anticipado» y no escribe
nada: así se entrenó la anticipación por instrumento. Por eso el bajo se le da como contrabajo (programa 43).

**Conversión** (`a_ly.py`). Se cuantiza a semicorcheas y se pasa por `notas_a_ly.py`. Las manos se reparten por
ataque: la m. i. lleva el bajo del dúo y lo que cabe en una 9.ª desde la nota más grave, por debajo del mi4. El
violonchelo es el original.

El **control O** es el piano original pasado por el mismo camino. Sale como la v2 (28 frente a 29 medidas fuera), así
que la conversión no sesga.

**Evaluación** (`evaluar.py`):
- `analizar.py` con `plan-v2.toml`;
- `evaluador.py --frente-a` el control;
- el perfil frente a los 60 maestros lentos, con `medir_perfil.py`, que es la copia sin cambios de `medir.py` del
  estudio de perfil. Se usan los maestros de ×½–×2 compases y el mismo filtro de medidas que su `tabla.py`.

## 2. Resultados

Las columnas de medidas dan el percentil frente a los maestros cuando la medida queda fuera de P10–P90; vacío = en banda.
«Evaluador» es la preferencia de `evaluador.py` frente al control.

| Textura | Notas | Errores | Fuera (de ~195) | figura_racha | figura_piano | encima | doblaje | par_int_100 | arm_cambios_compas | tema_patron | Evaluador |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **O (control)** | 470 | 0 | **28** | 91 | | | | | | | |
| A-s1 | 824 | 1 | 34 | | | 93 | 100 | 100 | | 6 | A (clara) |
| A-s2 | 293 | 1 | 41 | | | | | 93 | | 6 | A (leve) |
| A-s3 | 249 | 3 | 35 | | | | | | 5 | | empate |
| B-s1 | 951 | 2 | 35 | | | 98 | 100 | 98 | | 6 | A (clara) |
| B-s2 | 325 | 0 | 30 | | | | | | 2 | | empate |
| B-s3 | 280 | 0 | 41 | | | 91 | | 98 | 0 | 6 | empate |
| Bp-s1 | 378 | 0 | 28 | | 100 | | | | | | empate |
| Bp-s2 | 378 | 1 | 37 | 91 | 93 | | | | 7 | | empate |
| Bp-s3 | 378 | 0 | 32 | 91 | 100 | 91 | | | 5 | | empate |
| Br-s1 | 802 | 0 | **25** | | | | | | | 6 | A (leve) |
| Br-s2 | 346 | 0 | 28 | | | | | | 3 | | empate |
| Br-s3 | 242 | 1 | 37 | | | | | 98 | 2 | 6 | empate |
| Br-s4 | 253 | 1 | 29 | | | | | | 2 | | empate |

Lectura:

- **A (melodía sola).** Acordes placados en el ritmo del violonchelo, sobre un bajo de negra–corchea: acompañamiento de
  pop. El piano tapa la melodía y dobla sus notas.
- **B.** Las semillas varían mucho: de 280 a 951 notas. Hay texturas de coral denso (B-s1) y de arpegio de nocturno con
  9 compases vacíos al principio (B-s2).
- **Bp.** Copia el arpegio de la introducción durante toda la obra, exactamente 3 notas por pulso. `gram.figura_piano`
  queda en P100: es la fórmula que G1 castiga, llevada al extremo. Darle al modelo un comienzo bueno no le enseña a
  variar; le enseña a repetir.
- **Br.** Las restricciones quitan el piano encima y los doblajes. Br-s1 queda en banda en todas las medidas de
  textura, salvo el regreso (`tema_patron`, P6). Pero lo que sale es un piano apretado en el registro medio y grave
  (`estilo.tex_voces`, P91): no es la escritura de nocturno del control.
- **`evaluador.py`** prefiere con claridad A-s1 y B-s1, las texturas con más notas. Es su sesgo conocido («más sucesos»),
  y aquí además cambia el bajo, donde no vota bien. No se toma como veredicto.

**Br-s1 frente al control, medida a medida.**
- Solo en el control, fuera de banda:
  - la racha de figura;
  - demasiadas tonalidades;
  - cromatismo y apoyaturas largas;
  - fórmulas de catálogo y materiales por minuto.
- Solo en Br-s1, fuera de banda:
  - el regreso con otro patrón;
  - voces de la textura;
  - acentos en notas ajenas;
  - cadencias: entropía de fórmulas y llegadas distintas;
  - el bajo común.

Se cambian unos defectos por otros, con el mismo total.

## 3. Qué deja

- **El valor está donde ya estaba.** Hay que medir frente a los maestros de cada medida y que Claude sostenga la forma.
  Un modelo estadístico de superficie no aporta lo que nos falta. Lo que nos falta es memoria de la forma: regresos con
  el mismo patrón, economía motívica y cadencias repetidas. Es justo lo que peor hace un modelo de ventana corta.
- **Racha de figura.** Es lo único que el AMT hace mejor que el control. Corresponde al compositor: una regla o un aviso
  de racha máxima de la misma figura en el piano. Hoy `car.figura_racha` solo se mide.
- **Si algún día se retoma un modelo propio,** las condiciones mínimas serían estas:
  - corpus clásico de cuerda y piano, escrito a dos manos;
  - el acompañamiento del tema que vuelve se da como control, no se genera: el regreso lo decide la forma;
  - restricción de registro bajo el solista.

  Con todo eso, lo esperable sigue siendo paridad.
- **Hardware.** Para generar basta la CPU: 2–17 min por obra. La GTX 1060 no hizo falta. Para reentrenar sería la
  limitación principal.

## Apéndice. Reproducir

```powershell
python -X utf8 docs/investigacion/amt-relleno/preparar.py obras/2026-12-15-nocturno-dos-orillas/nocturno-dos-orillas-v2.ly salida/amt-relleno/nocturno-duo.json --tonalidad "fa# menor" --pulso 4. --tempo-negra 78
```
```powershell
tools/amt/venv/Scripts/python.exe -I docs/investigacion/amt-relleno/generar.py salida/amt-relleno/nocturno-duo.json salida/amt-relleno/nocturno-gen.json --variante Br --semillas 1 2 3 4
```
```powershell
python -X utf8 docs/investigacion/amt-relleno/a_ly.py salida/amt-relleno/nocturno-duo.json salida/amt-relleno/nocturno-gen.json salida/amt-relleno/ly
```
```powershell
python -X utf8 docs/investigacion/amt-relleno/evaluar.py salida/amt-relleno/ly salida/amt-relleno/evaluacion.json
```

`evaluar.py` necesita `salida/amt-relleno/maestros-lento.jsonl`: son las filas de los maestros lentos (y la del
Nocturno v2) del `medidas.jsonl` del estudio de perfil. Se regenera con su `medir.py`; aquí está la copia,
`medir_perfil.py`.
