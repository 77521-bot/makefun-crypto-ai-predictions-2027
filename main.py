"""make.fun entry: One Bold Line: Crypto and AI Predictions for 2027."""

import os

TEXT = "By 2027 the winning crypto won't be the loudest coin, it'll be the quietest infrastructure — and the winning AI won't be the biggest model, it'll be the one that ships."


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
