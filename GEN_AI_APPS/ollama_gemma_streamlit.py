from langchain_community.chat_models import ChatOllama
import streamlit as st

llm = ChatOllama(model = "gemma:2b")


st.title("I am ur ChatBot: Ask me anything")

question = st.text_input("Enter the prompt:")

if question:
    response = llm.invoke(question)
    st.write(response.content)

