from app.application.interfaces.model import IModel
from app.application.types import FeatureVector


class Model(IModel):
    # ========== Public API ==========
    def predict(self, data: FeatureVector) -> float:
        return 0

    # ========== Private API ==========
    def _load_weights(self) -> None:
        return
