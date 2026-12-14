"""Shared page layout and typography."""

from pathlib import Path

import streamlit as st

from utils.formatters import safe_html


def load_css():
    st.html(Path(__file__).resolve().parents[1] / "styles.css")


def icon(name: str, *, tile: bool = False) -> str:
    classes = "ui-icon icon-tile" if tile else "ui-icon"
    return f'<span class="{classes}" aria-hidden="true">{safe_html(name)}</span>'


def page_header(title: str, subtitle: str):
    st.html(
        f"""
        <div class="page-heading">
            <h1>{safe_html(title)}</h1>
            <p>{safe_html(subtitle)}</p>
        </div>
        """
    )


def section_header(title: str):
    st.html(f'<h2 class="section-heading">{safe_html(title)}</h2>')
