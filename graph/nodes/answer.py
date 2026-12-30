from graph.chains.answer_grader import chain_answer
from graph.state import GraphState
from typing import Any,Dict


def answer_grader(state:GraphState) ->Dict[str,Any]:
    print("---ANSWER GRADER---")
    question=state["question"]
    generation=state["generation"]

    answer_score=chain_answer.invoke({"question":question,"generation":generation})
    grade=answer_score.answer

    return {"question":question,"generation":generation,"answer":grade}


