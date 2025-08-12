
from src.pricing.strategy import CompositePricing, WeekendPricing, PrimeTimePricing, SeatTypePricing
from src.services.search_service import SearchService
from src.services.booking_service import BookingService
from src.storage.in_memory import InMemoryDB


def main():
    db = InMemoryDB().seed()
    search = SearchService(db)
    pricing = CompositePricing([
        WeekendPricing(percentage=0.20),
        PrimeTimePricing(percentage=0.10),
        SeatTypePricing(premium_map={"PREMIUM": 50, "RECLINER": 120})
    ])
    booking_service = BookingService(db, pricing)

    city = "Bengaluru"
    print(f"Movies in {city}: ", search.movies_in_city(city))

    # pick first show
    show_id, show = next(iter(db.shows.items()))
    sample_seats = list(show.screen.seats.keys())[:3]
    print("Show:", show.movie.title, "@", show.start_time, "Base:", show.base_price)
    print("Trying seats:", sample_seats)

    # quote
    price = booking_service.quote(show_id, sample_seats)
    print("Quoted total:", price)

    # reserve & create booking
    booking = booking_service.start_booking(user="riddhima", show_id=show_id, seat_ids=sample_seats)
    print("Booking created:", booking.id, "Amount:", booking.amount, "Payment:", booking.payment_status.value)

    # confirm payment
    booking = booking_service.confirm_payment(booking.id, success=True)
    print("Payment status:", booking.payment_status.value)

if __name__ == "__main__":
    main()
