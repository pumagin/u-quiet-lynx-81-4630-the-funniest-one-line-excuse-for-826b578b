import os

LINE = (
    "I set 14 alarms labelled 'DO NOT RUIN THIS,' hid your gift in my fridge, "
    "then ate your cake half-asleep at 3 a.m. and woke up convinced we'd "
    "celebrated — the crumbs ratted me out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
