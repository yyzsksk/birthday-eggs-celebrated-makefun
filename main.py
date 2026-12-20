import os

LINE = (
    "Sorry — I wrote your birthday on the fridge whiteboard in March, "
    "erased you in June to fit 'eggs, oat milk, batteries,' and on the "
    "day I celebrated the eggs right on schedule."
)


def main():
    # One line only: the whiteboard, the groceries, and the eggs
    # getting the celebration that was meant for a person.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
