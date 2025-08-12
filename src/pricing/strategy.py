
from __future__ import annotations
from dataclasses import dataclass
from datetime import time
from typing import Protocol, List, Dict
from ..models.enums import SeatType

class AbstractPricingStrategy(Protocol):
    def apply(self, base_price: float, *, seat_type: SeatType, start_time) -> float: ...

@dataclass(slots=True)
class WeekendPricing:
    percentage: float = 0.2  # +20%

    def apply(self, base_price: float, *, seat_type: SeatType, start_time) -> float:
        if start_time.weekday() >= 5:  # 5=Sat,6=Sun
            return base_price * (1 + self.percentage)
        return base_price

@dataclass(slots=True)
class PrimeTimePricing:
    percentage: float = 0.1  # +10%
    start: time = time(18, 0)
    end: time = time(22, 0)

    def apply(self, base_price: float, *, seat_type: SeatType, start_time) -> float:
        if self.start <= start_time.time() <= self.end:
            return base_price * (1 + self.percentage)
        return base_price

@dataclass(slots=True)
class SeatTypePricing:
    premium_map: Dict[str, float]  # e.g., {"PREMIUM": 50, "RECLINER": 120}

    def apply(self, base_price: float, *, seat_type: SeatType, start_time) -> float:
        return base_price + self.premium_map.get(seat_type.value, 0.0)

@dataclass(slots=True)
class CompositePricing:
    strategies: List[AbstractPricingStrategy]

    def apply(self, base_price: float, *, seat_type: SeatType, start_time) -> float:
        price = base_price
        for s in self.strategies:
            price = s.apply(price, seat_type=seat_type, start_time=start_time)
        return round(price, 2)
