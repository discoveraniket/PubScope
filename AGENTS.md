# AGENTS.md

> **Repository Status:** Working prototype undergoing structured cleanup.
> **Primary Goal:** Organize this codebase, establish deterministic verification, and make the repository agent-friendly **without breaking existing working behavior**.

---

## How Any Agent Should Approach This Repo

1. **Read the reorganization playbook first:** See [`docs/AGENTIZATION_PLAN.md`](docs/AGENTIZATION_PLAN.md) for the phased plan, current progress, and decision log.
2. **Preserve working behavior above all else:** Never perform a "big bang" rewrite. Establish a baseline and smoke tests before moving or refactoring code.
3. **Work incrementally:** Make small, focused changes. Run the verification commands after every logical step and update the checklist in `docs/AGENTIZATION_PLAN.md`.
4. **Confirm before destructive or architectural shifts:** Before renaming public entrypoints, changing dependency managers, or moving major directories, present your proposed layout and migration plan to the user for confirmation.
5. **Keep this file lean and current:** Once a phase establishes canonical commands, directory layouts, or boundaries, update the sections below with exact facts. Remove temporary migration notes when Phase 4 is complete.

---

## Hard Guardrails (Never Violate)

- **Never** commit secrets, API keys, tokens, or real `.env` files.
- **Never** delete working prototype scripts, data, or configs without first verifying they are unused or replaced with passing equivalents.
- **Never** invent or assume passing tests—only report commands and checks you actually ran after your latest edit.
- **Never** mix large structural file moves with behavioral/logic changes in the same step; separate refactoring from feature/bug fixes.

---

## Project Context & Commands

- **Tech Stack & Runtime:** Python 3.11+ (`.devcontainer` targets 3.11; verified locally on Python 3.14.10), Streamlit (`>=1.35.0`), Pandas (`>=2.0.0`), Plotly (`>=5.20.0`).
- **Primary Entrypoint(s):** `app.py` (kept at repository root for Streamlit Community Cloud and Render deployment compatibility).
- **Install:** `python3 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt` (or `requirements.txt` for production; `requirements.lock` holds exact frozen runtime versions)
- **Run / Dev:** `.venv/bin/streamlit run app.py` (serves on `http://localhost:8501`)
- **Test (Full / Single):** `.venv/bin/pytest -v` / `.venv/bin/pytest tests/test_app_smoke.py -k test_landing_renders_cleanly -v`
- **Lint / Format / Typecheck:** `.venv/bin/ruff check .` / `.venv/bin/ruff format --check .` (configured in `pyproject.toml`)

---

## Architecture & Gotchas

- **Run from repository root:** `load_data()` in `app.py` defaults to `PHAGESCOPE_DATASET_PATH` (or `LitSift_Extracted_Dataset.csv` relative to CWD; see `.env.example`), so the app and tests expect the repository root as working directory unless overridden.
- **Modular package layout:** `app.py` is a thin Streamlit entrypoint that adds `src/` to `sys.path` and imports from `phagescope` (`config.py`, `data.py`, `formatting.py`, `ui/styles.py`, `ui/components.py`). Pure helpers in `phagescope.data` and `phagescope.formatting` can be imported directly in unit tests without triggering Streamlit UI execution.
- **No runtime secrets or backend API calls:** The app requires no `.env` secrets or external API tokens; `fonts.googleapis.com`, `doi.org`, and `ncbi.nlm.nih.gov` appear only as CSS/client-side hyperlinks.
- **Streamlit server config:** `.streamlit/config.toml` sets `headless = true`, `enableCORS = false`, `enableXsrfProtection = true`.
- **Line endings:** `app.py` currently uses CRLF (`\r\n`) line endings.
