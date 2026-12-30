from typing import Any,Dict
from graph.state import GraphState
from graph.chains.retrieval_grader import chain_grader

def grade_documents(state:GraphState)->Dict[str,Any]:
    """
    Determine whether the retrieved documents are relevant to the question
    If any documents are not relevant to the question,we will set a flag to run web search

    Args:
        state[dict]:State içerisinde:
           - question: Kullanıcının sorusu.
           - documents: Retriever tarafından getirilen belgeler bulunacak.

    Returns:
          Burada yalnızca alakalı belgeleri geri döndürüyoruz.


    """
    print("----CHECK DOCUMENT RELEVANT QUESTIONS ")

    question=state["question"]
    documents=state["documents"]

    web_search=False

    filtered_docs=[]

    for d in documents:
        score=chain_grader.invoke({"question":question,"documents":d.page_content})

        grade=score.binary_score

        #Model her belge için: - Yes: Soru ile ilgili. - No: Soru ile ilgisiz.

        if grade.lower()=="yes":
            print("---GRADE RELEVANT DOCUMENTS")
            filtered_docs.append(d)
        else:
            print("---GRADE NOT RELEVANT DOCUMENTS")

   #len(filtered_docs) bize ilgili belge sayısını verir.
   #en az bir ilgili belge varsa internet araması yapmıyoruz.
    if len(filtered_docs)==0:
        web_search=True
    else:
        web_search=False
    return {"question":question,"documents":filtered_docs,"web_search":web_search}


