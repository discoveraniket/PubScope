"""Dataset loading, parsing, normalization, and search helpers."""

import re

import pandas as pd
import streamlit as st

from phagescope.config import COMMON_KEYWORDS, DEFAULT_DATASET_PATH
from phagescope.formatting import (
    extract_accession_link,
    format_doi_url,
    format_genbank_accession,
)


def clean_col_name(col: str) -> str:
    """Normalize degree symbols and whitespace in CSV column headers."""
    return col.replace(chr(176), "°").replace("\ufffd", "°").strip()


def parse_genome_size(val):
    """Parse genome size strings (bp or kb) into numeric base pairs."""
    if pd.isna(val):
        return None
    s = str(val).lower().strip()
    if "not reported" in s or "none" in s or "-" == s:
        return None
    m = re.search(r"(\d{1,3}(?:,\d{3})+|[0-9]+(?:\.[0-9]+)?)", s)
    if not m:
        return None
    num_str = m.group(1).replace(",", "")
    try:
        num = float(num_str)
        if "kb" in s:
            num *= 1000
        return num
    except ValueError:
        return None


def parse_gc(val):
    """Parse GC content percentage strings into float values."""
    if pd.isna(val):
        return None
    s = str(val).lower().strip()
    if "not reported" in s or "-" == s:
        return None
    m = re.search(r"([0-9]+(?:\.[0-9]+)?)", s)
    if not m:
        return None
    try:
        return float(m.group(1))
    except ValueError:
        return None


def normalize_phage_type(val):
    """Normalize raw phage lifecycle strings into canonical categories."""
    if pd.isna(val):
        return "Not reported"
    s = str(val).strip()
    s_lower = s.lower()
    if "lytic" in s_lower and "lysogenic" not in s_lower:
        return "Lytic"
    elif "lysogenic" in s_lower or "temperate" in s_lower:
        return "Lysogenic / Temperate"
    elif "engineered" in s_lower:
        return "Engineered"
    elif "not reported" in s_lower or s == "-" or s == "":
        return "Not reported"
    return s.capitalize()


@st.cache_data
def load_data(csv_path: str = DEFAULT_DATASET_PATH) -> pd.DataFrame:
    """Load, clean, and enrich the PhageScope CSV dataset."""
    df = pd.read_csv(csv_path, encoding="utf-8", encoding_errors="replace")
    df.columns = [clean_col_name(c) for c in df.columns]

    df = df.fillna("Not reported")
    for col in df.columns:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace(["nan", "None", "-", "NaN", "<NA>"], "Not reported")

    df["Phage_Type_Clean"] = df["Phage type: Lytic/ Lysogenic/ Engineered"].apply(normalize_phage_type)
    df["Genome_Size_bp_num"] = df["Phage Genome size (bp)"].apply(parse_genome_size)
    df["GC_Content_num"] = df["Phage GC content (%)"].apply(parse_gc)
    df["DOI_URL"] = df["Article DOI"].apply(format_doi_url)
    df["NCBI_URL"] = df["Phage Genome Accession/Bioproject"].apply(extract_accession_link)

    df["_search_corpus"] = df.apply(
        lambda row: " ".join(str(val) for val in row.values if pd.notna(val)), axis=1
    ).str.lower()
    return df


def search_dataframe(data_df: pd.DataFrame, query: str) -> pd.DataFrame:
    """Filter dataset rows where all whitespace-separated query tokens match _search_corpus."""
    if not query or not query.strip() or query == "__ALL__":
        return data_df.copy()
    words = [w.strip().lower() for w in re.split(r"\s+", query.strip()) if w.strip()]
    if not words:
        return data_df.copy()
    mask = pd.Series(True, index=data_df.index)
    for word in words:
        mask = mask & data_df["_search_corpus"].str.contains(word, case=False, na=False, regex=False)
    return data_df[mask]


def build_search_suggestions(df: pd.DataFrame) -> list[str]:
    """Build deduplicated autocomplete suggestions from dataset columns and common keywords."""
    hosts_raw = [
        h.strip() for h in df["Host Bacterial Species"].dropna().unique() if h.strip() and not h.startswith("Not")
    ]
    hosts = []
    for h_entry in hosts_raw:
        for part in re.split(r"[\n•]+", h_entry):
            cleaned_h = part.strip()
            if cleaned_h and not cleaned_h.startswith("Not"):
                hosts.append(cleaned_h)
    hosts = sorted(set(hosts))

    phages = sorted([p.strip() for p in df["Phage Name"].dropna().unique() if p.strip() and not p.startswith("Not")])
    places = sorted(
        [
            pl.strip()
            for pl in df["Place of Sample collection"].dropna().unique()
            if pl.strip() and not pl.startswith("Not")
        ]
    )
    samples = sorted(
        [s.strip() for s in df["Phage isolation Sample"].dropna().unique() if s.strip() and not s.startswith("Not")]
    )
    accessions = sorted(
        {
            format_genbank_accession(a)
            for a in df["Phage Genome Accession/Bioproject"].dropna().unique()
            if format_genbank_accession(a) != "Not deposited"
        }
    )
    authors = (
        sorted(
            [a.strip() for a in df["Corresponding Author"].dropna().unique() if a.strip() and not a.startswith("Not")]
        )
        if "Corresponding Author" in df.columns
        else []
    )
    institutions = (
        sorted([i.strip() for i in df["Author Institution"].dropna().unique() if i.strip() and not i.startswith("Not")])
        if "Author Institution" in df.columns
        else []
    )

    search_suggestions: list[str] = []
    for item in hosts + phages + authors + institutions + COMMON_KEYWORDS + places + samples + accessions:
        if item and item not in search_suggestions:
            search_suggestions.append(item)
    return search_suggestions
