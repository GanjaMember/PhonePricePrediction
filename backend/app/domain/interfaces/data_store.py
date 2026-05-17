from abc import ABC, abstractmethod
from app.domain.schemes.phone import PhoneFeatures


class IDataStore(ABC):
    @abstractmethod
    def store_prediction(self, features: PhoneFeatures, prediction: float, timestamp: float) -> None:
        pass
