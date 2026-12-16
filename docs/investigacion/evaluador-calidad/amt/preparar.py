# -*- coding: utf-8 -*-
"""Descarga stanford-crfm/music-medium-800k (Apache 2.0) en tools/amt/ y convierte los pesos a safetensors.

    tools/amt/venv/Scripts/python.exe -I preparar.py

Los pesos vienen en pytorch_model.bin (pickle): se leen solo con torch.load(weights_only=True), que no ejecuta
código, y se guardan como model.safetensors; el .bin se borra después.
"""
from pathlib import Path

import torch
from huggingface_hub import hf_hub_download
from safetensors.torch import save_file

DEST = Path(__file__).resolve().parents[4] / "tools" / "amt" / "music-medium-800k"
REPO = "stanford-crfm/music-medium-800k"

DEST.mkdir(parents=True, exist_ok=True)
for f in ("config.json", "README.md", "pytorch_model.bin"):
    hf_hub_download(REPO, f, local_dir=DEST)
sd = torch.load(DEST / "pytorch_model.bin", map_location="cpu", weights_only=True)
sd = {k: v.contiguous().clone() for k, v in sd.items() if isinstance(v, torch.Tensor)}
# los pesos compartidos (lm_head = wte) no se guardan dos veces
sd.pop("lm_head.weight", None)
save_file(sd, DEST / "model.safetensors")
(DEST / "pytorch_model.bin").unlink()
print(len(sd), "tensores en", DEST / "model.safetensors")
