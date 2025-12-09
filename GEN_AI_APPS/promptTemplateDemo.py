from langchain_openai import ChatOpenAI
import streamlit as st
from langchain_core.prompts import PromptTemplate

OPENAI_API_KEY =  os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(api_key = OPENAI_API_KEY, model = "gpt-4o")

prompt_template = PromptTemplate(input_variables= ["country", "paras", "language"],
template = """You are a travel expert in traditional cuisines. You provide information 
about a specific dish from a specific country. Avoid giving information of fictional places.
 If the country is fictional or non existent then answer like this- I don't know.
 
 Answer the question : What is the traditional pure Vegeterain cuisine of {country}
 Answer in {paras} short paras in {language}.
 """)

st.title("Traveler Chatbot")
country = st.text_input("Enter the country")
paras = st.number_input("Enter the no of paras", min_value=1, max_value=5)
lang = st.text_input("Enter the language")

if country:
    response = llm.invoke(prompt_template.format(country =country, paras = paras, language= lang))
    st.write(response.content)