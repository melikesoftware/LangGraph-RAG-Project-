from typing import TypedDict,List

class GraphState(TypedDict):
    """
    Represents a state of a graph
    Attributes:
        question:question
        generation:generation
        web search: whether to add seacrh or not
        documents:list of documents
    """


    question:str
    generation:str
    web_search:bool
    documents:List[str]
    hallucination_score:bool
    answer:str
    datasource:str
