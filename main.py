"""A tiny witness statement from the coldest seat in the kitchen.

The fridge light keeps its testimony to a single line, checks that
line for stray breaks and invisible characters, and leaves a copy
where the contest runner expects to find it.
"""

from pathlib import Path

SENTENCE = "At 3 a.m. I watched you eat your sister's last lasagna whispering 'she'd want me strong' — by breakfast you'll blame the dog, who has already hired a lawyer."
MAX_CHARS = 160


def inspect_testimony(text):
    """Refuse anything that would muddy a one-line confession."""
    if not text.strip():
        raise ValueError("the fridge saw nothing worth reporting")
    if "\n" in text or "\r" in text:
        raise ValueError("testimony must stay on one line")
    if "\t" in text:
        raise ValueError("tabs have no place in this kitchen")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("invisible control characters are not evidence")
    if len(text) > MAX_CHARS:
        raise ValueError(f"testimony runs {len(text)} chars, over the {MAX_CHARS} limit")
    if "lasagna" not in text.lower():
        raise ValueError("no lasagna, no crime -- the dish must be named")


def where_it_lands():
    shelf = Path("/output")
    return shelf / "entry.txt" if shelf.is_dir() else Path("entry.txt")


def main():
    inspect_testimony(SENTENCE)
    where_it_lands().write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
