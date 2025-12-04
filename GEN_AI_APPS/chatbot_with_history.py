import os
from langchain_openai import ChatOpenAI
import streamlit as st
##MessagesPlaceHolder: Insert all past chat messages (history) automatically
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_community.chat_message_histories import StreamlitChatMessageHistory

from langchain_core.runnables.history import RunnableWithMessageHistory

#OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_KEY ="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"


llm = ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY)

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are an AI Tools Recommender. Suggest Top 5 AI Tools "
               "to improve productivity, save time, and reduce effort. "
               "Provide each tool with a one-liner description."),
    ("human", "{input}")
])

chain = prompt_template | llm

# Chat history
history_for_chain = StreamlitChatMessageHistory()

# Stateful chain with history
chat_with_history = RunnableWithMessageHistory(
    chain,
    lambda session_id: history_for_chain,
    input_messages_key="input",   
    history_messages_key="chat_history"
)

# Streamlit UI
st.title("I can help you use AI for your work")

user_input = st.text_input("Enter the question:")

if user_input:
    response = chat_with_history.invoke(
        {"input": user_input},
        {"configurable": {"session_id": "session123"}}
    )
    st.write(response.content)

# Show history nicely
st.write("### Chat History")
for msg in history_for_chain.messages:
    st.write(f"**{msg.type.capitalize()}:** {msg.content}")
