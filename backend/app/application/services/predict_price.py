from app.application.dto.phone import PhoneData
from app.application.interfaces.data_processor import IDataProcessor
from app.application.interfaces.data_store import IDataStore
from app.application.interfaces.model import IModel
from datetime import datetime


class PredictPriceService:
    def __init__(
        self, processor: IDataProcessor, data_store: IDataStore, model: IModel
    ):
        self.processor = processor
        self.data_store = data_store
        self.model = model

    def predict_price(self, data: PhoneData):
        X = self.processor.process_data(data)
        y_pred = self.model.predict(X)
        price = self.processor.inverse_scale_price(y_pred)
        self.data_store.store_prediction(price, datetime.now())
        return price
