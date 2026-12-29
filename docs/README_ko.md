<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijMemory"></p>

# ZellijMemory

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · **한국어** · [Türkçe](README_tr.md)

## 개요

ZellijMemory는 AI 에이전트 기억 검색을 설명하기 위한 연구용 워크벤치입니다. 사실, 작업, 선호를 추가하고 TF-IDF, 최신성, 하이브리드 순위를 비교하며 기여 단어와 점수를 확인합니다. SQLite는 세션별로 격리되며 자동 에이전트 연결이나 프로덕션 영구 저장은 없습니다.

**Python 3.12 · TF-IDF · Streamlit · SQLite**

![ZellijMemory — 프로젝트 소개](../assets/dashboard-light.png)

## 실행 및 데모

- [브라우저 데모 열기](https://abdelbarakh.github.io/ZellijMemory/app/)
- [전체 기술 문서](../README.md)

**Python 3.12 · macOS / Linux / Windows**

저장소 루트 디렉터리에서 실행하세요:

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell, instead:
# .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## 라이선스

[MIT](../LICENSE)

---

이 현지화 소개는 영문 전체 문서를 보완합니다. 설치, 아키텍처, 테스트, 보안 제한 및 최신 변경 사항은 영문 README를 기준으로 확인하세요.

[영문 문서](../README.md)
