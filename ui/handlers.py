from langchain_core.messages import HumanMessage
from utils.thread import make_thread_id
from graph.graph_builder import build_graph

def process_message(message, success_criteria, chatbot, thread_id):
    state = {
        "messages": [HumanMessage(content=message)],
        "success_criteria": success_criteria,
        "feedback_on_work": None,
        "success_criteria_met": False,
        "user_input_needed": False
    }

    result = build_graph.ainvoke(
        state,
        config={"configurable": {"thread_id": thread_id}}
    )

    chatbot.append(("User", message))
    chatbot.append(("Sidekick", result["messages"][-1].content))

    return chatbot


def reset():
    return "", "", [], make_thread_id()
