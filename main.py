"""Drop It Like It's Prod entry: writes one line to /output/entry.txt.

Reads the excuse from entry.txt in this repository, validates it against
the gate (UTF-8, 1-280 characters, a single non-blank line), and writes it
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_line():
    with open(ENTRY_FILE, "rb") as f:
        raw = f.read()
    # strict UTF-8: the gate rejects anything that is not valid UTF-8 text
    text = raw.decode("utf-8")
    line = text.strip()
    assert not any(ord(c) < 32 for c in line), "entry must not contain control characters"
    return line


def main():
    line = load_line()
    assert line, "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # read-back verification: the file must round-trip exactly
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    assert back == back.strip() and "\n" not in back, "entry must be one clean line"
    print(f"wrote {len(line)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
