from abc import ABC, abstractmethod
from app.application.dto.phone import PhoneData
from datetime import datetime


class IDataStore(ABC):
    @abstractmethod
    def store_prediction(self, features: PhoneData, prediction: float, timestamp: datetime) -> None:
        pass
