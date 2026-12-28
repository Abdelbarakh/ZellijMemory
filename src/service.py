"""Application service: validate inputs and keep ranking separate from storage."""
from datetime import UTC, datetime, timedelta
from time import perf_counter

from .models import CATEGORIES, Match, Memory
from .ranking import rank
from .repository import MAX_MEMORIES, CapacityError, MemoryRepository


class MemoryService:
    def __init__(self, repository: MemoryRepository | None = None) -> None:
        self.repository = repository or MemoryRepository()

    def add(self, title: str, content: str, category: str,
            created_at: datetime | None = None) -> Memory:
        if not isinstance(title, str) or not isinstance(content, str):
            raise TypeError("Title and content must be text.")
        title, content = title.strip(), content.strip()
        if not 1 <= len(title) <= 100:
            raise ValueError("Title must contain 1–100 characters.")
        if not 1 <= len(content) <= 2000:
            raise ValueError("Content must contain 1–2,000 characters.")
        if category not in CATEGORIES:
            raise ValueError("Unsupported category.")
        if "\x00" in title + content:
            raise ValueError("NUL characters are not allowed.")
        if created_at is None:
            created_at = datetime.now(UTC)
        if created_at.tzinfo is None or created_at.utcoffset() is None:
            raise ValueError("Date must include its timezone.")
        return self.repository.add(title, content, category, created_at.astimezone(UTC))

    def browse(self, category: str = "All") -> list[Memory]:
        if category != "All" and category not in CATEGORIES:
            raise ValueError("Unsupported category.")
        return [memory for memory in self.repository.all()
                if category == "All" or memory.category == category]

    def search(self, query: str, mode: str, category: str, limit: int,
               query_weight: float, now: datetime | None = None) -> tuple[list[Match], float]:
        if not isinstance(query, str) or len(query) > 500:
            raise ValueError("Query must be text of at most 500 characters.")
        if now is None:
            now = datetime.now(UTC)
        started = perf_counter()
        matches = rank(self.browse(category), query, mode, now, limit, query_weight)
        return matches, (perf_counter() - started) * 1000

    def seed_demo(self) -> int:
        """Load a small synthetic dataset once; repeated calls skip existing demo titles."""
        items = [
            ("Supplier inspection plan", "Inspect incoming nozzles, record defect rates and quarantine suspect batches.",
             "Task", 2),
            ("Quality metric definition", "First pass yield equals accepted units divided by total inspected units.",
             "Fact", 36),
            ("Security default", "Require multifactor authentication and explicit approval for sensitive agent tools.",
             "Decision", 12),
            ("Dashboard style", "Prefer concise English dashboards with readable labels and light or dark themes.",
             "Preference", 4),
            ("Logistics meeting", "Review weekly inventory, shipment tracking and delivery exceptions on Friday.",
             "Note", 1),
            ("Search evaluation", "Measure retrieval precision on synthetic data and report latency with actual run times.",
             "Task", 8),
            ("Research note", "A knowledge base uses chunking, page provenance and local similarity search.",
             "Fact", 20),
            ("Memory retention", "Keep only necessary details, avoid secrets, and allow deletion of stored memories.",
             "Decision", 60),
        ]
        now = datetime.now(UTC)
        existing = {(memory.title, memory.content, memory.category) for memory in self.browse()}
        pending = [item for item in items if item[:3] not in existing]
        if self.repository.count() + len(pending) > MAX_MEMORIES:
            raise CapacityError("Not enough free memory slots to load the demo collection.")
        for title, body, category, day in pending:
            self.add(title, body, category, now - timedelta(days=day))
        return len(pending)
