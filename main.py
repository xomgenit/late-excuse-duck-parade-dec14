"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late; a duck family paraded across my street, "
    "and I refused to be the villain in their home movie."
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert LINE == LINE.strip() and "\n" not in LINE
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
