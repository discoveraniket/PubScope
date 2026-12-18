# PubScope

**Live App:** [pubscope.streamlit.app](https://pubscope.streamlit.app/)

<img width="741" height="419" alt="image" src="https://github.com/user-attachments/assets/172627f2-0c7f-4b95-a477-2ec11b5dc2dc" />
<img width="492" height="599" alt="image" src="https://github.com/user-attachments/assets/76956b3e-f7ca-49ac-a110-1f0cd7f9c97f" />


**PubScope (PhageScope)** is an open-source clinical bacteriophage directory built to help clinicians working with multidrug-resistant (MDR) bacteria quickly find out whether their target pathogen has been tested against a characterized phage—and **whom to contact** to request a live phage sample.

Instead of sifting through scattered open-access literature, clinicians and researchers can search curated, peer-reviewed phage characterizations in seconds, review essential virology and lab kinetics details, and reach the corresponding author or institution directly.

---

## Key Features
- **Clinician-First Search**: Search by keywords - including host bacterial species, phage name, GenBank accession, isolation source, location.
- **Direct Acquisition & Contact Info**: Surface corresponding author details, institution, ORCID, and original publication DOIs to streamline Material Transfer Agreements (MTAs) and sample requests.
- **Standardized Phage Profiles**: View lifecycle type, host range, and collapsible lab kinetics & virology parameters (genome size, GC%, burst size, latent period, optimal MOI, temperature, and pH).
- **GenBank & Literature Links**: Direct links to GenBank nucleotide/BioProject records and peer-reviewed articles.
- **One-Click Export & Analytics**: Download matching candidates as CSV or inspect cohort host distributions.

---

## Local Development

Create a virtual environment and install development dependencies from `requirements-dev.txt` (or `requirements.txt` for runtime only):

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
.venv/bin/streamlit run app.py
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
.venv\Scripts\streamlit.exe run app.py
```

The application will be accessible at `http://localhost:8501`.

### Testing & Linting
```bash
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/pytest -v
```

---

## Architecture

- `app.py` — Thin Streamlit entrypoint at the repository root.
- `src/phagescope/config.py` — Environment-configurable dataset path (`PHAGESCOPE_DATASET_PATH`) and constants.
- `src/phagescope/data.py` — CSV loading, parsing, normalization, and multi-token search.
- `src/phagescope/formatting.py` — Pure DOI/GenBank URL, unit, and HTML formatting helpers.
- `src/phagescope/ui/` — Theme CSS (`styles.py`) and reusable Streamlit components (`components.py`).
- `tests/` — Unit tests (`test_data_helpers.py`), dataset schema checks (`test_dataset_schema.py`), and Streamlit `AppTest` smoke tests (`test_app_smoke.py`).

---

## Deploying Online

### 1. Streamlit Community Cloud (Recommended)
1. Fork or push this repository to GitHub.
2. Sign in to [share.streamlit.io](https://share.streamlit.io) with GitHub.
3. Click **New app** → Select your repo `PubScope` → Main file: `app.py`.
4. Click **Deploy**.

### 2. Render.com
1. Create a new **Web Service** on [Render](https://render.com) linked to your GitHub repo.
2. Build Command: `pip install -r requirements.txt`
3. Start Command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

---

## Credits

- **Dr. Adhip Mukhopadhyay** — *Phage & Virology Domain Specialist*: Original concept, biology domain expertise, and active biological curation.
- **[Aniket Sarkar](https://github.com/discoveraniket)** — *Technical Lead & Developer*: Application architecture, UI/UX design, web app development, and database maintenance.
