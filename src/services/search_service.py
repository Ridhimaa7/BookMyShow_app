
from datetime import date
from typing import List
from ..storage.in_memory import InMemoryDB
from ..models.show import Show

class SearchService:
    def __init__(self, db: InMemoryDB):
        self.db = db

    def movies_in_city(self, city: str) -> List[str]:
        theater_ids = [t.id for t in self.db.theaters.values() if t.city.lower() == city.lower()]
        movie_titles = set()
        for show in self.db.shows.values():
            if show.screen.id.split('-')[0] in theater_ids:  # screen id prefixed by theater id
                movie_titles.add(show.movie.title)
        return sorted(movie_titles)

    def shows_for_movie(self, city: str, movie_title: str, on: date) -> List[Show]:
        result = []
        for show in self.db.shows.values():
            if (show.movie.title.lower() == movie_title.lower()
                and show.start_time.date() == on
                and any(t.id == show.screen.id.split('-')[0] and t.city.lower()==city.lower()
                        for t in self.db.theaters.values())):
                result.append(show)
        return sorted(result, key=lambda s: s.start_time)
