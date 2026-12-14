"""Assistant prompts and chat message rendering."""

from collections.abc import Iterable

import streamlit as st

from ui.components.layout import icon
from utils.session import set_session_value


PROMPTS = (
    ("leave", "calendar_today", "How many paid annual leave days do I get?"),
    ("remote", "home_work", "What is the work-from-home policy?"),
    ("notice", "schedule", "What notice do I need to give if I resign?"),
    ("expenses", "receipt_long", "Which expenses can I claim back?"),
)


def render_suggested_prompts():
    with st.container(key="assistant_starters"):
        st.html(
            f"""
            <div class="chat-welcome">
                {icon("forum", tile=True)}
                <h2>What would you like to know?</h2>
                <p>Choose a question below or write your own.</p>
            </div>
            """
        )
        for start in range(0, len(PROMPTS), 2):
            columns = st.columns(2, gap="small")
            for column, (topic, symbol, question) in zip(columns, PROMPTS[start:start + 2]):
                column.button(
                    question,
                    key=f"prompt_{topic}",
                    width="stretch",
                    icon=f":material/{symbol}:",
                    on_click=set_session_value,
                    args=("suggested_question", question),
                )


def render_chat_message(role: str, content: str, error: bool = False):
    with st.chat_message(role):
        if error:
            st.error(content)
        else:
            st.markdown(content)


def render_conversation(messages: list[dict]):
    for message in messages:
        render_chat_message(message["role"], message["content"], message.get("error", False))


def render_stream(stream: Iterable[str], response) -> str:
    answer = ""
    for chunk in stream:
        answer += chunk
        response.markdown(answer)
    return answer
