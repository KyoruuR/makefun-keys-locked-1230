"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "We only stayed in your coat pocket because you called the spare key "
    "'the reliable one' in front of us on Tuesday, and frankly we needed "
    "one quiet evening indoors to process that."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
