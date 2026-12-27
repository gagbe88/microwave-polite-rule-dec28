"""Contest entry: one polite rule to tape onto a shared office microwave."""

import os

LINE = (
    "Please cover your bowl, wipe the glass, and take your Tupperware home. "
    "I reheat lunches; I do not curate them for future archaeologists. "
    "With warm regards, the microwave."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
