import pytest

from graph import graph


@pytest.mark.parametrize(
    "cif,password,balance",
    [
        ("123456", "password123", 1000.0),
        ("654321", "securepass", 2500.0),
        ("111222", "alicepass", 500.0),
        ("333444", "bobsecure", 750.0),
    ],
)
def test_authenticated_balance(cif, password, balance):
    result = graph.invoke({"cif": cif, "password": password})

    assert result["authenticated"] is True
    assert result["balance"] == balance


@pytest.mark.parametrize(
    "cif,password",
    [
        ("123456", "wrong"),
        ("999999", "password123"),
        ("999999", None),
    ],
)
def test_failed_authentication(cif, password):
    result = graph.invoke({"cif": cif, "password": password})

    assert result["authenticated"] is False
    assert result["balance"] is None


def test_node_order():
    events = list(graph.stream(
        {"cif": "123456", "password": "password123"},
        stream_mode="updates",
    ))

    assert [name for event in events for name in event] == [
        "authenticate",
        "fetch_account",
        "fetch_balance",
    ]
