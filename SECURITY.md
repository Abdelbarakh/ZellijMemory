# Security

This is a research prototype, not a production security boundary.

Implemented controls:
- SQLite parameterized queries; no arbitrary SQL or code tool.
- Fixed categories and bounded titles, body, query, result count and storage.
- Independent in-memory SQLite collection per Streamlit session.
- User input rendered as plain text; static CSS only.
- Explicit confirmation for clearing all memories.
- No external model APIs or credentials.

Remaining risks:
- Hosted infrastructure processes input text; use synthetic or non-sensitive memories on shared deployments.
- No authentication, encryption at rest, hardened process isolation or global resource/rate quotas.
- In-memory deletion is best-effort application state removal, not forensic secure erasure.
- A session may remain in server memory briefly after disconnect until cleanup.
- The ranker treats memory content as data and cannot detect all harmful or inaccurate statements; a future agent must not treat retrieved content as authority.

Report suspected issues privately to the repository maintainer.

## Known dependency advisory

See [current CI status and upstream Pillow advisory](docs/ENGINEERING.md#current-ci-status) for the current review, evidence, and remediation plan. The dependency remains flagged while awaiting an upstream patched release.
