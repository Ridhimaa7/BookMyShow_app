
from __future__ import annotations
from dataclasses import replace
from typing import Dict, List
from datetime import datetime, timedelta
from ..models.movie import Movie
from ..models.screen import Screen
from ..models.theater import Theater
from ..models.show import Show
from ..models.booking import Booking

def _id(prefix: str, seq: int) -> str:
    return f"{prefix}_{seq:04d}"

class InMemoryDB:
    def __init__(self):
        self.movies: Dict[str, Movie] = {}
        self.theaters: Dict[str, Theater] = {}
        self.shows: Dict[str, Show] = {}
        self.bookings: Dict[str, Booking] = {}
        self._seq = 0

    def next_id(self, prefix: str) -> str:
        self._seq += 1
        return _id(prefix, self._seq)

    def add_movie(self, title: str, duration_min: int, language: str, certificate: str) -> Movie:
        mid = self.next_id("MOV")
        m = Movie(id=mid, title=title, duration_min=duration_min, language=language, certificate=certificate)
        self.movies[mid] = m
        return m

    def add_theater(self, name: str, city: str, screens: List[Screen]) -> Theater:
        tid = self.next_id("TH")
        # prefix screen ids with theater id for easy joins
        screens_prefixed = []
        for i, s in enumerate(screens, start=1):
            s = replace(s, id=f"{tid}-SCR{i}")
            s.__post_init__()  # rebuild seats with new id prefix
            screens_prefixed.append(s)
        t = Theater(id=tid, name=name, city=city, screens=screens_prefixed)
        self.theaters[tid] = t
        return t

    def add_show(self, movie: Movie, theater: Theater, screen_index: int, start_time: datetime, base_price: float) -> Show:
        sid = self.next_id("SHOW")
        screen = theater.screens[screen_index]
        show = Show(id=sid, movie=movie, screen=screen, start_time=start_time, base_price=base_price)
        self.shows[sid] = show
        return show

    def create_booking(self, user: str, show_id: str, seat_ids: List[str], amount: float) -> Booking:
        bid = self.next_id("BOOK")
        b = Booking(id=bid, user=user, show_id=show_id, seat_ids=seat_ids, amount=amount)
        self.bookings[bid] = b
        return b

    # Seed demo data
    def seed(self):
        m1 = self.add_movie("Interstellar", 169, "English", "U/A")
        m2 = self.add_movie("3 Idiots", 171, "Hindi", "U/A")
        t1 = self.add_theater("PVR Phoenix", "Bengaluru", screens=[Screen(id="X", name="Screen 1", rows=5, cols=6)])
        t2 = self.add_theater("INOX Galleria", "Bengaluru", screens=[Screen(id="Y", name="Screen 2", rows=6, cols=7)])
        now = datetime.now().replace(minute=0, second=0, microsecond=0)
        self.add_show(m1, t1, 0, now + timedelta(hours=2), base_price=250.0)
        self.add_show(m2, t2, 0, now + timedelta(hours=3), base_price=220.0)
        return self
