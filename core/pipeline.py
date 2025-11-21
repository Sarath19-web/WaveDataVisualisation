from .audio_input import load_audio
from .feature_extractor import FeatureExtractor
from .reduction import Reducer
from .dataset_io import save_dataset
from models.parameter_schema import AnalysisResult
from config.settings import AUDIO_FRAME_RATE, SAMPLE_RATE
from utils.logging_utils import get_logger
import os

logger = get_logger("Pipeline")

def run_analysis(audio_path: str, output_dir: str) -> str:
    # Load Audio
    audio_data = load_audio(audio_path, sr=SAMPLE_RATE)
    
    # Calculate hop length for fixed frame rate
    hop_length = int(SAMPLE_RATE / AUDIO_FRAME_RATE)
    
    # Extract Features
    extractor = FeatureExtractor(sr=SAMPLE_RATE, hop_length=hop_length)
    features, amplitude = extractor.extract_features(audio_data.y)
    
    # Reduce & Cluster
    reducer = Reducer()
    reduced_timbre = reducer.reduce_timbre(features)
    reduced_pitch = reducer.reduce_pitch(features)
    reduced_centroid_amp = reducer.reduce_centroid_amp(features)
    labels = reducer.cluster_features(features)
    
    # Create Result
    result = AnalysisResult(
        features=features,
        reduced_timbre=reduced_timbre,
        reduced_pitch=reduced_pitch,
        reduced_centroid_amp=reduced_centroid_amp,
        labels=labels,
        audio_path=audio_path,
        sr=SAMPLE_RATE,
        frame_rate=AUDIO_FRAME_RATE,
        amplitude=amplitude  # Add amplitude for sound detection
    )
    
    # Save
    # Remove any audio extension and add .npz
    filename = os.path.splitext(os.path.basename(audio_path))[0] + ".npz"
    output_path = os.path.join(output_dir, filename)
    save_dataset(result, output_path)
    
    return output_path
