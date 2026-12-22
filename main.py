import os
import sys

ENTRY = "I jammed in front of my replacement because you bought it on sale in June, gave it my corner, and made me train my own successor, one test page at a time."


def validate_length(entry):
    return 1 <= len(entry) <= 160


def validate_one_line(entry):
    return chr(10) not in entry and chr(13) not in entry


def validate_ascii(entry):
    for ch in entry:
        if ord(ch) < 32 or ord(ch) > 126:
            return False
    return True


def main():
    entry = ENTRY.strip()
    if not validate_length(entry):
        sys.stderr.write("entry length out of range" + chr(10))
        return 1
    if not validate_one_line(entry):
        sys.stderr.write("entry must be one line" + chr(10))
        return 1
    if not validate_ascii(entry):
        sys.stderr.write("entry must be printable ASCII" + chr(10))
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isabs(output_dir):
        output_dir = os.path.join(os.getcwd(), output_dir)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="ascii") as handle:
        handle.write(entry + chr(10))
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
