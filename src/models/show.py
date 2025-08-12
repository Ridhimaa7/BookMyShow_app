
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Dict, List
from .movie import Movie
from .screen import Screen
from .enums import SeatStatus
from .seat import Seat
from ..exceptions import InvalidSeatError, SeatUnavailableError

@dataclass(slots=True)
class Show:
    id: str
    movie: Movie
    screen: Screen
    start_time: datetime
    base_price: float
    _locks: Dict[str, datetime] = field(default_factory=dict)  # seat_id -> lock_expiry

    LOCK_MINUTES: int = 5

    def _find_seat(self, seat_id: str) -> Seat:
        seat = self.screen.seats.get(seat_id)
        if not seat:
            raise InvalidSeatError(f"Seat {seat_id} does not exist on screen {self.screen.id}")
        return seat

    def _clear_expired_locks(self):
        now = datetime.utcnow()
        expired = [sid for sid, t in self._locks.items() if t <= now]
        for sid in expired:
            # lock expiry returns seat to AVAILABLE only if still HELD
            seat = self._find_seat(sid)
            if seat.status == SeatStatus.HELD:
                seat.status = SeatStatus.AVAILABLE
            del self._locks[sid]

    def hold_seats(self, seat_ids: List[str]):
        self._clear_expired_locks()
        now = datetime.utcnow()
        for sid in seat_ids:
            seat = self._find_seat(sid)
            if seat.status != SeatStatus.AVAILABLE:
                raise SeatUnavailableError(f"Seat {sid} not available")
        # all good — hold
        for sid in seat_ids:
            seat = self._find_seat(sid)
            seat.status = SeatStatus.HELD
            self._locks[sid] = now + timedelta(minutes=self.LOCK_MINUTES)

    def book_seats(self, seat_ids: List[str]):
        self._clear_expired_locks()
        for sid in seat_ids:
            seat = self._find_seat(sid)
            if seat.status not in (SeatStatus.HELD, SeatStatus.AVAILABLE):
                raise SeatUnavailableError(f"Seat {sid} not bookable")
        # confirm
        for sid in seat_ids:
            seat = self._find_seat(sid)
            seat.status = SeatStatus.Booked if hasattr(SeatStatus, "Booked") else SeatStatus.BOOKED
            # remove lock if present
            if sid in self._locks:
                del self._locks[sid]
