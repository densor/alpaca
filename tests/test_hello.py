from src.hello import greet


def test_greet_returns_hello_world():
    assert greet() == "Hello, World!"


def test_greet_returns_string():
    assert isinstance(greet(), str)
