from graph.state import GraphState
from graph.chains.routers import chain_routers
from typing import Dict,Any

def route(state:GraphState)->Dict[str,Any]:
    print("---ROUTER---")
    question=state["question"]

    router=chain_routers.invoke({"question":question})
    router_question=router.datasource

    #datasource, Router'ın seçtiği veri kaynağını temsil ediyor.

    return {"question":question,"datasource":router_question}