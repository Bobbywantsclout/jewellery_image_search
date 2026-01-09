import torch, faiss, cv2
from PyQt5 import QtWidgets
import numpy as np
import sklearn

def main():
    print("Torch:", torch.__version__)
    print("FAISS:", faiss.__version__)
    print("OpenCV:", cv2.__version__)
    print("NumPy:", np.__version__)
    print("Scikit-learn:", sklearn.__version__)
    print("PyQt5 OK")

if __name__ == "__main__":
    main()