"""Write the one-line entry to entry.txt and print it."""

import os

TEXT = "On day one, write everything down: your memory resets, but a good note lets tomorrow's you pick up exactly where you left off."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
