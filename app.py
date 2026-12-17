import os
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import re
import math
import html
import urllib.parse

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="PhageScope | Clinical Phage Directory",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------
if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "System"

if "selected_query" not in st.session_state:
    st.session_state["selected_query"] = None

if "lytic_only" not in st.session_state:
    st.session_state["lytic_only"] = True

# ---------------------------------------------------------
# Dynamic Theme CSS (System, Light, Dark)
# ---------------------------------------------------------
theme_mode = st.session_state["theme_mode"]

if theme_mode == "Dark":
    theme_css = """
    :root {
        --bg-main: #0b0f19;
        --bg-card: #131b2e;
        --text-main: #f8fafc;
        --text-muted: #94a3b8;
        --key-label-color: #38bdf8;
        --tile-bg: rgba(11, 15, 25, 0.45);
        --tile-border: rgba(56, 189, 248, 0.22);
        --border-color: #243049;
        --stat-bg: #1c273e;
        --search-border: #38bdf8;
        --search-glow: rgba(56, 189, 248, 0.25);
        --tab-active: #38bdf8;
        --btn-bg: #1c273e;
        --btn-hover: #243049;
        --placeholder-color: #cbd5e1;
        --accent-green: #22c55e;
        --accent-green-bg: rgba(34, 197, 94, 0.15);
        --card-highlight: #18233c;
        --hero-bg: linear-gradient(180deg, rgba(56, 189, 248, 0.08) 0%, rgba(11, 15, 25, 0) 100%);
        --pill-bg: #1c273e;
        --pill-border: #243049;
        --pill-hover: #2a3b5c;
        --card-border-hover: rgba(148, 163, 184, 0.38);
        --card-shadow-hover: 0 8px 24px -8px rgba(0, 0, 0, 0.45);
        --chip-bg: rgba(148, 163, 184, 0.08);
        --chip-border: rgba(148, 163, 184, 0.18);
        --drawer-hover-bg: rgba(148, 163, 184, 0.06);
        --host-chip-bg: rgba(56, 189, 248, 0.08);
        --host-chip-border: rgba(56, 189, 248, 0.22);
    }
    .stApp {
        background-color: var(--bg-main) !important;
        color: var(--text-main) !important;
    }
    header[data-testid="stHeader"] {
        background-color: var(--bg-main) !important;
    }
    """
    plotly_template = "plotly_dark"
elif theme_mode == "Light":
    theme_css = """
    :root {
        --bg-main: #f8fafc;
        --bg-card: #ffffff;
        --text-main: #0f172a;
        --text-muted: #64748b;
        --key-label-color: #0284c7;
        --tile-bg: #ffffff;
        --tile-border: #e2e8f0;
        --border-color: #e2e8f0;
        --stat-bg: #f1f5f9;
        --search-border: #0284c7;
        --search-glow: rgba(2, 132, 199, 0.18);
        --tab-active: #0284c7;
        --btn-bg: #ffffff;
        --btn-hover: #f1f5f9;
        --placeholder-color: #64748b;
        --accent-green: #15803d;
        --accent-green-bg: #dcfce7;
        --card-highlight: #f0f9ff;
        --hero-bg: linear-gradient(180deg, rgba(2, 132, 199, 0.06) 0%, rgba(248, 250, 252, 0) 100%);
        --pill-bg: #ffffff;
        --pill-border: #cbd5e1;
        --pill-hover: #f1f5f9;
        --card-border-hover: #cbd5e1;
        --card-shadow-hover: 0 8px 24px -8px rgba(15, 23, 42, 0.08);
        --chip-bg: #f8fafc;
        --chip-border: #e2e8f0;
        --drawer-hover-bg: #f8fafc;
        --host-chip-bg: rgba(2, 132, 199, 0.06);
        --host-chip-border: rgba(2, 132, 199, 0.20);
    }
    .stApp {
        background-color: var(--bg-main) !important;
        color: var(--text-main) !important;
    }
    """
    plotly_template = "plotly_white"
