"""Explainable TF-IDF cosine / recency ranking using only the standard library."""
import math
import re
from collections import Counter
from datetime import datetime

from .models import Match, Memory

MODES = ("Hybrid", "TF-IDF", "Recency")
HALF_LIFE_DAYS = 30.0
TOKEN = re.compile(r"[^\W_]+", re.UNICODE)


def tokenize(text: str) -> list[str]:
    return TOKEN.findall(text.casefold())


def _dot(left: dict[str, float], right: dict[str, float]) -> float:
    return sum(value * right.get(term, 0.0) for term, value in left.items())


def _normalized(counts: Counter, idf: dict[str, float]) -> dict[str, float]:
    weights = {term: (1 + math.log(count)) * idf[term]
               for term, count in counts.items() if term in idf}
    norm = math.sqrt(sum(weight * weight for weight in weights.values()))
    return {term: weight / norm for term, weight in weights.items()} if norm else {}


def rank(memories: list[Memory], query: str, mode: str, now: datetime,
         limit: int = 5, query_weight: float = 0.75) -> list[Match]:
    """Build bounded corpus IDF and rank matches; recency never impersonates text relevance."""
    if mode not in MODES:
        raise ValueError("Unsupported ranking mode.")
    if not 1 <= limit <= 20 or not 0 <= query_weight <= 1:
        raise ValueError("Invalid ranking parameters.")
    if mode != "Recency" and not tokenize(query):
        raise ValueError("Enter a query for TF-IDF or Hybrid ranking.")
    if not memories:
        return []
    docs = [Counter(tokenize(f"{m.title} {m.content}")) for m in memories]
    frequencies: Counter = Counter()
    for doc in docs:
        frequencies.update(doc.keys())
    idf = {term: math.log((1 + len(docs)) / (1 + frequency)) + 1
           for term, frequency in frequencies.items()}
    query_vec = _normalized(Counter(tokenize(query)), idf)
    matches = []
    for memory, doc in zip(memories, docs):
        vector = _normalized(doc, idf)
        similarity = min(1.0, _dot(vector, query_vec))
        age = max(0.0, (now - memory.created_at).total_seconds() / 86400)
        recency = 2 ** (-age / HALF_LIFE_DAYS)
        if mode != "Recency" and similarity <= 0.0:
            continue
        if mode == "TF-IDF":
            score = similarity
        elif mode == "Recency":
            score = recency
        else:
            score = query_weight * similarity + (1 - query_weight) * recency
        terms = tuple(sorted(set(vector) & set(query_vec),
                             key=lambda term: (-vector[term] * query_vec[term], term))[:12])
        matches.append(Match(memory, score, similarity, recency, terms))
    return sorted(matches, key=lambda match: (-match.score, -match.memory.id))[:limit]
