import os
from sentence_transformers import SentenceTransformer
try:
    from chromadb import PersistentClient
except ImportError:
    from chromadb.client import Client as PersistentClient

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERSIST_DIR = os.path.join(BASE_DIR, "data", "vector_store")


def load_retriever():
    client = PersistentClient(path=PERSIST_DIR)
    collection = client.get_collection("shl_assessments")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return collection, model


def retrieve_candidates(query, top_k=20):
    collection, model = load_retriever()

    query_embedding = model.encode([query])[0].tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    candidates = []
    for meta in results["metadatas"][0]:
        candidates.append(meta)

    return candidates