from typing import Literal
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel,Field



# Gemini ile üretilen cevabın kaynak dokümanlarla desteklenip desteklenmediğini kontrol eden Chain'i oluşturduk.


model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

class HallucinationGrader(BaseModel):
    """Binary score for hallucination present in generated answer."""
    binary_score:Literal["Yes","No"]=Field(
        ...,
        description="Answer in grounded in the facts,'yes' or 'no'"
    )

structured_model_grader2=model.with_structured_output(HallucinationGrader)
#burda documents ve generation kullanılır.

system_prompt= """ You are a grader assessing whether an LLM generation is grounded in / supported by a set of retrieved facts. 
Give a binary score 'yes' or 'no'. 'Yes' means that the answer is grounded in / supported by the set of facts."""

prompt_template=ChatPromptTemplate.from_messages([("system", system_prompt),("human",""" Retrieved documents:{documents}  LLM generation:{generation}""" )])

chain_grader2=prompt_template|structured_model_grader2

