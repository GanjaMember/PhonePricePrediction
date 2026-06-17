from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.infra.db.session import get_session
from app.infra.repositories.data_processor_repo import get_processor
from app.infra.repositories.data_store_repo import DataStore
from app.infra.repositories.model_repo import get_model
from app.application.services.predict_price import PredictPriceService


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
