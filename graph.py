import mock_api
from langgraph.graph import StateGraph, START, END
from state import State
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver


def get_fee(state: State):
    fee_amount = mock_api.get_fee(state.get("cif"))
    if isinstance(fee_amount, ValueError):
        raise fee_amount

    return {"fee_amount": fee_amount}

def route(state):
    if state["fee_amount"] > 50:
        return "manual_review"
    else:
        return "auto_approve"

def manual_review(state):
    approval = interrupt({
        "message": "Manual review required for fee approval.",
        "cif": state.get("cif"),
        "fee_amount": state["fee_amount"],
    })
    if not isinstance(approval, bool):
        raise ValueError("Approval must be True or False")
    return {"approved": approval}

def auto_approve(state):
    return {"approved": True}

builder = StateGraph(State)
builder.add_node("get_fee", get_fee)
builder.add_node("manual_review", manual_review)
builder.add_node("auto_approve", auto_approve)

builder.add_edge(START, "get_fee")
builder.add_conditional_edges("get_fee", route, {
    "manual_review": "manual_review",
    "auto_approve": "auto_approve"
})
builder.add_edge("manual_review", END)
builder.add_edge("auto_approve", END)

graph = builder.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    from uuid import uuid4

    config = {"configurable": {"thread_id": str(uuid4())}}
    result = graph.invoke({"cif": "123456789"}, config=config)

    if result.get("__interrupt__"):
        print(result["__interrupt__"][0].value)
        answer = input("Approve fee? (y/n): ").strip().lower()
        while answer not in ("y", "n"):
            answer = input("Please enter y or n: ").strip().lower()
        result = graph.invoke(Command(resume=answer == "y"), config=config)

    print(result)
