from config.settings import AUDIO_FRAME_RATE, SAMPLE_RATE

def seconds_to_frames(seconds: float) -> int:
    return int(seconds * AUDIO_FRAME_RATE)

def frames_to_seconds(frames: int) -> float:
    return frames / AUDIO_FRAME_RATE

def samples_to_frames(samples: int) -> int:
    return int((samples / SAMPLE_RATE) * AUDIO_FRAME_RATE)

def frames_to_samples(frames: int) -> int:
    return int((frames / AUDIO_FRAME_RATE) * SAMPLE_RATE)
