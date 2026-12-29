<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijMemory"></p>

# ZellijMemory

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · **日本語** · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 概要

ZellijMemory は AI エージェントの記憶検索を説明可能にする研究用ワークベンチです。事実・タスク・好みを追加し、TF-IDF、鮮度、ハイブリッド順位付けを比較して寄与語とスコアを確認できます。SQLite はセッション単位で分離され、自動エージェント接続や本番用の永続保存はありません。

**Python 3.12 · TF-IDF · Streamlit · SQLite**

![ZellijMemory — プロジェクト概要](../assets/dashboard-light.png)

## 使い方・デモ

- [ブラウザ版デモを開く](https://abdelbarakh.github.io/ZellijMemory/app/)
- [完全な技術ドキュメント](../README.md)

**Python 3.12 · macOS / Linux / Windows**

リポジトリのルートディレクトリで実行します：

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell, instead:
# .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## ライセンス

[MIT](../LICENSE)

---

この日本語版は英語の完全なドキュメントを補足する紹介です。インストール、構成、テスト、セキュリティ上の制約、最新の変更は英語 README を参照してください。

[英語ドキュメント](../README.md)
