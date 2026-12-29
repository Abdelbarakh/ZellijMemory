<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijMemory"></p>

# ZellijMemory

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · **简体中文** · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 项目简介

ZellijMemory 是研究 AI 智能体可解释记忆检索的工作台。添加事实、任务和偏好，比较 TF-IDF、时间新近性与混合排序，并查看贡献词项和分数。SQLite 按会话隔离；不自动连接智能体，也不提供生产级永久存储。

**Python 3.12 · TF-IDF · Streamlit · SQLite**

![ZellijMemory — 项目介绍](../assets/dashboard-light.png)

## 快速体验

- [打开网页版演示](https://abdelbarakh.github.io/ZellijMemory/app/)
- [完整技术文档](../README.md)

**Python 3.12 · macOS / Linux / Windows**

在仓库根目录中：

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell, instead:
# .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## 许可证

[MIT](../LICENSE)

---

本地化简介是英文完整文档的补充。安装步骤、架构、测试、安全限制及最新更改以英文 README 为准。

[英文文档](../README.md)
