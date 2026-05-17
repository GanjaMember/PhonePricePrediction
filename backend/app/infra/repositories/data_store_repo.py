from app.domain.interfaces.data_store import IDataStore
from app.domain.schemes.phone import PhoneFeatures


class DataStore(IDataStore):
    def store_prediction(self, features: PhoneFeatures, prediction: float, timestamp: float) -> None:
        return
