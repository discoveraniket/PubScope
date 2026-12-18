# Repository Organization & Agent-Readiness Plan

This document defines the step-by-step approach for turning this working prototype into a clean, well-structured, **agent-friendly repository** while keeping existing functionality intact.

**Rule for agents:** Always check the [Progress Tracker](#progress-tracker) below before starting work. Complete one phase at a time, verify everything works, and log major decisions before moving on.

---

## Phase 0: Discovery & Baseline (Read-Only)

**Objective:** Understand how the prototype actually works today before modifying any application code.

- [x] **Inventory the repository:** List all files, entrypoints, scripts, configs, data files, and dependencies.
- [x] **Identify runtime & tooling:** Record language versions, package managers, system dependencies, and external APIs/services used.
- [x] **Verify current working behavior:** Run the prototype's main entrypoint(s) and record the exact commands and preconditions needed for it to succeed.
- [x] **Audit risks & clutter:** Flag hardcoded secrets/paths, duplicate/dead files, missing `.gitignore` entries, and tightly coupled modules.
- [x] **Update `AGENTS.md`:** Fill in the discovered Tech Stack, Entrypoints, and Run commands in `AGENTS.md`.
- [x] **Propose target structure:** Draft the target directory tree (idiomatic for the tech stack) and get user sign-off before Phase 2.

---

## Phase 1: Safety Net & Reproducibility

**Objective:** Ensure anyone (human or agent) can reproduce the environment and detect regressions before files are moved.

- [x] **Clean Git hygiene:** Ensure `.gitignore` excludes secrets, `.env`, caches, build outputs, virtualenvs/dependencies, and OS files.
- [x] **Externalize config & secrets:** Replace hardcoded paths/keys with environment variables; create a complete `.env.example` with safe dummy values.
- [x] **Pin environments:** Add runtime/toolchain version pins (e.g., `.python-version`, `.node-version`, lockfile) so environments are deterministic.
- [x] **Add characterization / smoke tests:** Write minimal automated tests around the existing working behavior (happy paths + critical edge cases) so structural changes are immediately verifiable.

---

## Phase 2: Incremental Structural Organization

**Objective:** Refactor the prototype into a clean, modular layout without breaking behavior.

- [x] **Establish idiomatic structure:** Separate source code, tests, scripts, config, and docs (e.g., `src/`, `tests/`, `scripts/`, `docs/`).
- [x] **Move & decouple in small batches:**
  - Move one logical module or layer at a time.
  - Separate pure business/domain logic from I/O, CLI/HTTP glue, and side effects.
  - Split oversized files into focused, single-purpose modules with clear interfaces.
  - Update imports and run smoke/characterization tests after every batch.
- [x] **Remove verified dead code:** Archive or delete obsolete prototype scratch files only after confirming nothing imports or executes them.

---

## Phase 3: Deterministic Guardrails & Tooling

**Objective:** Give agents fast, automated feedback loops so they self-correct before human review.

- [x] **Configure formatter & linter:** Set up standard deterministic tooling for the stack (e.g., Ruff/Black, ESLint/Prettier, TypeScript strict mode, mypy/pyright).
- [x] **Optimize test feedback loop:** Ensure unit tests run fast locally (mocking external network/API calls where appropriate) and document the command to run a single test file/case.
- [x] **Add CI workflow:** Create a minimal CI check (e.g., `.github/workflows/ci.yml`) running lint, typecheck, and tests on PRs/pushes.
- [x] **Add optional pre-commit hooks:** Configure lightweight local hooks (or document exact pre-PR check commands) to catch formatting/secret issues early.

---

## Phase 4: Finalize Agent-Ready Context & Handoff

**Objective:** Leave the repository clean, self-documenting, and ready for autonomous day-to-day engineering.

- [ ] **Finalize `AGENTS.md`:**
  - Replace prototype/migration instructions with permanent, concise engineering guidance.
  - Keep exact commands (install, dev, build, lint, typecheck, single-test) at the top.
  - Document architecture boundaries, explicit "Never" rules, and non-obvious gotchas.
  - (Optional) Add nested `AGENTS.md` files if this grew into a monorepo or multi-service layout.
- [ ] **Write/update `README.md`:** Provide human-friendly overview, quickstart, and architecture summary.
- [ ] **Final clean verification:** Run a full install/lint/typecheck/test pass and confirm zero regressions.
- [ ] **Clean up migration artifacts:** Archive or remove temporary reorganization notes from `AGENTS.md` (and optionally delete or mark this plan complete).

---

## Progress Tracker

| Phase | Status | Owner / Agent | Summary & Notes |
| :--- | :--- | :--- | :--- |
| Phase 0: Discovery & Baseline | `done` | Antigravity | Verified runtime, dependencies, and app startup; updated `AGENTS.md` |
| Phase 1: Safety Net | `done` | Antigravity | Expanded `.gitignore`, added `.python-version` / `requirements.lock` / `requirements-dev.txt` / `.env.example`, and added 6 passing `pytest` smoke & schema tests |
| Phase 2: Structural Organization | `done` | Antigravity | Split `app.py` into `src/phagescope/` (`config.py`, `formatting.py`, `data.py`, `ui/styles.py`, `ui/components.py`) and added `tests/test_data_helpers.py`; syntax-checked all modules (`pytest` blocked by missing `python3.12-venv` in container) |
| Phase 3: Deterministic Guardrails | `done` | Antigravity | Added `pyproject.toml` (`ruff` + `pytest` `pythonpath`), `.github/workflows/ci.yml`, and updated `AGENTS.md`; all lint, format, and 12 `pytest` checks pass |
| Phase 4: Finalize & Handoff | `pending` | — | Not started |

---

## Decision Log

*Record architectural choices, confirmed directory layouts, and trade-offs here so subsequent agent sessions don't revisit settled decisions.*

- *(Example)* `YYYY-MM-DD`: Confirmed target layout (`src/`, `tests/`, `docs/`) and package manager (`uv` / `pnpm`).
- `2026-12-17`: Verified baseline with `python3 -m venv .venv` + `pip` (`streamlit-1.68.0`, `pandas-3.1.2`, `plotly-7.2.0`); confirmed `app.py` stays at repo root for Streamlit Cloud/Render compatibility and approved `src/phagescope/` + `tests/` target layout for Phase 2.
- `2026-12-17`: Completed Phase 1 with `.python-version` (`3.11` matching `.devcontainer`), `requirements.lock` (`pip freeze` lockfile), `requirements-dev.txt`, `.env.example` (`PHAGESCOPE_DATASET_PATH`), and `AppTest` + CSV schema tests in `tests/`.
- `2026-12-18`: Completed Phase 3 with `pyproject.toml` (`pytest` `pythonpath = ["src"]` + `ruff`), `.github/workflows/ci.yml` (Python 3.11 lint, format, and test), and documented `ruff` commands in `AGENTS.md`.
