from fastapi import APIRouter
from app.application.services.predict_price import PredictPriceService
from app.infra.repositories.data_processor_repo import DataProcessor
from app.infra.repositories.data_store_repo import DataStore
from app.infra.repositories.model_repo import Model
from app.api.schemas.phone import PhoneInput
from app.api.mappers.phone import convert_to_phone_data
from app.infra.logger import get_logger

logger = get_logger(__name__)
predict_router = APIRouter(tags=["Predict Service Router"])


@predict_router.post("/predict", summary="Predict phone price")
async def predict(phone: PhoneInput):
    """
    Предсказывает стоимость телефона
    """
    try:
        processor = DataProcessor()
        data_store = DataStore()
        model = Model()
        service = PredictPriceService(processor, data_store, model)
        phone_data = convert_to_phone_data(phone)
        price = service.predict_price(phone_data)
        return {"predicted_price": round(float(price), 2)}
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return {"error": str(e)}
