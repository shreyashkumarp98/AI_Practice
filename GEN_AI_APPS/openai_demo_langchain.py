from langchain_openai import ChatOpenAI


OPENAI_API_KEY =  os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(api_key = OPENAI_API_KEY, model = "gpt-4o")

question = input("Enter your question:")
response = llm.invoke(question)

print(response.content)