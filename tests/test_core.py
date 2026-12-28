from datetime import UTC, datetime, timedelta

import pytest

from src.ranking import rank
from src.repository import MAX_MEMORIES, CapacityError, MemoryRepository
from src.service import MemoryService

NOW = datetime(2026, 12, 1, tzinfo=UTC)


def test_add_browse_delete_clear():
    service = MemoryService()
    first = service.add("Quality", "Inspect batch", "Fact", NOW)
    service.add("Task", "Write documentation", "Task", NOW)
    assert service.repository.count() == 2
    assert service.browse("Fact") == [first]
    assert service.repository.delete(first.id)
    assert not service.repository.delete(first.id)
    assert service.repository.count() == 1
    service.repository.clear()
    assert not service.browse()


@pytest.mark.parametrize("title,body,category", [
    ("", "content", "Fact"), ("x" * 101, "content", "Fact"),
    ("valid", "", "Fact"), ("valid", "x" * 2001, "Fact"),
    ("valid", "content", "unknown"), ("\x00", "content", "Fact"),
])
def test_validation(title, body, category):
    service = MemoryService()
    with pytest.raises(ValueError):
        service.add(title, body, category)


def test_date_validation():
    with pytest.raises(ValueError):
        MemoryService().add("title", "body", "Fact", datetime(2026, 1, 1))


def test_sql_literal_and_session_isolation():
    first = MemoryService()
    second = MemoryService()
    memory = first.add("'; DROP TABLE memories;--", "<script>unsafe</script>", "Note")
    assert memory == first.browse()[0]
    assert second.browse() == []
    assert first.repository.count() == 1


def test_capacity():
    repo = MemoryRepository()
    for _ in range(MAX_MEMORIES):
        repo.add("x", "y", "Fact", NOW)
    with pytest.raises(CapacityError):
        repo.add("x", "y", "Fact", NOW)


def test_tfidf_excludes_no_overlap_and_explains_terms():
    service = MemoryService()
    expected = service.add("Quality inspection", "Quality defect batch", "Task", NOW)
    service.add("Logistics", "Shipment tracking", "Note", NOW)
    results, elapsed = service.search("quality defect", "TF-IDF", "All", 5, 0.75, NOW)
    assert len(results) == 1 and results[0].memory == expected
    assert set(results[0].terms) == {"quality", "defect"}
    assert 0 < results[0].similarity <= 1
    assert elapsed >= 0


def test_recency_half_life():
    service = MemoryService()
    old = service.add("Old", "test", "Fact", NOW - timedelta(days=30))
    recent = service.add("Recent", "test", "Fact", NOW)
    matches = rank(service.browse(), "", "Recency", NOW)
    assert [m.memory for m in matches] == [recent, old]
    assert matches[1].recency == pytest.approx(0.5)


def test_hybrid_respects_relevance_and_weight():
    service = MemoryService()
    old = service.add("Older", "security", "Fact", NOW - timedelta(days=120))
    recent = service.add("Recent", "security other", "Fact", NOW)
    service.add("Unrelated", "potato", "Fact", NOW)
    matches, _ = service.search("security", "Hybrid", "All", 5, 0.0, NOW)
    assert [m.memory for m in matches] == [recent, old]
    for match in matches:
        assert match.score == match.recency


def test_unicode_tokenization_and_limit():
    service = MemoryService()
    service.add("Café", "qualité sécurité", "Note", NOW)
    matches, _ = service.search("QUALITÉ", "TF-IDF", "Note", 1, 0.75, NOW)
    assert matches[0].terms == ("qualité",)
    with pytest.raises(ValueError):
        service.search("x" * 501, "Hybrid", "All", 5, 0.75, NOW)


def test_empty_and_unknown_query():
    service = MemoryService()
    service.add("Inspection", "Quality", "Note", NOW)
    assert service.search("unknown", "Hybrid", "All", 5, 0.75, NOW)[0] == []
    with pytest.raises(ValueError):
        service.search("", "Hybrid", "All", 5, 0.75, NOW)


def test_demo_is_idempotent():
    service = MemoryService()
    assert service.seed_demo() == 8
    assert service.seed_demo() == 0
    assert service.repository.count() == 8
