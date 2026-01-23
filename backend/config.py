import os
from pathlib import ROOT_DIR

# Base Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
AUDIO_FOLDER = os.path.join(UPLOAD_FOLDER, 'audio')
IMAGE_FOLDER = os.path.join(UPLOAD_FOLDER, 'images')

# Persistence Files
MEMORY_FILE = os.path.join(DATA_DIR, 'memory.json')
INDEX_FILE = os.path.join(DATA_DIR, 'faiss.index')

# Make sure they exist
for folder in [DATA_DIR, AUDIO_FOLDER, IMAGE_FOLDER]:
    os.makedirs(folder, exist_ok=True)
