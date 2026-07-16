import os

import requests
import streamlit as st

from openrouter import ask_openrouter


def get_api_key():
    try:
        return st.secrets["OPENROUTER_API_KEY"]
    except Exception:
        return os.getenv("OPENROUTER_API_KEY") or ""


st.set_page_config(page_title="OpenRouter AI Chatbot", page_icon="🤖")

st.title("🤖 OpenRouter AI чатбот")


with st.sidebar:
    st.header("Параметри")

    model = st.selectbox(
        "Модель",
        [
            "openai/gpt-oss-20b:free"
        ]
    )

    temperature = st.slider("Температура", min_value=0.0, max_value=1.5, value=0.7, step=0.1, )

    assistant_mode = st.selectbox( "Режим асистента", ["Python tutor", "Code reviewer", "Study assistant", ],)

    prompts = {
        "Python tutor":
            "Ти викладач Python. Пояснюй Python простими словами та додавай короткі приклади.",

        "Code reviewer":
            "Ти досвідчений Code Reviewer. Перевіряй код, знаходь помилки та давай 2–4 конкретні поради щодо покращення.",

        "Study assistant":
            "Ти помічник у навчанні. Допомагай складати план навчання, пояснюй теми та допомагай повторювати матеріал.",
    }

    system_prompt = prompts[assistant_mode]

if "messages" not in st.session_state: st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_message = st.chat_input("Напишіть повідомлення...")

if user_message:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message,
        }
    )

    with st.chat_message("user"): st.markdown(user_message)

    with st.chat_message("assistant"):
        try:
            api_messages = [
                {
                    "role": "system",
                    "content": system_prompt,
                }
            ]

            api_messages.extend(st.session_state.messages)

            with st.spinner("Асистент думає..."):
                answer = ask_openrouter(
                    get_api_key(),
                    api_messages,
                    model,
                    temperature,
                )

        except requests.HTTPError as error:
            st.error(f"HTTP-помилка OpenRouter API:\n{error}")
            st.stop()

        except Exception as error:
            st.error(f"Помилка:\n{error}")
            st.stop()

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )

history = "# Історія діалогу\n\n"
history += f"**Режим асистента:** {assistant_mode}\n\n"
history += f"**Модель:** {model}\n\n"

role_name = {
    "user": "Користувач",
    "assistant": "Асистент",
}

for msg in st.session_state.messages:
    history += f"## {role_name.get(msg['role'], msg['role'])}\n"
    history += f"{msg['content']}\n\n"

if st.session_state.messages:
    st.sidebar.download_button(
        label="📥 Завантажити історію",
        data=history,
        file_name="chat_history.md",
        mime="text/markdown",
    )