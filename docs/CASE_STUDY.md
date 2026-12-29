# ZellijMemory — engineering case study

**Inspect why an agent memory retrieval strategy selects a record.**

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijmemory/) · [Browser edition](https://abdelbarakh.github.io/ZellijMemory/app/) · [Source at reviewed revision](https://github.com/Abdelbarakh/ZellijMemory/tree/8a5cc3310ae3c5ee30fb11d0e82e11a76111b277)

## Problem and requirements

Memory systems can return irrelevant or stale context. An engineer needs a transparent way to compare text relevance with recency before committing to a retrieval policy.

Add bounded typed memories, validate them, compare retrieval modes, explain matches and isolate the session.

## Proposed solution and scope

A typed local service stores memories in SQLite and exposes deterministic TF-IDF, exponential recency and hybrid ranking.

Browser edition implements sparse ranking and session records in JavaScript; local app uses Python and SQLite. Neither automatically extracts memories from external agents or LLM chats.

## My contribution — evidence and boundaries

The public repository is maintained under the Abdelbarakh account; reviewed commit history contains commits attributed to that account. The implementation and engineering records linked here are the verifiable portfolio contribution. The exact division of human-written, AI-assisted or other work is not independently established; no claim of sole authorship or enterprise deployment is made. [Commit history](https://github.com/Abdelbarakh/ZellijMemory/commits/main) · [Reviewed source](https://github.com/Abdelbarakh/ZellijMemory/tree/8a5cc3310ae3c5ee30fb11d0e82e11a76111b277).

## Architecture

**Stack:** Python · Streamlit · SQLite · pytest.

```mermaid
flowchart LR
 A[Typed records] --> B[Validation service]
 B --> C[Session SQLite]
 C --> D[TF-IDF recency hybrid]
 D --> E[Ranked explanations]
```

[Detailed architecture](ARCHITECTURE.md)

## Key engineering decisions and alternatives

- Pure ranker with injectable clock instead of nondeterministic time-dependent tests.
- Session SQLite rather than external vector infrastructure; explicit caps and validation.
- Reject zero textual overlap in text-based modes rather than presenting irrelevant matches.

These are observable design tradeoffs from the implementation and documentation, not a reconstruction of undocumented historical decision meetings.

## Implementation and technical challenges

`src/models.py`, `repository.py` and `service.py` encode validation and lifecycle; `src/ranking.py` normalizes term weights, computes cosine and recency and returns stable explanations.

- Create, inspect, filter and delete typed records
- Explain contributing terms and compare three ranking modes
- Session-local collection capped at 500 memories

## Results and reproducibility

18 tests passed; 138/144 src lines covered (95.83%). Browser smoke workflow passed on reviewed revision. No independent memory benchmark or validated long-term recall improvement.

Evidence: [Engineering workflow run](https://github.com/Abdelbarakh/ZellijMemory/actions/runs/52434889851) · [Application CI run](https://github.com/Abdelbarakh/ZellijMemory/actions/runs/52434889862) · [Engineering details](ENGINEERING.md). These are scoped recorded results, not customer or production outcomes. A passing test does not prove security or complete application coverage. No claimed adoption, revenue or time savings.

To reproduce, clone the repository, use the reviewed revision above and execute from its root in an isolated environment. No private credentials or external sends are required for these checks.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m streamlit run app.py
```

Use synthetic examples and non-confidential input. Optional network-dependent functionality is outside offline test guarantees.

## Known limitations and security considerations

Bounded human-entered synthetic data, not a deployed agent memory system; refresh/session loss can remove records; no authentication. Documented dependency audit remains failing.

[Security policy](../SECURITY.md) · [Engineering checks](ENGINEERING.md)

## Future improvements

Independent temporal recall and abstention benchmark, durable authenticated storage and integration evaluation. These are proposed improvements, not shipped capabilities.

## Application evidence

![Existing application capture from project repository; synthetic/demo data](../assets/dashboard-dark.png)

Existing application capture from the repository. It may show the full local edition rather than the separate browser implementation; it is not production evidence.


## Portfolio QA snapshot — 29 December 2026

Reviewed commit [`d3ccc2c9766a`](https://github.com/Abdelbarakh/ZellijMemory/commit/d3ccc2c9766aea3e13e656cb1964f1954480c015). These are observed workflow outcomes for that commit, not a guarantee of current or production reliability.

- [Engineering quality](https://github.com/Abdelbarakh/ZellijMemory/actions/runs/52546170040): **failure**.
- [Tests](https://github.com/Abdelbarakh/ZellijMemory/actions/runs/52546169949): **success**.
- [Publish project showcase](https://github.com/Abdelbarakh/ZellijMemory/actions/runs/52546169814): **success**.
- [Browser smoke tests](https://github.com/Abdelbarakh/ZellijMemory/actions/runs/52546170054): **success**.

The coverage/test jobs passed, but the dependency audit reported one known vulnerability in one package. The audit remains a failing gate; package identity and fixed version must be verified before remediation.

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijmemory/) · [Engineering checks](ENGINEERING.md) · [Current Actions](https://github.com/Abdelbarakh/ZellijMemory/actions)
