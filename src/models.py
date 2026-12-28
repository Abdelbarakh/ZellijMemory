"""Domain objects for the local memory workbench."""
from dataclasses import dataclass
from datetime import datetime

CATEGORIES = ("Fact", "Preference", "Task", "Decision", "Note")


@dataclass(frozen=True)
class Memory:
    id: int
    title: str
    content: str
    category: str
    created_at: datetime


@dataclass(frozen=True)
class Match:
    memory: Memory
    score: float
    similarity: float
    recency: float
    terms: tuple[str, ...]
