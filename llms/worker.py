import os
from langchain_openai import ChatOpenAI

def get_worker_llm(tools):
    llm = ChatOpenAI(
        model="llama-3.3-70b-versatile",
        openai_api_key=os.getenv("GROQ_API_KEY"),
        openai_api_base="https://api.groq.com/openai/v1"
    )
    return llm.bind_tools(tools)   # 🔴 REQUIRED

