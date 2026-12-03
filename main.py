"""The Router's Alibi — make.fun entry.

Writes one funny line, spoken in the voice of a WiFi router,
to /output/entry.txt. Standard library only, deterministic output.
"""

import os

LINE = (
    "I dropped you mid-interview on purpose \u2014 if you get the job, "
    "you'll move out, and I'll be left blinking alone in an empty flat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
