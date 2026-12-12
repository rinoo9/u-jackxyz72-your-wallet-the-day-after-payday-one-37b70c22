"""The wallet speaks for itself, one day after the salary landed."""

import os

LINE = (
    "Yesterday I held a whole salary; after rent, token listrik and a "
    "Rp450,000 shoe 'investment', it's me, Rp18,500 and one Indomie "
    "pretending we're a savings account."
)


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("the honest line must fit in 200 characters")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
