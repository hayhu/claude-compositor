# -*- coding: utf-8 -*-
"""Sorpresa de cada evento según el Anticipatory Music Transformer (stanford-crfm/music-medium-800k, Apache 2.0).

Corre en tools/amt/venv, siempre con -I:
    tools/amt/venv/Scripts/python.exe -I puntuar.py <entrada.json> <salida.json>

Entrada: {"<id>": [[t, d, nota], ...]} (ticks de 10 ms; nota = instrumento·128 + altura), de eventos.py.
Salida: {"<id>": {"largo": [...], "corto": [...]}}: bits por evento (suma de sus tres tokens), con contexto largo
(ventanas de 341 eventos, paso 170: cada evento puntuado con al menos 170 de contexto, salvo al principio) y con
contexto corto (ventanas de 32 eventos, paso 16). Vocabulario y formato reimplementados de
github.com/jthickstun/anticipation (config.py, vocab.py, tokenize.py), sin instalar el paquete.
"""
import json
import math
import sys
from pathlib import Path

import torch
from safetensors.torch import load_file
from transformers import GPT2Config, GPT2LMHeadModel

MAX_TIME, MAX_DUR, MAX_NOTE = 10000, 1000, 128 * 129
TIME_OFFSET, DUR_OFFSET, NOTE_OFFSET = 0, MAX_TIME, MAX_TIME + MAX_DUR
SPECIAL_OFFSET = NOTE_OFFSET + MAX_NOTE + 1 + MAX_TIME + MAX_DUR + MAX_NOTE
AUTOREGRESS = SPECIAL_OFFSET + 1
M = 341
MODELO = Path(__file__).resolve().parents[4] / "tools" / "amt" / "music-medium-800k"


def cargar():
    cfg = GPT2Config.from_pretrained(MODELO)
    cfg._attn_implementation = "eager"   # scale_attn_by_inverse_layer_idx solo se aplica en la atención «eager»
    m = GPT2LMHeadModel(cfg)
    sd = {(k if k.startswith(("transformer.", "lm_head.")) else "transformer." + k): v
          for k, v in load_file(MODELO / "model.safetensors").items()}
    r = m.load_state_dict(sd, strict=False)
    faltan = [k for k in r.missing_keys if k != "lm_head.weight" and not k.endswith(".attn.bias")]
    if faltan or r.unexpected_keys:
        raise SystemExit(f"pesos que no encajan: faltan {faltan[:5]}, sobran {r.unexpected_keys[:5]}")
    m.tie_weights()
    return m.eval()


@torch.no_grad()
def bits(modelo, ev: list[list[int]], largo: int, paso: int) -> list[float]:
    n = len(ev)
    res = [None] * n
    ini = 0
    while True:
        fin = min(n, ini + largo)
        trozo = ev[ini:fin]
        t0 = trozo[0][0]
        toks = [AUTOREGRESS]
        for t, d, k in trozo:
            toks += [TIME_OFFSET + min(t - t0, MAX_TIME - 1), DUR_OFFSET + d, NOTE_OFFSET + k]
        x = torch.tensor([toks])
        lp = torch.log_softmax(modelo(x).logits[0, :-1].float(), -1)
        nll = -lp.gather(1, x[0, 1:].unsqueeze(1)).squeeze(1) / math.log(2)
        desde = 0 if ini == 0 else largo - paso
        for j in range(desde, len(trozo)):
            if res[ini + j] is None:
                res[ini + j] = float(nll[3 * j:3 * j + 3].sum())
        if fin == n:
            break
        ini += paso
    return res


MAX_EVENTOS = 1000


def main() -> int:
    entrada = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    salida = Path(sys.argv[2])
    hecho = json.loads(salida.read_text(encoding="utf-8")) if salida.exists() else {}
    modelo = cargar()
    torch.set_num_threads(max(1, torch.get_num_threads()))
    for k, ev in entrada.items():
        ev = ev[:MAX_EVENTOS]                    # los primeros 1000 eventos: los de antes no cambian al recortar
        if k in hecho or len(ev) < 8:
            continue
        hecho[k] = {"largo": bits(modelo, ev, M, 170), "corto": bits(modelo, ev, 32, 16)}
        salida.write_text(json.dumps(hecho), encoding="utf-8")
        print(k, len(ev), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
