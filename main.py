"""Entry for the make.fun contest: Your Fridge Light Saw Everything at 3 A.M."""

import os

SENTENCE = "At 3 a.m. I watched you eat your sister's last lasagna whispering 'she'd want me strong' — by breakfast you'll blame the dog, who has already hired a lawyer."
MAX_CHARS = 160


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "lasagna" not in text:
        raise ValueError("entry must mention the lasagna the fridge light witnessed")
    return text


def main():
    entry = validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
