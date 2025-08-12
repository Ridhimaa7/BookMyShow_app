
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Movie:
    id: str
    title: str
    duration_min: int
    language: str
    certificate: str
