
from dataclasses import dataclass, field
from typing import Dict, Tuple
from .seat import Seat
from .enums import SeatType, SeatStatus

@dataclass(slots=True)
class Screen:
    id: str
    name: str
    rows: int
    cols: int
    default_type: SeatType = SeatType.REGULAR
    seats: Dict[str, Seat] = field(default_factory=dict)

    def __post_init__(self):
        # initialize grid seats if not provided
        if not self.seats:
            for r in range(self.rows):
                for c in range(self.cols):
                    sid = f"{self.id}-{r+1}-{c+1}"
                    stype = self.default_type
                    # simple tiering: last 2 rows premium, last row recliner
                    if r >= self.rows - 1:
                        stype = SeatType.RECLINER
                    elif r >= self.rows - 2:
                        stype = SeatType.PREMIUM
                    self.seats[sid] = Seat(id=sid, row=r+1, col=c+1, seat_type=stype)

    def seat_map(self):
        return self.seats