else:  # System Default
    theme_css = """
    :root {
        --bg-main: #f8fafc;
        --bg-card: #ffffff;
        --text-main: #0f172a;
        --text-muted: #64748b;
        --key-label-color: #0284c7;
        --tile-bg: #ffffff;
        --tile-border: #e2e8f0;
        --border-color: #e2e8f0;
        --stat-bg: #f1f5f9;
        --search-border: #0284c7;
        --search-glow: rgba(2, 132, 199, 0.18);
        --tab-active: #0284c7;
        --btn-bg: #ffffff;
        --btn-hover: #f1f5f9;
        --placeholder-color: #64748b;
        --accent-green: #15803d;
        --accent-green-bg: #dcfce7;
        --card-highlight: #f0f9ff;
        --hero-bg: linear-gradient(180deg, rgba(2, 132, 199, 0.06) 0%, rgba(248, 250, 252, 0) 100%);
        --pill-bg: #ffffff;
        --pill-border: #cbd5e1;
        --pill-hover: #f1f5f9;
        --card-border-hover: #cbd5e1;
        --card-shadow-hover: 0 8px 24px -8px rgba(15, 23, 42, 0.08);
        --chip-bg: #f8fafc;
        --chip-border: #e2e8f0;
        --drawer-hover-bg: #f8fafc;
        --host-chip-bg: rgba(2, 132, 199, 0.06);
        --host-chip-border: rgba(2, 132, 199, 0.20);
    }
    @media (prefers-color-scheme: dark) {
        :root {
            --bg-main: #0b0f19;
            --bg-card: #131b2e;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --key-label-color: #38bdf8;
            --tile-bg: rgba(11, 15, 25, 0.45);
            --tile-border: rgba(56, 189, 248, 0.22);
            --border-color: #243049;
            --stat-bg: #1c273e;
            --search-border: #38bdf8;
            --search-glow: rgba(56, 189, 248, 0.25);
            --tab-active: #38bdf8;
            --btn-bg: #1c273e;
            --btn-hover: #243049;
            --placeholder-color: #cbd5e1;
            --accent-green: #22c55e;
            --accent-green-bg: rgba(34, 197, 94, 0.15);
            --card-highlight: #18233c;
            --hero-bg: linear-gradient(180deg, rgba(56, 189, 248, 0.08) 0%, rgba(11, 15, 25, 0) 100%);
            --pill-bg: #1c273e;
            --pill-border: #243049;
            --pill-hover: #2a3b5c;
            --card-border-hover: rgba(148, 163, 184, 0.38);
            --card-shadow-hover: 0 8px 24px -8px rgba(0, 0, 0, 0.45);
            --chip-bg: rgba(148, 163, 184, 0.08);
            --chip-border: rgba(148, 163, 184, 0.18);
            --drawer-hover-bg: rgba(148, 163, 184, 0.06);
            --host-chip-bg: rgba(56, 189, 248, 0.08);
            --host-chip-border: rgba(56, 189, 248, 0.22);
        }
        .stApp {
            background-color: var(--bg-main) !important;
            color: var(--text-main) !important;
        }
        header[data-testid="stHeader"] {
            background-color: var(--bg-main) !important;
        }
    }
    """
    plotly_template = "plotly_dark" if theme_mode == "Dark" else "plotly_white"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');
    
    {theme_css}
    
    html, body, [class*="css"] {{
        font-family: 'Inter', -apple-system, sans-serif;
    }}
    
    /* Remove default Streamlit top whitespace */
    .block-container,
    div[data-testid="stMainBlockContainer"] {{
        padding-top: 1.2rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 1050px !important;
    }}
    header[data-testid="stHeader"] {{
        background: transparent !important;
        height: 0 !important;
        min-height: 0 !important;
    }}
    div[data-testid="stToolbar"],
    div[data-testid="stToolbarActions"],
    div[data-testid="stAppDeployButton"],
    div[data-testid="stDecoration"],
    #MainMenu,
    footer {{
        display: none !important;
        visibility: hidden !important;
    }}
    
    /* Top Header Bar */
    .top-header-bar {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 4px 0 12px 0;
        border-bottom: 1px solid var(--border-color);
        margin-bottom: 24px;
    }}
    .brand-title {{
        font-size: 1.35rem;
        font-weight: 800;
        color: var(--text-main);
        display: flex;
        align-items: center;
        gap: 10px;
        letter-spacing: -0.02em;
    }}
    .brand-badge {{
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        padding: 3px 8px;
        border-radius: 6px;
        background: rgba(2, 132, 199, 0.12);
        color: #0284c7;
        border: 1px solid rgba(2, 132, 199, 0.25);
    }}

    /* Sleek Floating Theme Button in Top-Right */
    div.st-key-theme_cycle_btn {{
        position: absolute !important;
        top: 0.55rem !important;
        right: 0.8rem !important;
        z-index: 9999 !important;
        width: auto !important;
    }}
    div.st-key-theme_cycle_btn button {{
        border-radius: 50% !important;
        width: 36px !important;
        height: 36px !important;
        min-height: 36px !important;
        max-width: 36px !important;
        padding: 0 !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        background: var(--stat-bg) !important;
        border: 1.5px solid var(--border-color) !important;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08) !important;
        cursor: pointer !important;
        transition: transform 0.15s ease, border-color 0.15s ease !important;
    }}
    div.st-key-theme_cycle_btn button:hover {{
        border-color: #0284c7 !important;
        transform: scale(1.08) !important;
    }}
    /* Hide any abrupt 'Press Enter to apply' popup */
    div[data-testid="InputInstructions"] {{
        display: none !important;
    }}

    /* Google-Style Unified Search Box */
    div[data-testid="stSelectbox"]:has(div[data-baseweb="select"]),
    div[data-testid="stTextInput"] > div > div {{
        background: var(--bg-card) !important;
        border: 2px solid var(--search-border) !important;
        border-radius: 16px !important;
        padding: 4px 10px !important;
        box-shadow: 0 8px 30px -6px var(--search-glow), 0 2px 6px rgba(0, 0, 0, 0.04) !important;
        margin-top: 4px !important;
        margin-bottom: 12px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }}
    div[data-testid="stSelectbox"]:has(div[data-baseweb="select"]):focus-within,
    div[data-testid="stTextInput"] > div > div:focus-within {{
        border-color: #0284c7 !important;
        box-shadow: 0 12px 36px -4px var(--search-glow) !important;
    }}
    div[data-baseweb="select"] > div {{
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }}
    div[data-baseweb="select"] input,
    div[data-testid="stTextInput"] input {{
        font-size: 1.1rem !important;
        color: var(--text-main) !important;
        -webkit-text-fill-color: var(--text-main) !important;
    }}
    div[data-baseweb="select"] input::placeholder,
    div[data-testid="stTextInput"] input::placeholder {{
        color: var(--placeholder-color) !important;
        -webkit-text-fill-color: var(--placeholder-color) !important;
        opacity: 0.85 !important;
    }}
    /* Dropdown suggestions popover styling */
    div[data-baseweb="popover"],
    ul[data-baseweb="menu"],
    li[data-baseweb="menu-item"] {{
        background-color: var(--bg-card) !important;
        color: var(--text-main) !important;
        font-size: 0.95rem !important;
        border-radius: 12px !important;
    }}
    li[data-baseweb="menu-item"]:hover {{
        background-color: var(--card-highlight) !important;
        color: #0284c7 !important;
    }}
    .clinician-card {{
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 14px;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.03);
        transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }}
    .clinician-card:hover {{
        border-color: var(--card-border-hover);
        box-shadow: var(--card-shadow-hover);
    }}
    .card-top-row {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 12px;
        margin-bottom: 14px;
    }}
    .card-phage-title {{
        font-size: 1.18rem;
        font-weight: 700;
        color: var(--text-main);
        line-height: 1.25;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        letter-spacing: -0.015em;
    }}
    .host-row {{
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 6px;
        margin-top: 8px;
    }}
    .host-row-label {{
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--text-muted);
        margin-right: 2px;
    }}
    .host-chip {{
        display: inline-flex;
        align-items: center;
        font-style: italic;
        font-size: 0.83rem;
        font-weight: 500;
        color: var(--text-main);
        background: var(--host-chip-bg);
        border: 1px solid var(--host-chip-border);
        border-radius: 6px;
        padding: 2px 9px;
        line-height: 1.35;
    }}

    /* Badges */
    .badge {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 3px 10px;
        border-radius: 9999px;
        font-size: 0.74rem;
        font-weight: 600;
        letter-spacing: 0.02em;
        white-space: nowrap;
        background-color: var(--chip-bg);
        color: var(--text-main);
        border: 1px solid var(--chip-border);
    }}
    .badge-dot {{
        width: 6px;
        height: 6px;
        border-radius: 50%;
        flex-shrink: 0;
    }}

    /* Researcher & Contact Band */
    .author-contact-row {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        flex-wrap: wrap;
        gap: 12px 20px;
    }}
    .author-info-block {{
        flex: 1 1 280px;
        min-width: 0;
        display: flex;
        flex-direction: column;
        gap: 3px;
    }}
    .author-cta-wrap {{
        flex-shrink: 0;
        display: flex;
        align-items: center;
        padding-top: 2px;
    }}
    .meta-block-label {{
        font-size: 0.68rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: var(--text-muted);
        line-height: 1.2;
    }}
    .author-name-line {{
        font-size: 0.9rem;
        font-weight: 600;
        color: var(--text-main);
        line-height: 1.4;
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 6px;
    }}
    .orcid-link {{
        display: inline-flex;
        align-items: center;
        gap: 3px;
        font-size: 0.74rem;
        font-weight: 500;
        color: var(--tab-active) !important;
        background: var(--chip-bg);
        border: 1px solid var(--chip-border);
        border-radius: 5px;
        padding: 1px 6px;
        text-decoration: none !important;
        transition: border-color 0.15s ease;
    }}
    .orcid-link:hover {{
        border-color: var(--tab-active);
    }}
    .author-inst-text {{
        font-size: 0.82rem;
        color: var(--text-muted);
        line-height: 1.45;
        word-break: break-word;
    }}

    /* Flexible Record Strip (Optional DOI + GenBank Chips) */
    .record-strip {{
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 8px;
        margin-top: 12px;
    }}
    .record-chip-prefix {{
        font-family: 'Inter', -apple-system, sans-serif;
        font-size: 0.72rem;
        font-weight: 600;
        color: var(--text-muted);
        margin-right: 2px;
    }}
    .accession-chip {{
        display: inline-flex;
        align-items: center;
        gap: 4px;
        font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
        font-size: 0.78rem;
        font-weight: 500;
        color: var(--tab-active) !important;
        background: var(--chip-bg);
        border: 1px solid var(--chip-border);
        border-radius: 7px;
        padding: 4px 10px;
        text-decoration: none !important;
        transition: border-color 0.15s ease;
    }}
    .accession-chip:hover {{
        border-color: var(--tab-active);
    }}
    .accession-muted {{
        display: inline-flex;
        align-items: center;
        gap: 4px;
        font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
        font-size: 0.78rem;
        color: var(--text-muted);
        background: var(--chip-bg);
        border: 1px solid var(--chip-border);
        border-radius: 7px;
        padding: 4px 10px;
    }}

    /* Actions & Secondary Record Links */
    .contact-cta-button {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background-color: #0284c7;
        color: #ffffff !important;
        font-weight: 600;
        font-size: 0.8rem;
        padding: 6px 13px;
        border-radius: 8px;
        text-decoration: none !important;
        transition: background-color 0.15s ease;
    }}
    .contact-cta-button:hover {{
        background-color: #0369a1;
    }}
    .secondary-link-btn {{
        display: inline-flex;
        align-items: center;
        gap: 5px;
        background-color: transparent;
        color: var(--text-main) !important;
        border: 1px solid var(--border-color);
        font-weight: 500;
        font-size: 0.78rem;
        padding: 4px 10px;
        border-radius: 7px;
        text-decoration: none !important;
        transition: border-color 0.15s ease, background-color 0.15s ease;
    }}
    .secondary-link-btn:hover {{
        border-color: var(--tab-active);
        background-color: var(--chip-bg);
    }}

    /* In-Card Collapsible Drawer */
    .card-details-drawer {{
        margin-top: 14px;
        border-top: 1px solid var(--border-color);
        padding-top: 10px;
    }}
    .card-details-drawer summary {{
        list-style: none;
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 0.8rem;
        font-weight: 600;
        color: var(--text-muted);
        cursor: pointer;
        user-select: none;
        outline: none;
        padding: 3px 8px;
        margin-left: -8px;
        border-radius: 6px;
        transition: color 0.15s ease, background-color 0.15s ease;
    }}
    .card-details-drawer summary::-webkit-details-marker {{
        display: none;
    }}
    .card-details-drawer summary:hover {{
        color: var(--text-main);
        background-color: var(--drawer-hover-bg);
    }}
    .drawer-chevron {{
        transition: transform 0.15s ease;
        flex-shrink: 0;
    }}
    .card-details-drawer[open] summary .drawer-chevron {{
        transform: rotate(90deg);
    }}
    .card-details-drawer[open] summary {{
        color: var(--text-main);
    }}
    .card-details-content {{
        margin-top: 10px;
        background: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        padding: 4px 0 2px 0 !important;
    }}
    .details-grid {{
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 14px 20px;
        margin-top: 2px;
    }}
    .details-item {{
        display: flex;
        flex-direction: column;
        background: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        padding: 0 !important;
    }}
    .details-label {{
        font-size: 0.66rem !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        color: var(--text-muted) !important;
        letter-spacing: 0.05em !important;
        line-height: 1.25 !important;
        margin-bottom: 3px !important;
        display: block !important;
    }}
    .details-val {{
        font-size: 0.86rem !important;
        font-weight: 500 !important;
        color: var(--text-main) !important;
        word-break: break-word !important;
        line-height: 1.4 !important;
        font-variant-numeric: tabular-nums !important;
    }}
    .details-list {{
        margin: 2px 0 0 0 !important;
        padding-left: 15px !important;
        list-style-type: disc !important;
    }}
    .details-list li {{
        margin-bottom: 3px !important;
        line-height: 1.4 !important;
        color: var(--text-main) !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
    }}
    .details-list li:last-child {{
        margin-bottom: 0 !important;
    }}

    /* Global Text & Heading Fixes */
    h1, h2, h3, h4, h5, h6,
    [data-testid="stHeadingWithActionElements"] * {{
        color: var(--text-main) !important;
    }}
    div[data-testid="stMarkdownContainer"] p,
    div[data-testid="stMarkdownContainer"] span,
    div[data-testid="stMarkdownContainer"] li {{
        color: var(--text-main);
    }}
    .stCaption, [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{
        color: var(--text-muted) !important;
    }}

    /* Buttons Fix */
    .stDownloadButton button,
    .stButton button,
    button[data-testid="stBaseButton-secondary"],
    button[data-testid="stBaseButton-primary"] {{
        background-color: var(--btn-bg) !important;
        color: var(--text-main) !important;
        border: 1.5px solid var(--border-color) !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        transition: all 0.15s ease !important;
    }}
    .stDownloadButton button:hover,
    .stButton button:hover,
    button[data-testid="stBaseButton-secondary"]:hover {{
        background-color: var(--btn-hover) !important;
        border-color: var(--tab-active) !important;
        color: var(--tab-active) !important;
    }}

    /* Expanders */
    div[data-testid="stExpander"] {{
        background-color: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 12px !important;
    }}
    div[data-testid="stExpander"] summary {{
        color: var(--text-main) !important;
    }}
    div[data-testid="stExpander"] summary span {{
        color: var(--text-main) !important;
        font-weight: 600 !important;
    }}

    /* Mobile media query */
    @media (max-width: 768px) {{
        .workflow-grid {{
            grid-template-columns: 1fr !important;
            gap: 12px !important;
        }}
        .hero-title {{
            font-size: 1.6rem !important;
        }}
        .hero-subtitle {{
            font-size: 0.95rem !important;
        }}
        .details-grid {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 12px 14px !important;
        }}
    }}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# Data Helpers
