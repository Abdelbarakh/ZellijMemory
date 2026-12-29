<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijMemory"></p>

# ZellijMemory

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · **Português (Brasil)** · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Visão geral

ZellijMemory é um protótipo de pesquisa para recuperação explicável de memória de agentes de IA. Adicione fatos, tarefas e preferências, compare TF-IDF, recência e ranking híbrido e examine termos e pontuações. SQLite isolado por sessão; sem conexão automática a agentes ou armazenamento persistente de produção.

**Python 3.12 · TF-IDF · Streamlit · SQLite**

![ZellijMemory — Visão geral do projeto](../assets/dashboard-light.png)

## Introdução e demonstração

- [Abrir demonstração web](https://abdelbarakh.github.io/ZellijMemory/app/)
- [Documentação técnica completa](../README.md)

**Python 3.12 · macOS / Linux / Windows**

Na raiz do repositório:

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell, instead:
# .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## Licença

[MIT](../LICENSE)

---

Esta introdução localizada complementa a documentação completa em inglês, que é a referência para instalação, arquitetura, testes, limites de segurança e atualizações.

[Documentação em inglês](../README.md)
