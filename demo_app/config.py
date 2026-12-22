"""Settings read from the environment."""

import os

STYLES = ("plain", "loud")


def greeting_style() -> str:
    """The style named by DEMO_GREETING_STYLE, or "plain" when it is not set."""
    style = os.environ.get("DEMO_GREETING_STYLE", "plain")
    if style not in STYLES:
        raise ValueError(f"unknown greeting style: {style!r}")
    return style
