from app.application.interfaces.model import IModel
from app.application.types import FeatureVector
from app.infra.config.app import MODEL_PATH
from sklearn.ensemble import ExtraTreesRegressor
import pickle


class Model(IModel):
    def __init__(self) -> None:
        self.model: ExtraTreesRegressor = None
        self._load_weights()

    # ========== Public API ==========
    def predict(self, data: FeatureVector) -> float:
        if self.model is None:
            raise Exception("The model isn't loaded")
        y_pred = self.model.predict(data)
        return y_pred.item()

    # ========== Private API ==========
    def _load_weights(self) -> None:
        if self.model is None:
            with open(MODEL_PATH, "rb") as file:
                self.model = pickle.load(file)


_model = Model()


def get_model() -> Model:
    return _model
