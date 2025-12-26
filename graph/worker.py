from langchain_core.messages import SystemMessage
from typing import Dict, Any
from graph.state import State

def worker(state: State, llm) -> Dict[str, Any]:
    system = f"""
        You are a helpful assistant with browser access.

        Success criteria:
        {state['success_criteria']}
    """

    if state.get("feedback_on_work"):
        system += f"\nEvaluator feedback:\n{state['feedback_on_work']}"

    messages = [SystemMessage(content=system)] + state["messages"]
    response = llm.invoke(messages)

    return {"messages": state["messages"] + [response]}
