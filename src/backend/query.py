import numpy as np
import faiss
import os
import json

# Import embedding function from backend/extract_embeddings.py
from backend.extract_embeddings import get_embedding

# Paths
INDEX_PATH = os.path.join("features", "faiss_index.index")
METADATA_PATH = os.path.join("features", "metadata.json")

# Load FAISS index + metadata
if not os.path.exists(INDEX_PATH) or not os.path.exists(METADATA_PATH):
    raise FileNotFoundError("❌ FAISS index or metadata not found. Run index_builder.py first.")

index = faiss.read_index(INDEX_PATH)
with open(METADATA_PATH, "r") as f:
    filenames = json.load(f)

def search(query_img_path: str, k: int = 5):
    """
    Search the FAISS index for the top-k most similar images to the query image.
    """
    vec = get_embedding(query_img_path)
    vec = np.expand_dims(vec, axis=0)

    # Search FAISS index
    distances, indices = index.search(vec, k)

    results = [(filenames[i], float(distances[0][j])) for j, i in enumerate(indices[0])]
    return results

if __name__ == "__main__":
    # Example: search with one of your images
    query_path = os.path.join("data", "processed", "necklace_25.jpg")
    if os.path.exists(query_path):
        results = search(query_path, k=5)
        print("Top matches:")
        for fname, dist in results:
            print(f"{fname} (distance={dist:.4f})")
    else:
        print(f"❌ Query image not found at {query_path}")