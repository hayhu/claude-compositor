# El Anticipatory Music Transformer como oyente (prueba 20)

**Modelo:** `stanford-crfm/music-medium-800k`.
- 360 M de parámetros, licencia Apache 2.0.
- Entrenado con Lakh MIDI, una colección sobre todo de música popular. No ha visto nada de este proyecto.
- Se guarda en `tools/amt/` (sin versionar) con su propio entorno, `tools/amt/venv`:
  - torch 2.15 para CPU;
  - transformers 4.57;
  - los pesos, pasados a safetensors con `preparar.py` (`torch.load(weights_only=True)`).

| Fichero | Qué hace |
|---|---|
| `eventos.py` | Partitura (`.ly` del corpus, partitura en texto o MusicXML) → eventos `[tiempo, duración, instrumento·128 + nota]` en centésimas de segundo |
| `puntuar.py` | Bits por evento con contexto largo (ventanas de 341 eventos) y corto (32), sobre los primeros 1000 eventos de cada pieza. Se ejecuta con `tools/amt/venv/Scripts/python.exe -I puntuar.py <eventos.json> <bits.json>` y retoma lo que ya esté hecho |
| `construir.py` | Eventos del corpus pedagógico y de las piezas con popularidad |
| `analizar.py` | Las medidas de la prueba 20 → `prueba20.md` |

**Dos trampas de carga** (comprobadas: una pieza real cuesta 1,7 bits por evento y la misma barajada, 6,2):
- los pesos vienen sin el prefijo `transformer.`;
- `scale_attn_by_inverse_layer_idx` solo se aplica con la atención `eager`.

Si falla cualquiera de las dos, el modelo da ~47 bits por evento: el azar.

Coste: unos 1300 eventos por minuto en CPU.

## Qué se encontró

1. **La sorpresa del modelo separa al maestro del menor** (AUC 0,78; exploratorio). Los menores le resultan mucho
   más previsibles. Es la señal más fuerte de todo el proyecto en esa frontera.
2. **La revisión de Claude sube la sorpresa** en el 71 % de los pares (preregistrado ✔), pero las revisiones del
   propio Bach también la suben, aunque menos (corales: 5 de 8, mediana +0,03 frente a +0,07). No es una huella
   exclusiva de Claude: adornar y variar sube la sorpresa, la haga quien la haga.
3. **Lo que falla:**
   - La ganancia de contexto (cuánto se apoya la obra en lo ya dicho) no separa al maestro del menor.
   - Tampoco predice la popularidad: −0,20, al revés de lo previsto.
   - No elige entre la primera versión de Bach y la definitiva.

**Lectura.** Un modelo grande ajeno al proyecto confirma la **banda**: el menor queda por debajo del maestro en
sorpresa, y lo variado de más, por encima. Pero la sorpresa no ordena versiones de calidad parecida, y nada de lo
medido predice la popularidad entre obras maestras. Sirve como **diagnóstico de grupo** (¿está nuestra obra en la
banda de sorpresa de los maestros de su carácter?), no como juez de versiones.
