from dataclasses import dataclass
import numpy as np
from typing import List, Optional, Dict, Any

@dataclass
class AudioData:
    y: np.ndarray
    sr: int
    duration: float

@dataclass
class AnalysisResult:
    features: np.ndarray
    reduced_timbre: np.ndarray
    reduced_pitch: np.ndarray
    reduced_centroid_amp: np.ndarray
    labels: np.ndarray
    audio_path: str
    sr: int
    frame_rate: int
    amplitude: Optional[np.ndarray] = None  # RMS amplitude for sound detection
