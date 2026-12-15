"""One excuse for missing the 9 AM call.

No alarm, no traffic: a reading-comprehension failure.
"""

import os

ENTRY = (
    "Sorry I missed the 9 AM call — my calendar said '9 AM' "
    "and my brain read it as a suggestion, not a time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
