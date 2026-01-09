import numpy as np
import faiss
import os
import json

# Paths
EMBEDDINGS_PATH = os.path.join("features", "embeddings.npy")
FILENAMES_PATH = os.path.join("features", "filenames.npy")
INDEX_PATH = os.path.join("features", "faiss_index.index")
METADATA_PATH = os.path.join("features", "metadata.json")

def run():
    """
    Build a FAISS index from precomputed embeddings and filenames.
    Saves both the index and metadata for later querying.
    """
    # Check files exist
    if not os.path.exists(EMBEDDINGS_PATH) or not os.path.exists(FILENAMES_PATH):
        raise FileNotFoundError("❌ Embeddings or filenames file not found. Run extract_embeddings.py first.")

    # Load embeddings + filenames
    embeddings = np.load(EMBEDDINGS_PATH)
    filenames = np.load(FILENAMES_PATH, allow_pickle=True).tolist()

    if embeddings.shape[0] != len(filenames):
        raise ValueError("❌ Mismatch: number of embeddings does not match number of filenames.")

    # Build FAISS index (L2 distance)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    # Save index
    faiss.write_index(index, INDEX_PATH)

    # Save metadata (filenames list)
    with open(METADATA_PATH, "w") as f:
        json.dump(filenames, f)

    print(f"✅ FAISS index built with {len(filenames)} items")
    print(f"📦 Index saved to {INDEX_PATH}")
    print(f"📝 Metadata saved to {METADATA_PATH}")

if __name__ == "__main__":
    run()