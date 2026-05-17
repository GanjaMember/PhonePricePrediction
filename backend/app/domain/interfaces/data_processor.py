from abc import ABC, abstractmethod
from typing import Iterable
from app.domain.schemes.phone import PhoneFeatures


class IDataProcessor(ABC):
    # ========== Public API ==========
    @abstractmethod
    def process_data(self, data: PhoneFeatures) -> Iterable:
        pass

    @abstractmethod
    def predict2price(self, y_pred: float) -> float:
        pass

    # ========== Private API ==========
    @abstractmethod
    def _load_data(self, data: Iterable) -> None:
        pass

    @abstractmethod
    def _clear_data(self, data: PhoneFeatures) -> Iterable:
        pass

    @abstractmethod
    def _featurize_data(self, data: Iterable) -> Iterable:
        pass
