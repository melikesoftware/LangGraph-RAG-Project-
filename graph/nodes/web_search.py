from typing import Any,Dict
from graph.state import GraphState
from langchain_tavily import TavilySearch
#Arama sonuçlarını LangChain belge formatına çevirmek için.
from langchain_core.documents import Document


web_search_tool=TavilySearch(max_results=3)

def web_search(state:GraphState)->Dict[str,Any]:
    print("----WEB SEARCH---")

    question=state["question"]
    documents=state["documents"]

    #Bu satır soruyu Tavily'a gönderir ve arama sonuçlarını alır.
    search_results=web_search_tool.invoke({"query":question})


    result="\n".join(search["content"] for search in search_results["results"])

    #Sonuçları Document nesnesine dönüştürüyoruz.
    web_results=Document(page_content=result)

    #Web aramasından gelen sonucu mevcut belge listesine ekler.
    if documents is not None:
        documents.append(web_results)
    #Web arama sonucunu içeren yeni bir liste oluşturur.
    else:
        documents=[web_results]
    return {"documents":documents,"question":question}

   #- Liste doluysa → Sonucu ekler.
   # - Liste boşsa veya None ise → Yeni liste oluşturur.



