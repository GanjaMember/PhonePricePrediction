from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.application.services.predict_price import PredictPriceService
from app.infra.repositories.data_processor_repo import get_processor
from app.infra.repositories.data_store_repo import DataStore
from app.infra.repositories.model_repo import get_model
from app.api.schemas.phone import PhoneInput
from app.api.mappers.phone import convert_to_phone_data
from app.infra.db.session import get_session
from app.infra.logger import get_logger

logger = get_logger(__name__)
predict_router = APIRouter(tags=["Predict Service Router"])


async def get_predict_price_service(
    session: AsyncSession = Depends(get_session),
) -> PredictPriceService:
    """
    Creates PredictPriceService with all dependencies injected.
    """
    processor = get_processor()
    model = get_model()
    data_store = DataStore(session)

    service = PredictPriceService(processor, data_store, model)
    return service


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
