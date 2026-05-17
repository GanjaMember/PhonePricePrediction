from app.domain.interfaces.model import IModel
from typing import Iterable


class Model(IModel):
    # ========== Public API ==========
    def predict(self, data: Iterable) -> float:
        return 0

    # ========== Private API ==========
    def _load_weights(self) -> None:
        return
