from sklearn.decomposition import PCA
from sklearn.preprocessing import MinMaxScaler
import numpy as np

class PitchClassSpaceModel:
    def __init__(self, random_state=42):
        self.pca = PCA(n_components=3, random_state=random_state)
        self.scaler = MinMaxScaler()

    def fit_transform(self, features: np.ndarray) -> np.ndarray:
        # Chroma features are usually after MFCCs. Assuming 40:52.
        chroma = features[:, 40:52]
        reduced = self.pca.fit_transform(chroma)
        return self.scaler.fit_transform(reduced)
