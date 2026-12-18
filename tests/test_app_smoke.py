"""Smoke and characterization tests for the PhageScope Streamlit app."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = str(Path(__file__).resolve().parent.parent / "app.py")


def _run_app() -> AppTest:
    at = AppTest.from_file(APP_PATH, default_timeout=15)
    at.run()
    assert not at.exception, f"App raised unexpected exception: {at.exception}"
    return at


def test_landing_renders_cleanly():
    at = _run_app()
    assert at.session_state["selected_query"] is None
    assert at.button(key="browse_all_landing") is not None
    assert at.selectbox(key="autocomplete_search") is not None


def test_browse_all_and_pagination():
    at = _run_app()
    at.button(key="browse_all_landing").click().run()
    assert not at.exception
    assert at.session_state["selected_query"] == "__ALL__"
    assert at.session_state["results_page_selector"] == 1

    at.button(key="bottom_next_page").click().run()
    assert not at.exception
    assert at.session_state["results_page_selector"] == 2

    at.button(key="back_to_search_btn").click().run()
    assert not at.exception
    assert at.session_state["selected_query"] is None


def test_search_filters_and_clear():
    at = _run_app()
    search_box = at.selectbox(key="autocomplete_search")
    assert len(search_box.options) > 0

    target = "Shigella flexneri" if "Shigella flexneri" in search_box.options else search_box.options[0]
    search_box.select(target).run()
    assert not at.exception
    assert at.session_state["selected_query"] == target

    at.button(key="clear_dirty_search_btn").click().run()
    assert not at.exception
    assert at.session_state["selected_query"] is None


def test_empty_search_state():
    at = AppTest.from_file(APP_PATH, default_timeout=15)
    at.session_state["selected_query"] = "nonexistent_phage_xyz_999"
    at.run()
    assert not at.exception
    assert len(at.info) == 1
    assert "nonexistent_phage_xyz_999" in at.info[0].value
    assert at.button(key="empty_clear_btn") is not None
    assert at.button(key="empty_browse_all_btn") is not None


def test_theme_toggle_cycles():
    at = _run_app()
    assert at.session_state["theme_mode"] == "System"

    for expected in ("Light", "Dark", "System"):
        at.button(key="theme_cycle_btn").click().run()
        assert not at.exception
        assert at.session_state["theme_mode"] == expected


def test_about_credits_dialog_on_landing():
    at = _run_app()
    about_btn = at.button(key="about_credits_btn")
    assert about_btn is not None
    about_btn.click().run()
    assert not at.exception
