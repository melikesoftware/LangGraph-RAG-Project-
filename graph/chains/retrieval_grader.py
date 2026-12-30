from typing import Literal
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel,Field
from langchain_core.prompts import ChatPromptTemplate



#ChromaDB'den gelen dokümanların soruyla alakalı olup olmadığını kontrol eden Chain'i oluşturduk.

model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


class GradeDocuments(BaseModel):
    """Binary score for relevance check on retrieved documents."""

    binary_score:Literal["Yes","No"]=Field(
        ...,
        description="Documents are relevant to the question, 'yes' or 'no'")

structured_model_grader=model.with_structured_output(GradeDocuments)
#burda documents ve quesiton kullanılır.
system_prompt = """You are a grader assessing relevance of a retrieved document to a user question. 
    If the document contains keyword(s) or semantic meaning related to the question, grade it as relevant. 
    Give a binary score 'yes' or 'no' score to indicate whether the document is relevant to the question."""
prompt_template=ChatPromptTemplate.from_messages([("system",system_prompt),("human",""" Retrieved documents:{documents}  User question:
    {question}""")])

chain_grader=prompt_template|structured_model_grader


