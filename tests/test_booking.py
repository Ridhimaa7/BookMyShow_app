
from src.storage.in_memory import InMemoryDB
from src.pricing.strategy import CompositePricing, WeekendPricing, PrimeTimePricing, SeatTypePricing
from src.services.booking_service import BookingService
import unittest
class BookingFlowTest(unittest.TestCase):
    def setUp(self):
        self.db = InMemoryDB().seed()
        self.pricing = CompositePricing([
            WeekendPricing(0.2),
            PrimeTimePricing(0.1),
            SeatTypePricing({"PREMIUM": 50, "RECLINER": 120})
        ])
        self.svc = BookingService(self.db, self.pricing)

    def test_quote_and_book(self):
        show_id, show = next(iter(self.db.shows.items()))
        seats = list(show.screen.seats.keys())[:2]
        quoted = self.svc.quote(show_id, seats)
        self.assertGreater(quoted, 0)
        b = self.svc.start_booking("user", show_id, seats)
        self.assertEqual(b.amount, quoted)
        b2 = self.svc.confirm_payment(b.id, True)
        self.assertEqual(b2.payment_status.value, "PAID")

if __name__ == "__main__":
    unittest.main()
