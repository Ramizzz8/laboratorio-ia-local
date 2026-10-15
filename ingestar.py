"""Indexa los documentos de la carpeta `documentos/` en ChromaDB.

Uso:  python ingestar.py
(La web también indexa automáticamente la primera vez que buscas.)
"""

import time

from ia import buscador

if __name__ == "__main__":
    inicio = time.perf_counter()
    print(f"Modelo de embeddings: {buscador.MODELO_EMBEDDINGS}")
    print(f"Leyendo documentos de {buscador.CARPETA_DOCUMENTOS} …")
    resultado = buscador.ingestar()
    print(f"✔ {resultado['documentos']} documentos, {resultado['fragmentos']} fragmentos "
          f"indexados en {time.perf_counter() - inicio:.1f} s")
