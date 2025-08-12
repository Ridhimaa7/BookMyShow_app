
from dataclasses import dataclass, field
from typing import List
from .screen import Screen

@dataclass(slots=True)
class Theater:
    id: str
    name: str
    city: str
    screens: List[Screen] = field(default_factory=list)
