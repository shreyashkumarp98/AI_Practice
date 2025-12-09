from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma



OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = OpenAIEmbeddings(api_key = OPENAI_API_KEY)

document = TextLoader("./job_listings.txt").load()
text_spliiter = RecursiveCharacterTextSplitter(chunk_size = 200, chunk_overlap =10)
chunks = text_spliiter.split_documents(document)


db = Chroma.from_documents(chunks, llm)

retreiver = db.as_retriever()

text = input("What role you are looking for? : ")

docs = retreiver.invoke(text)

for doc in docs:
    print(doc.page_content)




