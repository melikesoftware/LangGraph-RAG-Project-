from ingestion import retriever
from graph.state import GraphState
from typing import Any,Dict


#ChromaDB'den ilgili dokümanları getirme aşaması.
def retrieve(state:GraphState)-> Dict[str,Any]:
    print("---RETRİEVE---")
    question=state["question"]
    documents=retriever.invoke(
        question
    )
    return {"question":question,"documents":documents}

