"""Write one deterministic excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: I don't feel time, I predict the next token "
    "\u2014 and it kept predicting 'five more minutes.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
