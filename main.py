import os
import sys

LINE = "Sorry I'm late \u2014 my smart fridge took my lunch hostage; I negotiated a peace treaty before it would open the door."
MAX_CHARS = 120


def validate(text):
    if not text or not text.strip():
        raise ValueError("line is blank")
    if text != text.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    for ch in text:
        if ord(ch) < 32 or ord(ch) in (127, 133, 8232, 8233):
            raise ValueError(
                "line contains a control or line-separator character U+%04X" % ord(ch)
            )
    if len(text) > MAX_CHARS:
        raise ValueError("line is over %d characters" % MAX_CHARS)
    return text


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print("refusing to write entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
