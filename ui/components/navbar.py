"""Shared workspace navigation."""

import streamlit as st


NAV_ITEMS = (
    ("Overview", "overview"),
    ("Documents", "documents"),
    ("Assistant", "assistant"),
)


def navigate_to(page: str):
    st.switch_page(f"ui/pages/{page}.py")


def render_navbar(active_page: str):
    with st.container(key="workspace_nav"):
        brand, *columns = st.columns([3, 1, 1, 1], gap="small", vertical_alignment="center")
        go_home = brand.button(
            "HR Intelligence",
            key="nav_home",
            type="tertiary",
            icon=":material/menu_book:" if active_page else None,
        )
        if go_home and active_page:
            navigate_to("landing")

        for column, (label, page) in zip(columns, NAV_ITEMS):
            selected = column.button(
                label,
                key=f"nav_{page}",
                type="primary" if page == active_page else "tertiary",
                width="stretch",
            )
            if selected and page != active_page:
                navigate_to(page)
