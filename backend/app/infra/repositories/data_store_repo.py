from app.application.interfaces.data_store import IDataStore
from datetime import datetime


class DataStore(IDataStore):
    def store_prediction(self, prediction: float, timestamp: datetime) -> None:
        return
