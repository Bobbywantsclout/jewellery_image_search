import os
import numpy as np
import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import io

# Paths
IMAGE_DIR = os.path.join("data", "processed")
EMBEDDINGS_PATH = os.path.join("features", "embeddings.npy")
FILENAMES_PATH = os.path.join("features", "filenames.npy")

# Load pretrained ResNet50
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
model = torch.nn.Sequential(*list(model.children())[:-1])  # remove final layer
model.eval()

# Preprocessing transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
])

def get_embedding(img_path: str) -> np.ndarray:
    """Extract embedding from an image file path."""
    img = Image.open(img_path).convert("RGB")
    tensor = transform(img).unsqueeze(0)
    with torch.no_grad():
        vec = model(tensor).squeeze().numpy().astype("float32")
    return vec

def get_embedding_from_bytes(img_bytes: bytes) -> np.ndarray:
    """Extract embedding directly from raw image bytes (for API uploads)."""
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    tensor = transform(img).unsqueeze(0)
    with torch.no_grad():
        vec = model(tensor).squeeze().numpy().astype("float32")
    return vec

def run():
    """Generate embeddings for all images in IMAGE_DIR and save them."""
    files = [f for f in os.listdir(IMAGE_DIR)
             if f.lower().endswith((".jpg", ".jpeg", ".png"))]
    embeddings, filenames = [], []

    for f in files:
        path = os.path.join(IMAGE_DIR, f)
        try:
            vec = get_embedding(path)
            embeddings.append(vec)
            filenames.append(f)
        except Exception as e:
            print(f"Skipped {f}: {e}")

    embeddings = np.array(embeddings)
    np.save(EMBEDDINGS_PATH, embeddings)
    np.save(FILENAMES_PATH, filenames)

    print(f"✅ Saved {len(embeddings)} embeddings to {EMBEDDINGS_PATH}")

if __name__ == "__main__":
    run()