"""One-line product review of being human."""

import os

ENTRY = (
    "206 bones, an appendix with no uninstall button, and a brain "
    "still rehearsing comebacks in the shower \u2014 3 stars."
)

MAX_CHARS = 180
MAX_WORDS = 25


def word_count(text):
    return len(text.split())


def has_star_rating(text):
    tail = text.rsplit("\u2014", 1)[-1].strip()
    parts = tail.rstrip(".").split()
    return (
        len(parts) == 2
        and parts[0].isdigit()
        and 1 <= int(parts[0]) <= 5
        and parts[1] in ("star", "stars")
    )


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 180 characters")
    if word_count(text) > MAX_WORDS:
        raise ValueError("entry exceeds 25 words")
    if not has_star_rating(text):
        raise ValueError("entry must close with a star rating")
    return text


def write_best_effort(path, text):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    text = validate(ENTRY)
    write_best_effort("/output/entry.txt", text)
    write_best_effort("entry.txt", text)
    print(text)


if __name__ == "__main__":
    main()
