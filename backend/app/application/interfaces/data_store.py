from abc import ABC, abstractmethod
from app.application.dto.prediction import Prediction


class IDataStore(ABC):
    @abstractmethod
    async def save_prediction(self, prediction: Prediction) -> None:
        pass
