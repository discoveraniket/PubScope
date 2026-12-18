"""Unit tests for pure data parsing, formatting, and search helpers."""

import sys
from pathlib import Path
import pandas as pd

_SRC_DIR = str(Path(__file__).resolve().parent.parent / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

from phagescope.data import (  # noqa: E402
    normalize_phage_type,
    parse_gc,
    parse_genome_size,
    search_dataframe,
)
from phagescope.formatting import (  # noqa: E402
    extract_accession_link,
    format_burst_size,
    format_doi_url,
    format_genbank_accession,
    is_reported,
    parse_host_species,
)


def test_parse_genome_size():
    assert parse_genome_size("50,390 bp") == 50390.0
    assert parse_genome_size("45.2 kb") == 45200.0
    assert parse_genome_size("Not reported") is None
    assert parse_genome_size("-") is None


def test_parse_gc():
    assert parse_gc("44.90%") == 44.9
    assert parse_gc("Not reported") is None


def test_normalize_phage_type():
    assert normalize_phage_type("lytic") == "Lytic"
    assert normalize_phage_type("temperate") == "Lysogenic / Temperate"
    assert normalize_phage_type("Engineered") == "Engineered"
    assert normalize_phage_type("Not reported") == "Not reported"


def test_accession_and_doi_formatters():
    assert format_doi_url("10.3389/fmicb.2023.1240570") == "https://doi.org/10.3389/fmicb.2023.1240570"
    assert format_doi_url("Not reported") is None
    assert extract_accession_link("MK972831") == "https://www.ncbi.nlm.nih.gov/nuccore/MK972831"
    assert extract_accession_link("PRJNA123456") == "https://www.ncbi.nlm.nih.gov/bioproject/PRJNA123456"
    assert format_genbank_accession("BioProject PRJNA123456, MK972831") == "MK972831"


def test_host_and_burst_formatters():
    assert is_reported("Shigella flexneri") is True
    assert is_reported("Not reported") is False
    assert parse_host_species("• Shigella flexneri\n• Shigella sonnei") == [
        "Shigella flexneri",
        "Shigella sonnei",
    ]
    assert format_burst_size("120 PFU/cell") == "120"


def test_search_dataframe_multi_token():
    df = pd.DataFrame({
        "Phage Name": ["Sfin-2", "Kpn-1"],
        "_search_corpus": ["sfin-2 shigella flexneri india", "kpn-1 klebsiella mumbai"],
    })
    assert len(search_dataframe(df, "shigella india")) == 1
    assert len(search_dataframe(df, "__ALL__")) == 2
    assert len(search_dataframe(df, "nonexistent")) == 0
