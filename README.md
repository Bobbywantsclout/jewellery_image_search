# Jewellery Image Search

A full-stack app for **content-based image retrieval**. Upload a jewellery image and get back visually similar pieces from a database of 100,000+ images, in milliseconds.

Built with ResNet-50 embeddings and a FAISS index.

---

## 🚀 Features

- **ResNet-50 embeddings** — every image becomes a 2048-dimensional feature vector
- **FAISS index** — nearest-neighbour search across 100k+ vectors in milliseconds
- **FastAPI backend** — handles upload, embedding extraction, and similarity search
- **React frontend** — upload an image, see the matches
- **Static image serving** — result images served directly from the backend

---

## ⚙️ Workflow

1. User uploads an image from the frontend.
2. Backend extracts its embedding using ResNet-50.
3. FAISS searches the pre-computed index.
4. Top-k similar images are returned and displayed.

The index is built once, offline. Queries only ever touch the vectors, never the original images.

---

## 📂 Project structure

```
jewellery_image_search/
├── api.py               # FastAPI backend
├── features/            # Precomputed embeddings, FAISS index, metadata
├── frontend/            # React app
├── requirements.txt     # Python dependencies
└── package.json         # Frontend dependencies
```

---

## ⚡ Performance

| Metric | Value |
|---|---|
| Dataset size | 100,000 images |
| Embedding extraction | ~50–100 ms per image (CPU), ~5–10 ms (GPU) |
| Search latency | ~5–20 ms per query |

---

## 🛠️ Installation

### Backend

```bash
cd jewellery_image_search
pip install -r requirements.txt
uvicorn api:app --reload
```

Runs on `http://localhost:8000`.

### Frontend

```bash
cd frontend
npm install
npm start
```

Runs on `http://localhost:3000` and expects the backend on port 8000.

> The FAISS index and embeddings in `features/` need to exist before the backend can serve queries — build them from your image directory first.

---

## 📝 Notes

- Matching is visual, not semantic. A gold-plated piece and a solid gold piece with the same design will look near-identical to the model, so material and price need to come from metadata filtering.
- Works best on clean catalogue shots. Images with multiple pieces or heavy hand/model context embed poorly.
- The index is static — adding images means re-embedding and rebuilding it.
