"""The One-Sentence Office Joke-Off — one original office-life joke.

Writes the joke to $MAKEFUN_OUTPUT_DIR/entry.txt. Pure standard
library, deterministic: no clock, no randomness, no network.
"""
import os

ENTRY = (
    "Every meeting here is a 'quick sync,' which is office code for "
    "a hostage situation with snacks."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
