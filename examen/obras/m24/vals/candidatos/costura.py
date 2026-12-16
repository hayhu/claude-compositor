"""F6, pasada v2: candidatos de la costura del regreso (c. 30–32) sobre la particella elegida (b).
a: la cabeza liquidada en el violín (Do6–Si5, luego Mi5–Re♯5), cada vez más grave y p (la de la particella);
b: dominante prolongada con la célula en el piano: el violín sostiene Si5–La5–Sol♯5 y la m.d. dice la cabeza;
c: la cabeza liquidada y un silencio general en el c. 32 (atasco, la única cesura de la obra) antes del regreso."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import part  # noqa: E402  (vuelve a escribir las particellas)
from gen import escribir  # noqa: E402

AQUI = Path(__file__).parent

RT = {
    "a": part.RTb,
    "b": [
        ("b'2.~\\f\\>", "e,", "=r4 b4( c'4~"),
        ("b'2 a'4~", "e,", "=c'4 b4) r4"),
        ("a'4 gis'4\\p r4", "e,", "=r4 e4( dis4)"),
    ],
    "c": [
        ("r4\\f b'4(\\> c''4~", "e,", "<e gis d'>"),
        ("c''4 b'4)\\p r4", "e,", "<d e gis>"),
        ("r2.\\fermata", "r2. ", "=r2."),
    ],
}

for letra, rt in RT.items():
    secs = []
    for i, n, k, d in part.SEC["b"]:
        secs.append((i, n, k, rt if i == "RT" else d))
    marc = part.MARC["b"]
    escribir(AQUI / f"costura-{letra}.ly", f"Costura {letra}",
             [dict(id=i, inicio=n, key=k, compases=part.cs(d)) for i, n, k, d in secs], marc, part.DIN, part.PED)
print("ok")
