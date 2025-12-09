from langchain_openai import ChatOpenAI




llm = ChatOpenAI(api_key = OPENAI_API_KEY, model = "gpt-4o")

question = input("Enter your question:")
response = llm.invoke(question)

print(response.content)