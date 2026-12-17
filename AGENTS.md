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

> *Agent task (Phase 0): Inspect the repository, verify how it currently installs, runs, and tests, and replace the placeholders below with exact, verified commands.*

- **Tech Stack & Runtime:** `<!-- TODO: e.g., Python 3.12 (uv) / Node 22 (pnpm) -->`
- **Primary Entrypoint(s):** `<!-- TODO: e.g., src/main.py or npm start -->`
- **Install:** `<!-- TODO: exact command -->`
- **Run / Dev:** `<!-- TODO: exact command -->`
- **Test (Full / Single):** `<!-- TODO: exact full suite & single-test commands -->`
- **Lint / Format / Typecheck:** `<!-- TODO: exact commands -->`

---

## Architecture & Gotchas

> *Agent task (Phase 0–2): Document only non-obvious layout details, coupling risks, or constraints that an agent cannot easily infer by reading the code.*

- `<!-- TODO: Note external services, required env vars, generated directories, or fragile prototype assumptions here -->`
