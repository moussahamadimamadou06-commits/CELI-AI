import streamlit as st
import requests

st.set_page_config(
    page_title="CELI AI",
    page_icon="🤖",
    layout="wide"
)

st.title("CELI AI")
st.caption("Votre assistant intelligent")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Nouvelle discussion"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Posez votre question à CELI AI...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            messages = [
                {
                    "role": "system",
                    "content": "Tu es CELI AI. Réponds en français."
                }
            ] + st.session_state.messages

            response = requests.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": "llama3.2",
                    "messages": messages,
                    "stream": False
                },
                timeout=180
            )

            response.raise_for_status()
            reponse = response.json()["message"]["content"]

            st.markdown(reponse)

            st.session_state.messages.append({
                "role": "assistant",
                "content": reponse
            })

        except requests.exceptions.RequestException:
            st.error("Impossible de contacter Ollama.")