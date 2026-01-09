import os
from PIL import Image

# Paths
RAW_DIR = os.path.join("data", "raw")
PROCESSED_DIR = os.path.join("data", "processed")
ALLOWED_EXTS = (".jpg", ".jpeg", ".png", ".webp")

def ensure_dirs():
    """Ensure raw and processed directories exist."""
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(PROCESSED_DIR, exist_ok=True)

def is_image(fname: str) -> bool:
    """Check if a filename has a valid image extension."""
    return fname.lower().endswith(ALLOWED_EXTS)

def resize_image(src_path: str, dst_path: str, size=(224, 224)):
    """Resize and save a single image to the processed directory."""
    img = Image.open(src_path).convert("RGB")
    img = img.resize(size, Image.Resampling.LANCZOS)
    img.save(dst_path, quality=90)

def run():
    """Preprocess all images in RAW_DIR and save them to PROCESSED_DIR."""
    ensure_dirs()
    files = [f for f in os.listdir(RAW_DIR) if is_image(f)]
    print(f"📂 Found {len(files)} images in {RAW_DIR}")

    count = 0
    for f in files:
        src = os.path.join(RAW_DIR, f)
        dst = os.path.join(PROCESSED_DIR, f)
        try:
            resize_image(src, dst)
            count += 1
            print(f"✅ Processed: {f}")
        except Exception as e:
            print(f"❌ Skipped {f}: {e}")

    print(f"🎉 Preprocessing complete → {count} images saved to {PROCESSED_DIR}")

if __name__ == "__main__":
    run()