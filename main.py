import os
from pathlib import Path

line = "Sorry, the neighbour reheated fish on my frequency, so for three minutes I was a microwave with a password."


def write_entry() -> None:
    assert 1 <= len(line) <= 200
    output_path = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
