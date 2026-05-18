from abc import ABC, abstractmethod
from datetime import datetime


class IDataStore(ABC):
    @abstractmethod
    def store_prediction(self, prediction: float, timestamp: datetime) -> None:
        pass
