"""Streamlit entry point for HR Intelligence."""

import streamlit as st

from ui.components.layout import load_css
from ui.components.navbar import render_navbar


def main():
    st.set_page_config(
        page_title="HR Intelligence",
        page_icon="📖",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    page = st.navigation(
        [
            st.Page("ui/pages/landing.py", title="HR Intelligence", default=True),
            st.Page("ui/pages/overview.py", title="Overview"),
            st.Page("ui/pages/documents.py", title="Documents"),
            st.Page("ui/pages/assistant.py", title="Assistant"),
        ],
        position="hidden",
    )
    load_css()

    st.session_state.setdefault("agent", None)
    st.session_state.setdefault("messages", [])

    render_navbar(page.url_path)
    page.run()


if __name__ == "__main__":
    main()
