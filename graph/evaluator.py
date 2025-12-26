from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from graph.state import State

def evaluator(state: State, llm) -> State:
    last = state["messages"][-1].content

    messages = [
        SystemMessage(content="You evaluate task completion."),
        HumanMessage(content=f"""
Conversation:
{last}

Success criteria:
{state['success_criteria']}
""")
    ]

    result = llm.invoke(messages)

    return {
        **state,
        "messages": state["messages"] + [
            AIMessage(content=f"Evaluator Feedback: {result.feedback}")
        ],
        "feedback_on_work": result.feedback,
        "success_criteria_met": result.success_criteria_met,
        "user_input_needed": result.user_input_needed
    }
