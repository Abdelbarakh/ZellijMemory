<div align="center">

<img src="assets/logo.png" height="120" alt="ZellijMemory pixel-art archive chip">

# ZellijMemory

**An explainable memory workbench for AI agents**

[![Tests](../../actions/workflows/tests.yml/badge.svg)](../../actions/workflows/tests.yml)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)
![SQLite](https://img.shields.io/badge/SQLite-session%20local-003B57)
![License MIT](https://img.shields.io/badge/License-MIT-brightgreen)

</div>

<!-- zellij-ci-status -->
> **Working research preview — CI status (29 Dec 2026).** [Application tests passed](https://github.com/Abdelbarakh/ZellijMemory/actions/runs/52431946510); the [live browser demo](https://abdelbarakh.github.io/ZellijMemory/app/) is available. The **Engineering quality** badge is red because its dependency audit reports **one upstream Pillow 13.0.0 advisory** ([CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)), not because the application tests or coverage job failed. No patched release was listed at review time. [Exact failing job and technical explanation](docs/ENGINEERING.md#current-ci-status).
<!-- /zellij-ci-status -->

<!-- zellij-language-nav -->
**English** · [العربية](docs/README_ar.md) · [Deutsch](docs/README_de.md) · [Français](docs/README_fr.md) · [हिन्दी](docs/README_hi.md) · [Español](docs/README_es.md) · [Português (Brasil)](docs/README_pt-BR.md) · [简体中文](docs/README_zh-CN.md) · [日本語](docs/README_ja.md) · [한국어](docs/README_ko.md) · [Türkçe](docs/README_tr.md)
<!-- /zellij-language-nav -->

**Case study:** [Engineering case study](docs/CASE_STUDY.md) · [Portfolio overview](https://abdelbarakh.github.io/case-studies/zellijmemory/)

ZellijMemory is an open-source research prototype for inspecting how agent memories are stored, recalled, and ranked. Add typed memories, explore a bounded session collection, and compare TF-IDF cosine similarity with recency and hybrid retrieval. Inspect the contributing terms and scores without paying for an LLM or an external model API.


**Zellij Studio · [Project website](https://abdelbarakh.github.io/ZellijMemory/)** · [Share feedback](https://github.com/Abdelbarakh/ZellijMemory/issues)


<!-- technical-navigation:start -->
**Engineering & technical documentation:** [Engineering quality](docs/ENGINEERING.md) · [Architecture & data flow](docs/ARCHITECTURE.md) · [Inline workflow diagram](#architecture) · [Engineering case study](docs/CASE_STUDY.md) · [CI & build status](https://github.com/Abdelbarakh/ZellijMemory/actions) · [Tests & verification](#verification)
<!-- technical-navigation:end -->

<!-- platform-access:start -->
## Downloads & quick install

[![Windows: Source](docs/platform-badges/windows.svg)](#quick-start) [![Linux: Source](https://img.shields.io/badge/Linux-Source-555555?style=for-the-badge&logo=linux&logoColor=white)](#quick-start) [![macOS: Source](https://img.shields.io/badge/macOS-Source-555555?style=for-the-badge&logo=apple&logoColor=white)](#quick-start) [![Android: Browser](https://img.shields.io/badge/Android-Browser-21834F?style=for-the-badge&logo=android&logoColor=white)](https://abdelbarakh.github.io/ZellijMemory/app/) [![iOS: Browser](https://img.shields.io/badge/iOS-Browser-555555?style=for-the-badge&logo=apple&logoColor=white)](https://abdelbarakh.github.io/ZellijMemory/app/) [![Web: Open](https://img.shields.io/badge/Web-Open-165DAB?style=for-the-badge&logo=googlechrome&logoColor=white)](https://abdelbarakh.github.io/ZellijMemory/app/)

- **Desktop:** [Run from source](#quick-start) with Python; Windows, Linux and macOS are source-based targets, not published native installers. Compatibility and test coverage vary by OS.
- **Mobile / Web:** [Open the browser edition](https://abdelbarakh.github.io/ZellijMemory/app/) on Android, iPhone/iPad or desktop. The browser edition is not a native APK or iOS app; see the project limitations below.

![Google Play: Not listed](https://img.shields.io/badge/Google%20Play-Not%20listed-666666?style=for-the-badge&logo=googleplay&logoColor=white) ![App Store: Not listed](https://img.shields.io/badge/App%20Store-Not%20listed-666666?style=for-the-badge&logo=appstore&logoColor=white)

No verified store listing is linked. Store badges indicate availability status, not download buttons.
<!-- platform-access:end -->

## Features

- Create, browse, filter and delete typed facts, tasks, preferences, decisions and notes.
- Genuine TF-IDF cosine ranking implemented in Python, recency half-life and adjustable hybrid weighting.
- Explainable retrieval scores, contributing terms and measured local search latency.
- SQLite session isolation, explicit deletion and a maximum of 500 memories.
- Synthetic example collection, responsive original pixel-art themed dashboard, native light/dark/system appearance.
- Streamlit AppTest and core regression tests, CI and browser screenshots workflow.

## Interface

The same original retro interface supports both native themes.

| Light | Dark |
| --- | --- |
| ![Light theme desktop](assets/dashboard-light.png) | ![Dark theme desktop](assets/dashboard-dark.png) |

**Mobile:** [Light](assets/mobile-light.png) · [Dark](assets/mobile-dark.png) · [Recall and scores](assets/mobile-results-light.png).

These previews are captures of the working application with synthetic memories, not design mockups.

## Quick start

Python 3.12 is recommended.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell, instead:
# .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the URL printed by Streamlit, or deploy this repository to Streamlit Community Cloud using `app.py` as the entry point.

Select **Load demo memories**, type **inspection** into Recall, and click **Retrieve memories**. Try changing the ranking model or hybrid weight. Select System, Light or Dark via the Streamlit menu. The application stores text in the running session and does not send records to an LLM API; on a remotely hosted deployment, the host still processes memory text, so never submit private data.

## Architecture

```mermaid
flowchart TD
    UI[Streamlit memory desk] --> S[MemoryService]
    S --> V[Validate title content and category]
    V --> DB[(Session SQLite)]
    UI --> Q[Query and controls]
    Q --> S
    S --> DB
    DB --> R[TF-IDF and recency ranker]
    R --> X[Explain weights and matched terms]
    X --> UI
```

| Layer | Responsibility |
|---|---|
| UI | User input, session state, and accessible presentation |
| Application | Input validation, filtering, coordination and synthetic examples |
| Domain | Immutable memory and match dataclasses |
| Storage | Parameterized SQLite transactions, capacity limits |
| Retrieval | Bounded corpus TF-IDF cosine and recency scoring |

## Repository structure

```text
ZellijMemory/
├── app.py
├── assets/
│   └── logo.png
├── docs/
│   └── ARCHITECTURE.md
├── src/
│   ├── models.py
│   ├── ranking.py
│   ├── repository.py
│   └── service.py
├── tests/
├── scripts/capture_demo.py
├── .streamlit/config.toml
├── .github/workflows/
├── requirements.txt
├── requirements-dev.txt
├── SECURITY.md
└── LICENSE
```

## Retrieval model

TF-IDF uses sublinear term frequency and smoothed inverse document frequency for the selected category. Each document is L2-normalized; cosine similarity measures matching term weights. Recency decays with a 30-day half-life. Hybrid combines the two:

`hybrid = text_weight × similarity + (1 − text_weight) × recency`

A zero-overlap candidate is excluded from TF-IDF and Hybrid modes rather than presenting freshness as relevance. Recency mode disregards the query entirely. Scores are heuristic ranking values, not probabilities. This small, in-memory corpus is recomputed per query; there is no neural embedding model or generative AI.

## Use cases

- Inspect memory retrieval for a simulated research assistant.
- Compare recent notes against older but textually relevant decisions.
- Learn how sparse vector retrieval works before integrating a complete agent.
- Prototype explainable user-memory controls, retention and deletion.

## Verification

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m ruff check .
python -m playwright install chromium
python scripts/capture_demo.py
```

The test suite includes input bounds, Unicode tokenization, literal SQL payloads, session isolation, search scoring, capacity and interactive UI flows. The MVP was verified locally using Python 3.12: 18 tests passed, Ruff reported no issues, and Chromium successfully retrieved a synthetic memory in both Light and Dark modes and captured desktop/mobile screenshots.

## Limitations

This prototype does not connect to any agent, real email, external vector databases or LLM APIs. It does not infer memories automatically, retain session data after disconnect/restart, provide account authentication, enforce server-wide usage quotas or provide encrypted production storage. The UI style is original retro pixel desktop-inspired artwork.

See [Security](SECURITY.md) and [Architecture](docs/ARCHITECTURE.md).

## License

MIT.

## Website and browser edition

**[Launch the interactive browser edition](https://abdelbarakh.github.io/ZellijMemory/app/)** — no installation or account required. This is a separate, browser-native implementation of the project's core workflow. It does not run the Python backend; the original full application is unchanged. See the browser page for feature differences.

[Public project showcase](https://abdelbarakh.github.io/ZellijMemory/) presents actual screenshots and installation instructions. GitHub Pages serves static content only; run the Python application locally as documented above.


## Preview releases

[Public pre-releases and source archives](https://github.com/Abdelbarakh/ZellijMemory/releases) · [Release notes](docs/RELEASE_PREVIEW.md). The animated screenshot preview, when published, is attached to the pre-release; the browser application remains available from the live demo link above.

## Engineering & contribution

[![Engineering quality](https://github.com/Abdelbarakh/ZellijMemory/actions/workflows/engineering-quality.yml/badge.svg)](https://github.com/Abdelbarakh/ZellijMemory/actions/workflows/engineering-quality.yml)

[Architecture](docs/ARCHITECTURE.md) · [Engineering checks](docs/ENGINEERING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

The workflow badge reflects the aggregate result, including dependency auditing. See [current CI status and known advisory](docs/ENGINEERING.md#current-ci-status) for the exact failing job and verified passing checks. This remains a research preview.


## Portfolio review

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijmemory/) · [QA snapshot and limitations](docs/CASE_STUDY.md#portfolio-qa-snapshot--29-december-2026) · [Current CI and deployments](https://github.com/Abdelbarakh/ZellijMemory/actions)
