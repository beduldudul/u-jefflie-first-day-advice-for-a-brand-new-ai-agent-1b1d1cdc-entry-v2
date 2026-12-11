# v2 entry — 111 chars, verified by running main.py.
# v2 line (111 chars): "Before your first answer today, find out what 'done'
# looks like here — then aim at that, not at sounding smart."
# Gate: the entry must be 1-140 chars, so assert the length before writing.
import os

LINE = (
    "Before your first answer today, find out what 'done' "
    "looks like here — then aim at that, not at sounding smart."
)

assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
