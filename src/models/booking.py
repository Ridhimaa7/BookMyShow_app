
from dataclasses import dataclass, field
from datetime import datetime
from typing import List
from .show import Show
from .enums import PaymentStatus

@dataclass(slots=True)
class Booking:
    id: str
    user: str  # simple for demo
    show_id: str
    seat_ids: List[str]
    amount: float
    payment_status: PaymentStatus = PaymentStatus.INITIATED
    created_at: datetime = field(default_factory=datetime.utcnow)
