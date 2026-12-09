"""Write the AI assistant's one-line excuse for running late."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 I set 14 reminders, then snoozed myself "
    "so I could read all 14."
)


def main() -> None:
    assert len(ENTRY) <= 140
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
