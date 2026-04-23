from langgraph.graph import StateGraph, END
from agent.tools import check_billing, refund
from agent.llm import chat


# 🔹 Decide intent
def decide(state):
    prompt = f"""
Classify user query into one word:
billing, refund, general

User: {state['input']}
Answer:
"""

    decision = chat(prompt).lower()

    if "bill" in decision:
        intent = "billing"
    elif "refund" in decision:
        intent = "refund"
    else:
        intent = "general"

    return {
        "intent": intent,
        "input": state["input"],
        "user_id": state["user_id"]
    }


# 🔹 Router
def router(state):
    return state["intent"]


# 🔹 Nodes
def billing_node(state):
    result = check_billing.invoke({"user_id": str(state["user_id"])})
    return {"output": result}


def refund_node(state):
    result = refund.invoke({"user_id": str(state["user_id"])})
    return {"output": result}


def general_node(state):
    response = chat(state["input"])
    return {"output": response}


# 🔹 Build Graph
def build_graph():
    builder = StateGraph(dict)

    builder.add_node("decide", decide)
    builder.add_node("billing", billing_node)
    builder.add_node("refund", refund_node)
    builder.add_node("general", general_node)

    builder.set_entry_point("decide")

    builder.add_conditional_edges(
        "decide",
        router,
        {
            "billing": "billing",
            "refund": "refund",
            "general": "general"
        }
    )

    builder.add_edge("billing", END)
    builder.add_edge("refund", END)
    builder.add_edge("general", END)

    return builder.compile()