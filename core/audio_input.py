import librosa
import numpy as np
from utils.logging_utils import get_logger
from models.parameter_schema import AudioData

logger = get_logger("AudioInput")

def load_audio(file_path: str, sr: int = 44100) -> AudioData:
    logger.info(f"Loading audio from {file_path} with sr={sr}")
    y, sr = librosa.load(file_path, sr=sr)
    duration = librosa.get_duration(y=y, sr=sr)
    logger.info(f"Loaded {duration:.2f}s of audio")
    return AudioData(y=y, sr=sr, duration=duration)
