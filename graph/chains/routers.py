
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import Literal



#Kullanıcının sorusunun kendi dokümanlarımızla mı yoksa web aramasıyla mı cevaplanacağına karar veren yapıyı oluşturduk.

#BaseModel:	Veri modelini oluşturur.
#Field	:Alanlara açıklama ekler.
#Literal :İzin verilen değerleri sınırlar.

#Bu model, LLM'in kullanıcı sorusunu iki kaynaktan birine yönlendirmesini istiyor:
#- vectorstore: Önceden yüklediğimiz ve Chroma'da sakladığımız belgeler.
#- websearch: İnternette arama yapmak.
#... önemli: Bu alanın boş bırakılamayacağını, zorunlu olduğunu belirtir.
class RouteQuery(BaseModel):
    """ Route a user query to the most relevant datasource """
    datasource:Literal["vectorstore","websearch"]=Field(
        ...,
        description="Given a user question choose to route it to web search or  a vector store")

#0 demek temperature yaratıcı olsun tam cevabı versin.
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
#ikisi bağlandı böylece
structured_model_router=model.with_structured_output(RouteQuery)


system_prompt= """You are an expert at routing a user question to a vectorstore or web search.
The vectorstore contains documents related to retrieval augmented generation (RAG),embeddings,
vector databases.Use the vectorstore for questions on these topics. For all else, use web-search."""


prompt_template=ChatPromptTemplate.from_messages([("system",system_prompt),("human","{question}")])

chain_routers=  prompt_template | structured_model_router

