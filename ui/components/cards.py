"""Shared policy card."""

import streamlit as st

from ui.components.layout import icon
from utils.formatters import format_chunk_count, safe_html
from utils.session import get_document_info


def render_active_policy():
    document = get_document_info()
    source = "Uploaded document" if document["is_custom"] else "Built-in demo handbook"
    if document["chunks"] is not None:
        source += f" · {format_chunk_count(document['chunks'])} indexed"

    st.html(
        f"""
        <div class="policy-card-copy">
            <div class="policy-card-label">
                {icon("description", tile=True)}
                <span>Active policy</span>
            </div>
            <h2>{safe_html(document["name"])}</h2>
            <p>{source}</p>
        </div>
        """
    )
