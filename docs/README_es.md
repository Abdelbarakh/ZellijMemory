<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijMemory"></p>

# ZellijMemory

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · **Español** · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Descripción

ZellijMemory es un prototipo para comprender la recuperación de memoria de agentes de IA. Añade hechos, tareas y preferencias, compara TF-IDF, recencia y ranking híbrido e inspecciona términos y puntuaciones. SQLite aislado por sesión; sin conexión automática a agentes ni almacenamiento persistente de producción.

**Python 3.12 · TF-IDF · Streamlit · SQLite**

![ZellijMemory — Descripción del proyecto](../assets/dashboard-light.png)

## Inicio y demostración

- [Abrir demo web](https://abdelbarakh.github.io/ZellijMemory/app/)
- [Documentación técnica completa](../README.md)

**Python 3.12 · macOS / Linux / Windows**

Desde la raíz del repositorio:

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell, instead:
# .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```


## Licencia

[MIT](../LICENSE)

---

Esta introducción localizada complementa la documentación completa en inglés, que es la referencia para instalación, arquitectura, pruebas, límites de seguridad y cambios recientes.

[Documentación en inglés](../README.md)
