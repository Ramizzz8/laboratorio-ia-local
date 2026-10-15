"""Búsqueda semántica sobre documentos de texto con ChromaDB y sentence-transformers.

1. Los documentos de la carpeta `documentos/` se dividen en fragmentos con solapamiento.
2. Cada fragmento se convierte en un vector (embedding) con un modelo multilingüe.
3. Los vectores se guardan en una base de datos vectorial persistente (ChromaDB).
4. Una consulta se convierte en vector y se buscan los fragmentos más cercanos (similitud coseno).
"""

import hashlib
import re
from functools import lru_cache
from pathlib import Path

import chromadb
from chromadb.config import Settings

RAIZ = Path(__file__).resolve().parent.parent
CARPETA_DOCUMENTOS = RAIZ / "documentos"
CARPETA_DATOS = RAIZ / "chroma_data"
COLECCION = "apuntes"
MODELO_EMBEDDINGS = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

TAM_FRAGMENTO = 700      # caracteres por fragmento
SOLAPAMIENTO = 150       # caracteres compartidos entre fragmentos consecutivos


@lru_cache(maxsize=1)
def _modelo():
    # Import diferido: cargar PyTorch tarda unos segundos y solo hace falta al buscar
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(MODELO_EMBEDDINGS)


@lru_cache(maxsize=1)
def _coleccion():
    cliente = chromadb.PersistentClient(path=str(CARPETA_DATOS), settings=Settings(anonymized_telemetry=False))
    return cliente.get_or_create_collection(COLECCION, metadata={"hnsw:space": "cosine"})


def _vectorizar(textos: list[str]) -> list[list[float]]:
    return _modelo().encode(textos, normalize_embeddings=True, show_progress_bar=False).tolist()


def fragmentar(texto: str) -> list[tuple[int, int, str]]:
    """Divide el texto en fragmentos solapados, cortando preferiblemente en un final de frase."""
    texto = re.sub(r"[ \t]+", " ", texto.replace("\r\n", "\n")).strip()
    fragmentos, inicio = [], 0
    while inicio < len(texto):
        fin = min(inicio + TAM_FRAGMENTO, len(texto))
        if fin < len(texto):
            corte = max(texto.rfind(". ", inicio, fin), texto.rfind("\n", inicio, fin))
            if corte > inicio + TAM_FRAGMENTO // 2:
                fin = corte + 1
        fragmentos.append((inicio, fin, texto[inicio:fin].strip()))
        if fin == len(texto):
            break
        inicio = fin - SOLAPAMIENTO
    return fragmentos


def _titulo(texto: str, archivo: Path) -> str:
    primera = texto.strip().splitlines()[0] if texto.strip() else ""
    return primera.lstrip("# ").strip() or archivo.stem


def ingestar() -> dict:
    """Indexa todos los .md y .txt de `documentos/`. Es idempotente: los ids se derivan del contenido."""
    coleccion = _coleccion()
    ids, textos, metadatos = [], [], []
    for archivo in sorted(CARPETA_DOCUMENTOS.glob("*")):
        if archivo.suffix.lower() not in {".md", ".txt"}:
            continue
        contenido = archivo.read_text(encoding="utf-8")
        titulo = _titulo(contenido, archivo)
        for inicio, fin, trozo in fragmentar(contenido):
            ids.append(hashlib.sha1(f"{archivo.name}:{inicio}:{trozo}".encode()).hexdigest())
            textos.append(trozo)
            metadatos.append({"archivo": archivo.name, "titulo": titulo, "inicio": inicio, "fin": fin})

    for i in range(0, len(textos), 64):
        coleccion.upsert(
            ids=ids[i:i + 64],
            documents=textos[i:i + 64],
            embeddings=_vectorizar(textos[i:i + 64]),
            metadatas=metadatos[i:i + 64],
        )
    return {"documentos": len({m["archivo"] for m in metadatos}), "fragmentos": len(textos)}


def buscar(consulta: str, k: int = 5) -> list[dict]:
    coleccion = _coleccion()
    if coleccion.count() == 0:
        ingestar()
    res = coleccion.query(
        query_embeddings=_vectorizar([consulta]),
        n_results=k,
        include=["documents", "metadatas", "distances"],
    )
    resultados = []
    for texto, meta, distancia in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        # En espacio coseno, distancia = 1 - similitud
        similitud = max(0.0, min(1.0, 1.0 - float(distancia)))
        resultados.append({"texto": texto, "similitud": round(similitud * 100, 1), **meta})
    return resultados


def estadisticas() -> dict:
    return {"fragmentos": _coleccion().count(), "modelo": MODELO_EMBEDDINGS}
