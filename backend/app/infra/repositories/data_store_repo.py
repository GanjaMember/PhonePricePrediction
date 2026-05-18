from app.application.interfaces.data_store import IDataStore
from app.application.dto.phone import PhoneData
from datetime import datetime


class DataStore(IDataStore):
    def store_prediction(self, features: PhoneData, prediction: float, timestamp: datetime) -> None:
        return
