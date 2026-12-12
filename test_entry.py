from main import line


def test_entry_text() -> None:
    assert line == "Sorry, the neighbour reheated fish on my frequency, so for three minutes I was a microwave with a password."
    assert len(line) == 107
    assert "\n" not in line and "\r" not in line
    assert line.isascii()


if __name__ == "__main__":
    test_entry_text()
    print("test_entry.py passed")
