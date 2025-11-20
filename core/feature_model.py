from abc import ABC, abstractmethod
import numpy as np

class FeatureModel(ABC):
    @abstractmethod
    def fit_transform(self, features: np.ndarray) -> np.ndarray:
        pass
