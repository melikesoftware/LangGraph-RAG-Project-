from graph.chains.generation import chain
from graph.state import GraphState
from typing import Any,Dict

def generate(state:GraphState)->Dict[str,Any]:
    print("---GENERATE---")
    question=state["question"]
    documents=state["documents"]

    generation=chain.invoke(
        { "context":documents,"question":question}

    )

    return { "question":question, "documents":documents,"generation":generation}