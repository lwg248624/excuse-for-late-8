import os

LINE = (
    "My grandmother video-called to show me her new dentures, "
    "and you don't hang up on a woman mid-demonstration."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
