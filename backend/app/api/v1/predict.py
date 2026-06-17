from fastapi import APIRouter, Depends
from app.application.services.predict_price import PredictPriceService
from app.api.schemas.phone import PhoneInput
from app.api.mappers.phone import convert_to_phone_data
from app.infra.logger import get_logger
from app.bootstrap.dependencies import get_predict_price_service

logger = get_logger(__name__)
predict_router = APIRouter(tags=["Predict Service Router"])


@predict_router.post("/predict", summary="Predict phone price")
async def predict(
    phone: PhoneInput,
    service: PredictPriceService = Depends(get_predict_price_service)
):
    """
    Predict phone price
    """
    try:
        phone_data = convert_to_phone_data(phone)
        price = await service.predict_price(phone_data)
        return {"predicted_price": round(float(price), 2)}
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return {"error": str(e)}
