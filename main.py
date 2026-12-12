import os

LINE = (
    "Two stars: third packet this week, boiled at 2:07 a.m., eaten from "
    "the pot over a deadline due at nine. He calls it dinner; I'm the "
    "fire extinguisher he eats."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
