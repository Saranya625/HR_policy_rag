"""Workspace overview and recent chat activity."""

import streamlit as st

from ui.components.cards import render_active_policy
from ui.components.layout import icon, page_header, section_header
from ui.components.navbar import navigate_to
from utils.formatters import format_message_preview, safe_html
from utils.session import get_chat_stats, reset_chat_history


def render_overview_page():
    page_header("Overview", "Check your active policy and pick up where you left off.")

    with st.container(key="overview_grid"):
        policy, session = st.columns([1.55, 1], gap="medium")

        with policy, st.container(key="overview_policy"):
            render_active_policy()
            with st.container(key="overview_policy_actions", horizontal=True):
                if st.button(
                    "Open assistant",
                    key="overview_assistant",
                    type="primary",
                    icon=":material/arrow_forward:",
                ):
                    navigate_to("assistant")
                if st.button(
                    "Manage documents",
                    key="overview_documents",
                ):
                    navigate_to("documents")

        with session, st.container(key="overview_session"):
            stats = get_chat_stats()
            st.html(
                f"""
                <h2 class="panel-heading">This session</h2>
                <dl class="session-stats">
                    <div><dt>Questions asked</dt><dd>{stats["user"]}</dd></div>
                    <div><dt>Messages in chat</dt><dd>{stats["total"]}</dd></div>
                </dl>
                """
            )
            st.button(
                "Clear chat",
                key="overview_clear",
                type="tertiary",
                icon=":material/delete:",
                disabled=not stats["total"],
                on_click=reset_chat_history,
            )

    with st.container(key="recent_activity"):
        section_header("Recent activity")
        _render_recent_activity(st.session_state.messages)


def _render_recent_activity(messages: list[dict]):
    if not messages:
        st.html(
            f"""
            <div class="activity-empty">
                {icon("forum", tile=True)}
                <div>
                    <strong>No chat activity yet</strong>
                    <p>Questions and replies will appear here.</p>
                </div>
            </div>
            """
        )
        return

    rows = []
    for message in reversed(messages[-5:]):
        author = "You" if message["role"] == "user" else "Assistant"
        symbol = "person" if author == "You" else "auto_awesome"
        preview = safe_html(format_message_preview(message["content"], max_length=140))
        rows.append(
            f"""
            <li class="activity-item">
                {icon(symbol, tile=True)}
                <div><strong>{author}</strong><p>{preview}</p></div>
            </li>
            """
        )
    st.html(f'<ul class="activity-list">{"".join(rows)}</ul>')


if __name__ == "__main__":
    render_overview_page()
