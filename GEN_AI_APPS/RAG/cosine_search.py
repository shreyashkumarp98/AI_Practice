from langchain_openai import OpenAIEmbeddings
import numpy as np

OPENAI_API_KEY ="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"


llm = OpenAIEmbeddings(api_key = OPENAI_API_KEY)

text1 = input("Enter the Text1: ")
text2 = input("Enter the Text2: ")

response1 = llm.embed_query(text1)
response2 = llm.embed_query(text2)

n1 = np.array(response1)
n2 = np.array(response2)

similarity_score = np.dot(n1, n2) /(np.linalg.norm(n1) * np.linalg.norm(n2))
print(similarity_score *100)