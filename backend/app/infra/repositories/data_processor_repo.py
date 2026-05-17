from app.domain.interfaces.data_processor import IDataProcessor
from app.domain.schemes.phone import PhoneFeatures
from typing import Iterable


class DataProcessor(IDataProcessor):
    # ========== Public API ==========
    def process_data(self, data: PhoneFeatures) -> Iterable:
        return []

    def predict2price(self, y_pred: float) -> float:
        return 0

    # ========== Private API ==========
    def _load_data(self, data: Iterable) -> None:
        return

    def _clear_data(self, data: Iterable) -> Iterable:
        return []

    def _featurize_data(self, data: Iterable) -> Iterable:
        return []
