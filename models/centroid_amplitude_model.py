from sklearn.preprocessing import MinMaxScaler
import numpy as np

class CentroidAmplitudeModel:
    def __init__(self):
        self.scaler = MinMaxScaler()

    def fit_transform(self, features: np.ndarray) -> np.ndarray:
        # Centroid (52), RMS (53), Bandwidth (54)
        target = features[:, 52:55]
        return self.scaler.fit_transform(target)
