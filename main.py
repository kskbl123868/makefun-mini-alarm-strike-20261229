import os

ENTRY = (
    "I won't ring again until that gym bag by the door, untouched since "
    "Thursday, stops being set dressing for a healthier person."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
