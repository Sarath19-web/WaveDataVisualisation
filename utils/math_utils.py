import numpy as np

def normalize(data: np.ndarray) -> np.ndarray:
    """Min-max normalization to [0, 1]."""
    min_val = np.min(data)
    max_val = np.max(data)
    if max_val - min_val == 0:
        return np.zeros_like(data)
    return (data - min_val) / (max_val - min_val)

def map_range(value, in_min, in_max, out_min, out_max):
    return out_min + (out_max - out_min) * ((value - in_min) / (in_max - in_min))
