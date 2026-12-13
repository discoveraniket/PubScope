# PhageScope Client Review — Structured Update Plan

This document organizes the client-side review notes into an actionable update plan mapped to [`app.py`](app.py) and [`LitSift_Extracted_Dataset.csv`](LitSift_Extracted_Dataset.csv).

---

## Original Client Notes

1. Sort by host bacteria (not phage name)
2. Search field modification
3. Burst kinetics
4. Reduce redundancy through standardization of field labels
5. Shift challenge to lab kinetics section, taxonomy, ORCID to CA
6. GenBank accession — no need for NCBI
7. Remove tick from lytic badge and `!` from lysogenic; remove color and make it a simple badge

---

## Phase 1: Search & Host Bacteria Shortlisting *(Items #1, #2)*

### 1. Sort by Host Bacteria (`#1`) [We will work on it later]
- **Current state:** Result cards are displayed in raw CSV order (not sorted by host bacteria), with **Phage Name** as the primary card heading and `Target Pathogen` underneath. Additionally, several rows in `LitSift_Extracted_Dataset.csv` contain multi-line bulleted strings (e.g., `• Shigella flexneri\n• Shigella dysenteriae\n• Shigella sonnei`).
- **Planned update:**
  - **Sort result cards alphabetically by `Host Bacterial Species`** (normalized, stripping leading bullets/whitespace so multi-host entries sort cleanly by their primary host name) instead of phage name or raw CSV order.
  - Optionally display/emphasize the **Host Bacteria** prominently in the card hierarchy and/or provide a quick host bacteria filter alongside the sort.

### 2. Search Field Modification (`#2`)
[for search field modification, I want the field to be like google search box. no drop down list. user can write anything top 5 suggestion should appear as list.]
- **Current state:** Uses `st.selectbox` with `accept_new_options=True` and `filter_mode="fuzzy"` (`app.py`), mixing raw multi-line hosts, locations, accessions, and hardcoded `common_keywords` in one dropdown.
- **Planned update:**
  - Replace the `st.selectbox` dropdown with a **standard text search input** (`st.text_input`) so partial keywords, multi-word queries, and typing-then-Enter work directly without dropdown selection friction.
  - Update the search placeholder to match the revised, standardized fields.

---

## Phase 2: Card Hierarchy & Field Relocation *(Items #5, #6)*

### 3. Relocate Card Fields (`#5`)
- **Challenge Host → Lab Kinetics section:**
  - *Current:* `Experimental / Challenge Host` is displayed in the card header next to `Target Pathogen`.
  - *Update:* Remove `Challenge` from the card header and move it into the collapsible **Lab Kinetics & Virology Parameters** drawer (`details-grid`).
- **Taxonomy → Lab Kinetics / Virology section (remove from top card):**
  - *Current:* `Phage Taxonomy` is rendered twice—once in `genomic_str` on the card body and again inside the drawer.
  - *Update:* Keep `Taxonomy` only inside the collapsible Lab Kinetics & Virology drawer and remove it from the primary card summary line.
- **ORCID → Corresponding Author (CA) line:**
  - *Current:* `Author ORCID` is a standalone button (`🆔 ORCID ↗`) in `.card-actions-row`.
  - *Update:* Remove the standalone ORCID button and render ORCID inline with the **Corresponding Author** line (`author_str`), e.g., `Corresponding Author: <Name> (ORCID ↗) · <Institution>`.

### 4. GenBank Accession Only — Remove "NCBI" (`#6`)
- **Current state:** Card meta shows `🧬 Accession: ...`, the action row includes a separate `🧬 NCBI ↗` button, and the landing footer mentions `NCBI GenBank accessions`.
- **Planned update:**
  - Rename the field label to **`GenBank Accession`**.
  - Link the accession value itself directly to the GenBank record URL (extracting the GenBank ID cleanly when `BioProject` + `GenBank` both appear in the CSV).
  - Remove the separate `🧬 NCBI ↗` button and replace `NCBI` references in UI copy with `GenBank`.

---

## Phase 3: Badge & Visual Simplification *(Item #7)*

### 5. Simplify Phage Lifecycle Badges (`#7`)
- **Current state:**
  - `badge_text` prepends `"✓ "` for Lytic and `"⚠️ "` for all other types.
  - CSS applies green coloring via `.badge-lytic` and muted styling via `.badge-other`.
- **Planned update:**
  - Remove `"✓ "` from the Lytic badge (`Lytic`) and `"⚠️ "` from Lysogenic / Temperate / Engineered / Not reported badges (`Lysogenic / Temperate`, etc.).
  - Remove color differentiation (`.badge-lytic` green styling) and use a single simple, neutral pill badge style across all phage types.

---

## Phase 4: Label Standardization, Burst Kinetics & Redundancy Removal *(Items #3, #4)*

### 6. Eliminate Duplicate Fields Across Card & Drawer (`#4`)
- Remove fields currently shown in two places:
  - `Taxonomy`: keep only in the drawer (per Item `#5`).
  - `DOI Reference`: already accessible via the `📄 DOI ↗` button; either remove the duplicate `DOI Reference` cell in the drawer or display the DOI text cleanly without duplication.

### 7. Standardize Field Labels, Units & Burst Kinetics (`#3`, `#4`)
- **Standardize labels & explicit units in `app.py`:**
  - `Target Pathogen` → standardize consistently with host filter/analytics (e.g., `Host Bacteria` / `Target Host Bacteria`).
  - `Accession` → `GenBank Accession`.
  - `Optimal Temp` → `Optimal Temperature (°C)`.
  - `Genome Size` → `Genome Size (bp)`.
  - `GC Content` → `GC Content (%)`.
  - `Latent Period` → `Latent Period (min)`.
  - `Plaque Shape` → `Plaque Morphology` (or `Plaque Characteristics`).
  - `TEM Morphology` → `Capsid / TEM Morphology`.
  - `Isolation Lab / Location` → `Sample Collection Location` (since `Author Institution` already represents the lab).
  - `Sample Source` → `Isolation Source` (or `Isolation Sample`).
  - `Challenge` → `Challenge Host` (in the Lab Kinetics drawer).
- **Standardize `Burst Size` (`#3`):**
  - Rename `Burst Kinetics` to **`Burst Size (PFU/cell)`** as a single standardized field.
  - Currently `Burst size (phage/infected bacterium)` has mixed CSV formats (`47`, `142 ± 5`, `34 ± 7 PFU/cell`, `50 PFU per cell`, `62.95 ± 17.42 phages/cell`, and multi-host bulleted lists). Normalize units consistently (e.g., `PFU/cell`), strip redundant unit suffixes when the label already carries the unit, and format cleanly.

---

## Confirmed Decisions

1. **Search field modification (`#2`):** Use a **standard text search input** (`st.text_input`) instead of `st.selectbox`.
2. **Burst Kinetics (`#3`):** Rename `Burst Kinetics` to **`Burst Size (PFU/cell)`**.
