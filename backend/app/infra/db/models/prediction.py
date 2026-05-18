from datetime import datetime
from sqlalchemy import Float, DateTime
from app.infra.db.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column
import uuid


class PredictionORM(Base):
    __tablename__ = "predictions"

    pred_id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
