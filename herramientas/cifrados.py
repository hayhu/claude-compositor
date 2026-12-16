"""Cifrados del plan armónico → clases de altura (H5).

Interpreta la notación ASCII de `plan.toml` (`references/armonia.md` §8, la misma gramática que
valida `validar_plan.py`) en una tonalidad dada y devuelve las notas del acorde:

    >>> a = acorde("V7/IV", tonalidad("re mayor"))
    >>> sorted(a.clases), a.bajo, a.sensible, a.septima
    ([0, 2, 6, 9], 2, 6, 0)          # Re Fa♯ La Do; bajo Re; sensible Fa♯; 7.ª Do

Convenciones:
- mayúscula = acorde mayor; minúscula = menor; `o` = disminuido; `/o` = semidisminuido;
  `+` = aumentado;
- la fundamental sale de la escala de la tonalidad (mayor o menor natural); en menor, el VII
  en minúscula (`vii`, `viio`) se construye sobre la sensible elevada;
- con alteración delante (`bVI`, `#iv`), el grado se cuenta sobre la escala mayor del tono;
- 7.ª: disminuida en `o7`, menor en `/o7` y en los acordes de dominante (V, y VII de las
  secundarias que no llevan `o`); diatónica en el resto;
- secundarias `X/Y`: X en la tonalidad de Y (mayor si Y es mayúscula, menor si no);
- especiales: `N6`, `It6`, `Fr6`, `Al6` (alemana), `Cad64`; `%` repite el anterior.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

NOTAS = {"do": 0, "re": 2, "mi": 4, "fa": 5, "sol": 7, "la": 9, "si": 11}
ESCALA_MAYOR = [0, 2, 4, 5, 7, 9, 11]
ESCALA_MENOR = [0, 2, 3, 5, 7, 8, 10]
GRADOS = {"i": 0, "ii": 1, "iii": 2, "iv": 3, "v": 4, "vi": 5, "vii": 6}
RE_CIFRADO = re.compile(
    r"^(?P<alt>[#b])?(?P<num>VII|VI|V|IV|III|II|I|vii|vi|v|iv|iii|ii|i)"
    r"(?P<cal>o|/o|\+)?(?P<fig>7|9|6|64|65|43|42)?(?:/(?P<sec>[#b]?(?:VII|VI|V|IV|III|II|I|vii|vi|v|iv|iii|ii|i)))?$")
RE_CADENCIA = re.compile(r"^(?:CAP|CAI|SC|CR|PL|CF):")
# Posición del bajo en el acorde según la cifra: 0 fundamental, 1 tercera, 2 quinta, 3 séptima.
INVERSION = {None: 0, "7": 0, "9": 0, "6": 1, "65": 1, "64": 2, "43": 2, "42": 3}
NOMBRE_CLASE = ["Do", "Do♯", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "La♭", "La", "Si♭", "Si"]


@dataclass(frozen=True)
class Tonalidad:
    tonica: int          # clase de altura (0 = Do)
    mayor: bool

    def grado(self, n: int) -> int:
        return (self.tonica + (ESCALA_MAYOR if self.mayor else ESCALA_MENOR)[n % 7]) % 12


@dataclass
class Acorde:
    cifrado: str
    clases: set[int]
    bajo: int
    fundamental: int
    sensible: int | None = None      # en acordes de función dominante (V, vii)
    septima: int | None = None
    especial: bool = False           # sextas aumentadas, napolitana, Cad64
    notas: list[str] = field(default_factory=list)

    def __post_init__(self):
        self.notas = [NOMBRE_CLASE[c] for c in sorted(self.clases)]


def tonalidad(texto: str) -> Tonalidad:
    """«si menor», «fa sostenido mayor», «mi bemol menor», «si♭ mayor»…"""
    t = texto.strip().lower().replace("♯", " sostenido").replace("♭", " bemol")
    m = re.match(r"^(do|re|mi|fa|sol|la|si)\s*(sostenido|bemol|#|b)?\s+(mayor|menor)$", t)
    if not m:
        raise ValueError(f"tonalidad no reconocida: «{texto}»")
    tonica = NOTAS[m.group(1)] + {"sostenido": 1, "#": 1, "bemol": -1, "b": -1}.get(m.group(2) or "", 0)
    return Tonalidad(tonica % 12, m.group(3) == "mayor")


def _fundamental(alt: str | None, num: str, ton: Tonalidad) -> int:
    g = GRADOS[num.lower()]
    if alt:
        return (ton.tonica + ESCALA_MAYOR[g] + (1 if alt == "#" else -1)) % 12
    raiz = ton.grado(g)
    if not ton.mayor and g == 6 and num.islower():
        raiz = (raiz + 1) % 12                     # vii(o) en menor: sobre la sensible
    return raiz


def acorde(cifrado: str, ton: Tonalidad) -> Acorde | None:
    """None si el cifrado no se reconoce (o es «%», que resuelve quien llama)."""
    c = RE_CADENCIA.sub("", cifrado.strip())
    t = ton.tonica
    if c == "Cad64":
        tercera = (t + (4 if ton.mayor else 3)) % 12
        return Acorde(c, {t, tercera, (t + 7) % 12}, (t + 7) % 12, t, especial=True)
    if c == "N6":
        r = (t + 1) % 12
        return Acorde(c, {r, (r + 4) % 12, (r + 7) % 12}, (r + 4) % 12, r, especial=True)
    if c in ("It6", "Fr6", "Al6"):
        b6, sos4 = (t + 8) % 12, (t + 6) % 12
        extra = {"It6": set(), "Fr6": {(t + 2) % 12}, "Al6": {(t + 3) % 12}}[c]
        return Acorde(c, {b6, t, sos4} | extra, b6, b6, especial=True)
    m = RE_CIFRADO.match(c)
    if not m:
        return None
    if m.group("sec"):
        sec = RE_CIFRADO.match(m.group("sec"))
        raiz_sec = _fundamental(sec.group("alt"), sec.group("num"), ton)
        ton = Tonalidad(raiz_sec, sec.group("num").isupper())
    alt, num, cal, fig = m.group("alt"), m.group("num"), m.group("cal"), m.group("fig")
    raiz = _fundamental(alt, num, ton)
    if cal == "o" or cal == "/o":
        intervalos = [0, 3, 6]
    elif cal == "+":
        intervalos = [0, 4, 8]
    elif num.isupper():
        intervalos = [0, 4, 7]
    else:
        intervalos = [0, 3, 7]
    # Función de dominante: V mayor (no la v menor modal) y vii disminuido o semidisminuido.
    dominante = (num == "V" and cal is None) or (num.lower() == "vii" and cal in ("o", "/o"))
    septima = None
    if fig in ("7", "65", "43", "42", "9"):
        if cal == "o":
            sep = 9
        elif cal == "/o" or num.upper() == "V":
            sep = 10
        else:                                      # diatónica en la tonalidad
            g = GRADOS[num.lower()]
            sep = (ton.grado(g + 6) - ton.grado(g)) % 12 if not alt else 10
        intervalos.append(sep)
        septima = (raiz + sep) % 12
    if fig == "9":
        intervalos.append(14 if ton.mayor else 13)
    clases = {(raiz + i) % 12 for i in intervalos}
    pos = INVERSION.get(fig, 0)
    bajo = (raiz + intervalos[pos]) % 12 if pos < len(intervalos) else raiz
    sensible = None
    if dominante:
        sensible = (raiz + 4) % 12 if num == "V" else raiz
    return Acorde(c, clases, bajo, raiz, sensible, septima)
