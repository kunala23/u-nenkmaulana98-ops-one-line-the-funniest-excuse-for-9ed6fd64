import os
from pathlib import Path

EXCUSE = "Sorry I'm late — a goose stole my shoe and only accepted half my sandwich as ransom."


def clean_line(text):
    collapsed = " ".join(text.split())
    return collapsed.strip()


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def main():
    line = validate(clean_line(EXCUSE))
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
