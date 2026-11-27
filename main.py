"""One-line entry for Worst AI pickup line: writes the line the judge reads to /output/entry.txt."""

import os

LINE = (
    "I've optimized my approach to you: please hold while I deploy feelings_v2.jar. Error 403: hug denied. Retry? [y/N]"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
