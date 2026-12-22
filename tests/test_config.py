from demo_app.config import greeting_style


def test_the_default_style_is_plain():
    assert greeting_style() == "plain"
