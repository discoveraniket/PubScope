"""Theme CSS for PhageScope."""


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
    return theme_css


def get_plotly_template(theme_mode: str) -> str:
    """Return the Plotly template name for the active theme."""
    return "plotly_dark" if theme_mode == "Dark" else "plotly_white"
