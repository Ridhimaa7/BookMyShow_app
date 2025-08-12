
from dataclasses import dataclass
from .enums import SeatType, SeatStatus

@dataclass(slots=True)
class Seat:
    id: str
    row: int
    col: int
    seat_type: SeatType
    status: SeatStatus = SeatStatus.AVAILABLE

    def is_available(self) -> bool:
        return self.status == SeatStatus.AVAILABLE
