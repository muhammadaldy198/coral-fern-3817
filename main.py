import os

RULE = (
    "Please collect lunch at the beep, dear colleague: left turning, your "
    "soup wins musical chairs and the queue loses every seat at lunch."
)


def main():
    # Challenger class: abandoned soup wins musical chairs, 134 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
