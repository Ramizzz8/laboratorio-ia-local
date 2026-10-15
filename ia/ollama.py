"""Cliente mínimo para la API HTTP de Ollama (http://localhost:11434)."""

import json
import os
from typing import Iterator

import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODELO = os.getenv("OLLAMA_MODELO", "qwen2.5:3b-instruct")


def disponible() -> dict:
    """Comprueba si Ollama responde y si el modelo está descargado."""
    try:
        r = requests.get(f"{OLLAMA_URL}/api/tags", timeout=3)
        r.raise_for_status()
        modelos = [m["name"] for m in r.json().get("models", [])]
        return {"ok": MODELO in modelos, "modelo": MODELO, "instalados": modelos}
    except requests.RequestException:
        return {"ok": False, "modelo": MODELO, "instalados": [], "error": "Ollama no está en marcha"}


def chat_stream(mensajes: list[dict], sistema: str | None = None, temperatura: float = 0.7,
                max_tokens: int | None = None) -> Iterator[str]:
    """Envía una conversación y va devolviendo el texto de la respuesta a trozos."""
    if sistema:
        mensajes = [{"role": "system", "content": sistema}] + mensajes
    with requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": MODELO,
            "messages": mensajes,
            "stream": True,
            "options": {"temperature": temperatura, **({"num_predict": max_tokens} if max_tokens else {})},
        },
        stream=True,
        timeout=300,
    ) as r:
        r.raise_for_status()
        for linea in r.iter_lines():
            if not linea:
                continue
            datos = json.loads(linea)
            trozo = datos.get("message", {}).get("content", "")
            if trozo:
                yield trozo
            if datos.get("done"):
                break


def completar(prompt: str, temperatura: float = 0.3) -> str:
    """Respuesta completa (sin streaming) a un único mensaje."""
    return "".join(chat_stream([{"role": "user", "content": prompt}], temperatura=temperatura))
