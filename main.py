"""Friday-deploy one-liner, written to the judge's entry file."""
from pathlib import Path

LINE = "I deployed on Friday because my weekend plans were just 'sit near a laptop, refreshing a dashboard, lying to my family.'"
LIMIT = 140  # characters


def checked_line():
    value = LINE.strip()
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("line outside the gate")
    return value


def emit():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(checked_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
