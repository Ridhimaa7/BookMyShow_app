
# BookMyShow – Low-Level Design (Python)

Object-oriented movie ticket booking system simulating core flows of BookMyShow:
- Multiplex & screens
- Shows & scheduling
- Seat inventory & locking
- Booking & payment status
- Pluggable pricing strategies (weekend, prime-time, seat-type)

**Tech:** Python 3.10+, no external deps. In-memory storage for simplicity.

## Run (VS Code friendly)

```bash
# 1) Create & activate venv
python -m venv .venv
# Windows PowerShell
. .venv/Scripts/Activate.ps1
# macOS/Linux
# source .venv/bin/activate

# 2) Run demo
python src/app.py
```

## Project Structure

```
src/
  models/
    enums.py, movie.py, seat.py, screen.py, theater.py, show.py, booking.py
  pricing/strategy.py
  services/booking_service.py, search_service.py
  storage/in_memory.py
  exceptions.py
  app.py
tests/
  test_booking.py
```

## Design Notes

- **SRP/ISP**: Models only hold data + minimal invariants; services orchestrate use-cases.
- **Open/Closed**: Pricing uses the **Strategy** pattern. Add new strategies without touching booking logic.
- **Liskov**: Pricing strategies share a common interface and are freely swappable.
- **Dependency Inversion**: Services depend on `AbstractPricingStrategy` and storage interfaces (in-memory impl provided).

## Example — Pricing Strategy Composition

```py
from pricing.strategy import CompositePricing, WeekendPricing, PrimeTimePricing, SeatTypePricing

strategy = CompositePricing([
    WeekendPricing(percentage=0.20),      # +20% on Sat/Sun
    PrimeTimePricing(percentage=0.10),    # +10% 6–10pm
    SeatTypePricing(premium_map={"PREMIUM": 50, "RECLINER": 120}) # flat add-ons
])
```

## Tests

```bash
python -m unittest -v
```

## Git Quickstart

```bash
git init
git add .
git commit -m "feat: initial BookMyShow LLD in Python"
git branch -M main
# Create an empty repo on GitHub first (no README). Then set your remote:
git remote add origin https://github.com/<YOUR_USERNAME>/bookmyshow-lld-python.git
git push -u origin main
```
