from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from graph.state import State
from graph.worker import worker
from graph.evaluator import evaluator
from graph.router import worker_router, eval_router

def build_graph(llm, evaluator_llm, tools, memory):
    g = StateGraph(State)

    g.add_node("worker", lambda s: worker(s, llm))
    g.add_node("tools", ToolNode(tools))
    g.add_node("evaluator", lambda s: evaluator(s, evaluator_llm))

    g.add_edge(START, "worker")
    g.add_conditional_edges("worker", worker_router, {
        "tools": "tools",
        "evaluator": "evaluator"
    })
    g.add_edge("tools", "worker")
    g.add_conditional_edges("evaluator", eval_router, {
        "worker": "worker",
        "END": END
    })

    return g.compile(checkpointer=memory)
