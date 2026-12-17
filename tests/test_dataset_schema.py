"""Characterization tests for the PhageScope CSV dataset contract."""

import os
from pathlib import Path
import pandas as pd


REQUIRED_COLUMNS = {
    "Article DOI",
    "Phage Name",
    "Phage Genome Accession/Bioproject",
    "Phage Genome size (bp)",
    "Phage GC content (%)",
    "Phage Taxonomy",
    "Phage type: Lytic/ Lysogenic/ Engineered",
    "Place of Sample collection",
    "Phage isolation Sample",
    "Host Bacterial Species",
    "Experimental / Challenge Host",
    "Corresponding Author",
    "Author Institution",
    "Author ORCID",
}


def test_dataset_exists_and_has_expected_schema():
    dataset_path = Path(os.getenv("PHAGESCOPE_DATASET_PATH", "LitSift_Extracted_Dataset.csv"))
    assert dataset_path.exists(), f"Dataset not found at {dataset_path}"

    df = pd.read_csv(dataset_path, encoding="utf-8", encoding_errors="replace")
    cleaned_cols = {c.replace(chr(176), "°").replace("\ufffd", "°").strip() for c in df.columns}

    assert len(df) > 0
    missing = REQUIRED_COLUMNS - cleaned_cols
    assert not missing, f"Missing required dataset columns: {sorted(missing)}"