# ---------------------------------------------------------
def clean_col_name(col: str) -> str:
    return col.replace(chr(176), "°").replace("\ufffd", "°").strip()

def parse_genome_size(val):
    if pd.isna(val):
        return None
    s = str(val).lower().strip()
    if "not reported" in s or "none" in s or "-" == s:
        return None
    m = re.search(r'([0-9]+(?:\.[0-9]+)?|\d{1,3}(?:,\d{3})+)', s)
    if not m:
        return None
    num_str = m.group(1).replace(',', '')
    try:
        num = float(num_str)
        if 'kb' in s:
            num *= 1000
        return num
    except ValueError:
        return None

def parse_gc(val):
    if pd.isna(val):
        return None
    s = str(val).lower().strip()
    if "not reported" in s or "-" == s:
        return None
    m = re.search(r'([0-9]+(?:\.[0-9]+)?)', s)
    if not m:
        return None
    try:
        return float(m.group(1))
    except ValueError:
        return None

def normalize_phage_type(val):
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
    parts = [re.sub(r'^[\s•\-\*]+', '', p).strip() for p in re.split(r'[\n;]+|•', s)]
    return [p for p in parts if p]

def format_details_val(val) -> str:
    """Render single values safely and convert bulleted/multi-line entries into clean HTML lists."""
    s = str(val).strip()
    if "•" in s or "\n" in s:
        items = [re.sub(r'^[\s•\-\*]+', '', line).strip() for line in re.split(r'[\n•]+', s)]
        items = [item for item in items if item]
        if len(items) > 1:
            lis = "".join(f"<li>{html.escape(item)}</li>" for item in items)
            return f'<ul class="details-list">{lis}</ul>'
        if len(items) == 1:
            return html.escape(items[0])
    return html.escape(s)

