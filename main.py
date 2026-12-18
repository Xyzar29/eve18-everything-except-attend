import os

LINE = (
    "Sorry, I did everything except attend: RSVP'd, "
    "prepped my talking points, even ironed my shirt."
)


def check(line: str) -> None:
    # The bounty form: one English sentence, at most 20 words, 1-150 chars.
    assert 1 <= len(line) <= 150
    assert len(line.split()) <= 20
    assert line.endswith(".") and line.count(".") == 1


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
