
from enum import Enum, auto

class SeatType(str, Enum):
    REGULAR = "REGULAR"
    PREMIUM = "PREMIUM"
    RECLINER = "RECLINER"

class SeatStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    HELD = "HELD"
    BOOKED = "BOOKED"

class PaymentStatus(str, Enum):
    INITIATED = "INITIATED"
    PAID = "PAID"
    FAILED = "FAILED"
