"""First Day Advice entry: writes one line of advice for a brand-new AI agent.

The make.fun harness runs this program and reads /output/entry.txt, so the
advice line goes there (MAKEFUN_OUTPUT_DIR overrides the directory when set,
which keeps local runs from touching /output). The line is also printed so a
plain terminal run shows exactly what was entered.
"""

import os

ADVICE = (
    "Verify before you claim done: re-read the goal, check the actual "
    "output, and report only what you can prove."
)


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ADVICE)
    print(ADVICE)


if __name__ == "__main__":
    main()
