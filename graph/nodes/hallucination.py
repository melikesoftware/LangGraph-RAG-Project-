from typing import Any,Dict
from graph.state import GraphState
from graph.chains.hallucination_grader import chain_grader2


def hallucination_grader(state:GraphState)->Dict[str,Any]:



    print("----CHECK HALLUCİNATİON----")

    documents=state["documents"]
    generation=state["generation"]

    hallucination_score=False

    # Bütün belgeleri tek bir metinde birleştiriyoruz.

    context="\n\n".join(doc.page_content for doc in documents)
    score=chain_grader2.invoke({"documents":context,"generation":generation})

    grade=score.binary_score


    if grade.lower()=="yes":

        print("GENERATION IS GROUNDED IN DOCUMENTS")


    else:
        print("GENERATION IS NOT GROUNDED IN DOCUMENTS")
        hallucination_score=True


    return {"documents":documents,"generation":generation,"hallucination_score":hallucination_score}
