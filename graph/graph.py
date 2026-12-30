

from graph.nodes import (generate,answer_grader,grade_documents,
                         hallucination_grader,retrieve,web_search,route)


from graph.state import GraphState
from langgraph.graph import END,StateGraph,START
from dotenv import load_dotenv

load_dotenv()

#karar aşaması vector store mu web mi
def decide_to_route(state:GraphState):
    datasource=state["datasource"]
    if datasource =="vectorstore":
        return "retrieve"
    elif datasource =="websearch":
        return "web_search"

def decide_to_grade(state:GraphState):
    web_search=state["web_search"]
    if web_search:
        return "web_search"
    else:
        return "generate"

def decide_to_hallucination(state:GraphState):
    hallucination_score=state["hallucination_score"]
    if hallucination_score:
        return "generate"
    else:
        return "answer_grader"

def decide_to_answer(state:GraphState):
    answer=state["answer"]
    if answer.lower()=="yes":
        return "end"
    else:
        return "web_search"

#worflowu oluşturduğumuz sınıf
workflow=StateGraph(GraphState)


workflow.add_node("generate",generate)
workflow.add_node("answer_grader",answer_grader)

workflow.add_node("grade_documents",grade_documents)
workflow.add_node("hallucination",hallucination_grader)
workflow.add_node("retrieve",retrieve)
workflow.add_node("web_search",web_search)
workflow.add_node("route",route)


workflow.add_edge(START,"route")
workflow.add_conditional_edges("route",decide_to_route,{
    "retrieve":"retrieve","web_search":"web_search"
})
workflow.add_edge("retrieve","grade_documents")
workflow.add_conditional_edges("grade_documents",decide_to_grade,{
    "generate":"generate","web_search":"web_search"
})
workflow.add_edge("web_search","generate")
workflow.add_edge("generate","hallucination")

workflow.add_conditional_edges("hallucination",decide_to_hallucination,{
    "generate":"generate","answer_grader":"answer_grader"
})

workflow.add_conditional_edges("answer_grader",decide_to_answer,
                               {"end":END,"web_search":"web_search"}
                               )

#graph oluşturup çiz ve png kaydet
app=workflow.compile()
app.get_graph().draw_mermaid_png(output_file_path="graph.png")
