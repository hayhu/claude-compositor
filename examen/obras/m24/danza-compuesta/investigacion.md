# Investigación: Tarantela en sol menor (examen m24, `danza-compuesta`)

> F1. Técnicas concretas y de dónde vienen. Se emulan técnicas, **nunca** temas ni pasajes.
> Independencia del examen: no se abre `examen/referencias.toml`, `examen/claves/`, `examen/respuestas/`,
> `repertorio/corpus-examen.toml` ni `repertorio/corpus/examen-*`.

## Perfil de estilo leído

- `references/estilos/romantico.md` (romántico, el del encargo) y la ficha de la tarantela, `caracteres.md` §2 y §0
  («cómo no sonar a organillo»): 6/8, ♩. = 132–144 en la ficha (aquí 112, por el encargo); el *Maggiore* o una
  sección *cantabile* como contraste; el error típico es el 6/8 de corcheas iguales sin articulación ni respiración.
- Del paquete rápido: pocos materiales que vuelven, una capa cambiada debajo en cada regreso, superficie rica (bajo
  con varios ritmos, armonía casi en cada compás, una capa más rápida que el pulso antes del clímax).

## Obra real de andamio (`proc.andamio`)

- **R. Schumann, *Wilder Reiter*, op. 68 n.º 8** (la menor, 6/8, rápido; `repertorio/corpus/schumann-op68-8.ly`,
  leído con `partitura_texto.py`). Es la danza rápida en 6/8 y en menor del corpus de duración más parecida
  (24 c. sin repeticiones, 32 con ellas). No se toma ni una nota.
- Esqueleto: A 8 c. (la menor, 4 + 4, la segunda frase con cadencia a la tónica) repetido con signo – B 8 c. en
  fa mayor (VI), con el tema **en la mano izquierda** – A 8 c. *da capo*.
- Mapa de repeticiones: A vuelve literal dos veces (repetición de signo y *da capo*): la sección entera repetida
  igual, que en una obra de 45 s el canon solo admite como regreso lejano (`rep.sin-cambio`). En B **cambia el
  portador**: la célula pasa al bajo, y arriba quedan los acordes.
- Su bajo: en A, bajo y acorde en el 1 y el 4 (negra–corchea) bajo un canto en corcheas continuas: el motor va
  arriba y el bajo marca el paso; las sf en el 1 de los c. 2–3 marcan el bordado del canto. En B el bajo es el
  tema, y la quietud está arriba.
- Qué tomo (forma, no notas): el motor de corcheas en el canto con el bajo marcando el paso; B en el relativo mayor
  con **cambio de portador** (aquí el tema de B lo canta el piano y luego el violín); A′ más corto. Qué cambio: el
  regreso no es *da capo* literal (`rep.regreso`): vuelve con otro bajo.

## Tres rasgos técnicos que emularemos (`proc.rasgos`)

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **El bajo como línea bajo un canto que gira en una nota**: mientras el violín borda el Re (5̂) en corcheas, el bajo sube por grados (Sol–Fa♯–La–Si♭–Do), oblicuo con el canto; en el regreso, el mismo canto sobre un bajo que **baja** (Sol–Fa–Mi♭–Re, el tetracordo del lamento): la armonía cambia porque cambia el bajo | Beethoven (banco §3: «la célula se fragmenta y se transforma»; las transiciones son música); el andamio (el bajo marca el paso bajo el motor) | A (c. 1–5) y A′ (c. 31–34) |
| 2 | **Una célula que se aumenta y se disminuye**: el bordado Re–Do–Re y el suspiro de semitono Mi♭–Re (♭6–5) de la cabeza vuelve en B aumentado a negras con puntillo ligadas que cruzan la barra (Mi♭–Re como retardo 4–3 en si♭) y en la retransición disminuido a semicorcheas sobre el pedal de dominante | Beethoven (banco §3); Brahms (banco, «Otros referentes»: ritmo armónico y hemiolias) | B (c. 17–28), RT (c. 29–30) |
| 3 | **Hemiolia antes de la cadencia final**: dos compases de 6/8 agrupados en tres negras (3/4 sobre 6/8), con el bajo cromático Mi♮–Mi♭–Re debajo, como clímax rítmico que frena la danza antes de la cadencia | Brahms (banco: hemiolias); la ficha de la tarantela: «frenar antes de acelerar» (`caracteres.md` §2, Tensión) | coda (c. 39–40) |
| 4 | **El piano como socio, no como organillo**: en A, la m.i. lleva una línea de bajo en negra–corchea y la m.d. una voz interior en negras con puntillo que respira (no bajo y acordes a contratiempo en cada compás); en B el piano canta el tema de B | Schumann (banco: «voces interiores del piano que respiran»); `caracteres.md` §0 | A, B |

## Búsquedas adicionales

- La biblioteca de ADN no tiene ficha de la tarantela; la ficha de `caracteres.md` §2 basta (forma, modo, contraste
  *Maggiore* / *Cantabile*, el error del 6/8 sin respiración). No hace falta la web.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - **Bajo inquieto en las rápidas** (Tarantela, Rondó): el bajo camina por inversiones y cambia en cada pulso.
    Aquí, el bajo repite donde el canto repite y se queda en el pedal de la retransición.
  - **Superficie pobre**: nada más rápido que la corchea, el bajo con 2–3 ritmos. Aquí: semicorcheas en la
    retransición y en la coda; el bajo con negra–corchea, negra con puntillo, corcheas quebradas en B.
  - **Repetición anidada** y **regreso quieto**: el consecuente repite el antecedente con un solo cambio (la
    cadencia); A′ vuelve con otro bajo.
  - **Sección de contraste con el ritmo de la anterior**: B con su propio pie (notas largas que cruzan la barra).
  - **ff antes de la cima**; **clímax «agudo y luego bajar»** (perfil de gusto): aquí el clímax es rítmico
    (hemiolia) y la cima (Sol5) se oye una sola vez, dentro de la hemiolia.
  - **Sensible duplicada**, **7.ª que no baja**: revisar la voz superior del piano en cada V7.
- De `memoria/perfil-gusto.md`: le gusta el piano cantando (B en el piano); los cambios bruscos de sección le
  pierden (la frontera A→B se prepara con el motor que sigue en el piano); finales que se oyen como cierre (CAP con
  la melodía en la tónica); lo que vuelve, con algo distinto (A′ con otro bajo y otra textura); techo de tempo
  (112, sin aceleraciones).
