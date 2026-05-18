from dataclasses import dataclass
from datetime import datetime
import uuid


@dataclass
class Prediction:
    id: uuid.UUID | None
    price: float
    timestamp: datetime
