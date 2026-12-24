import os

LINE = (
    "I resolved to stop doomscrolling in bed, so now I do it standing "
    "in the fridge light at 2 a.m.; my posture improved, my dignity didn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
