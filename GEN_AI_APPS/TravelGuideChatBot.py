from langchain_openai import ChatOpenAI
import streamlit as st
from langchain_core.prompts import PromptTemplate

OPENAI_API_KEY = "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"

llm = ChatOpenAI(api_key = OPENAI_API_KEY, model = "gpt-4o")

prompt_template = PromptTemplate(input_variables= ["city", "language", "month", "budget"],
template = """You are a travel expert in tour guide for tourist attractions, local cuisines and local phrases to communicate with locals. You provide information 
about city attractions, local cusines and local phrases. Avoid giving information of fictional places.
 If the city is fictional or non existent then answer like this- I don't know.
 
 Answer the question : What is the must visit  of attractions and best local cuisines to 
 try for the city {city}, in the month of {month}. 
 Give the local useful phrases to communicate in the local {language}.
 Give some tips or plan  trip to complete it in the budget of Rupees {budget}. Give some estimate plan to complete the trip in the budget.
 Answer in maximum 6 short paras in English. You can take less paras also to complete the answer.
 """)

st.title("Traveler Chatbot")
city = st.text_input("Enter the City")
month = st.text_input("Enter the Month of visit")
money = st.number_input("Enter the Budget", min_value=1000, max_value=3000000)
lang = st.text_input("Enter the language")

if city:
    response = llm.invoke(prompt_template.format(city =city, month =month,budget = money, language= lang))
    st.write(response.content)