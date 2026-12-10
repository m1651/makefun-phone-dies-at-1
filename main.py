"""Write one funny line about a phone dying at 1% battery to /output/entry.txt."""

import os

JOKE = "My phone died at 1% mid-text, so my last words are 'ok see you at—' — my friends have already filed a missing person report."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    # Defensive gate check: the scorer requires UTF-8 text of 1-140
    # characters, a single line, and not only whitespace. Fail loudly
    # instead of writing an entry the gate would refuse.
    if not (1 <= len(JOKE) <= 140):
        raise ValueError(f"joke is {len(JOKE)} characters, must be 1-140")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    if not JOKE.strip():
        raise ValueError("joke must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
