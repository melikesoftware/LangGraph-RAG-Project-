
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


#Amacımız: Dokümanları internetten çektik, parçalara böldük,
# Gemini Embedding ile vektörlere dönüştürdük ve ChromaDB'ye kaydettik.

load_dotenv()
urls = [
    "https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/",
    "https://cloud.google.com/blog/topics/developers-practitioners/meet-ais-multitool-vector-embeddings",
    "https://docs.pinecone.io/guides/get-started/overview"
]

embeddings=GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")


loader=WebBaseLoader(web_paths=(urls))
docs=loader.load()
#from_tiktoken_encoder:tokenlerı saymak için büyük projelerde
text_splitter=RecursiveCharacterTextSplitter.from_tiktoken_encoder(chunk_size=600,chunk_overlap=100)
splits=text_splitter.split_documents(docs)


#collection_name="rag-chroma" :Bu, Chroma içerisindeki koleksiyonun adı.
#persist_directory="./.chroma" :Bu ise verilerin bilgisayarında hangi klasörde saklanacağını belirtir.
vector_store=Chroma.from_documents(documents=splits,collection_name="rag_chroma",embedding=embeddings,persist_directory="./chroma")
retriever=vector_store.as_retriever()