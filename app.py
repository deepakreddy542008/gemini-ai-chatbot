
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Gemini AI Chatbot")
st.write("Ask me anything!")

# API key
api_key = st.sidebar.text_input(
    "Enter your Gemini API Key",
    type="password"
)

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
prompt = st.chat_input("Type your message here...")

if prompt:
    if not api_key:
        st.warning("Please enter your Gemini API Key.")
    else:
        # Add user message
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        client = None

        try:
            with st.spinner("Gemini is thinking..."):

                # Create a fresh client for this request
                client = genai.Client(api_key=api_key)

                # Prepare conversation history
                history = []

                for msg in st.session_state.messages:
                    history.append({
                        "role": (
                            "user"
                            if msg["role"] == "user"
                            else "model"
                        ),
                        "parts": [
                            {"text": msg["content"]}
                        ]
                    })

                # Generate response
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=history
                )

                answer = response.text

                if not answer:
                    answer = "No response received."

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()

        except Exception as e:
            st.error(f"Gemini Error: {e}")

        finally:
            if client is not None:
                client.close()
