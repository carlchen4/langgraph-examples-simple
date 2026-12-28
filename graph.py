from langgraph.graph import StateGraph, START, END
from state import State
from mock_api import authenticate_user, get_balance, get_account

def authenticate(state: State) -> State:
    """Authenticate the user based on their CIF and password."""    
    state["authenticated"] = authenticate_user(state["cif"], state["password"])
    return {"authenticated": state["authenticated"]}

def fetch_account(state: State) -> State:
    """Fetch the user's account information if authenticated."""
    if state["authenticated"]:
        account = get_account(state["cif"])
        state["balance"] = account["balance"]
    else:
        state["balance"] = None
    return {"balance": state["balance"]}

def fetch_balance(state: State) -> State:
    """Fetch the user's balance if authenticated."""
    state["balance"] = get_balance(get_account(state["cif"])) if state["authenticated"] else None
    return {"balance": state["balance"]}

builder = StateGraph(State)
builder.add_node("authenticate", authenticate)
builder.add_node("fetch_balance", fetch_balance)
builder.add_node("fetch_account", fetch_account)
builder.add_edge(START, "authenticate")
builder.add_edge("authenticate", "fetch_account")
builder.add_edge("fetch_account", "fetch_balance")

graph = builder.compile()
if __name__ == "__main__":
    result = graph.invoke({"cif": "123456", "password": "password123"})
    print(result)