def format_doi_url(val):
    if pd.isna(val):
        return None
    s = str(val).strip()
    if not s or s.lower() in ["not reported", "-", "none"]:
        return None
    if s.startswith("http://") or s.startswith("https://"):
        return s
    return f"https://doi.org/{s}"

def extract_accession_link(val):
    if pd.isna(val):
        return None
    s = str(val).strip()
    if not s or s.lower() in ["not reported", "-", "none"]:
        return None
    match_acc = re.search(r'\b([A-Z]{1,2}[0-9]{5,8}(?:\.[0-9]+)?)\b', s)
    if match_acc:
        acc = match_acc.group(1)
        return f"https://www.ncbi.nlm.nih.gov/nuccore/{acc}"
    match_prj = re.search(r'\b(PRJNA[0-9]+)\b', s)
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
    match_acc = re.search(r'\b([A-Z]{1,2}[0-9]{5,8}(?:\.[0-9]+)?)\b', s)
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
    cleaned = re.sub(r'\s*(?:PFU\s*/\s*cell|PFU\s+per\s+cell|phages?\s*/\s*cell)\b', '', s, flags=re.IGNORECASE).strip()
    return cleaned if cleaned else s

DEFAULT_DATASET_PATH = os.getenv("PHAGESCOPE_DATASET_PATH", "LitSift_Extracted_Dataset.csv")


@st.cache_data
def load_data(csv_path: str = DEFAULT_DATASET_PATH):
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
    
    # Pre-compute search corpus across all columns for fast multi-keyword search
    df["_search_corpus"] = df.apply(lambda row: " ".join(str(val) for val in row.values if pd.notna(val)), axis=1).str.lower()
    return df

def search_dataframe(data_df: pd.DataFrame, query: str) -> pd.DataFrame:
    if not query or not query.strip() or query == "__ALL__":
        return data_df.copy()
    words = [w.strip().lower() for w in re.split(r'\s+', query.strip()) if w.strip()]
    if not words:
        return data_df.copy()
    mask = pd.Series(True, index=data_df.index)
    for word in words:
        mask = mask & data_df["_search_corpus"].str.contains(word, case=False, na=False, regex=False)
    return data_df[mask]

# Load dataset
try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.stop()


# ---------------------------------------------------------
# FLOATING COMPACT THEME TOGGLE (TOP-RIGHT CORNER)
# ---------------------------------------------------------
mode_icons = {
    "System": ":material/contrast:",
    "Light": ":material/light_mode:",
    "Dark": ":material/dark_mode:",
}
mode_next = {"System": "Light", "Light": "Dark", "Dark": "System"}
current_icon = mode_icons.get(theme_mode, ":material/contrast:")

if st.button("", icon=current_icon, key="theme_cycle_btn", help=f"Theme: {theme_mode} · Click to cycle"):
    st.session_state["theme_mode"] = mode_next.get(theme_mode, "System")
    st.rerun()


