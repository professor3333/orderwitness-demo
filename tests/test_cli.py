from demo_app.cli import main


def test_the_cli_prints_a_greeting(capsys):
    assert main(["Ada"]) == 0
    assert capsys.readouterr().out == "Hello, Ada.\n"


def test_the_cli_honours_the_loud_style(capsys, monkeypatch):
    monkeypatch.setenv("DEMO_GREETING_STYLE", "loud")
    assert main(["Ada"]) == 0
    assert capsys.readouterr().out == "HELLO, ADA!\n"


def test_the_cli_needs_a_name(capsys):
    assert main([]) == 2
