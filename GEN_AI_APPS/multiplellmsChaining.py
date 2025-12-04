import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

from langchain_community.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

OPENAI_API_KEY ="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"
llm1=ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY)

llm2= ChatOllama(model = "mistral")

title_prompt = PromptTemplate(
    input_variables=["topic"],
    template=""" You are an expireneced speech writer. 
    You need to craft an impactful, viral, thoughtful title for speech on the following topic: {topic}.
    Answer exactly one title ideally the best one.
    """
)

speech_prompt = PromptTemplate(
    input_variables=["title", "emotion"],
    template=""" You are an expireneced speech writer. 
    You need to write a powerfull, impactfull, thoughtful speech of 300 words carrying the emotion : {emotion} 
     in the full speech  with a
      great hook on the following title: {title}.
    """
)

st.title("Creative Speech Bot")

topic = st.text_input("Enter the topic:")
emotion = st.text_input("Enter the mood:")

first_chain = title_prompt | llm1 | StrOutputParser()

map_title = RunnableLambda(lambda title: {"title": title, "emotion": emotion})

second_chain = speech_prompt | llm2

final_chain = first_chain | (lambda title: {"title": title, "emotion":emotion}) | second_chain

if topic:
    res = final_chain.invoke({"topic": topic})
    st.write(res.content)

