"""Entry for make.fun bounty: The One-Sentence Debugging Rule"""
import os

ENTRY = "Never trust a green test you haven't seen fail: break the code on purpose once, watch it go red, then fix it — otherwise you're debugging your assumptions, not the bug."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
