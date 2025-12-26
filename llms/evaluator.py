import os
from pydantic import BaseModel
from langchain_openai import ChatOpenAI

class EvaluatorOutput(BaseModel):
    feedback: str
    success_criteria_met: bool
    user_input_needed: bool

def get_evaluator_llm():
    llm = ChatOpenAI(
        model="gemini-2.5-flash",
        openai_api_key=os.getenv("GOOGLE_API_KEY"),
        openai_api_base="https://generativelanguage.googleapis.com/v1beta/openai/",
        model_kwargs={
            "response_format": {"type": "json_object"}
        }
    )
    return llm.with_structured_output(EvaluatorOutput)
