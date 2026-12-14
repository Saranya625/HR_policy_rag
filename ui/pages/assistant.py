"""Policy assistant chat page."""

import streamlit as st

from ui.components.chat import (
    render_chat_message,
    render_conversation,
    render_stream,
    render_suggested_prompts,
)
from ui.components.layout import icon, page_header
from utils.formatters import safe_html
from utils.session import get_document_info


@st.cache_resource(show_spinner=False)
def _load_default_agent():
    from src.pipeline import build_hr_assistant

    return build_hr_assistant()


def render_assistant_page():
    with st.container(key="assistant_header"):
        heading, source = st.columns([2, 1], gap="small", vertical_alignment="bottom")
        with heading:
            page_header("Assistant", "Ask a question about the active HR policy.")
        with source:
            document_name = safe_html(get_document_info()["name"])
            st.html(
                f"""
                <div class="chat-source">
                    {icon("description")}
                    <div><span>Active policy</span><strong>{document_name}</strong></div>
                </div>
                """
            )

    conversation = st.container(key="assistant_body")
    typed_question = st.chat_input("Ask about your HR policy…", key="policy_question")
    suggested_question = st.session_state.pop("suggested_question", "")
    question = (typed_question or suggested_question).strip()

    with conversation:
        messages = st.session_state.messages
        render_conversation(messages)
        if question:
            _process_query(question)
        elif not messages:
            render_suggested_prompts()


def _process_query(question: str):
    messages = st.session_state.messages
    messages.append({"role": "user", "content": question})
    render_chat_message("user", question)

    with st.chat_message("assistant"):
        response = st.empty()
        response.html('<p class="chat-thinking" role="status">Searching the policy…</p>')

        try:
            from src.pipeline import ask_stream

            if st.session_state.agent is None:
                st.session_state.agent = _load_default_agent()
            answer = render_stream(ask_stream(st.session_state.agent, question), response)
        except Exception as error:
            answer = f"Could not answer this question. {error}"
            failed = True
        else:
            failed = not answer.strip()
            if failed:
                answer = "The assistant returned an empty reply. Try asking again."

        if failed:
            response.error(answer)

    messages.append({"role": "assistant", "content": answer, "error": failed})


if __name__ == "__main__":
    render_assistant_page()
