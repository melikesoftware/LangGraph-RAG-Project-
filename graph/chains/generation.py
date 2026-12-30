
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()
#Kullanıcının sorusunu ve bulunan dokümanları Gemini'ye göndererek cevap üreten Chain'i oluşturduk.
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
prompt=ChatPromptTemplate.from_template("""You are an assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. Use three sentences maximum and keep the answer concise.
Question: {question}
Context: {context}
Answer:""")

parser=StrOutputParser()
chain=prompt|model|parser
