from app.domain.schemes.phone import PhoneFeatures
from app.domain.interfaces.data_processor import IDataProcessor
from app.domain.interfaces.data_store import IDataStore
from app.domain.interfaces.model import IModel


class PredictPriceService:
    def __init__(
        self, processor: IDataProcessor, data_store: IDataStore, model: IModel
    ):
        self.processor = processor
        self.data_store = data_store
        self.model = model

    def predict_price(self, data: PhoneFeatures):
        X = self.processor.process_data(data)
        price = self.model.predict(X)
        self.data_store.store_prediction(data, price, 0)
        return price
