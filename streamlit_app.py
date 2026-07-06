
import streamlit as st
from chatbot import ask_llm

st.title("Smart FAQ Chatbot")
st.write("Ask any question – I'll use the syllabus when possible, otherwise my general knowledge.")

question = st.text_input("Enter your question")

if st.button("Ask"):
    if question:
        answer = ask_llm(question)
        st.write(answer)