# ---------------------------------------------------------
# AUTO-SUGGESTIONS DICTIONARY (Normalized Hosts, Phages, Accessions, Authors, Locations)
# ---------------------------------------------------------
hosts_raw = [h.strip() for h in df['Host Bacterial Species'].dropna().unique() if h.strip() and not h.startswith('Not')]
hosts = []
for h_entry in hosts_raw:
    for part in re.split(r'[\n•]+', h_entry):
        cleaned_h = part.strip()
        if cleaned_h and not cleaned_h.startswith('Not'):
            hosts.append(cleaned_h)
hosts = sorted(set(hosts))

phages = sorted([p.strip() for p in df['Phage Name'].dropna().unique() if p.strip() and not p.startswith('Not')])
places = sorted([pl.strip() for pl in df['Place of Sample collection'].dropna().unique() if pl.strip() and not pl.startswith('Not')])
samples = sorted([s.strip() for s in df['Phage isolation Sample'].dropna().unique() if s.strip() and not s.startswith('Not')])
accessions = sorted({
    format_genbank_accession(a)
    for a in df['Phage Genome Accession/Bioproject'].dropna().unique()
    if format_genbank_accession(a) != "Not deposited"
})
authors = sorted([a.strip() for a in df['Corresponding Author'].dropna().unique() if a.strip() and not a.startswith('Not')]) if 'Corresponding Author' in df.columns else []
institutions = sorted([i.strip() for i in df['Author Institution'].dropna().unique() if i.strip() and not i.startswith('Not')]) if 'Author Institution' in df.columns else []
common_keywords = ["Sewage", "India", "Manipal", "Mumbai", "Pune", "River water", "Hospital effluent", "Lytic", "MDR", "Capsid"]

search_suggestions = []
for item in hosts + phages + authors + institutions + common_keywords + places + samples + accessions:
    if item and item not in search_suggestions:
        search_suggestions.append(item)


# ---------------------------------------------------------
# HEADER / BRANDING & AUTOCOMPLETE KEYWORD SEARCH
# ---------------------------------------------------------
active_query = st.session_state.get("selected_query")
is_searching = bool(active_query)

