"""Upload and manage the active HR policy."""

import streamlit as st

from ui.components.cards import render_active_policy
from ui.components.layout import icon, page_header
from ui.components.navbar import navigate_to
from utils.session import reset_chat_history, reset_document_state


def render_documents_page():
    page_header("Documents", "Choose which policy the assistant uses to answer questions.")

    with st.container(key="documents_grid"):
        upload, active_policy = st.columns([1.55, 1], gap="medium")

        with upload, st.container(key="document_upload"):
            st.html(
                f"""
                <div class="upload-heading">
                    {icon("upload_file", tile=True)}
                    <div>
                        <h2 class="panel-heading">Upload a policy</h2>
                        <p>Drag a file into the upload area or select Upload.</p>
                    </div>
                </div>
                """
            )
            revision = st.session_state.get("policy_uploader_revision", 0)
            uploaded_file = st.file_uploader(
                "Upload an HR policy",
                type=["pdf", "md", "txt"],
                key=f"policy_upload_{revision}",
                label_visibility="collapsed",
            )
            if uploaded_file is not None:
                _index_document(uploaded_file)

            st.html(
                f'<p class="upload-note">{icon("info")} Use PDFs with selectable text.</p>'
            )

        with active_policy, st.container(key="documents_policy"):
            render_active_policy()
            if st.button(
                "Open assistant",
                key="documents_assistant",
                type="primary",
                icon=":material/arrow_forward:",
            ):
                navigate_to("assistant")
            if st.session_state.get("is_custom_doc"):
                st.button(
                    "Reset to default",
                    key="documents_reset",
                    type="tertiary",
                    icon=":material/restart_alt:",
                    on_click=_restore_default_policy,
                )


def _index_document(uploaded_file):
    if uploaded_file.file_id == st.session_state.get("last_uploaded_file_id"):
        return

    try:
        with st.spinner("Indexing policy…"):
            from src.pipeline import build_hr_assistant_from_upload

            agent, chunk_count = build_hr_assistant_from_upload(
                uploaded_file.getvalue(), uploaded_file.name
            )
    except Exception as error:
        st.error(f"Could not index the document. {error}")
        return

    st.session_state.agent = agent
    st.session_state.active_doc_name = uploaded_file.name
    st.session_state.is_custom_doc = True
    st.session_state.active_chunk_count = chunk_count
    st.session_state.last_uploaded_file_id = uploaded_file.file_id
    reset_chat_history()
    st.success("Policy indexed. The assistant now uses this document.")


def _restore_default_policy():
    reset_document_state()
    reset_chat_history()
    st.session_state.agent = None
    # A new widget key clears the previously selected file.
    st.session_state.policy_uploader_revision = (
        st.session_state.get("policy_uploader_revision", 0) + 1
    )


if __name__ == "__main__":
    render_documents_page()
