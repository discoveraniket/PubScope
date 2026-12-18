"""Pure formatting, URL extraction, and HTML sanitization helpers."""

import html
import re

import pandas as pd


def is_reported(val) -> bool:
    """Return True when a field contains a meaningful reported value."""
    if pd.isna(val):
        return False
    s = str(val).strip().lower()
    if not s or s in {"nan", "none", "-", "<na>", "n/a", "na"}:
        return False
    return not (s.startswith("not reported") or s.startswith("not deposited"))


def parse_host_species(val) -> list[str]:
    """Normalize single or bulleted multi-line host species strings into a clean list."""
    if not is_reported(val):
        return []
    s = str(val).strip()
    parts = [re.sub(r"^[\s•\-\*]+", "", p).strip() for p in re.split(r"[\n;]+|•", s)]
    return [p for p in parts if p]


def format_details_val(val) -> str:
    """Render single values safely and convert bulleted/multi-line entries into clean HTML lists."""
    s = str(val).strip()
    if "•" in s or "\n" in s:
        items = [re.sub(r"^[\s•\-\*]+", "", line).strip() for line in re.split(r"[\n•]+", s)]
        items = [item for item in items if item]
        if len(items) > 1:
            lis = "".join(f"<li>{html.escape(item)}</li>" for item in items)
            return f'<ul class="details-list">{lis}</ul>'
        if len(items) == 1:
            return html.escape(items[0])
    return html.escape(s)


def format_doi_url(val):
    """Normalize a DOI string or URL into a full https://doi.org/ link."""
    if pd.isna(val):
        return None
    s = str(val).strip()
    if not s or s.lower() in ["not reported", "-", "none"]:
        return None
    if s.startswith("http://") or s.startswith("https://"):
        return s
    return f"https://doi.org/{s}"


def extract_accession_link(val):
    """Extract a GenBank nucleotide or BioProject URL from an accession field."""
    if pd.isna(val):
        return None
    s = str(val).strip()
    if not s or s.lower() in ["not reported", "-", "none"]:
        return None
    match_acc = re.search(r"\b([A-Z]{1,2}[0-9]{5,8}(?:\.[0-9]+)?)\b", s)
    if match_acc:
        acc = match_acc.group(1)
        return f"https://www.ncbi.nlm.nih.gov/nuccore/{acc}"
    match_prj = re.search(r"\b(PRJNA[0-9]+)\b", s)
    if match_prj:
        return f"https://www.ncbi.nlm.nih.gov/bioproject/{match_prj.group(1)}"
    return None


def format_genbank_accession(val):
    """Return a clean GenBank accession label when present in mixed BioProject/GenBank strings."""
    if pd.isna(val):
        return "Not deposited"
    s = str(val).strip()
    if not s or s.lower() in ["not reported", "-", "none"]:
        return "Not deposited"
    match_acc = re.search(r"\b([A-Z]{1,2}[0-9]{5,8}(?:\.[0-9]+)?)\b", s)
    if match_acc:
        return match_acc.group(1)
    return s


def strip_unit_suffix(val, pattern):
    """Remove redundant unit text when the field label already specifies the unit."""
    if pd.isna(val):
        return "Not reported"
    s = str(val).strip()
    if not s or s.lower() in ["not reported", "-", "none"]:
        return "Not reported"
    cleaned = re.sub(pattern, "", s, flags=re.IGNORECASE).strip()
    return cleaned if cleaned else s


def format_burst_size(val):
    """Standardize burst size units (PFU/cell) and remove redundant unit text."""
    if pd.isna(val):
        return "Not reported"
    s = str(val).strip()
    if not s or s.lower() in ["not reported", "-", "none"]:
        return "Not reported"
    cleaned = re.sub(
        r"\s*(?:PFU\s*/\s*cell|PFU\s+per\s+cell|phages?\s*/\s*cell)\b",
        "",
        s,
        flags=re.IGNORECASE,
    ).strip()
    return cleaned if cleaned else s
