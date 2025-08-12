
from __future__ import annotations
from typing import List
from ..models.booking import Booking
from ..models.enums import PaymentStatus
from ..pricing.strategy import AbstractPricingStrategy
from ..exceptions import BookingStateError
from ..storage.in_memory import InMemoryDB

class BookingService:
    def __init__(self, db: InMemoryDB, pricing: AbstractPricingStrategy):
        self.db = db
        self.pricing = pricing

    def quote(self, show_id: str, seat_ids: List[str]) -> float:
        show = self.db.shows[show_id]
        total = 0.0
        for sid in seat_ids:
            seat = show.screen.seats[sid]
            total += self.pricing.apply(show.base_price, seat_type=seat.seat_type, start_time=show.start_time)
        return round(total, 2)

    def start_booking(self, user: str, show_id: str, seat_ids: List[str]) -> Booking:
        show = self.db.shows[show_id]
        show.hold_seats(seat_ids)
        amount = self.quote(show_id, seat_ids)
        booking = self.db.create_booking(user=user, show_id=show_id, seat_ids=seat_ids, amount=amount)
        return booking

    def confirm_payment(self, booking_id: str, success: bool) -> Booking:
        booking = self.db.bookings[booking_id]
        if booking.payment_status != PaymentStatus.INITIATED:
            raise BookingStateError("Booking already finalized")
        booking.payment_status = PaymentStatus.PAID if success else PaymentStatus.FAILED
        if success:
            show = self.db.shows[booking.show_id]
            show.book_seats(booking.seat_ids)
        return booking
