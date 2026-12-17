"""Writes one sentence explaining a modern job so grandma laughs."""

import os

LINE = (
    "Grandma, I'm a cloud engineer: I rent out invisible filing cabinets "
    "to companies and get paged at 3 a.m. when one falls over."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
