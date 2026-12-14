"""Welcome page for the HR policy workspace."""

import streamlit as st

from ui.components.layout import section_header
from ui.components.navbar import navigate_to


WORKSPACE_LINKS = (
    (
        "overview",
        "Overview",
        "See which policy is active and revisit recent chat activity.",
        "View overview",
    ),
    (
        "documents",
        "Documents",
        "Upload a PDF, Markdown, or text file to use as the policy source.",
        "Manage documents",
    ),
    (
        "assistant",
        "Assistant",
        "Ask about leave, remote work, or another topic in your handbook.",
        "Open assistant",
    ),
)


def render_landing_page():
    with st.container(key="landing_hero"):
        st.html(
            """
            <div class="hero-copy">
                <h1>Find answers in your HR handbook</h1>
                <p>Ask questions about the demo handbook or upload your own company policy.</p>
            </div>
            """
        )
        if st.button(
            "Get started",
            key="landing_cta",
            type="primary",
        ):
            navigate_to("overview")

    with st.container(key="landing_links"):
        section_header("Explore the workspace")
        columns = st.columns(3, gap="medium")
        for column, (page, title, description, action) in zip(columns, WORKSPACE_LINKS):
            with column, st.container(key=f"landing_card_{page}"):
                st.html(
                    f"""
                    <div class="workspace-card-copy">
                        <h3>{title}</h3>
                        <p>{description}</p>
                    </div>
                    """
                )
                if st.button(
                    action,
                    key=f"landing_{page}",
                    type="tertiary",
                ):
                    navigate_to(page)


if __name__ == "__main__":
    render_landing_page()
