from fastapi import APIRouter
from app.services.predict_price import PredictPriceService
from app.infra.repositories.data_processor_repo import DataProcessor
from app.infra.repositories.data_store_repo import DataStore
from app.infra.repositories.model_repo import Model
from app.domain.schemes.phone import PhoneFeatures
from app.infra.logger import get_logger

logger = get_logger(__name__)
predict_router = APIRouter(tags=["Predict Service Router"])


@predict_router.post("/predict", summary="Predict phone price")
async def predict(phone: PhoneFeatures):
    """
    Предсказывает стоимость телефона
    """
    try:
        processor = DataProcessor()
        data_store = DataStore()
        model = Model()
        service = PredictPriceService(processor, data_store, model)
        price = service.predict_price(phone)
        return {"predicted_price": round(float(price), 2)}
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return {"error": str(e)}
