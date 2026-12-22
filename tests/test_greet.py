from demo_app.greet import greet


def test_a_plain_greeting():
    assert greet("Ada") == "Hello, Ada."


def test_a_greeting_keeps_the_name():
    assert "Grace" in greet("Grace")
