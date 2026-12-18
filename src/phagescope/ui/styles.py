"""Theme CSS and Plotly template helpers for PhageScope."""


def get_theme_css(theme_mode: str) -> str:
    """Return the full <style> block for System, Light, or Dark theme."""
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

    return f"""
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
        /* Dropdown suggestions popover styling (scoped to menus only, so it
           never bleeds into button tooltips rendered in a BaseUI popover) */
        div[data-baseweb="popover"]:has(ul[data-baseweb="menu"]),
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

        /* Theme-aware tooltip styling: Streamlit's default tooltip colors are
           tied to its own theme, not ours, which caused text to vanish into
           the bubble on theme changes. Force both surfaces from our vars. */
        div[data-baseweb="popover"]:has([data-testid="stTooltipContent"]) {{
            z-index: 10000 !important;
        }}
        [data-testid="stTooltipContent"],
        [data-testid="stTooltipContent"] p {{
            background-color: var(--bg-card) !important;
            color: var(--text-main) !important;
            border: 1px solid var(--border-color) !important;
            box-shadow: 0 4px 14px -4px rgba(0, 0, 0, 0.25) !important;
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

    div.st-key-about_credits_btn button {{
        color: var(--text-muted) !important;
        opacity: 0.75 !important;
        font-size: 0.82rem !important;
        font-weight: 500 !important;
        padding: 2px 10px !important;
        min-height: 0 !important;
        border: none !important;
        background: transparent !important;
    }}
    div.st-key-about_credits_btn button:hover {{
        opacity: 1 !important;
        color: var(--text-main) !important;
    }}

    /* About dialog (st.dialog): Streamlit renders dialogs in a portal that
       uses its own built-in theme colors, not ours — so the panel stayed
       fixed while the app theme changed. Drive every surface from our
       live CSS variables so it re-themes instantly on toggle. */
    div[data-testid="stDialog"] > div:first-child {{
        background-color: rgba(0, 0, 0, 0.45) !important;
    }}
    div[data-testid="stDialogContent"] {{
        background-color: var(--bg-card) !important;
        color: var(--text-main) !important;
        border: 1px solid var(--border-color) !important;
        box-shadow: 0 16px 48px -12px rgba(0, 0, 0, 0.35) !important;
    }}
    div[data-testid="stDialogHeader"] {{
        background-color: var(--bg-card) !important;
        border-bottom: 1px solid var(--border-color) !important;
    }}
    div[data-testid="stDialogHeaderTitle"] p,
    div[data-testid="stDialogContent"] p,
    div[data-testid="stDialogContent"] li,
    div[data-testid="stDialogContent"] strong,
    div[data-testid="stDialogContent"] em {{
        color: var(--text-main) !important;
    }}
    div[data-testid="stDialogContent"] hr {{
        border-color: var(--border-color) !important;
    }}
    div[data-testid="stDialogContent"] a {{
        color: var(--key-label-color) !important;
    }}
    div[data-testid="stDialogContent"] [data-testid="baseButton-default"],
    div[data-testid="stDialogCloseButtonContainer"] button {{
        background-color: transparent !important;
        color: var(--text-muted) !important;
        border-color: var(--border-color) !important;
    }}
    div[data-testid="stDialogContent"] [data-testid="baseButton-default"]:hover,
    div[data-testid="stDialogCloseButtonContainer"] button:hover {{
        background-color: var(--card-highlight) !important;
        color: var(--text-main) !important;
        border-color: var(--card-border-hover) !important;
    }}
    </style>
    """


def get_plotly_template(theme_mode: str) -> str:
    """Return the Plotly template name for the active theme."""
    return "plotly_dark" if theme_mode == "Dark" else "plotly_white"
