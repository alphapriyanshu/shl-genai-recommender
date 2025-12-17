import os
import pandas as pd
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
from chromadb import PersistentClient

CATALOG_PATH = "data/processed/shl_individual_tests.csv"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PERSIST_DIR = os.path.join(BASE_DIR, "data", "vector_store")

def main():
    print("Loading catalog...")
    df = pd.read_csv(CATALOG_PATH)

    print("Total assessments:", len(df))

    # Create text for embeddings
    documents = []
    metadatas = []
    ids = []

    for i, row in df.iterrows():
        text = f"""
        Assessment Name: {row['assessment_name']}
        Test Type: {row.get('test_type', 'Unknown')}
        Catalog Section: {row.get('catalog_type')}
        """

        documents.append(text.strip())
        metadatas.append({
            "assessment_name": row["assessment_name"],
            "assessment_url": row["assessment_url"],
            "catalog_type": row["catalog_type"]
        })
        ids.append(str(i))

    print("Loading embedding model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Generating embeddings...")
    embeddings = model.encode(documents, show_progress_bar=True)

    print("Creating vector store...")
    print("Persist directory:", PERSIST_DIR)

    client = PersistentClient(path=PERSIST_DIR)

    try:
        client.delete_collection("shl_assessments")
    except Exception:
        pass

    collection = client.get_or_create_collection(
        name="shl_assessments"
    )

    collection.add(
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas,
        ids=ids
    )
    collection.count()  # forces flush

    print("✅ Vector store created successfully")
    print("Total vectors stored:", collection.count())


if __name__ == "__main__":
    main()