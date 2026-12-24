
import streamlit as st
from google import genai

st.title("My Gemini AI Chatbot")

api_key = st.secrets.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.chat_message("user").write(prompt)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    st.chat_message("assistant").write(response.text)
