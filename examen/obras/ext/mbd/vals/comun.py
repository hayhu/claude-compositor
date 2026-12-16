"""Utilidades comunes de los tres encargos compuestos con music.build (examen ext/mbd).

Solo envuelve el cliente MCP del analista: cada llamada se registra (herramienta, argumentos, respuesta, ms).
Todas las notas las producen las herramientas del servidor (voice.create/append, transformaciones, generadores).
"""
from __future__ import annotations

import base64
import json
import os
import sys
import time

CLIENTE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "music.build-cliente"))
sys.path.insert(0, CLIENTE)
from mcp_cliente import Cliente  # noqa: E402


class Sesion:
    def __init__(self, carpeta: str):
        self.carpeta = carpeta
        self.c = Cliente()
        self.c.inicializar()
        self.registro: list[str] = []
        self.t0 = time.perf_counter()
        self.n = 0

    def ll(self, nombre: str, args: dict | None = None, exigir_ok: bool = True) -> str:
        t = time.perf_counter()
        txt = self.c.llamar(nombre, args or {}, exigir_ok=exigir_ok)
        dt = (time.perf_counter() - t) * 1000
        self.n += 1
        self.registro.append(f"> {nombre} {json.dumps(args or {}, ensure_ascii=False)}  [{dt:.0f} ms]\n{txt}\n")
        return txt

    def compases(self, voz: str) -> int:
        txt = self.ll("voice.measure_count", {"voice": voz})
        num = [int(s) for s in txt.replace(".", " ").split() if s.isdigit()]
        return num[0] if num else -1

    def exportar(self, nombre: str) -> list[str]:
        """export.all: guarda los recursos base64 de la respuesta (el .ly en disco lo borra el servidor)."""
        t = time.perf_counter()
        recursos = self.c.recursos("export.all", {"folder": nombre})
        dt = (time.perf_counter() - t) * 1000
        self.n += 1
        rutas = []
        for r in recursos:
            ruta = os.path.join(self.carpeta, os.path.basename(r["uri"]))
            with open(ruta, "wb") as f:
                f.write(base64.b64decode(r["text"] if "text" in r else r["blob"]))
            rutas.append(ruta)
        self.registro.append(f"> export.all {{\"folder\": \"{nombre}\"}}  [{dt:.0f} ms]\n" + "\n".join(rutas) + "\n")
        return rutas

    def cerrar(self, fichero: str = "llamadas.txt") -> None:
        total = time.perf_counter() - self.t0
        self.registro.append(f"TOTAL {total:.2f} s, {self.n} llamadas")
        with open(os.path.join(self.carpeta, fichero), "w", encoding="utf-8") as f:
            f.write("\n".join(self.registro))
        print(f"{self.n} llamadas en {total:.1f} s")


def b(*compases: str) -> str:
    """Une compases escritos a mano (el lenguaje de notas de music.build no admite «|»)."""
    return " ".join(compases)
