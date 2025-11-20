from sklearn.decomposition import PCA
from sklearn.preprocessing import MinMaxScaler
import numpy as np

class TimbreSpaceModel:
    def __init__(self, random_state=42):
        self.pca = PCA(n_components=3, random_state=random_state)
        self.scaler = MinMaxScaler()

    def fit_transform(self, features: np.ndarray) -> np.ndarray:
        # MFCCs are usually the first coefficients. Assuming first 40.
        mfcc = features[:, :40]
        reduced = self.pca.fit_transform(mfcc)
        return self.scaler.fit_transform(reduced)
