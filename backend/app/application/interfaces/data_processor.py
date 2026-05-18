from abc import ABC, abstractmethod
from app.application.types import FeatureVector
from app.application.dto.phone import PhoneData


class IDataProcessor(ABC):
    # ========== Public API ==========
    @abstractmethod
    def process_data(self, data: PhoneData) -> FeatureVector:
        pass

    @abstractmethod
    def inverse_scale_price(self, y_pred: float) -> float:
        pass
