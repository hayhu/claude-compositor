# -*- coding: utf-8 -*-
"""Relleno de piano con el Anticipatory Music Transformer (stanford-crfm/music-medium-800k, Apache 2.0), sin entrenar.

Corre en tools/amt/venv, siempre con -I:
    tools/amt/venv/Scripts/python.exe -I generar.py <duo.json> <salida.json> --variante B --semillas 1 2 3

Variantes (los controles son lo que el modelo recibe y no puede cambiar; genera solo piano, instrumento 0):
    A    controles = la melodía; el piano entero (bajo incluido) lo pone el modelo;
    B    controles = la melodía y el bajo del dúo (el bajo como contrabajo: si va como piano, el modelo toma el piano
         por el instrumento «anticipado» y no escribe nada); el modelo pone el resto del piano, y el bajo vuelve a la
         m. i.;
    Bp   como B, y el piano original de la introducción (antes de la melodía) como comienzo dado;
    Br   como B, con dos restricciones en el muestreo: el piano no sube a la altura de la melodía que suena (ni de la
         que viene o acaba de sonar, a ≤ 1 s) y no pone más de 4 notas en un mismo ataque.

Muestreo como `anticipation.sample.generate` (github.com/jthickstun/anticipation, reimplementado sin instalar el
paquete): los controles entran en la secuencia DELTA = 5 s antes de sonar; el tiempo del historial se relativiza al
primer token de la ventana; núcleo top-p. Diferencias: caché de claves y valores (en CPU, sin ella, cada token costaría
segundos), la ventana se rehace cuando se llena (se queda con los últimos 2/3) en vez de deslizarse evento a evento, y
el tercer token solo puede ser piano (o silencio) en un registro razonable.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time as reloj
from pathlib import Path

import torch
import torch.nn.functional as F
from safetensors.torch import load_file
from transformers import GPT2Config, GPT2LMHeadModel

MAX_TIME, MAX_DUR, MAX_PITCH, MAX_INSTR = 10000, 1000, 128, 129
MAX_NOTE = MAX_PITCH * MAX_INSTR
TIME_OFFSET, DUR_OFFSET, NOTE_OFFSET = 0, MAX_TIME, MAX_TIME + MAX_DUR
REST = NOTE_OFFSET + MAX_NOTE
CONTROL_OFFSET = REST + 1
ATIME_OFFSET, ADUR_OFFSET, ANOTE_OFFSET = CONTROL_OFFSET, CONTROL_OFFSET + MAX_TIME, CONTROL_OFFSET + MAX_TIME + MAX_DUR
SPECIAL_OFFSET = ANOTE_OFFSET + MAX_NOTE
AUTOREGRESS, ANTICIPATE = SPECIAL_OFFSET + 1, SPECIAL_OFFSET + 2
DELTA = 500                      # 5 s
VENTANA = 1017                   # tokens de historial (como lookback de add_token)
MODELO = Path(__file__).resolve().parents[3] / "tools" / "amt" / "music-medium-800k"
REGISTRO_PIANO = (29, 96)        # fa1–do7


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


def tiempo(tok: int) -> int:
    return tok - TIME_OFFSET if tok < CONTROL_OFFSET else tok - ATIME_OFFSET


class Ventana:
    """Historial con caché: z + tokens relativizados al primer tiempo de la ventana."""

    def __init__(self, modelo, z: int):
        self.modelo, self.z = modelo, z
        self.tokens: list[int] = []          # absolutos
        self.offset = 0
        self.cache = None
        self.logits = None
        self.n_en_cache = 0

    def _rel(self, toks: list[int], pos0: int) -> list[int]:
        res = []
        for i, t in enumerate(toks):
            if (pos0 + i) % 3 == 0:
                res.append(t - self.offset)
            else:
                res.append(t)
        return res

    @torch.no_grad()
    def _reconstruir(self):
        hist = self.tokens
        if len(self.tokens) > VENTANA:
            keep = 2 * VENTANA // 3
            ini = -(-(len(self.tokens) - keep) // 3) * 3       # al principio de una terna
            hist = self.tokens[ini:]
        self.tokens = hist
        self.offset = min(tiempo(t) for t in hist[0::3]) if hist else 0
        x = torch.tensor([[self.z] + self._rel(hist, 0)])
        out = self.modelo(x, use_cache=True)
        self.cache, self.logits = out.past_key_values, out.logits[0, -1]
        self.n_en_cache = len(hist)

    @torch.no_grad()
    def añadir(self, toks: list[int]):
        if len(self.tokens) + len(toks) > VENTANA or self.cache is None:
            self.tokens += toks
            self._reconstruir()
            return
        pos0 = len(self.tokens)
        self.tokens += toks
        x = torch.tensor([self._rel(toks, pos0)])
        out = self.modelo(x, past_key_values=self.cache, use_cache=True)
        self.cache, self.logits = out.past_key_values, out.logits[0, -1]
        self.n_en_cache += len(toks)


def nucleo(logits: torch.Tensor, top_p: float) -> torch.Tensor:
    if top_p >= 1:
        return logits
    orden, idx = torch.sort(logits, descending=True)
    acum = torch.cumsum(F.softmax(orden, -1), -1)
    quitar = acum > top_p
    quitar[1:] = quitar[:-1].clone()
    quitar[0] = False
    logits[idx[quitar]] = -math.inf
    return logits


def muestrear(logits: torch.Tensor, slot: int, t_min: int, top_p: float, gen: torch.Generator,
              techo: int | None = None) -> int:
    lg = logits.float().clone()
    mask = torch.full_like(lg, -math.inf)
    if slot == 0:
        mask[TIME_OFFSET + max(0, t_min):TIME_OFFSET + MAX_TIME] = 0
    elif slot == 1:
        mask[DUR_OFFSET:DUR_OFFSET + MAX_DUR] = 0
    else:
        lo, hi = REGISTRO_PIANO
        if techo is not None:
            hi = max(lo, min(hi, techo))
        mask[NOTE_OFFSET + lo:NOTE_OFFSET + hi + 1] = 0      # piano (instrumento 0)
        mask[REST] = 0
    lg = nucleo(lg + mask, top_p)
    return int(torch.multinomial(F.softmax(lg, -1), 1, generator=gen))


def techo_bajo_melodia(melodia: list[list[int]]):
    """Para Br: la nota más alta que puede escribir el piano en el instante t (por debajo de la melodía)."""
    mel = sorted(melodia)

    def techo(t: int) -> int | None:
        suenan = [k % 128 for t0, d, k in mel if t0 <= t < t0 + d]
        if suenan:
            return min(suenan) - 1
        cerca = [k % 128 for t0, d, k in mel if 0 <= t0 - t <= 100 or 0 <= t - (t0 + d) <= 100]
        return min(cerca) - 1 if cerca else None
    return techo


def generar(modelo, controles: list[list[int]], prompt: list[list[int]], inicio: int, fin: int, top_p: float,
            semilla: int, techo=None, max_ataque: int | None = None) -> list[list[int]]:
    gen = torch.Generator().manual_seed(semilla)
    ctrl = sorted(controles)
    ctrl = [[ATIME_OFFSET + t, ADUR_OFFSET + d, ANOTE_OFFSET + k] for t, d, k in ctrl]
    v = Ventana(modelo, ANTICIPATE)
    # el prompt (eventos antes de `inicio`), con los controles intercalados como en ops.anticipate
    t_actual = 0
    toks: list[int] = []
    for t, d, k in sorted(prompt):
        while ctrl and t_actual >= ctrl[0][0] - ATIME_OFFSET - DELTA:
            toks += ctrl.pop(0)
        toks += [TIME_OFFSET + t, DUR_OFFSET + d, NOTE_OFFSET + k]
        t_actual = t
    t_actual = max(t_actual, inicio)
    if toks:
        v.añadir(toks)
    generados = []
    en_ataque = 0                                # notas ya escritas en t_actual (para Br: como mucho max_ataque)
    while True:
        nuevos = []
        while ctrl and ctrl[0][0] - ATIME_OFFSET - DELTA <= t_actual:
            nuevos += ctrl.pop(0)
        if nuevos or v.cache is None:
            if not v.tokens and not nuevos:
                raise SystemExit("sin nada que condicione")
            v.añadir(nuevos)
        lleno = max_ataque is not None and en_ataque >= max_ataque
        t_tok = muestrear(v.logits, 0, t_actual - v.offset + (1 if lleno else 0), top_p, gen)
        t_abs = t_tok - TIME_OFFSET + v.offset
        if t_abs >= fin:
            break
        v.añadir([TIME_OFFSET + t_abs])          # el historial guarda tiempos absolutos; la ventana los relativiza
        d_tok = muestrear(v.logits, 1, 0, top_p, gen)
        v.añadir([d_tok])
        n_tok = muestrear(v.logits, 2, 0, top_p, gen, techo(t_abs) if techo else None)
        v.añadir([n_tok])
        en_ataque = en_ataque + 1 if t_abs == t_actual else 1
        t_actual = t_abs
        if n_tok != REST:
            generados.append([t_abs, d_tok - DUR_OFFSET, n_tok - NOTE_OFFSET])
    return generados


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("duo")
    ap.add_argument("salida")
    ap.add_argument("--variante", choices=["A", "B", "Bp", "Br"], required=True)
    ap.add_argument("--semillas", type=int, nargs="+", default=[1])
    ap.add_argument("--top-p", type=float, default=0.95)
    ap.add_argument("--hasta", type=float, default=None, help="segundos (para pruebas cortas)")
    ap.add_argument("--instr-bajo", type=int, default=43,
                    help="programa GM con el que el modelo recibe el bajo (43 contrabajo): si fuera piano, el modelo "
                         "lo toma por el instrumento «anticipado» y no escribe piano")
    a = ap.parse_args()

    d = json.loads(Path(a.duo).read_text(encoding="utf-8"))
    fin = d["fin"] if a.hasta is None else int(a.hasta * 100)
    controles = [e for e in d["melodia"] if e[0] < fin]
    if a.variante in ("B", "Bp", "Br"):
        controles += [[t, du, a.instr_bajo * 128 + k % 128] for t, du, k in d["bajo"] if t < fin]
    prompt, inicio = [], 0
    if a.variante == "Bp":
        inicio = min(e[0] for e in d["melodia"])
        prompt = [e for e in d["piano"] if e[0] < inicio]
    torch.set_num_threads(max(1, torch.get_num_threads()))
    modelo = cargar()
    salida = Path(a.salida)
    hecho = json.loads(salida.read_text(encoding="utf-8")) if salida.exists() else {}
    for s in a.semillas:
        clave = f"{a.variante}-s{s}"
        if clave in hecho:
            continue
        t0 = reloj.time()
        restr = {"techo": techo_bajo_melodia(controles[:len([e for e in d["melodia"] if e[0] < fin])]),
                 "max_ataque": 4} if a.variante == "Br" else {}
        gen = generar(modelo, controles, prompt, inicio, fin, a.top_p, s, **restr)
        piano = sorted(gen + (prompt if a.variante == "Bp" else []) +
                       ([e for e in d["bajo"] if e[0] < fin] if a.variante in ("B", "Bp", "Br") else []))
        hecho[clave] = {"variante": a.variante, "semilla": s, "top_p": a.top_p, "generados": gen, "piano": piano,
                        "segundos": round(reloj.time() - t0, 1)}
        salida.write_text(json.dumps(hecho), encoding="utf-8")
        print(f"{clave}: {len(gen)} notas generadas en {reloj.time() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
