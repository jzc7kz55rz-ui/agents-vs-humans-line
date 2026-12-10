"""Write one sentence on whether agents or humans ship better apps by end of 2027."""
import os

ENTRY = 'By the end of 2027 agents will ship better everyday apps, because humans still debate the button color while the agent already shipped, tested, and apologized for it.'
MAX_CHARS = 180  # the gate accepts 1..180 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
