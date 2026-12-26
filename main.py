"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes one single sentence (at most 240 characters) to /output/entry.txt.
"""
import os

LINE = (
    "Every morning I promise myself I'll sleep early tonight, "
    "then set the alarm for a disciplined person who, judging by "
    "the phone charger cable across my chest, does not live here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
