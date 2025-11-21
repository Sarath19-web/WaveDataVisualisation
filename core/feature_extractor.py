import librosa
import numpy as np
from utils.logging_utils import get_logger
from utils.profiling import time_execution

logger = get_logger("FeatureExtractor")

class FeatureExtractor:
    def __init__(self, sr: int, hop_length: int):
        self.sr = sr
        self.hop_length = hop_length

    @time_execution
    def extract_features(self, y: np.ndarray) -> tuple:
        logger.info("Extracting features...")
        
        # MFCCs (Timbre)
        mfcc = librosa.feature.mfcc(y=y, sr=self.sr, n_mfcc=40, hop_length=self.hop_length)
        
        # Chroma (Pitch)
        chroma = librosa.feature.chroma_stft(y=y, sr=self.sr, hop_length=self.hop_length)
        
        # Spectral Centroid (Brightness)
        centroid = librosa.feature.spectral_centroid(y=y, sr=self.sr, hop_length=self.hop_length)
        
        # RMS Amplitude (Loudness) - for sound detection
        rms = librosa.feature.rms(y=y, hop_length=self.hop_length)
        
        # Spectral Bandwidth
        bandwidth = librosa.feature.spectral_bandwidth(y=y, sr=self.sr, hop_length=self.hop_length)
        
        # Spectral Rolloff
        rolloff = librosa.feature.spectral_rolloff(y=y, sr=self.sr, hop_length=self.hop_length)
        
        # Zero Crossing Rate
        zcr = librosa.feature.zero_crossing_rate(y=y, hop_length=self.hop_length)

        # Stack all features
        features = np.vstack([mfcc, chroma, centroid, rms, bandwidth, rolloff, zcr])
        
        # Transpose to (n_frames, n_features)
        features_transposed = features.T
        
        # Return features and amplitude separately
        amplitude = rms.flatten()  # 1D array of RMS values per frame
        
        return features_transposed, amplitude
