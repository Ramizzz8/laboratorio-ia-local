"""Laboratorio de IA local: chat, búsqueda semántica con RAG y saneado de texto.

Todo se ejecuta en tu equipo: el modelo de lenguaje con Ollama y los embeddings
con sentence-transformers. Ningún dato sale a servicios externos.
"""

import json

import requests
from flask import Flask, Response, jsonify, render_template, request, stream_with_context

from ia import buscador, ollama

app = Flask(__name__)

SISTEMA_CHAT = (
    "Eres un asistente útil y conciso. Responde siempre en español, "
    "usando listas o pasos cuando ayuden a entender mejor la respuesta."
)

SISTEMA_RAG = (
    "Eres un asistente que responde preguntas a partir de unos apuntes. "
    "Usa SOLO la información de los fragmentos proporcionados y no inventes nada que no aparezca en ellos. "
    "Responde en español con una lista de entre 3 y 5 puntos breves (una o dos frases cada uno) que cubran las distintas ideas útiles de los fragmentos. "
    "Al final de cada punto cita el fragmento del que sale entre corchetes, por ejemplo [1]. "
    "Si los fragmentos no contienen la respuesta, dilo claramente."
)

PROMPT_SANEAR = """Corrige el siguiente texto, que es la transcripción automática de un audio:
- Añade signos de puntuación, mayúsculas y tildes.
- Separa el contenido en párrafos cuando cambie el tema (deja una línea en blanco entre párrafos).
- Marca en negrita, rodeándolas con **dos asteriscos**, las 3 o 4 ideas clave de cada párrafo.
- No resumas, no añadas información y no escribas nada más que el texto corregido.

Texto:
{texto}"""


def _stream(generador):
    """Envía el texto al navegador según se genera; los errores llegan como un último trozo."""
    def envoltorio():
        try:
            yield from generador
        except requests.RequestException:
            yield "\n\n⚠️ No se pudo conectar con Ollama. ¿Está en marcha y descargado el modelo?"
    return Response(stream_with_context(envoltorio()), mimetype="text/plain; charset=utf-8")


@app.route("/")
def inicio():
    return render_template("index.html", modelo=ollama.MODELO)


@app.get("/api/estado")
def estado():
    return jsonify(ollama=ollama.disponible())


@app.post("/api/chat")
def chat():
    mensajes = request.get_json(force=True).get("mensajes", [])[-20:]  # memoria de los últimos 20 mensajes
    mensajes = [m for m in mensajes if m.get("role") in {"user", "assistant"} and m.get("content")]
    return _stream(ollama.chat_stream(mensajes, sistema=SISTEMA_CHAT))


@app.post("/api/buscar")
def buscar():
    consulta = (request.get_json(force=True).get("consulta") or "").strip()
    if not consulta:
        return jsonify(resultados=[])
    return jsonify(resultados=buscador.buscar(consulta, k=5), **buscador.estadisticas())


@app.post("/api/rag")
def rag():
    """Retrieval-Augmented Generation: busca fragmentos relevantes y la IA responde a partir de ellos."""
    consulta = (request.get_json(force=True).get("consulta") or "").strip()
    fragmentos = buscador.buscar(consulta, k=4)
    contexto = "\n\n".join(f"[{i}] ({f['titulo']})\n{f['texto']}" for i, f in enumerate(fragmentos, 1))
    mensaje = {"role": "user", "content": f"Fragmentos:\n{contexto}\n\nPregunta: {consulta}"}
    return _stream(ollama.chat_stream([mensaje], sistema=SISTEMA_RAG, temperatura=0.1, max_tokens=450))


@app.post("/api/sanear")
def sanear():
    texto = (request.get_json(force=True).get("texto") or "").strip()[:6000]
    if not texto:
        return Response("", mimetype="text/plain")
    return _stream(ollama.chat_stream([{"role": "user", "content": PROMPT_SANEAR.format(texto=texto)}], temperatura=0.2))


@app.post("/api/reindexar")
def reindexar():
    return jsonify(buscador.ingestar())


if __name__ == "__main__":
    app.run(debug=True, port=5050)
