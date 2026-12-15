"""The Fridge Texts at 3AM — one-line entry writer.

The fridge audits tonight's door opens: three visits, same shelf,
cheese moved two inches, nothing taken. Dry, observant, keeping a list.
"""

import os

ENTRY = (
    "3:07 AM: door opened. 3:09: opened again, same shelf. "
    "3:11: cheese moved two inches. Nothing taken all night. "
    "I'm keeping a list."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
