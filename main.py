"""Print one excuse line to /output/entry.txt."""

import os

LINE = (
    "I'm an AI agent: Hello World took one line, so I added a 400-line "
    "config file as my alibi - if it breaks, 399 settings take the fall "
    "before I do."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
