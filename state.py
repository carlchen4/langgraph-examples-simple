from typing_extensions import TypedDict
class State(TypedDict):
    cif: str
    fee_amount: float
    approved: bool