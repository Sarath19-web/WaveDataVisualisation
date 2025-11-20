from sklearn.cluster import KMeans
import numpy as np
from models.timbre_space_model import TimbreSpaceModel
from models.pitch_class_space_model import PitchClassSpaceModel
from models.centroid_amplitude_model import CentroidAmplitudeModel
from utils.logging_utils import get_logger

logger = get_logger("Reduction")

class Reducer:
    def __init__(self, random_state: int = 42):
        self.random_state = random_state
        self.timbre_model = TimbreSpaceModel(random_state)
        self.pitch_model = PitchClassSpaceModel(random_state)
        self.amp_model = CentroidAmplitudeModel()

    def reduce_timbre(self, features: np.ndarray) -> np.ndarray:
        return self.timbre_model.fit_transform(features)

    def reduce_pitch(self, features: np.ndarray) -> np.ndarray:
        return self.pitch_model.fit_transform(features)

    def reduce_centroid_amp(self, features: np.ndarray) -> np.ndarray:
        return self.amp_model.fit_transform(features)

    def cluster_features(self, features: np.ndarray, n_clusters: int = 5) -> np.ndarray:
        kmeans = KMeans(n_clusters=n_clusters, random_state=self.random_state, n_init=10)
        return kmeans.fit_predict(features)
