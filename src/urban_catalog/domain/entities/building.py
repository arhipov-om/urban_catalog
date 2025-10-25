from dataclasses import dataclass
from uuid import UUID


@dataclass
class Building:
    """Domain building"""
    uid: UUID
    name: str
    coordinates: list[tuple[int, int]]
