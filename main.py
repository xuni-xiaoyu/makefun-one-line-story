import os

LINE = (
    "Every morning the lighthouse keeper set out two cups, one for the wife "
    "the sea took in 1987; on his last morning before automation, both cups "
    "were empty and a wet footprint dried by the door."
)


def main():
    assert 1 <= len(LINE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
