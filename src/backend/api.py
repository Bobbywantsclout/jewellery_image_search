from fastapi import FastAPI, UploadFile, File
import uvicorn
import numpy as np
import faiss
import json
import os
from src.backend.extract_embeddings import get_embedding_from_bytes
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Paths
INDEX_PATH = os.path.join("features", "faiss_index.index")
METADATA_PATH = os.path.join("features", "metadata.json")

# Load FAISS index + metadata
index = faiss.read_index(INDEX_PATH)
with open(METADATA_PATH, "r") as f:
    filenames = json.load(f)

# FastAPI app
app = FastAPI()

# Absolute path for static images
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "../../data/processed")

app.mount("/images", StaticFiles(directory=IMAGE_DIR), name="images")

# Add CORS middleware immediately after app creation
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or restrict to ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/search")
async def search(file: UploadFile = File(...), k: int = 5):
    img_bytes = await file.read()
    vec = get_embedding_from_bytes(img_bytes)
    vec = np.expand_dims(vec, axis=0)

    distances, indices = index.search(vec, k)
    results = [
        {"filename": filenames[i], "distance": float(distances[0][j])}
        for j, i in enumerate(indices[0])
    ]
    return {"results": results}

@app.get("/")
def root():
    return {"message": "Jewellery Image Search API is running 🚀"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)