if is_searching:
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 10px; padding: 4px 0 10px 0;">
        <svg width="26" height="26" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" style="color: #0284c7; flex-shrink: 0;">
            <polygon points="18,2 25.5,6.5 25.5,14.5 18,18.5 10.5,14.5 10.5,6.5" fill="rgba(2, 132, 199, 0.2)" stroke-width="2" />
            <polyline points="10.5,6.5 18,10.5 25.5,6.5" stroke-width="1.2" opacity="0.65" />
            <polyline points="10.5,14.5 18,10.5 25.5,14.5" stroke-width="1.2" opacity="0.65" />
            <line x1="18" y1="2" x2="18" y2="10.5" stroke-width="1.2" opacity="0.65" />
            <line x1="18" y1="10.5" x2="18" y2="18.5" stroke-width="1.2" opacity="0.65" />
            <line x1="14.5" y1="19.5" x2="21.5" y2="19.5" stroke-width="2.4" />
            <line x1="16.5" y1="20" x2="16.5" y2="27" stroke-width="1.8" />
            <line x1="19.5" y1="20" x2="19.5" y2="27" stroke-width="1.8" />
            <polygon points="13.5,27 22.5,27 23.5,28.5 12.5,28.5" fill="currentColor" stroke-width="1" />
            <polyline points="13.5,28 7,26 3,34" stroke-width="1.9" />
            <polyline points="22.5,28 29,26 33,34" stroke-width="1.9" />
        </svg>
        <span style="font-size: 1.3rem; font-weight: 800; letter-spacing: -0.02em;">PhageScope</span>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div style="text-align: center; padding: 36px 16px 14px 16px;">
        <svg width="46" height="46" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" style="color: #0284c7; margin-bottom: 8px;">
            <polygon points="18,2 25.5,6.5 25.5,14.5 18,18.5 10.5,14.5 10.5,6.5" fill="rgba(2, 132, 199, 0.2)" stroke-width="2" />
            <polyline points="10.5,6.5 18,10.5 25.5,6.5" stroke-width="1.2" opacity="0.65" />
            <polyline points="10.5,14.5 18,10.5 25.5,14.5" stroke-width="1.2" opacity="0.65" />
            <line x1="18" y1="2" x2="18" y2="10.5" stroke-width="1.2" opacity="0.65" />
            <line x1="18" y1="10.5" x2="18" y2="18.5" stroke-width="1.2" opacity="0.65" />
            <line x1="14.5" y1="19.5" x2="21.5" y2="19.5" stroke-width="2.4" />
            <line x1="16.5" y1="20" x2="16.5" y2="27" stroke-width="1.8" />
            <line x1="19.5" y1="20" x2="19.5" y2="27" stroke-width="1.8" />
            <polygon points="13.5,27 22.5,27 23.5,28.5 12.5,28.5" fill="currentColor" stroke-width="1" />
            <polyline points="13.5,28 7,26 3,34" stroke-width="1.9" />
            <polyline points="22.5,28 29,26 33,34" stroke-width="1.9" />
        </svg>
        <div style="font-size: 2.25rem; font-weight: 800; letter-spacing: -0.03em; color: var(--text-main); margin-bottom: 4px;">
            PhageScope
        </div>
    </div>
    """, unsafe_allow_html=True)

# Autocomplete Suggestions Search Box (with Clear Button ONLY when dirty)
def reset_search():
    st.session_state["selected_query"] = None
    st.session_state["autocomplete_search"] = None

def on_search_change():
    st.session_state["selected_query"] = st.session_state.get("autocomplete_search")

def set_browse_all():
    st.session_state["selected_query"] = "__ALL__"
    st.session_state["autocomplete_search"] = None

current_selection = st.session_state.get("selected_query")
if current_selection == "__ALL__":
    current_selection = None

is_dirty = bool(current_selection)

# Sync autocomplete_search in session_state with current_selection
if st.session_state.get("autocomplete_search") != current_selection:
    st.session_state["autocomplete_search"] = current_selection

search_placeholder = "🔍 Search by host bacteria, phage, GenBank accession, location, or keyword..."

if is_dirty:
    s_col1, s_col2 = st.columns([5.2, 1.0], vertical_alignment="center")
    with s_col1:
        st.selectbox(
            "Search keywords",
            options=search_suggestions,
            index=search_suggestions.index(current_selection) if current_selection in search_suggestions else None,
            placeholder=search_placeholder,
            accept_new_options=False,
            filter_mode="fuzzy",
            label_visibility="collapsed",
            key="autocomplete_search",
            on_change=on_search_change
        )
    with s_col2:
        st.button("✕ Clear", key="clear_dirty_search_btn", on_click=reset_search, use_container_width=True)
else:
    st.selectbox(
        "Search keywords",
        options=search_suggestions,
        index=None,
        placeholder=search_placeholder,
        accept_new_options=False,
        filter_mode="fuzzy",
        label_visibility="collapsed",
        key="autocomplete_search",
        on_change=on_search_change
    )


# ---------------------------------------------------------
# VIEW LOGIC: LANDING PAGE vs CLINICAL RESULTS VIEW
# ---------------------------------------------------------
if not is_searching:
    # =====================================================
    # PURE MINIMAL LANDING PAGE
    # =====================================================
    st.markdown("<div style='text-align: center; margin-top: 14px;'>", unsafe_allow_html=True)
    st.button(f"🔍 Or browse all {len(df)} phages in catalog →", key="browse_all_landing", on_click=set_browse_all)
    st.markdown("</div>", unsafe_allow_html=True)

    # Re-positioned description moved BELOW the search box to reclaim top area
    st.markdown("""
    <div style="text-align: center; color: var(--text-muted); font-size: 0.95rem; max-width: 580px; margin: 34px auto 0 auto; line-height: 1.55;">
        Search peer-reviewed bacteriophages by bacterial pathogen, accession, or keyword to find <b>where and whom to contact</b> to acquire live phage samples or MTAs.
    </div>
    <div style="text-align: center; color: var(--text-muted); font-size: 0.8rem; margin-top: 36px; padding-top: 16px; border-top: 1px solid var(--border-color); opacity: 0.85;">
        Curated across peer-reviewed studies on clinical MDR isolates · Direct DOI author links & GenBank accessions
    </div>
    """, unsafe_allow_html=True)

else:
    # =====================================================
    # CLINICAL RESULTS VIEW (DOCTOR-FIRST)
    # =====================================================
    is_browse_all = (active_query == "__ALL__")
    filtered_df = search_dataframe(df, active_query)

    # Results Header
    if is_browse_all:
        st.markdown(f"<div style='font-size: 1.05rem; font-weight: 600; margin-bottom: 12px; color: var(--text-main);'>Showing all <b>{len(filtered_df)}</b> phages in catalog</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div style='font-size: 1.05rem; font-weight: 600; margin-bottom: 12px; color: var(--text-main);'>Showing <b>{len(filtered_df)}</b> candidate phages for: <span style='color: #0284c7;'>`{active_query}`</span></div>", unsafe_allow_html=True)

    if filtered_df.empty:
        st.info(f"No phages found matching `{active_query}`. Try selecting another host bacteria, phage, or GenBank accession from the suggestions.")
        empty_col1, empty_col2 = st.columns(2)
        with empty_col1:
            st.button("✕ Clear Search", key="empty_clear_btn", on_click=reset_search, use_container_width=True)
        with empty_col2:
            st.button(f"🔍 Browse All {len(df)} Phages", key="empty_browse_all_btn", on_click=set_browse_all, use_container_width=True)
    else:
        # Pagination
        PAGE_SIZE = 8
        total_items = len(filtered_df)
        total_pages = max(1, math.ceil(total_items / PAGE_SIZE))

        if total_pages > 1:
            if "results_page_selector" not in st.session_state or st.session_state["results_page_selector"] < 1:
                st.session_state["results_page_selector"] = 1
            elif st.session_state["results_page_selector"] > total_pages:
                st.session_state["results_page_selector"] = total_pages

            active_page = st.session_state["results_page_selector"]
            preview_start = (active_page - 1) * PAGE_SIZE
            preview_end = min(preview_start + PAGE_SIZE, total_items)

            p_bar1, p_bar2 = st.columns([3, 1], vertical_alignment="center")
            with p_bar1:
                st.caption(f"Showing candidate records {preview_start + 1} - {preview_end} of {total_items}")
            with p_bar2:
                current_page = st.selectbox(
                    "Page",
                    options=list(range(1, total_pages + 1)),
                    format_func=lambda x: f"Page {x} of {total_pages}",
                    label_visibility="collapsed",
                    key="results_page_selector"
                )
            start_idx = (current_page - 1) * PAGE_SIZE
            end_idx = min(start_idx + PAGE_SIZE, total_items)
            page_records = filtered_df.iloc[start_idx:end_idx]
        else:
            current_page = 1
            page_records = filtered_df

        # Monochrome inline SVG icons for minimalist card UI
        phage_icon_svg = (
            '<svg width="19" height="19" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" style="color: var(--tab-active, #0284c7); flex-shrink: 0;">'
            '<polygon points="18,2 25.5,6.5 25.5,14.5 18,18.5 10.5,14.5 10.5,6.5" fill="rgba(2, 132, 199, 0.16)" stroke-width="2" />'
            '<polyline points="10.5,6.5 18,10.5 25.5,6.5" stroke-width="1.2" opacity="0.65" />'
            '<polyline points="10.5,14.5 18,10.5 25.5,14.5" stroke-width="1.2" opacity="0.65" />'
            '<line x1="18" y1="2" x2="18" y2="10.5" stroke-width="1.2" opacity="0.65" />'
            '<line x1="18" y1="10.5" x2="18" y2="18.5" stroke-width="1.2" opacity="0.65" />'
            '<line x1="14.5" y1="19.5" x2="21.5" y2="19.5" stroke-width="2.4" />'
            '<line x1="16.5" y1="20" x2="16.5" y2="27" stroke-width="1.8" />'
            '<line x1="19.5" y1="20" x2="19.5" y2="27" stroke-width="1.8" />'
            '<polygon points="13.5,27 22.5,27 23.5,28.5 12.5,28.5" fill="currentColor" stroke-width="1" />'
            '<polyline points="13.5,28 7,26 3,34" stroke-width="1.9" />'
            '<polyline points="22.5,28 29,26 33,34" stroke-width="1.9" />'
            '</svg>'
        )
        mail_icon_svg = (
            '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
            '<rect width="20" height="16" x="2" y="4" rx="2" />'
            '<path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" />'
            '</svg>'
        )
        doc_icon_svg = (
            '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
            '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />'
            '<polyline points="14 2 14 8 20 8" />'
            '<line x1="16" y1="13" x2="8" y2="13" />'
            '<line x1="16" y1="17" x2="8" y2="17" />'
            '</svg>'
        )
        chevron_icon_svg = (
            '<svg class="drawer-chevron" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<polyline points="9 18 15 12 9 6" />'
            '</svg>'
        )
        flask_icon_svg = (
            '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
            '<path d="M9 3h6" />'
            '<path d="M10 3v6.17a2 2 0 0 1-.51 1.34L4.2 16.4A2 2 0 0 0 5.69 19.7h12.62a2 2 0 0 0 1.49-3.3l-5.29-5.89A2 2 0 0 1 14 9.17V3" />'
            '</svg>'
        )

        # Render Phage Cards (Minimalist, Clinician-Researcher Bridge Design)
        for idx, row in page_records.iterrows():
            phage_name = str(row.get("Phage Name", "Unnamed Phage")).strip()
            host_list = parse_host_species(row.get("Host Bacterial Species", ""))
            host_name_plain = ", ".join(host_list) if host_list else "the target bacterial pathogen"
            host_row_html = (
                '<div class="host-row"><span class="host-row-label">Host</span>'
                + "".join(f'<span class="host-chip">{html.escape(h)}</span>' for h in host_list)
                + '</div>'
                if host_list else ""
            )

            challenge_host = str(row.get("Experimental / Challenge Host", "Not reported")).strip()
            p_type = row.get("Phage_Type_Clean", "Not reported")
            if is_reported(p_type):
                p_lower = p_type.lower()
                if "lytic" in p_lower and "lysogenic" not in p_lower:
                    dot_color = "#22c55e"
                elif "lysogenic" in p_lower or "temperate" in p_lower:
                    dot_color = "#f59e0b"
                elif "engineered" in p_lower:
                    dot_color = "#60a5fa"
                else:
                    dot_color = "#94a3b8"
                badge_html = (
                    f'<div><span class="badge">'
                    f'<span class="badge-dot" style="background-color: {dot_color};"></span>'
                    f'{html.escape(p_type)}</span></div>'
                )
            else:
                badge_html = ""

            location = str(row.get("Place of Sample collection", "Not reported")).strip()
            sample_src = str(row.get("Phage isolation Sample", "Not reported")).strip()
            raw_doi_url = row.get("DOI_URL")
            doi_url = str(raw_doi_url).strip() if pd.notna(raw_doi_url) and is_reported(raw_doi_url) else ""
            doi_raw = row.get("Article DOI", "")
            raw_genbank_url = row.get("NCBI_URL")
            genbank_url = str(raw_genbank_url).strip() if pd.notna(raw_genbank_url) and is_reported(raw_genbank_url) else ""
            accession_raw = row.get("Phage Genome Accession/Bioproject", "Not reported")
            acc_display = format_genbank_accession(accession_raw)

            raw_author = str(row.get("Corresponding Author", "")).strip()
            author_name = raw_author if is_reported(raw_author) else ""

            raw_inst = str(row.get("Author Institution", "")).strip()
            author_inst = raw_inst if is_reported(raw_inst) else ""

            author_orcid = str(row.get("Author ORCID", "")).strip()
            if not is_reported(author_orcid):
                author_orcid = ""
            orcid_inline = (
                f'<a href="{html.escape(author_orcid, quote=True)}" target="_blank" class="orcid-link">ORCID ↗</a>'
                if author_orcid and author_orcid.startswith("http")
                else ""
            )

            raw_tax = str(row.get("Phage Taxonomy", "")).strip()
            taxonomy = raw_tax if is_reported(raw_tax) else "Not reported"

            # Check if author email column is in dataset (ready for user's updated CSV)
            author_email = ""
            for em_col in ["Author Email", "Email", "Contact Email", "Corresponding Author Email"]:
                if em_col in row and is_reported(row[em_col]):
                    author_email = str(row[em_col]).strip()
                    break

            # Pre-filled email request link with personalized author greeting
            salutation = f"Dr. {author_name}" if author_name else "Corresponding Author"
            email_subject = urllib.parse.quote(f"Phage Sample / MTA Request: {phage_name} (DOI: {doi_raw})")
            email_body = urllib.parse.quote(
                f"Dear {salutation},\n\n"
                f"I am contacting you regarding your published study on bacteriophage '{phage_name}' (DOI: {doi_raw}).\n\n"
                f"We are evaluating phage therapy options for a clinical infection involving {host_name_plain} "
                f"and would like to inquire whether a sample/aliquot of this phage is available for therapeutic evaluation or research "
                f"under a standard Material Transfer Agreement (MTA).\n\n"
                f"Looking forward to your response.\n\n"
                f"Sincerely,\n[Clinician / Researcher Name]\n[Hospital / Institution]"
            )
            mailto_link = f"mailto:{author_email}?subject={email_subject}&body={email_body}"

            contact_btn_html = f'<a href="{mailto_link}" class="contact-cta-button">{mail_icon_svg}<span>Contact Author</span></a>'
            doi_btn_html = (
                f'<a href="{html.escape(doi_url, quote=True)}" target="_blank" class="secondary-link-btn">{doc_icon_svg}<span>DOI ↗</span></a>'
                if doi_url else ''
            )

            # Author + Contact CTA paired together in one cohesive band
            display_author = html.escape(author_name) if author_name else "Available via study DOI"
            inst_html = f'<div class="author-inst-text">{html.escape(author_inst)}</div>' if author_inst else ''
            author_contact_html = (
                f'<div class="author-contact-row">'
                f'<div class="author-info-block">'
                f'<span class="meta-block-label">Corresponding Author</span>'
                f'<div class="author-name-line"><span>{display_author}</span>{orcid_inline}</div>'
                f'{inst_html}'
                f'</div>'
                f'<div class="author-cta-wrap">{contact_btn_html}</div>'
                f'</div>'
            )

            # Flexible horizontal Record strip (DOI + GenBank chips, dynamically omitting missing items)
            record_chips = []
            if doi_btn_html:
                record_chips.append(doi_btn_html)
            if is_reported(acc_display):
                if genbank_url:
                    record_chips.append(
                        f'<a href="{html.escape(genbank_url, quote=True)}" target="_blank" class="accession-chip">'
                        f'<span class="record-chip-prefix">GenBank</span>{html.escape(acc_display)} ↗</a>'
                    )
                else:
                    record_chips.append(
                        f'<span class="accession-muted"><span class="record-chip-prefix">GenBank</span>{html.escape(acc_display)}</span>'
                    )

            record_strip_html = (
                f'<div class="record-strip"><span class="host-row-label">Record</span>{"".join(record_chips)}</div>'
                if record_chips else ""
            )

            # Virology & Growth Parameters for in-card drawer (dynamically skip unreported fields)
            temp = strip_unit_suffix(row.get("Optimal Temperature (°C)", "Not reported"), r'\s*°?\s*C\b')
            ph_val = row.get("Optimal pH", "Not reported")
            burst = format_burst_size(row.get("Burst size (phage/infected bacterium)", "Not reported"))
            latent = strip_unit_suffix(row.get("Latent period (min)", "Not reported"), r'\s*(?:min|minutes?)\b')
            plaque_char = row.get("Phage's Plaque characteristics/Shape", "Not reported")
            morphology = row.get("Phage TEM dimensions/Capsid morphology", "Not reported")
            similarity = row.get("Phage TEM shows structural similarity with", "Not reported")
            g_size = strip_unit_suffix(row.get("Phage Genome size (bp)", "Not reported"), r'\s*bp\b')
            gc_val = strip_unit_suffix(row.get("Phage GC content (%)", "Not reported"), r'\s*%')
            moi_val = row.get("Optimal MOI", "Not reported")

            drawer_fields = [
                ("Optimal Temperature (°C)", temp),
                ("Optimal pH", ph_val),
                ("Burst Size (PFU/cell)", burst),
                ("Latent Period (min)", latent),
                ("Optimal MOI", moi_val),
                ("Challenge Host", challenge_host),
                ("Taxonomy", taxonomy),
                ("Structural Similarity", similarity),
                ("Genome Size (bp)", g_size),
                ("GC Content (%)", gc_val),
                ("Isolation Source", sample_src),
                ("Capsid / TEM Morphology", morphology),
                ("Plaque Morphology", plaque_char),
                ("Sample Collection Location", location),
            ]
            drawer_items_html = "".join(
                f'<div class="details-item">'
                f'<span class="details-label">{html.escape(label)}</span>'
                f'<span class="details-val">{format_details_val(val)}</span>'
                f'</div>'
                for label, val in drawer_fields
                if is_reported(val)
            )
            drawer_html = (
                f'<details class="card-details-drawer">'
                f'<summary>{chevron_icon_svg}{flask_icon_svg}<span>Lab Kinetics &amp; Virology Parameters</span></summary>'
                f'<div class="card-details-content">'
                f'<div class="details-grid">{drawer_items_html}</div>'
                f'</div>'
                f'</details>'
                if drawer_items_html else ""
            )

            card_html = (
                f'<div class="clinician-card">'
                f'<div class="card-top-row">'
                f'<div>'
                f'<div class="card-phage-title">{phage_icon_svg}<span>{html.escape(phage_name)}</span></div>'
                f'{host_row_html}'
                f'</div>'
                f'{badge_html}'
                f'</div>'
                f'{author_contact_html}'
                f'{record_strip_html}'
                f'{drawer_html}'
                f'</div>'
            )
            st.markdown(card_html, unsafe_allow_html=True)

        # Bottom page navigation (synced with top selector)
        if total_pages > 1:
            def go_prev_page():
                st.session_state["results_page_selector"] = max(1, st.session_state.get("results_page_selector", 1) - 1)

            def go_next_page(max_p=total_pages):
                st.session_state["results_page_selector"] = min(max_p, st.session_state.get("results_page_selector", 1) + 1)

            st.markdown("<div style='margin-top: 8px;'></div>", unsafe_allow_html=True)
            b_prev, b_info, b_next = st.columns([1, 2, 1], vertical_alignment="center")
            with b_prev:
                st.button(
                    "← Previous",
                    key="bottom_prev_page",
                    on_click=go_prev_page,
                    disabled=(current_page <= 1),
                    use_container_width=True,
                )
            with b_info:
                st.markdown(
                    f"<div style='text-align: center; font-size: 0.85rem; color: var(--text-muted);'>"
                    f"Page <b style='color: var(--text-main);'>{current_page}</b> of {total_pages} "
                    f"· {start_idx + 1}–{end_idx} of {total_items}"
                    f"</div>",
                    unsafe_allow_html=True,
                )
            with b_next:
                st.button(
                    "Next →",
                    key="bottom_next_page",
                    on_click=go_next_page,
                    disabled=(current_page >= total_pages),
                    use_container_width=True,
                )

        # Bottom actions
        st.markdown("<br>", unsafe_allow_html=True)
        dl_col1, dl_col2 = st.columns(2)
        with dl_col1:
            csv_matches = filtered_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Export Matching Phages (CSV)",
                data=csv_matches,
                file_name=f"PhageScope_{active_query}_candidates.csv",
                mime="text/csv",
                use_container_width=True
            )
        with dl_col2:
            if st.button("← Back to Search", key="back_to_search_btn", use_container_width=True):
                st.session_state["selected_query"] = None
                st.rerun()

        # Optional Researcher Analytics (tucked away at the bottom)
        with st.expander("📊 View Cohort Analytics (for researchers)", expanded=False):
            st.caption("Distribution across matching phages:")
            top_hosts = filtered_df["Host Bacterial Species"].value_counts().head(8).reset_index()
            top_hosts.columns = ["Host Species", "Count"]

            fig_hosts = px.bar(
                top_hosts,
                x="Count",
                y="Host Species",
                orientation="h",
                title="Bacterial Host Frequency",
                color="Count",
                color_continuous_scale="Blues",
                template=plotly_template
            )
            fig_hosts.update_layout(yaxis=dict(autorange="reversed"), margin=dict(l=10, r=10, t=35, b=20), height=300)
            st.plotly_chart(fig_hosts, use_container_width=True)
