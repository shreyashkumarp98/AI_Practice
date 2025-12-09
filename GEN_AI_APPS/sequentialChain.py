import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from langchain_community.chat_models import ChatOllama

OPENAI_API_KEY =  os.getenv("OPENAI_API_KEY")
llm=ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY)




title_prompt=PromptTemplate(
    input_variables=["topic"],
    template="""You are an experienced speech writer.
    You need to craft an impactful, viral, thoughtful title for a 
    speech on the following topic: {topic}
    Answer exactly with one title ideally the best one.
"""
)


speech_prompt=PromptTemplate(
    input_variables=["title"],
    template="""You are an experienced speech writer.
    You need to Write a powerful, impactful, thoughtful speechof 300 words
    with a great hook on following title: {title}
"""
)

first_chain=title_prompt | llm | StrOutputParser()| (lambda title: (st.write(title),title[1]))
second_chain=speech_prompt | llm
final_chain=first_chain | second_chain


st.title("Generate Speech at the Best!")
topic=st.text_input("What's on your mind today")

if topic:
    response=final_chain.invoke({"topic":topic})
    st.write(response.content)