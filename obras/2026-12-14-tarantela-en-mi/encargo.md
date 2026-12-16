# Encargo: Tarantela en mi menor

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`violin-piano`) | usuario (encargo) |
| Estilo | romántico | por defecto del proyecto; el modelo de técnica es Beethoven medio (*Kreutzer*) y las tarantelas de concierto del XIX (Wieniawski, Squire) |
| Carácter / tipo | tarantela (danza rápida) | usuario (encargo) |
| Tonalidad | mi menor; 2.º tema en sol mayor (III) y, en la reexposición, en mi mayor | usuario (mi menor); los otros, criterio: el contraste menor → mayor homónimo de `caracteres.md` §2 |
| Compás | 6/8 | usuario (encargo) |
| Tempo | *Presto*, ♩. = 138; 2.º tema de la reexposición *Meno mosso* ♩. = 104; parada *Adagio* (3 c.); *stretta* *Più presto* con *accelerando* | usuario (*Presto*); las cifras, criterio: ♩. = 132–168 en `caracteres.md` §2; 138 deja el *spiccato* tocable (≈ 7 corcheas por segundo) |
| Duración objetivo | ≈ 2 min 35 s (170 compases) | usuario: 2½–3½ min; el perfil de gusto prefiere lo breve («2:55, algo larga»): se elige el extremo inferior del encargo |
| Forma | sonatina breve (exposición con dos temas, desarrollo, reexposición con el 2.º tema en mayor, *stretta* y coda) | semilla (forma 11). Encaja con el modelo: el *Presto* de la *Kreutzer* es una forma sonata |
| Imagen poética | Despedida en un andén | semilla (imagen 12, tras descartar la 14) |
| Recurso firma | Sección en *pizzicato* con el piano llevando el canto (el 2.º tema en mi mayor, *Meno mosso*) | semilla (firma 10) |
| Modo | autónomo | usuario (encargo) |

## Petición literal del usuario

> Una Tarantela para violín y piano, en mi menor, 6/8, Presto, de unos 2½–3½ minutos. Plantilla
> violin-piano. Es la primera obra rápida del catálogo; hasta ahora todo era lento.
>
> El listón: lo que generamos suena a «una melodía decente, muy de organillo». Pide «entidad de obra
> musical». Eso significa, a la vez y no por separado: una armonía con oficio (dominantes secundarias,
> mixtura, napolitana o sexta aumentada solo donde la curva lo pida, retardos y cadencias evitadas);
> frases que no sean 4 + 4 mecánico (oración con continuación que se fragmenta y acelera,
> expansiones y elisiones); un piano con escritura real (el bajo de tarantela bien hecho y variado,
> contracantos, imitación de la célula y figura que cambia con la sección); una forma con contraste
> real entre secciones (por ejemplo, un episodio cantabile en mayor) y desarrollo de la célula;
> virtuosismo dosificado en el violín, tocable (spiccato, sautillé, dobles cuerdas puntuales y
> pizzicato); una stretta y una coda brillante con acelerando.

## Semillas tiradas y descartadas

`python -c "import random; ..."`, el 14-12-2026. El usuario fijó carácter, tonalidad, compás, tempo,
duración y plantilla: solo se tiraron forma, imagen y recurso firma.

- Forma: 11 → **sonatina breve (dos temas contrastantes)** → aceptada. Da lo que pide el encargo: un
  2.º tema que contrasta (cantabile, en mayor) y un desarrollo real de la célula. Es la forma del
  *Presto* de la *Kreutzer*, el modelo de técnica.
- Imagen: 14 → «Una oración sin palabras» → **descartada**: es lo contrario de una tarantela
  (quietud, recogimiento); obligaría a traicionar el carácter.
- Imagen (2.ª tirada): 12 → **«Despedida en un andén»** → aceptada. El motor de corcheas es la prisa
  del andén; el 2.º tema, el abrazo; el 2.º tema en mayor y *pizzicato*, la despedida; la parada
  *Adagio*, la última mirada; la *stretta* con *accelerando*, el tren que arranca.
- Recurso firma: 10 → **sección en *pizzicato* con el piano llevando el canto** → aceptada. Encaja con
  el perfil del usuario («le gusta el piano cantando») y con el *pizzicato* que pide el encargo.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Arioso en re (re mayor, 4/4, A1 A2 B1 B2 A3), Largo en do
  (do menor, 4/4, ritornello), Romanza en sol (sol mayor, 4/4, A1 A2 B A3 coda).
- **Tonalidad**: mi menor no está en el catálogo. **Compás**: 6/8 solo lo usó «El camino alto»
  (lento), fuera de las 3 últimas. **Forma**: ninguna obra es una sonatina. **Recurso firma**: nuevo
  (ninguna obra usa el *pizzicato* como sección).
- Es la primera obra rápida del catálogo. Hay otra obra en curso hoy (`2026-12-14-humoresque-en-fa`,
  fa mayor), sin fila en el catálogo: no comparte tonalidad.
- **Clímax de las dos últimas**: Romanza en sol, registral agudo y modal (Fa6 *ff*); Largo en do,
  registral (la nota más aguda del violonchelo). Esta obra usará un clímax **rítmico** (hemiolia que
  rompe el 6/8, con textura de octavas), no registral: ver `[climax]` del plan.
