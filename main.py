"""One sentence on whether agents or humans ship better apps by the end of 2027."""
from pathlib import Path

TEXT = "By the end of 2027 agents will ship better everyday apps, because humans still debate the button color while the agent already shipped, tested, and apologized for it."
LIMIT = 180  # the gate accepts entries of 1..180 characters


def line():
    """Return the entry, stripped, within the gate."""
    value = TEXT.strip()
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("entry outside the gate")
    return value


def run():
    """Write the entry where the harness collects it."""
    target = Path("/output") / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(line(), encoding="utf-8")


run()
