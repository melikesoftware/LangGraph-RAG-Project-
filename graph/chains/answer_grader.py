from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import Literal
from pydantic import BaseModel, Field


#Üretilen cevabın kullanıcının sorusunu gerçekten cevaplayıp cevaplamadığını kontrol eden Chain'i oluşturduk.
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


class Answer(BaseModel):
    answer: Literal["Yes", "No"] = Field(
        ...,
        description="Answer in grounded in the facts,'yes' or 'no'"
    )


structured_model_answer = model.with_structured_output(Answer)

system_prompt = """You are a grader assessing whether an answer addresses / resolves a question
 Give a binary score 'yes' or 'no'. Yes' means that the answer resolves the question."""

prompt_template = ChatPromptTemplate(
    [("system", system_prompt), ("human",""" User question: {question}  LLM generation: {generation}""")]
)

chain_answer = prompt_template | structured_model_answer

