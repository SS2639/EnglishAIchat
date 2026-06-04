import re
from contextlib import contextmanager

import streamlit as st
from dotenv import load_dotenv

from config import (
    AI_ROLES,
    CORRECTION_STRICTNESS_LEVELS,
    DEFAULT_AI_ROLE,
    DEFAULT_CORRECTION_STRICTNESS,
    DEFAULT_RESPONSE_LENGTH,
    DEFAULT_THEME_ID,
    DEFAULT_VOCABULARY_LEVEL,
    RESPONSE_LENGTH_LEVELS,
    THEMES,
    VOCABULARY_LEVELS,
    get_ai_role,
    get_system_prompt,
    get_theme,
)
from openai_client import (
    chat_completion,
    get_api_key,
    get_correction,
    get_translation,
)

load_dotenv()

st.set_page_config(page_title="English AI Chat", page_icon="💬", layout="centered")

st.markdown(
    """
    <style>
    .main .block-container { font-size: 1.125rem; }
    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] li { font-size: 1.2rem; line-height: 1.6; }
    [data-testid="stChatInput"] textarea { font-size: 1.125rem; }
    [class*="st-key-feedback"] [data-testid="stChatMessageAvatarCustom"] {
        background-color: #7dd3fc !important;
    }
    [class*="st-key-feedback"] [data-testid="stIconMaterial"] {
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("English AI Chat")


@contextmanager
def feedback_chat_message(container_key: str = "feedback"):
    with st.container(key=container_key):
        with st.chat_message("assistant", avatar=":material/edit_note:"):
            yield


def render_feedback_block(correction: dict | str, container_key: str = "feedback") -> None:
    with feedback_chat_message(container_key):
        render_correction(correction)


def messages_for_api(messages: list[dict]) -> list[dict]:
    return [{"role": m["role"], "content": m["content"]} for m in messages]


def is_looks_good(suggested: str) -> bool:
    return suggested.strip().lower().rstrip("!.") == "looks good"


def render_correction(correction: dict | str) -> None:
    if isinstance(correction, str):
        st.markdown(format_one_sentence_per_line(correction))
        return

    suggested = correction.get("suggested", "").strip()
    notes = correction.get("notes", "").strip()

    if suggested:
        if not is_looks_good(suggested):
            st.markdown("**Suggested**")
        st.markdown(format_one_sentence_per_line(suggested))
    if notes:
        st.markdown("**Notes**")
        st.markdown(format_one_sentence_per_line(notes))


def format_one_sentence_per_line(text: str) -> str:
    text = text.strip()
    if not text:
        return text
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return "\n\n".join(s.strip() for s in sentences if s.strip())


def init_session_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "initialized" not in st.session_state:
        st.session_state.initialized = False
    if "review_pending" not in st.session_state:
        st.session_state.review_pending = None
    if "translation_state" not in st.session_state:
        st.session_state.translation_state = None
    if "expanded_feedback" not in st.session_state:
        st.session_state.expanded_feedback = set()
    if "selected_theme_id" not in st.session_state:
        st.session_state.selected_theme_id = DEFAULT_THEME_ID
    if "vocabulary_level" not in st.session_state:
        st.session_state.vocabulary_level = DEFAULT_VOCABULARY_LEVEL
    if "correction_strictness" not in st.session_state:
        st.session_state.correction_strictness = DEFAULT_CORRECTION_STRICTNESS
    if "response_length_level" not in st.session_state:
        st.session_state.response_length_level = DEFAULT_RESPONSE_LENGTH
    if "ai_role" not in st.session_state:
        st.session_state.ai_role = DEFAULT_AI_ROLE


def reset_chat_state() -> None:
    st.session_state.messages = []
    st.session_state.initialized = False
    st.session_state.review_pending = None
    st.session_state.translation_state = None
    st.session_state.expanded_feedback = set()


def render_option_slider(
    label: str,
    options: list[dict],
    session_key: str,
    default: str,
) -> str:
    levels = [str(option["level"]) for option in options]
    labels = [str(option["label"]) for option in options]
    current = str(st.session_state[session_key])
    if current not in levels:
        current = default
        st.session_state[session_key] = current

    selected_label = st.select_slider(
        label,
        options=labels,
        value=labels[levels.index(current)],
    )
    selected_level = levels[labels.index(selected_label)]
    st.session_state[session_key] = selected_level
    return selected_level


def render_sidebar_settings() -> None:
    theme_ids = [theme["id"] for theme in THEMES]
    current_index = theme_ids.index(st.session_state.selected_theme_id)

    with st.sidebar:
        st.subheader("Topic")
        selected_id = st.selectbox(
            "Conversation topic",
            options=theme_ids,
            index=current_index,
            format_func=lambda theme_id: get_theme(theme_id)["label_en"],
            label_visibility="collapsed",
        )
        if selected_id != st.session_state.selected_theme_id:
            st.session_state.selected_theme_id = selected_id
            reset_chat_state()
            st.rerun()

        role_ids = [role["level"] for role in AI_ROLES]
        role_index = (
            role_ids.index(st.session_state.ai_role)
            if st.session_state.ai_role in role_ids
            else role_ids.index(DEFAULT_AI_ROLE)
        )
        st.subheader("Role")
        selected_role = st.selectbox(
            "AI role",
            options=role_ids,
            index=role_index,
            format_func=lambda role_id: get_ai_role(role_id)["label"],
            label_visibility="collapsed",
        )
        if selected_role != st.session_state.ai_role:
            st.session_state.ai_role = selected_role

        st.subheader("Settings")
        render_option_slider(
            "Vocabulary level",
            VOCABULARY_LEVELS,
            "vocabulary_level",
            DEFAULT_VOCABULARY_LEVEL,
        )
        render_option_slider(
            "Correction strictness",
            CORRECTION_STRICTNESS_LEVELS,
            "correction_strictness",
            DEFAULT_CORRECTION_STRICTNESS,
        )
        render_option_slider(
            "Response length",
            RESPONSE_LENGTH_LEVELS,
            "response_length_level",
            DEFAULT_RESPONSE_LENGTH,
        )

    theme = get_theme(st.session_state.selected_theme_id)
    st.caption(f"Topic: {theme['theme']} — Chat in English")


def toggle_saved_feedback(index: int) -> None:
    expanded = st.session_state.expanded_feedback
    if index in expanded:
        expanded.discard(index)
    else:
        expanded.add(index)


def clear_translation_state() -> None:
    st.session_state.translation_state = None


def set_translation_target(index: int) -> None:
    st.session_state.translation_state = {
        "message_index": index,
        "ja_text": None,
    }


def get_latest_assistant_index() -> int | None:
    messages = st.session_state.messages
    if not messages or messages[-1]["role"] != "assistant":
        return None
    return len(messages) - 1


def should_show_translate(index: int) -> bool:
    state = st.session_state.translation_state
    return state is not None and state["message_index"] == index


def render_translate_ui(index: int, content: str) -> None:
    if not should_show_translate(index):
        return

    state = st.session_state.translation_state
    if state["ja_text"]:
        st.markdown("**日本語**")
        st.markdown(state["ja_text"])
        return

    if st.button("Translate", key="btn_translate"):
        try:
            with st.spinner("Translating..."):
                state["ja_text"] = get_translation(content)
        except Exception as e:
            st.error(f"Failed to translate: {e}")
            return
        st.rerun(scope="fragment")


def render_user_message(index: int, msg: dict) -> None:
    correction = msg.get("correction")
    is_expanded = index in st.session_state.expanded_feedback
    with st.container(key=f"msg-{index}"):
        col_msg, col_toggle = st.columns([6, 1], vertical_alignment="top")
        with col_msg:
            with st.chat_message("user"):
                st.markdown(format_one_sentence_per_line(msg["content"]))
        if correction:
            with col_toggle:
                if st.button(
                    "📝",
                    key=f"btn_saved_feedback_{index}",
                    help="Show or hide feedback",
                    type="primary" if is_expanded else "secondary",
                ):
                    toggle_saved_feedback(index)
                    st.rerun()
        if correction and is_expanded:
            render_feedback_block(correction, container_key=f"feedback-msg-{index}")


def render_message_at(index: int, msg: dict) -> None:
    if msg["role"] == "user" and msg.get("correction"):
        render_user_message(index, msg)
        return
    with st.container(key=f"msg-{index}"):
        with st.chat_message(msg["role"]):
            st.markdown(format_one_sentence_per_line(msg["content"]))


def render_chat_history() -> None:
    for i, msg in enumerate(st.session_state.messages):
        render_message_at(i, msg)


@st.fragment
def translate_fragment() -> None:
    index = get_latest_assistant_index()
    if index is None:
        return
    msg = st.session_state.messages[index]
    with st.container(key="translate-active"):
        render_translate_ui(index, msg["content"])


def ensure_greeting() -> None:
    if not st.session_state.initialized:
        greeting = get_theme(st.session_state.selected_theme_id)["greeting"]
        st.session_state.messages.append(
            {"role": "assistant", "content": greeting}
        )
        st.session_state.initialized = True
        set_translation_target(0)


def render_rewrite_editor(pending: dict) -> None:
    render_feedback_block(pending["correction"], container_key="feedback-review-edit")

    st.markdown("**Edit your message**")
    edited = st.text_area(
        "Edit your message",
        value=pending["user_text"],
        height=120,
        label_visibility="collapsed",
        key="rewrite_text",
    )

    col_cancel, col_resubmit = st.columns(2)
    with col_cancel:
        if st.button("Cancel", use_container_width=True, key="btn_cancel_edit"):
            pending["editing"] = False
            st.rerun(scope="fragment")
    with col_resubmit:
        if st.button("Check again", use_container_width=True, key="btn_resubmit"):
            if not edited.strip():
                st.warning("Please enter your message in English.")
            else:
                submit_rewrite(edited.strip())


def submit_rewrite(edited_text: str) -> None:
    with st.spinner("Checking your English..."):
        try:
            correction = get_correction(
                edited_text,
                st.session_state.selected_theme_id,
                st.session_state.correction_strictness,
            )
        except Exception as e:
            st.error(f"Failed to get feedback: {e}")
            return

    st.session_state.review_pending = {
        "user_text": edited_text,
        "correction": correction,
        "editing": False,
    }
    st.rerun(scope="fragment")


def render_review_pending() -> None:
    pending = st.session_state.review_pending
    if not pending:
        return

    if pending.get("editing"):
        render_rewrite_editor(pending)
        st.caption("Edit your message, then press Check again or Cancel to go back.")
        return

    with st.chat_message("user"):
        st.markdown(format_one_sentence_per_line(pending["user_text"]))

    render_feedback_block(pending["correction"], container_key="feedback-review")

    col_rewrite, col_continue = st.columns(2)
    with col_rewrite:
        if st.button("Rewrite", use_container_width=True, key="btn_rewrite"):
            pending["editing"] = True
            st.rerun(scope="fragment")
    with col_continue:
        if st.button("Continue", use_container_width=True, key="btn_continue"):
            continue_conversation(pending["user_text"], pending["correction"])
    st.caption("Review the feedback, then choose Rewrite or Continue.")


@st.fragment
def review_fragment() -> None:
    render_review_pending()


def continue_conversation(user_text: str, correction: dict[str, str]) -> None:
    clear_translation_state()
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_text,
            "correction": correction,
        }
    )
    st.session_state.review_pending = None

    api_messages = [
        {
            "role": "system",
            "content": get_system_prompt(
                st.session_state.selected_theme_id,
                st.session_state.vocabulary_level,
                st.session_state.response_length_level,
                st.session_state.ai_role,
            ),
        },
        *messages_for_api(st.session_state.messages),
    ]

    try:
        with st.spinner("Thinking..."):
            reply = chat_completion(api_messages)
    except Exception as e:
        st.session_state.messages.pop()
        st.error(f"Failed to get a response: {e}")
        st.rerun(scope="fragment")
        return

    st.session_state.messages.append({"role": "assistant", "content": reply})
    set_translation_target(len(st.session_state.messages) - 1)
    st.rerun()


def check_api_key() -> bool:
    if get_api_key():
        return True
    st.error(
        "OPENAI_API_KEY is not set. "
        "Locally: copy `.env.example` to `.env`. "
        "On Streamlit Cloud: add OPENAI_API_KEY in App settings → Secrets."
    )
    st.stop()
    return False


def handle_new_input(prompt: str) -> None:
    clear_translation_state()
    with st.spinner("Checking your English..."):
        try:
            correction = get_correction(
                prompt,
                st.session_state.selected_theme_id,
                st.session_state.correction_strictness,
            )
        except Exception as e:
            st.error(f"Failed to get feedback: {e}")
            return

    st.session_state.review_pending = {
        "user_text": prompt,
        "correction": correction,
        "editing": False,
    }


init_session_state()
check_api_key()
render_sidebar_settings()
ensure_greeting()

render_chat_history()
translate_fragment()

if st.session_state.review_pending is None:
    if prompt := st.chat_input("Type your message in English..."):
        handle_new_input(prompt)

review_fragment()
