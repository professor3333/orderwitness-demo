"""python -m demo_app.cli NAME prints a greeting in the configured style."""

import sys

from demo_app.greet import greet


def main(argv: "list[str] | None" = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: python -m demo_app.cli NAME", file=sys.stderr)
        return 2
    print(greet(args[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
