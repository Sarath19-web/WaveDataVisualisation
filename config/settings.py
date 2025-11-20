import os
from dotenv import load_dotenv

load_dotenv()

AUDIO_FRAME_RATE = int(os.getenv("AUDIO_FRAME_RATE", 60))
SAMPLE_RATE = int(os.getenv("SAMPLE_RATE", 44100))
DATA_DIR = os.getenv("DATA_DIR", "data")
AUDIO_DIR = os.path.join(DATA_DIR, "audio")
DATASETS_DIR = os.path.join(DATA_DIR, "datasets")

# Ensure directories exist
os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(DATASETS_DIR, exist_ok=True)
