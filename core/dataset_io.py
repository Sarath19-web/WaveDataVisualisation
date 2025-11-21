import numpy as np
import json
import os
from models.parameter_schema import AnalysisResult
from utils.logging_utils import get_logger

logger = get_logger("DatasetIO")

def save_dataset(result: AnalysisResult, output_path: str):
    logger.info(f"Saving dataset to {output_path}")
    np.savez(
        output_path,
        features=result.features,
        reduced_timbre=result.reduced_timbre,
        reduced_pitch=result.reduced_pitch,
        reduced_centroid_amp=result.reduced_centroid_amp,
        labels=result.labels,
        amplitude=result.amplitude  # Save amplitude
    )
    
    meta_path = output_path.replace(".npz", ".json")
    with open(meta_path, "w") as f:
        json.dump({
            "audio_path": result.audio_path,
            "sr": result.sr,
            "frame_rate": result.frame_rate,
            "n_frames": result.features.shape[0]
        }, f, indent=4)

def load_dataset(path: str) -> AnalysisResult:
    logger.info(f"Loading dataset from {path}")
    data = np.load(path, allow_pickle=True)
    meta_path = path.replace(".npz", ".json")
    with open(meta_path, "r") as f:
        meta = json.load(f)
        
    return AnalysisResult(
        features=data["features"],
        reduced_timbre=data["reduced_timbre"],
        reduced_pitch=data["reduced_pitch"],
        reduced_centroid_amp=data["reduced_centroid_amp"],
        labels=data["labels"],
        audio_path=meta["audio_path"],
        sr=meta["sr"],
        frame_rate=meta["frame_rate"],
        amplitude=data.get("amplitude", None)  # Load amplitude if available
    )
