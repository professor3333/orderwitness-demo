"""Greetings in the configured style."""

from demo_app.config import greeting_style


def greet(name: str) -> str:
    text = f"Hello, {name}."
    if greeting_style() == "loud":
        return text.upper().replace(".", "!")
    return text
