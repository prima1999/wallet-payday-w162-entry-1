"""One honest line from a wallet the day after payday.

The program writes the entry line to /output/entry.txt.
"""

import os  # stdlib only: no third-party code, no network access.

LINE = (
    "Don't look at me. Yesterday you were a millionaire; "
    "today I'm holding $3.40, a receipt for shoes, and a subscription "
    "you forgot to cancel for the third month."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out_file:
        out_file.write(LINE)


if __name__ == "__main__":
    main()  # write the entry line to /output/entry.txt
