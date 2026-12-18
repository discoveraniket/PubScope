"""Reusable Streamlit UI components for PhageScope."""

import streamlit as st

from phagescope.config import MODE_ICONS, MODE_NEXT


def render_theme_toggle(theme_mode: str) -> None:
    """Render the floating top-right theme cycle button."""
    current_icon = MODE_ICONS.get(theme_mode, ":material/contrast:")
    if st.button("", icon=current_icon, key="theme_cycle_btn", help=f"Theme: {theme_mode} · Click to cycle"):
        st.session_state["theme_mode"] = MODE_NEXT.get(theme_mode, "System")
        st.rerun()


def reset_search() -> None:
    st.session_state["selected_query"] = None
    st.session_state["autocomplete_search"] = None


def on_search_change() -> None:
    st.session_state["selected_query"] = st.session_state.get("autocomplete_search")


def set_browse_all() -> None:
    st.session_state["selected_query"] = "__ALL__"
    st.session_state["autocomplete_search"] = None


def render_header_and_search(search_suggestions: list[str], is_searching: bool) -> None:
    """Render the PhageScope branding header and autocomplete search bar."""
    if is_searching:
        st.markdown(
            """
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
        """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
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
        """,
            unsafe_allow_html=True,
        )

    current_selection = st.session_state.get("selected_query")
    if current_selection == "__ALL__":
        current_selection = None

    is_dirty = bool(current_selection)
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
                on_change=on_search_change,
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
            on_change=on_search_change,
        )


@st.dialog("About PhageScope")
def show_about_dialog() -> None:
    """Display project credits and maintainer roles."""
    st.markdown(
        """
        **PhageScope** is an open-source clinical bacteriophage directory helping clinicians
        and researchers identify characterized phages for multidrug-resistant (MDR) pathogens
        and connect directly with sample holders.

        ---

        **Credits**
        - **Dr. Adhip Mukhopadhyay** — *Phage & Virology Domain Specialist*
          Original concept, biology domain expertise, and active biological curation.
        - **[Aniket Sarkar](https://github.com/discoveraniket)** — *Technical Lead & Developer*
          Web application design, development, and database maintenance.
        """
    )


def render_landing_page(total_phages: int) -> None:
    """Render the minimal landing page below the search box."""
    st.markdown("<div style='text-align: center; margin-top: 14px;'>", unsafe_allow_html=True)
    st.button(f"🔍 Or browse all {total_phages} phages in catalog →", key="browse_all_landing", on_click=set_browse_all)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        """
    <div style="text-align: center; color: var(--text-muted); font-size: 0.95rem; max-width: 580px; margin: 34px auto 0 auto; line-height: 1.55;">
        Search peer-reviewed bacteriophages by bacterial pathogen, accession, or keyword to find <b>where and whom to contact</b> to acquire live phage samples or MTAs.
    </div>
    <div style="text-align: center; color: var(--text-muted); font-size: 0.8rem; margin-top: 36px; padding-top: 16px; border-top: 1px solid var(--border-color); opacity: 0.85;">
        Curated across peer-reviewed studies on clinical MDR isolates · Direct DOI author links & GenBank accessions
    </div>
    """,
        unsafe_allow_html=True,
    )

    _, center_col, _ = st.columns([5, 1, 5])
    with center_col:
        if st.button("", icon=":material/info:", key="about_credits_btn", help="About & Credits", type="tertiary"):
            show_about_dialog()
