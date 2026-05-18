from abc import ABC, abstractmethod
from app.application.types import FeatureVector


class IModel(ABC):
    # ========== Public API ==========
    @abstractmethod
    def predict(self, data: FeatureVector) -> float:
        pass
