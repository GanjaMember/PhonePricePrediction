from abc import ABC, abstractmethod
from typing import Iterable


class IModel(ABC):
    # ========== Public API ==========
    @abstractmethod
    def predict(self, data: Iterable) -> float:
        pass

    # ========== Private API ==========
    @abstractmethod
    def _load_weights(self) -> None:
        pass
