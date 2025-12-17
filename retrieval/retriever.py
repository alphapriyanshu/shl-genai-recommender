import os


_model = None
_collection = None

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERSIST_DIR = os.path.join(BASE_DIR, "data", "vector_store")


def get_resources():
    global _model, _collection

    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("all-MiniLM-L6-v2")

    if _collection is None:
        try:
            from chromadb import PersistentClient
        except ImportError:
            from chromadb.client import Client as PersistentClient

        client = PersistentClient(path=PERSIST_DIR)
        _collection = client.get_collection("shl_assessments")

    return _model, _collection


def retrieve_candidates(query, top_k=20):
    model, collection = get_resources()

    query_embedding = model.encode([query])[0].tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    candidates = []
    for meta in results["metadatas"][0]:
        candidates.append(meta)

    return candidates