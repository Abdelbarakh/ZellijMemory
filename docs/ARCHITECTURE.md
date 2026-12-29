# Architecture and System Design

## Scope and trust boundaries

A standalone, local or hosted Streamlit workbench for human-entered synthetic agent memories. Browser input is untrusted; MemoryService validates lengths, category and dates before storage. UI user strings are rendered as text rather than interpolated into HTML. There is no tool execution, network API or automatic memory extraction.

## Design

A modular monolith with immutable domain models, a repository owning SQLite lifecycle, and a service coordinating retrieval and validation. Composition is used rather than inheritance. The ranker is a pure function with an injectable clock, enabling deterministic unit tests. Session state owns a distinct service and in-memory database; it is not cached globally.

## Retrieval

1. Category filter using typed categories.
2. Unicode casefolded word tokenization on title and content.
3. Smoothed IDF and sublinear term frequency; vector normalization.
4. Calculate cosine similarity and exponential recency decay.
5. Reject zero textual overlap for text-dependent modes and sort stably.
6. Return bounded result count, contributing terms, and elapsed processing time.

Time cost is approximately linear in corpus tokens plus sorting by score; memory usage is linear in total distinct weighted terms. Limit of 500 records, title 100 characters, body 2,000 characters, query 500 characters, max 20 returned matches. No token API cost. No unbounded retries or LLM calls.

## Failure modes and trade-offs

- Invalid input: explicit validation error; no storage change.
- Empty keyword query: reject; Recency mode supports empty queries.
- Unknown terms: no results in TF-IDF/Hybrid.
- Capacity reached: reject writes and reject demo load before partial insertion.
- Session loss: memories intentionally disappear. No arbitrary persistent data path.
- Public host: anyone with access may run their own session; this is not authenticated production multi-tenancy.
- UI reruns invalidate earlier search results on changes; scores reflect the query and collection at time of retrieval.

## Data flow

```mermaid
flowchart LR
  A[Typed memories] --> B[Validation service]
  B --> C[Session SQLite]
  C --> D[TF-IDF / recency / hybrid]
  D --> E[Ranked explanations]
```
