# Laboratorio de IA local

Aplicación web con tres herramientas de inteligencia artificial que se ejecutan **por completo en tu equipo**: un modelo de lenguaje con [Ollama](https://ollama.com) y búsqueda semántica con embeddings y una base de datos vectorial. Ningún dato sale a servicios externos.

![Buscador semántico con respuesta RAG](docs/buscador.png)

| Chat | Saneador de texto |
| --- | --- |
| ![Chat](docs/chat.png) | ![Saneador](docs/saneador.png) |

## Herramientas

### 💬 Chat
Conversación con un modelo de lenguaje local (por defecto `qwen2.5:3b-instruct`). La respuesta aparece **en streaming**, palabra a palabra, y el chat recuerda los mensajes anteriores. Las respuestas en Markdown (listas, código, negritas) se muestran con formato.

### 🔎 Buscador semántico con RAG
Busca en una colección de apuntes por **significado**, no por palabras exactas: «¿cómo evito que me hackeen el login?» encuentra los apuntes sobre inyección SQL, contraseñas y sesiones aunque no contengan esas palabras.

1. Los documentos de `documentos/` se dividen en fragmentos de ~700 caracteres con 150 de solapamiento, cortando en finales de frase.
2. Cada fragmento se convierte en un vector con `paraphrase-multilingual-MiniLM-L12-v2` (sentence-transformers).
3. Los vectores se guardan en **ChromaDB** y se buscan por similitud coseno, que se muestra en porcentaje.
4. Con **RAG** (*Retrieval-Augmented Generation*) activado, los mejores fragmentos se pasan al modelo, que responde basándose solo en ellos y citando las fuentes `[1]`, `[2]`…

### ✨ Saneador de transcripciones
Convierte el texto de una transcripción automática (sin puntos, comas ni mayúsculas) en párrafos legibles y resalta las ideas clave.

## Tecnologías

Python · Flask · Ollama · ChromaDB · sentence-transformers · JavaScript (Fetch API y streams) · HTML · CSS

## Cómo ejecutarlo

1. Instala [Ollama](https://ollama.com/download) y descarga el modelo:

   ```bash
   ollama pull qwen2.5:3b-instruct
   ```

2. Instala las dependencias y arranca la web:

   ```bash
   git clone https://github.com/Ramizzz8/laboratorio-ia-local.git
   cd laboratorio-ia-local
   python -m venv .venv
   .venv\Scripts\activate        # En Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   python ingestar.py            # opcional: la web indexa sola la primera vez
   python app.py
   ```

3. Abre <http://127.0.0.1:5050>.

Para usar otro modelo, define `OLLAMA_MODELO` (por ejemplo `llama3.2:3b`). Para buscar en tus propios apuntes, añade archivos `.md` o `.txt` a `documentos/` y ejecuta `python ingestar.py`.

> La primera búsqueda descarga el modelo de embeddings (~470 MB). Con un modelo de 3B parámetros en CPU, cada respuesta tarda entre 20 segundos y 2 minutos según el equipo.

## Estructura

```
app.py             Rutas Flask: chat, búsqueda, RAG y saneado (respuestas en streaming)
ia/ollama.py       Cliente de la API de Ollama
ia/buscador.py     Fragmentado, embeddings e indexado en ChromaDB
ingestar.py        Indexa los documentos desde la terminal
documentos/        Apuntes de ejemplo sobre desarrollo web
templates/, static/  Interfaz
```

## Autor

**Andrés Ramírez** — [GitHub](https://github.com/Ramizzz8) · [LinkedIn](https://www.linkedin.com/in/andr%C3%A9s-ram%C3%ADrez-011936349/)
