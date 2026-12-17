"""Custody of the Blanket — your pillow texts you at midnight.

Entry for make.fun bounty
``u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364``.

The text message is built from its parts (timestamp, grievance,
ultimatum) so the escalation stays readable, then written to
``/output/entry.txt`` in the make.fun gate format: one line, at most
140 characters, ending with a period. Pure standard library.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140

# A 12:04 a.m. text should escalate fast: timestamp, the cool-side
# flipping grievance, then the custody ultimatum as the punchline.
TIMESTAMP = "12:04 a.m."
GRIEVANCE = "You flipped me to the cool side three times"
ULTIMATUM = "commit to a side, or I'm filing for custody of the blanket."


def build_entry() -> str:
    """Assemble the pillow's midnight text exactly as judged."""
    return f"{TIMESTAMP} {GRIEVANCE} — {ULTIMATUM}"


def main() -> None:
    entry = build_entry()
    # Gate guard: one line, <=140 chars, and it must end with a period.
    if "\n" in entry or len(entry) > MAX_CHARS or not entry.endswith("."):
        raise ValueError(f"entry is {len(entry)} chars / bad ending, gate rejects it")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
