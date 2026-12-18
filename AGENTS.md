# AGENTS.md

Engineering instructions for **PubScope / PhageScope** — a Streamlit clinical bacteriophage directory backed by `LitSift_Extracted_Dataset.csv`.

---

## Commands

- **Tech Stack & Runtime:** Python 3.11+ (`.python-version` targets `3.11`), Streamlit (`>=1.35.0`), Pandas (`>=2.0.0`), Plotly (`>=5.20.0`).
- **Primary Entrypoint:** `app.py` (kept at repository root for Streamlit Community Cloud and Render compatibility).
- **Install:** `python3 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt` (use `requirements.txt` for production; `requirements.lock` holds frozen runtime versions).
- **Run / Dev:** `.venv/bin/streamlit run app.py` (serves on `http://localhost:8501`).
- **Test (Full / Single):** `.venv/bin/pytest -v` / `.venv/bin/pytest tests/test_app_smoke.py -k test_landing_renders_cleanly -v`
- **Lint / Format:** `.venv/bin/ruff check .` / `.venv/bin/ruff format --check .` (configured in `pyproject.toml`).

---

## Hard Guardrails

- **Never** commit secrets, API keys, tokens, or real `.env` files.
- **Never** invent or assume passing tests—only report commands and checks you actually ran after your latest edit.
- **Never** mix large structural file moves with behavioral/logic changes in the same step.

---

## Architecture & Gotchas

- **Package Layout:** `app.py` is a thin Streamlit entrypoint that adds `src/` to `sys.path` and imports from `phagescope`:
  - `src/phagescope/config.py`: dataset path (`PHAGESCOPE_DATASET_PATH`), `PAGE_SIZE`, theme/keyword constants.
  - `src/phagescope/formatting.py`: pure URL, accession, unit, and HTML formatters.
  - `src/phagescope/data.py`: pure parsing, normalization, `search_dataframe()`, and `@st.cache_data` `load_data()`.
  - `src/phagescope/ui/styles.py` & `src/phagescope/ui/components.py`: theme CSS, Plotly template, and Streamlit UI components.
- **Unit Testing:** `pyproject.toml` sets `pythonpath = ["src"]`, so `phagescope.data` and `phagescope.formatting` can be imported directly in `pytest` without triggering Streamlit UI execution.
- **Working Directory:** `load_data()` defaults to `PHAGESCOPE_DATASET_PATH` or `LitSift_Extracted_Dataset.csv` relative to CWD (see `.env.example`), so run the app and tests from the repository root.
- **No Runtime Secrets:** No `.env` secrets or backend API tokens are required; `fonts.googleapis.com`, `doi.org`, and `ncbi.nlm.nih.gov` are client-side CSS/hyperlinks only.
- **Streamlit Server Config:** `.streamlit/config.toml` sets `headless = true`, `enableCORS = false`, `enableXsrfProtection = true`.
