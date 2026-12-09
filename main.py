"""One Line, One Whole Story entry: write the story to /output/entry.txt."""

from pathlib import Path

STORY = (
    "Every morning the lighthouse keeper set out two cups, one for the wife "
    "the sea took in 1987; on his last morning before automation, both cups "
    "were empty and a wet footprint dried by the door."
)
CAP = 240


def checked(text: str) -> str:
    if len(text) > CAP:
        raise ValueError(f"story runs {len(text)} chars, cap is {CAP}")
    return text


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    text = checked(STORY)
    destination.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
