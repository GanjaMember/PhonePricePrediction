from app.application.interfaces.data_store import IDataStore
from app.application.dto.prediction import Prediction
from app.infra.db.models.prediction import PredictionORM
from app.infra.logger import get_logger
from sqlalchemy.ext.asyncio import AsyncSession

logger = get_logger(__name__)


class DataStore(IDataStore):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def save_prediction(self, prediction: Prediction) -> None:
        logger.info(f"Saving prediction: {prediction}")
        db_prediction = PredictionORM(
            price=prediction.price,
            timestamp=prediction.timestamp
        )
        self.session.add(db_prediction)
        await self.session.flush()
