from typing_extensions import TypedDict

class State(TypedDict):
    cif: str
    balance: float
    authenticated: bool
    password: str


