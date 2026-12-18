import sys
from pathlib import Path

_SRC_DIR = str(Path(__file__).resolve().parent / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

import html
import math
import urllib.parse

import pandas as pd
import plotly.express as px
import streamlit as st

from phagescope.config import PAGE_SIZE
from phagescope.data import build_search_suggestions, load_data, search_dataframe
from phagescope.formatting import (
    format_burst_size,
    format_details_val,
    format_genbank_accession,
    is_reported,
    parse_host_species,
    strip_unit_suffix,
)
from phagescope.ui.components import (
    render_header_and_search,
    render_landing_page,
    render_theme_toggle,
    reset_search,
    set_browse_all,
)
from phagescope.ui.styles import get_plotly_template, get_theme_css

st.set_page_config(
    page_title="PhageScope | Clinical Phage Directory",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "System"
if "selected_query" not in st.session_state:
    st.session_state["selected_query"] = None
if "lytic_only" not in st.session_state:
    st.session_state["lytic_only"] = True

theme_mode = st.session_state["theme_mode"]
plotly_template = get_plotly_template(theme_mode)
st.markdown(f"<style>{get_theme_css(theme_mode)}</style>", unsafe_allow_html=True)

try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.stop()

render_theme_toggle(theme_mode)
search_suggestions = build_search_suggestions(df)
active_query = st.session_state.get("selected_query")
is_searching = bool(active_query)

render_header_and_search(search_suggestions, is_searching)

if not is_searching:
    render_landing_page(len(df))
else:
    # =====================================================
    # CLINICAL RESULTS VIEW (DOCTOR-FIRST)
    # =====================================================
    is_browse_all = active_query == "__ALL__"
    filtered_df = search_dataframe(df, active_query)

    # Results Header
    if is_browse_all:
        st.markdown(
            f"<div style='font-size: 1.05rem; font-weight: 600; margin-bottom: 12px; color: var(--text-main);'>Showing all <b>{len(filtered_df)}</b> phages in catalog</div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"<div style='font-size: 1.05rem; font-weight: 600; margin-bottom: 12px; color: var(--text-main);'>Showing <b>{len(filtered_df)}</b> candidate phages for: <span style='color: #0284c7;'>`{active_query}`</span></div>",
            unsafe_allow_html=True,
        )

    if filtered_df.empty:
        st.info(
            f"No phages found matching `{active_query}`. Try selecting another host bacteria, phage, or GenBank accession from the suggestions."
        )
        empty_col1, empty_col2 = st.columns(2)
        with empty_col1:
            st.button("✕ Clear Search", key="empty_clear_btn", on_click=reset_search, use_container_width=True)
        with empty_col2:
            st.button(
                f"🔍 Browse All {len(df)} Phages",
                key="empty_browse_all_btn",
                on_click=set_browse_all,
                use_container_width=True,
            )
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
                    key="results_page_selector",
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
            "</svg>"
        )
        mail_icon_svg = (
            '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
            '<rect width="20" height="16" x="2" y="4" rx="2" />'
            '<path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" />'
            "</svg>"
        )
        doc_icon_svg = (
            '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
            '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />'
            '<polyline points="14 2 14 8 20 8" />'
            '<line x1="16" y1="13" x2="8" y2="13" />'
            '<line x1="16" y1="17" x2="8" y2="17" />'
            "</svg>"
        )
        chevron_icon_svg = (
            '<svg class="drawer-chevron" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<polyline points="9 18 15 12 9 6" />'
            "</svg>"
        )
        flask_icon_svg = (
            '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
            '<path d="M9 3h6" />'
            '<path d="M10 3v6.17a2 2 0 0 1-.51 1.34L4.2 16.4A2 2 0 0 0 5.69 19.7h12.62a2 2 0 0 0 1.49-3.3l-5.29-5.89A2 2 0 0 1 14 9.17V3" />'
            "</svg>"
        )

        # Render Phage Cards (Minimalist, Clinician-Researcher Bridge Design)
        for _idx, row in page_records.iterrows():
            phage_name = str(row.get("Phage Name", "Unnamed Phage")).strip()
            host_list = parse_host_species(row.get("Host Bacterial Species", ""))
            host_name_plain = ", ".join(host_list) if host_list else "the target bacterial pathogen"
            host_row_html = (
                '<div class="host-row"><span class="host-row-label">Host</span>'
                + "".join(f'<span class="host-chip">{html.escape(h)}</span>' for h in host_list)
                + "</div>"
                if host_list
                else ""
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
                    f"{html.escape(p_type)}</span></div>"
                )
            else:
                badge_html = ""

            location = str(row.get("Place of Sample collection", "Not reported")).strip()
            sample_src = str(row.get("Phage isolation Sample", "Not reported")).strip()
            raw_doi_url = row.get("DOI_URL")
            doi_url = str(raw_doi_url).strip() if pd.notna(raw_doi_url) and is_reported(raw_doi_url) else ""
            doi_raw = row.get("Article DOI", "")
            raw_genbank_url = row.get("NCBI_URL")
            genbank_url = (
                str(raw_genbank_url).strip() if pd.notna(raw_genbank_url) and is_reported(raw_genbank_url) else ""
            )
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

            contact_btn_html = (
                f'<a href="{mailto_link}" class="contact-cta-button">{mail_icon_svg}<span>Contact Author</span></a>'
            )
            doi_btn_html = (
                f'<a href="{html.escape(doi_url, quote=True)}" target="_blank" class="secondary-link-btn">{doc_icon_svg}<span>DOI ↗</span></a>'
                if doi_url
                else ""
            )

            # Author + Contact CTA paired together in one cohesive band
            display_author = html.escape(author_name) if author_name else "Available via study DOI"
            inst_html = f'<div class="author-inst-text">{html.escape(author_inst)}</div>' if author_inst else ""
            author_contact_html = (
                f'<div class="author-contact-row">'
                f'<div class="author-info-block">'
                f'<span class="meta-block-label">Corresponding Author</span>'
                f'<div class="author-name-line"><span>{display_author}</span>{orcid_inline}</div>'
                f"{inst_html}"
                f"</div>"
                f'<div class="author-cta-wrap">{contact_btn_html}</div>'
                f"</div>"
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
                if record_chips
                else ""
            )

            # Virology & Growth Parameters for in-card drawer (dynamically skip unreported fields)
            temp = strip_unit_suffix(row.get("Optimal Temperature (°C)", "Not reported"), r"\s*°?\s*C\b")
            ph_val = row.get("Optimal pH", "Not reported")
            burst = format_burst_size(row.get("Burst size (phage/infected bacterium)", "Not reported"))
            latent = strip_unit_suffix(row.get("Latent period (min)", "Not reported"), r"\s*(?:min|minutes?)\b")
            plaque_char = row.get("Phage's Plaque characteristics/Shape", "Not reported")
            morphology = row.get("Phage TEM dimensions/Capsid morphology", "Not reported")
            similarity = row.get("Phage TEM shows structural similarity with", "Not reported")
            g_size = strip_unit_suffix(row.get("Phage Genome size (bp)", "Not reported"), r"\s*bp\b")
            gc_val = strip_unit_suffix(row.get("Phage GC content (%)", "Not reported"), r"\s*%")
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
                f"</div>"
                for label, val in drawer_fields
                if is_reported(val)
            )
            drawer_html = (
                f'<details class="card-details-drawer">'
                f"<summary>{chevron_icon_svg}{flask_icon_svg}<span>Lab Kinetics &amp; Virology Parameters</span></summary>"
                f'<div class="card-details-content">'
                f'<div class="details-grid">{drawer_items_html}</div>'
                f"</div>"
                f"</details>"
                if drawer_items_html
                else ""
            )

            card_html = (
                f'<div class="clinician-card">'
                f'<div class="card-top-row">'
                f"<div>"
                f'<div class="card-phage-title">{phage_icon_svg}<span>{html.escape(phage_name)}</span></div>'
                f"{host_row_html}"
                f"</div>"
                f"{badge_html}"
                f"</div>"
                f"{author_contact_html}"
                f"{record_strip_html}"
                f"{drawer_html}"
                f"</div>"
            )
            st.markdown(card_html, unsafe_allow_html=True)

        # Bottom page navigation (synced with top selector)
        if total_pages > 1:

            def go_prev_page():
                st.session_state["results_page_selector"] = max(1, st.session_state.get("results_page_selector", 1) - 1)

            def go_next_page(max_p=total_pages):
                st.session_state["results_page_selector"] = min(
                    max_p, st.session_state.get("results_page_selector", 1) + 1
                )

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
            csv_matches = filtered_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Export Matching Phages (CSV)",
                data=csv_matches,
                file_name=f"PhageScope_{active_query}_candidates.csv",
                mime="text/csv",
                use_container_width=True,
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
                template=plotly_template,
            )
            fig_hosts.update_layout(yaxis=dict(autorange="reversed"), margin=dict(l=10, r=10, t=35, b=20), height=300)
            st.plotly_chart(fig_hosts, use_container_width=True)
