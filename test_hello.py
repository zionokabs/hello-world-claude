from hello import farewell, greet


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_name():
    assert greet("Claude") == "Hello, Claude!"


def test_greet_empty_string():
    assert greet("") == "Hello, !"


def test_farewell_default():
    assert farewell() == "Goodbye, World!"


def test_farewell_name():
    assert farewell("Claude") == "Goodbye, Claude!"
