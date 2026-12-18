"""Application configuration and domain constants for PhageScope."""

import os

DEFAULT_DATASET_PATH = os.getenv("PHAGESCOPE_DATASET_PATH", "LitSift_Extracted_Dataset.csv")
PAGE_SIZE = 8

COMMON_KEYWORDS = [
    "Sewage",
    "India",
    "Manipal",
    "Mumbai",
    "Pune",
    "River water",
    "Hospital effluent",
    "Lytic",
    "MDR",
    "Capsid",
]

MODE_ICONS = {
    "System": ":material/contrast:",
    "Light": ":material/light_mode:",
    "Dark": ":material/dark_mode:",
}

MODE_NEXT = {
    "System": "Light",
    "Light": "Dark",
    "Dark": "System",
}
