from pathlib import Path


def main() -> None:
    sentence = (
        "Toast the dry noodle cake in a skillet until nutty, then simmer it in broth; "
        "browned edges perfume the bowl and keep every springy strand toothsome."
    )
    Path("/output/entry.txt").write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    main()
